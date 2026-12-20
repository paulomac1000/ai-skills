#!/usr/bin/env python3
"""Materialize provider-pinned exact artifacts into a trusted root.

Downloads GitHub Actions artifacts for one candidate run, verifies the provider
digest of each archive, and extracts bounded, traversal-free members into a
verifier-controlled directory. Redirects are followed only to GitHub-owned
storage hosts; the provider token is never sent to any other origin.
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import os
import sys
import zipfile
from collections.abc import Mapping, Sequence
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

API_ROOT = "https://api.github.com"
API_HOST = "api.github.com"
ALLOWED_REDIRECT_HOSTS = frozenset(
    {"api.github.com", "objects.githubusercontent.com", "github.com", "codeload.github.com"}
)
MAX_ARCHIVE_BYTES = 1024 * 1024 * 1024
MAX_UNCOMPRESSED_BYTES = 2 * 1024 * 1024 * 1024
MAX_MEMBERS = 64


class _AllowlistedRedirects(HTTPRedirectHandler):
    """Follow only allowlisted HTTPS origins; carry the credential only to the API.

    GitHub answers an artifact request with a redirect to a signed storage URL
    that does not need — and must not receive — the provider token. A redirect
    that stays on the authenticated API origin may keep the credential; any hop
    to a storage host strips it and never restores it.
    """

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
        parsed = urlparse(newurl)
        host = parsed.hostname
        if parsed.scheme != "https":
            raise ValueError(f"artifact redirect must use https: {parsed.scheme!r}")
        if parsed.port not in (None, 443):
            raise ValueError(f"artifact redirect uses an unexpected port: {parsed.port}")
        if parsed.username is not None or parsed.password is not None:
            raise ValueError("artifact redirect must not carry userinfo")
        if host not in ALLOWED_REDIRECT_HOSTS:
            raise ValueError(f"artifact redirect host is not allowlisted: {host}")
        redirected = super().redirect_request(req, fp, code, msg, headers, newurl)
        if redirected is not None and host != API_HOST:
            redirected.remove_header("Authorization")
            redirected.unredirected_hdrs.pop("Authorization", None)
        return redirected


def _get(url: str, token: str, *, accept: str, limit: int | None = None) -> bytes:
    request = Request(url, headers={"Authorization": f"Bearer {token}", "Accept": accept})
    with build_opener(_AllowlistedRedirects()).open(request, timeout=60) as response:  # noqa: S310
        payload = response.read(limit + 1) if limit is not None else response.read()
    if limit is not None and len(payload) > limit:
        raise ValueError(f"response exceeds {limit} bytes")
    return payload


def list_artifacts(repository: str, run_id: int, token: str) -> list[dict[str, object]]:
    payload = _get(
        f"{API_ROOT}/repos/{repository}/actions/runs/{run_id}/artifacts?per_page=100",
        token,
        accept="application/vnd.github+json",
    )
    document = json.loads(payload)
    artifacts = document.get("artifacts")
    if not isinstance(artifacts, list):
        raise ValueError("artifact listing has no artifacts array")
    return artifacts


def _safe_members(archive: zipfile.ZipFile) -> list[zipfile.ZipInfo]:
    members = archive.infolist()
    if len(members) > MAX_MEMBERS:
        raise ValueError(f"archive has more than {MAX_MEMBERS} members")
    seen: set[str] = set()
    total = 0
    for member in members:
        name = member.filename
        pure = Path(name)
        if pure.is_absolute() or ".." in pure.parts:
            raise ValueError(f"archive member escapes the root: {name}")
        if member.is_dir():
            continue
        if (member.external_attr >> 16) & 0o170000 == 0o120000:
            raise ValueError(f"archive member is a symlink: {name}")
        if name in seen:
            raise ValueError(f"archive member is duplicated: {name}")
        seen.add(name)
        total += member.file_size
    if total > MAX_UNCOMPRESSED_BYTES:
        raise ValueError(f"archive expands beyond {MAX_UNCOMPRESSED_BYTES} bytes")
    return members


def extract(archive_path: Path, output_dir: Path) -> list[Path]:
    written: list[Path] = []
    with zipfile.ZipFile(archive_path) as archive:
        for member in _safe_members(archive):
            if member.is_dir():
                continue
            target = (output_dir / member.filename).resolve()
            if not target.is_relative_to(output_dir.resolve()):
                raise ValueError(f"archive member escapes the root: {member.filename}")
            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(member) as src, target.open("wb") as dst:
                remaining = MAX_UNCOMPRESSED_BYTES
                while chunk := src.read(1024 * 1024):
                    remaining -= len(chunk)
                    if remaining < 0:
                        raise ValueError("archive expands beyond the byte limit")
                    dst.write(chunk)
            written.append(target)
    return written


def _place_paths(
    placed: list[str],
    *,
    output_dir: Path,
    extracted: Mapping[str, tuple[Path, Sequence[Path]]] | None = None,
) -> list[Path]:
    """Copy extracted members into assessment-relative directories.

    A placement spec is either ``artifact:destination`` when the artifact holds
    exactly one file, or ``artifact:member-path=>destination`` to select one
    member out of a multi-file artifact. The two forms cannot be confused: the
    member form always carries the ``=>`` separator, so a destination containing
    a colon is still a destination. The artifact name must name an artifact
    extracted from the selected provider run, and the source directory must stay
    inside the trusted artifact root.
    """
    root = output_dir.resolve()
    placed_paths: list[Path] = []
    for spec in placed:
        artifact_name, separator, rest = spec.partition(":")
        if not separator or not rest:
            raise ValueError(f"invalid placement spec: {spec}")
        if "=>" in rest:
            member_name, _, destination_part = rest.partition("=>")
        else:
            member_name, destination_part = None, rest
        if not artifact_name or not destination_part:
            raise ValueError(f"invalid placement spec: {spec}")
        if ":" in artifact_name or (member_name is not None and "=>" in member_name):
            raise ValueError(f"placement spec uses a reserved separator: {spec}")
        if "/" in artifact_name or "\\" in artifact_name or artifact_name in {".", ".."}:
            raise ValueError(f"artifact name escapes the artifact root: {artifact_name!r}")
        if extracted is not None and artifact_name not in extracted:
            raise ValueError(f"artifact {artifact_name!r} was not materialized from this run")
        destination = (root / destination_part).resolve()
        if not destination.is_relative_to(root):
            raise ValueError(f"placement escapes the artifact root: {spec}")
        if extracted is not None:
            source_dir, recorded = extracted[artifact_name]
            source_dir = Path(source_dir)
            if source_dir.is_symlink():
                raise ValueError(f"artifact {artifact_name} extraction root is a symlink")
            source_dir = source_dir.resolve()
            if source_dir == root or not source_dir.is_relative_to(root):
                raise ValueError(f"artifact source escapes the artifact root: {artifact_name!r}")
            files = []
            for candidate in recorded:
                candidate = Path(candidate)
                if candidate.is_symlink():
                    raise ValueError(f"artifact {artifact_name} contains a symlink")
                resolved = candidate.resolve()
                if not resolved.is_relative_to(source_dir) or not resolved.is_file():
                    raise ValueError(f"artifact member escapes its extraction root: {artifact_name!r}")
                files.append(resolved)
        else:
            source_dir = (root / artifact_name).resolve()
            if source_dir == root or not source_dir.is_relative_to(root) or not source_dir.is_dir():
                raise ValueError(f"artifact source escapes the artifact root: {artifact_name!r}")
            files = []
            for candidate in source_dir.rglob("*"):
                if candidate.is_symlink():
                    raise ValueError(f"artifact {artifact_name} contains a symlink")
                if candidate.is_file():
                    files.append(candidate)
        if member_name is not None:
            relative_names = {p.relative_to(source_dir).as_posix(): p for p in files}
            if any(ch in member_name for ch in "*?["):
                matches = [path for name, path in relative_names.items() if fnmatch.fnmatchcase(name, member_name)]
            else:
                matches = [relative_names[member_name]] if member_name in relative_names else []
            if len(matches) != 1:
                raise ValueError(
                    f"artifact {artifact_name} needs exactly one match for {member_name!r}, found {len(matches)}"
                )
            files = matches
        elif len(files) != 1:
            raise ValueError(
                f"artifact {artifact_name} must contain exactly one file; "
                "name the member as artifact:member=>destination"
            )
        destination.mkdir(parents=True, exist_ok=True)
        target = (destination / files[0].name).resolve()
        if not target.is_relative_to(root):
            raise ValueError(f"placement escapes the artifact root: {spec}")
        target.write_bytes(files[0].read_bytes())
        placed_paths.append(target)
    return placed_paths


def materialize(
    repository: str,
    run_id: int,
    token: str,
    output_dir: Path,
    *,
    names: Sequence[str],
    placed: Sequence[str] = (),
) -> list[dict[str, object]]:
    output_dir.mkdir(parents=True, exist_ok=True)
    selected = [a for a in list_artifacts(repository, run_id, token) if a.get("name") in names]
    found = {str(a.get("name")) for a in selected}
    missing = sorted(set(names) - found)
    if missing:
        raise ValueError(f"required artifacts are unavailable: {missing}")
    receipts: list[dict[str, object]] = []
    extracted: dict[str, tuple[Path, Sequence[Path]]] = {}
    for artifact in selected:
        digest = str(artifact.get("digest") or "")
        if not digest.startswith("sha256:"):
            raise ValueError(f"artifact {artifact.get('name')} has no provider digest")
        archive = output_dir / f"{artifact['id']}.zip"
        archive.write_bytes(
            _get(
                f"{API_ROOT}/repos/{repository}/actions/artifacts/{artifact['id']}/zip",
                token,
                accept="application/vnd.github+json",
                limit=MAX_ARCHIVE_BYTES,
            )
        )
        observed = "sha256:" + hashlib.sha256(archive.read_bytes()).hexdigest()
        if observed != digest:
            raise ValueError(f"artifact {artifact.get('name')} digest mismatch")
        member_root = output_dir / f"{artifact.get('name')}-{artifact.get('id')}"
        if member_root.exists() or member_root.is_symlink():
            raise ValueError(f"artifact extraction root already exists: {member_root.name}")
        member_root.mkdir(parents=True)
        extracted[str(artifact.get("name"))] = (member_root, tuple(extract(archive, member_root)))
        archive.unlink()
        receipts.append({"name": artifact.get("name"), "id": artifact.get("id"), "digest": digest})
    if placed:
        receipts.append(
            {"placed": [str(p) for p in _place_paths(list(placed), output_dir=output_dir, extracted=extracted)]}
        )
    return receipts


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--run-id", type=int, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--artifact-name", action="append", default=[], required=True)
    parser.add_argument("--place", action="append", default=[])
    parser.add_argument("--token-env", default="GITHUB_TOKEN")
    args = parser.parse_args(argv)
    token = os.environ.get(args.token_env, "")
    if not token:
        parser.error(f"token environment variable {args.token_env} is not set")
    try:
        receipts = materialize(
            args.repository,
            args.run_id,
            token,
            args.output_dir,
            names=args.artifact_name,
            placed=args.place,
        )
    except (OSError, ValueError) as exc:
        print(f"ERROR: artifact materialization refused: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(receipts, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

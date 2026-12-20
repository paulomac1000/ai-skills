"""Exact-artifact materialization must refuse unsafe or unverifiable archives."""

from __future__ import annotations

import importlib.util
import sys
import zipfile
from pathlib import Path
from types import ModuleType

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "materialize_exact_artifacts", SCRIPTS / "materialize_exact_artifacts.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


MATERIALIZE = _load()


def _zip(tmp_path: Path, members: dict[str, bytes]) -> Path:
    path = tmp_path / "artifact.zip"
    with zipfile.ZipFile(path, "w") as archive:
        for name, data in members.items():
            archive.writestr(name, data)
    return path


def test_valid_archive_extracts(tmp_path: Path) -> None:
    archive = _zip(tmp_path, {"wheel.whl": b"wheel"})
    written = MATERIALIZE.extract(archive, tmp_path / "out")
    assert [p.name for p in written] == ["wheel.whl"]
    assert (tmp_path / "out" / "wheel.whl").read_bytes() == b"wheel"


@pytest.mark.parametrize("name", ["../escape.txt", "/absolute.txt", "nested/../../escape.txt"])
def test_traversal_and_absolute_members_are_refused(tmp_path: Path, name: str) -> None:
    archive = _zip(tmp_path, {name: b"x"})
    with pytest.raises(ValueError, match="escapes"):
        MATERIALIZE.extract(archive, tmp_path / "out")


def test_symlink_member_is_refused(tmp_path: Path) -> None:
    path = tmp_path / "artifact.zip"
    info = zipfile.ZipInfo("link")
    info.external_attr = 0o120777 << 16
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr(info, "target")
    with pytest.raises(ValueError, match="symlink"):
        MATERIALIZE.extract(path, tmp_path / "out")


def test_duplicate_members_are_refused(tmp_path: Path) -> None:
    path = tmp_path / "artifact.zip"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("same.txt", b"1")
        archive.writestr("same.txt", b"2")
    with pytest.raises(ValueError, match="duplicated"):
        MATERIALIZE.extract(path, tmp_path / "out")


def test_member_count_is_bounded(tmp_path: Path) -> None:
    members = {f"f{i}.bin": b"x" for i in range(MATERIALIZE.MAX_MEMBERS + 1)}
    archive = _zip(tmp_path, members)
    with pytest.raises(ValueError, match="members"):
        MATERIALIZE.extract(archive, tmp_path / "out")


def test_uncompressed_size_is_bounded(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(MATERIALIZE, "MAX_UNCOMPRESSED_BYTES", 8)
    archive = _zip(tmp_path, {"big.bin": b"x" * 32})
    with pytest.raises(ValueError, match="expands"):
        MATERIALIZE.extract(archive, tmp_path / "out")


def test_missing_provider_digest_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(MATERIALIZE, "list_artifacts", lambda *a, **k: [{"name": "exact-wheel", "id": 1}])
    with pytest.raises(ValueError, match="provider digest"):
        MATERIALIZE.materialize("owner/repo", 1, "token", tmp_path / "out", names=["exact-wheel"])


def test_missing_artifact_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(MATERIALIZE, "list_artifacts", lambda *a, **k: [])
    with pytest.raises(ValueError, match="unavailable"):
        MATERIALIZE.materialize("owner/repo", 1, "token", tmp_path / "out", names=["exact-wheel"])


def test_digest_mismatch_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        MATERIALIZE,
        "list_artifacts",
        lambda *a, **k: [{"name": "exact-wheel", "id": 7, "digest": "sha256:" + "0" * 64}],
    )
    monkeypatch.setattr(MATERIALIZE, "_get", lambda *a, **k: b"zip-bytes")
    with pytest.raises(ValueError, match="digest mismatch"):
        MATERIALIZE.materialize("owner/repo", 1, "token", tmp_path / "out", names=["exact-wheel"])


def test_redirect_host_is_allowlisted() -> None:
    handler = MATERIALIZE._AllowlistedRedirects()
    request = __import__("urllib.request", fromlist=["Request"]).Request("https://api.github.com/x")
    with pytest.raises(ValueError, match="allowlisted"):
        handler.redirect_request(request, None, 302, "Found", {}, "https://evil.example/x")


def test_redirect_to_signed_storage_drops_the_provider_credential() -> None:
    """A signed storage URL must never receive the provider Authorization header."""
    from urllib.request import Request

    handler = MATERIALIZE._AllowlistedRedirects()
    request = Request(
        "https://api.github.com/repos/o/r/actions/artifacts/1/zip",
        headers={"Authorization": "Bearer provider-secret"},
    )
    redirected = handler.redirect_request(
        request, None, 302, "Found", {}, "https://objects.githubusercontent.com/signed?x=1"
    )

    assert redirected is not None
    assert "Authorization" not in redirected.headers
    assert "Authorization" not in redirected.unredirected_hdrs


def test_api_origin_redirect_keeps_the_credential_and_bad_origins_are_refused() -> None:
    """Credential stays inside the authenticated API boundary; transport checks fail closed."""
    from urllib.request import Request

    handler = MATERIALIZE._AllowlistedRedirects()
    request = Request("https://api.github.com/x", headers={"Authorization": "Bearer provider-secret"})

    same_origin = handler.redirect_request(
        request, None, 302, "Found", {}, "https://api.github.com/repos/o/r/artifacts"
    )
    assert same_origin is not None
    assert same_origin.headers.get("Authorization") == "Bearer provider-secret"

    for bad in (
        "http://api.github.com/x",
        "https://api.github.com:8443/x",
        "https://user:pass@api.github.com/x",
    ):
        with pytest.raises(ValueError):
            handler.redirect_request(request, None, 302, "Found", {}, bad)


def test_placement_copies_single_member_to_assessment_relative_dir(tmp_path: Path) -> None:
    root = tmp_path / "out"
    member = root / "wheel-artifact" / "pkg-1.0.0-py3-none-any.whl"
    member.parent.mkdir(parents=True)
    member.write_bytes(b"wheel")
    placed = MATERIALIZE._place_paths(["wheel-artifact:evidence/dist"], output_dir=root)
    assert placed[0] == (root / "evidence" / "dist" / member.name).resolve()
    assert placed[0].read_bytes() == b"wheel"


def test_placement_escapes_are_refused(tmp_path: Path) -> None:
    root = tmp_path / "out"
    member = root / "wheel-artifact" / "a.whl"
    member.parent.mkdir(parents=True)
    member.write_bytes(b"x")
    with pytest.raises(ValueError, match="escapes"):
        MATERIALIZE._place_paths(["wheel-artifact:../escape"], output_dir=root)


def test_placement_requires_exactly_one_member(tmp_path: Path) -> None:
    root = tmp_path / "out"
    directory = root / "wheel-artifact"
    directory.mkdir(parents=True)
    (directory / "a.whl").write_bytes(b"a")
    (directory / "b.whl").write_bytes(b"b")
    with pytest.raises(ValueError, match="exactly one file"):
        MATERIALIZE._place_paths(["wheel-artifact:evidence/dist"], output_dir=root)


def test_multi_member_artifact_requires_and_honours_member_selection(tmp_path: Path) -> None:
    """A wheel artifact carrying checksums and metadata selects exactly the wheel."""
    root = tmp_path / "out"
    artifact = root / "wheel-artifact"
    (artifact / "dist").mkdir(parents=True)
    (artifact / "dist" / "pkg-1.0.0-py3-none-any.whl").write_bytes(b"wheel")
    (artifact / "SHA256SUMS").write_bytes(b"sum")
    (artifact / "metadata.json").write_bytes(b"{}")

    with pytest.raises(ValueError, match="exactly one file"):
        MATERIALIZE._place_paths(["wheel-artifact:evidence/dist"], output_dir=root)

    placed = MATERIALIZE._place_paths(
        ["wheel-artifact:dist/pkg-1.0.0-py3-none-any.whl=>evidence/dist"], output_dir=root
    )
    assert placed[0] == (root / "evidence" / "dist" / "pkg-1.0.0-py3-none-any.whl").resolve()
    assert placed[0].read_bytes() == b"wheel"
    with pytest.raises(ValueError, match="needs exactly one match"):
        MATERIALIZE._place_paths(["wheel-artifact:dist/other.whl=>evidence/dist"], output_dir=root)


def test_source_directory_and_selector_containment(tmp_path: Path) -> None:
    root = tmp_path / "out"
    (root / "selected").mkdir(parents=True)
    (root / "selected" / "artifact.bin").write_bytes(b"ok")
    (root / "outside.txt").write_bytes(b"secret")
    (root / "other").mkdir()
    (root / "other" / "artifact.bin").write_bytes(b"other")

    # The artifact must be one selected from this provider run.
    with pytest.raises(ValueError, match="not materialized"):
        MATERIALIZE._place_paths(
            ["selected:artifact.bin=>evidence"],
            output_dir=root,
            extracted={"different": (root / "selected", [root / "selected" / "artifact.bin"])},
        )
    # Parent traversal, absolute paths and separators in the artifact name fail.
    for spec in ("..:outside.txt=>evidence", "/etc:passwd=>evidence", "a/b:artifact.bin=>evidence"):
        with pytest.raises(ValueError):
            MATERIALIZE._place_paths([spec], output_dir=root)


def _zip_bytes(members: dict[str, bytes]) -> bytes:
    import io
    import zipfile

    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for name, payload in members.items():
            archive.writestr(name, payload)
    return buffer.getvalue()


def _rewrite_digest(archive: bytes) -> tuple[str, bytes]:
    import hashlib

    return "sha256:" + hashlib.sha256(archive).hexdigest(), archive


def test_stale_members_from_an_earlier_extraction_are_never_selected(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A reused output directory must not lend an old wheel to a new artifact."""
    archive = _zip_bytes({"metadata.json": b"{}"})
    digest, archive = _rewrite_digest(archive)
    monkeypatch.setattr(
        MATERIALIZE,
        "list_artifacts",
        lambda *a, **k: [{"name": "wheel-artifact", "id": 11, "digest": digest}],
    )
    monkeypatch.setattr(MATERIALIZE, "_get", lambda *a, **k: archive)

    output = tmp_path / "out"
    (output / "wheel-artifact" / "dist").mkdir(parents=True)
    (output / "wheel-artifact" / "dist" / "old.whl").write_bytes(b"stale")

    with pytest.raises(ValueError, match="needs exactly one match"):
        MATERIALIZE.materialize(
            "o/r",
            1,
            "t",
            output,
            names=["wheel-artifact"],
            placed=["wheel-artifact:dist/*.whl=>evidence/dist"],
        )


def test_reused_extraction_root_and_unknown_artifact_are_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    archive = _zip_bytes({"dist/pkg.whl": b"wheel"})
    digest, archive = _rewrite_digest(archive)
    monkeypatch.setattr(
        MATERIALIZE,
        "list_artifacts",
        lambda *a, **k: [{"name": "wheel-artifact", "id": 22, "digest": digest}],
    )
    monkeypatch.setattr(MATERIALIZE, "_get", lambda *a, **k: archive)

    output = tmp_path / "out"
    (output / "wheel-artifact-22").mkdir(parents=True)
    with pytest.raises(ValueError, match="already exists"):
        MATERIALIZE.materialize("o/r", 1, "t", output, names=["wheel-artifact"])

    (output / "wheel-artifact-22").rmdir()
    with pytest.raises(ValueError, match="not materialized"):
        MATERIALIZE.materialize(
            "o/r",
            1,
            "t",
            output,
            names=["wheel-artifact"],
            placed=["other-artifact:dist/pkg.whl=>evidence/dist"],
        )

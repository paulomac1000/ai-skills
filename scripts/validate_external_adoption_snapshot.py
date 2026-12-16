#!/usr/bin/env python3
"""Run canonical external adoption against a digest-pinned detached assessment.

The reference contract permits an assessment that is "committed with the
implementation or retained as an immutable release artifact". The canonical
``contracts/validate_external_adoption.py`` CLI reads the first form only, so
this thin entrypoint supplies the second form and delegates every binding to
the canonical implementation: candidate identity, immutable catalogs, schema,
provider evidence, artifact digests, reviewer independence and approval.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = ROOT / "contracts"
if str(CONTRACTS) not in sys.path:
    sys.path.insert(0, str(CONTRACTS))

import validate_external_adoption as canonical  # noqa: E402

MAX_SNAPSHOT_BYTES = canonical.MAX_DOCUMENT_BYTES


def load_snapshot(path: Path) -> "dict[str, object] | object":
    """Load and bound the detached assessment snapshot."""
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise ValueError(f"assessment snapshot cannot be read: {exc}") from exc
    if len(raw) > MAX_SNAPSHOT_BYTES:
        raise ValueError(f"assessment snapshot exceeds {MAX_SNAPSHOT_BYTES} bytes")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("assessment snapshot must be UTF-8") from exc
    return canonical._mapping_from_text(text, path.name)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assessment-snapshot", type=Path, required=True)
    parser.add_argument("--candidate-root", type=Path, required=True)
    parser.add_argument("--candidate-repository", required=True)
    parser.add_argument("--candidate-revision", required=True)
    parser.add_argument("--authority-root", type=Path, required=True)
    parser.add_argument("--authority-repository", required=True)
    parser.add_argument("--authority-revision", required=True)
    parser.add_argument("--authority-workflow-path", required=True)
    parser.add_argument("--artifact-root", type=Path, default=None)
    parser.add_argument("--github-token-env", default="GITHUB_TOKEN")
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    args = parser.parse_args(argv)

    token = __import__("os").environ.get(args.github_token_env, "")
    if not token:
        parser.error(f"provider token environment variable {args.github_token_env} is not set")
    try:
        candidate_root = args.candidate_root.resolve(strict=True)
        authority_root = args.authority_root.resolve(strict=True)
        candidate_repository, candidate_revision = canonical._external_candidate(
            args.candidate_repository,
            args.candidate_revision,
        )
        canonical.trusted_sources._verify_candidate_identity(
            candidate_root,
            candidate_repository,
            candidate_revision,
        )
        assessment = load_snapshot(args.assessment_snapshot)
        findings = canonical.validate_external_adoption(
            assessment,
            candidate_root=candidate_root,
            candidate_repository=candidate_repository,
            candidate_revision=candidate_revision,
            authority_root=authority_root,
            authority_repository=args.authority_repository,
            authority_revision=args.authority_revision,
            authority_workflow_path=args.authority_workflow_path,
            token=token,
            as_of=args.as_of,
            artifact_root=args.artifact_root,
        )
    except (OSError, ValueError) as exc:
        print(f"ERROR: snapshot adoption validation could not start: {exc}", file=sys.stderr)
        return 1
    for finding in findings:
        print(finding, file=sys.stderr)
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Exact artifacts must be verifiable without weakening pristine source identity."""

from __future__ import annotations

import inspect
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = ROOT / "contracts"
if str(CONTRACTS) not in sys.path:
    sys.path.insert(0, str(CONTRACTS))

import validate_adoption as canonical  # noqa: E402
import validate_trusted_executable_sources as trusted_sources  # noqa: E402


def _git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=root, check=True, capture_output=True, text=True
    ).stdout.strip()


def _candidate(tmp_path: Path) -> tuple[Path, str]:
    root = tmp_path / "candidate"
    root.mkdir()
    _git(root, "init", "-q")
    _git(root, "config", "user.email", "candidate@example.test")
    _git(root, "config", "user.name", "Candidate")
    _git(root, "remote", "add", "origin", "https://github.com/owner/repo")
    (root / "README.md").write_text("candidate\n", encoding="utf-8")
    _git(root, "add", "README.md")
    _git(root, "commit", "-q", "-m", "candidate")
    return root, _git(root, "rev-parse", "HEAD")


def test_artifact_materialized_inside_checkout_violates_pristine_identity(tmp_path: Path) -> None:
    """The current contract makes artifact presence and pristine identity mutually exclusive."""
    root, revision = _candidate(tmp_path)
    artifact = root / "evidence" / "dist" / "candidate-0.0.0-py3-none-any.whl"
    artifact.parent.mkdir(parents=True)
    artifact.write_bytes(b"wheel-bytes")

    with pytest.raises(ValueError, match="pristine"):
        trusted_sources._verify_candidate_identity(root, "owner/repo", revision)


def test_validate_document_accepts_a_trusted_artifact_root() -> None:
    """A verifier-supplied artifact root must exist as an explicit contract surface."""
    parameters = inspect.signature(canonical.validate_document).parameters
    assert "artifact_root" in parameters, (
        "validate_document has no artifact_root parameter, so exact artifacts cannot be "
        "validated without dirtying the immutable candidate checkout"
    )


def test_external_adoption_accepts_a_trusted_artifact_root() -> None:
    parameters = inspect.signature(canonical.validate_document).parameters
    root_parameter = parameters.get("artifact_root")
    assert root_parameter is not None and root_parameter.default is None, (
        "artifact_root must be optional so existing callers keep the repository root"
    )


def test_artifact_base_prefers_trusted_root(tmp_path: Path) -> None:
    source = tmp_path / "candidate"
    artifacts = tmp_path / "artifacts"
    source.mkdir()
    artifacts.mkdir()
    assert canonical._artifact_base(source, artifacts) == artifacts.resolve()
    assert canonical._artifact_base(source, None) == source


def test_artifact_base_rejects_symlink_and_missing_root(tmp_path: Path) -> None:
    source = tmp_path / "candidate"
    source.mkdir()
    real = tmp_path / "real"
    real.mkdir()
    link = tmp_path / "link"
    link.symlink_to(real, target_is_directory=True)
    with pytest.raises(ValueError, match="symlink"):
        canonical._artifact_base(source, link)
    with pytest.raises(ValueError, match="readable"):
        canonical._artifact_base(source, tmp_path / "missing")


def test_artifact_base_rejects_file_root(tmp_path: Path) -> None:
    source = tmp_path / "candidate"
    source.mkdir()
    not_a_dir = tmp_path / "file.txt"
    not_a_dir.write_text("x", encoding="utf-8")
    with pytest.raises(ValueError, match="directory"):
        canonical._artifact_base(source, not_a_dir)


def test_validate_document_threads_artifact_root(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    captured: dict[str, object] = {}
    artifacts = tmp_path / "artifacts"
    artifacts.mkdir()

    def fake_artifacts(*args, **kwargs):  # noqa: ANN002, ANN003
        captured.update(kwargs)
        return []

    monkeypatch.setattr(canonical, "_validate_artifacts", fake_artifacts)
    monkeypatch.setattr(canonical, "_schema_findings", lambda *a, **k: [])
    canonical.validate_document(
        {"schema_version": 1},
        {"skills": {}},
        tmp_path,
        require_approval=False,
        as_of=__import__("datetime").date.today(),
        repository_root=tmp_path,
        artifact_root=artifacts,
    )
    assert captured.get("artifact_root") == artifacts

"""Detached assessment snapshots are opt-in and keep every binding intact."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = ROOT / "contracts"
if str(CONTRACTS) not in sys.path:
    sys.path.insert(0, str(CONTRACTS))


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "external_adoption_detached_snapshot", CONTRACTS / "validate_external_adoption.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


VALIDATOR = _load()


def test_snapshot_loader_accepts_utf8_mapping(tmp_path: Path) -> None:
    snapshot = tmp_path / "assessment.yaml"
    snapshot.write_text("schema_version: 1\nrepository:\n  name: owner/repo\n", encoding="utf-8")
    document = VALIDATOR._load_snapshot_mapping(snapshot)
    assert dict(document)["schema_version"] == 1


def test_snapshot_loader_rejects_oversized_document(tmp_path: Path) -> None:
    snapshot = tmp_path / "assessment.yaml"
    snapshot.write_bytes(b"x" * (VALIDATOR.MAX_DOCUMENT_BYTES + 1))
    with pytest.raises(ValueError, match="exceeds"):
        VALIDATOR._load_snapshot_mapping(snapshot)


def test_snapshot_loader_rejects_non_mapping(tmp_path: Path) -> None:
    snapshot = tmp_path / "assessment.yaml"
    snapshot.write_text("- 1\n- 2\n", encoding="utf-8")
    with pytest.raises(ValueError, match="mapping"):
        VALIDATOR._load_snapshot_mapping(snapshot)


def test_snapshot_loader_rejects_invalid_utf8(tmp_path: Path) -> None:
    snapshot = tmp_path / "assessment.yaml"
    snapshot.write_bytes(b"\xff\xfe\x00")
    with pytest.raises(ValueError, match="UTF-8"):
        VALIDATOR._load_snapshot_mapping(snapshot)


def test_cli_prefers_snapshot_and_never_reads_candidate_object(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    candidate = tmp_path / "candidate"
    candidate.mkdir()
    snapshot = tmp_path / "assessment.yaml"
    snapshot.write_text("schema_version: 1\n", encoding="utf-8")
    captured: dict[str, object] = {}

    def forbidden(*args: object, **kwargs: object) -> None:
        raise AssertionError("candidate Git object must not be read for a detached snapshot")

    def fake_validate(assessment, **kwargs):  # noqa: ANN001, ANN003
        captured["assessment"] = dict(assessment)
        return []

    monkeypatch.setattr(VALIDATOR, "_load_candidate_mapping", forbidden)
    monkeypatch.setattr(VALIDATOR.trusted_sources, "_verify_candidate_identity", lambda *a, **k: None)
    monkeypatch.setattr(VALIDATOR, "validate_external_adoption", fake_validate)
    monkeypatch.setenv("PREFLIGHT_TEST_TOKEN", "token")

    code = VALIDATOR.main(
        [
            "unused-assessment.yaml",
            "--candidate-root",
            str(candidate),
            "--candidate-repository",
            "owner/repo",
            "--candidate-revision",
            "a" * 40,
            "--authority-root",
            str(candidate),
            "--authority-repository",
            "owner/repo",
            "--authority-revision",
            "b" * 40,
            "--authority-workflow-path",
            ".github/workflows/adoption-verifier.yml",
            "--assessment-snapshot",
            str(snapshot),
            "--github-token-env",
            "PREFLIGHT_TEST_TOKEN",
        ]
    )
    assert code == 0
    assert captured["assessment"] == {"schema_version": 1}


def test_cli_without_snapshot_still_reads_candidate_object(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    candidate = tmp_path / "candidate"
    candidate.mkdir()
    called: dict[str, object] = {}

    def fake_candidate(root, revision, relative):  # noqa: ANN001
        called["read"] = (str(root), revision, relative)
        return {"schema_version": 1}

    monkeypatch.setattr(VALIDATOR, "_load_candidate_mapping", fake_candidate)
    monkeypatch.setattr(VALIDATOR.trusted_sources, "_verify_candidate_identity", lambda *a, **k: None)
    monkeypatch.setattr(VALIDATOR, "validate_external_adoption", lambda *a, **k: [])
    monkeypatch.setenv("PREFLIGHT_TEST_TOKEN", "token")

    code = VALIDATOR.main(
        [
            "adoption-assessment.yaml",
            "--candidate-root",
            str(candidate),
            "--candidate-repository",
            "owner/repo",
            "--candidate-revision",
            "a" * 40,
            "--authority-root",
            str(candidate),
            "--authority-repository",
            "owner/repo",
            "--authority-revision",
            "b" * 40,
            "--authority-workflow-path",
            ".github/workflows/adoption-verifier.yml",
            "--github-token-env",
            "PREFLIGHT_TEST_TOKEN",
        ]
    )
    assert code == 0
    assert called["read"][2] == "adoption-assessment.yaml"

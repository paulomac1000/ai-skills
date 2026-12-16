"""The detached assessment entrypoint delegates every binding to the canonical module."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "validate_external_adoption_snapshot", SCRIPTS / "validate_external_adoption_snapshot.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


ENTRYPOINT = _load()


def test_snapshot_loader_accepts_mapping(tmp_path: Path) -> None:
    snapshot = tmp_path / "assessment.yaml"
    snapshot.write_text("schema_version: 1\n", encoding="utf-8")
    assert dict(ENTRYPOINT.load_snapshot(snapshot))["schema_version"] == 1


def test_snapshot_loader_rejects_non_mapping(tmp_path: Path) -> None:
    snapshot = tmp_path / "assessment.yaml"
    snapshot.write_text("- 1\n", encoding="utf-8")
    with pytest.raises(ValueError, match="mapping"):
        ENTRYPOINT.load_snapshot(snapshot)


def test_snapshot_loader_rejects_oversize(tmp_path: Path) -> None:
    snapshot = tmp_path / "assessment.yaml"
    snapshot.write_bytes(b"x" * (ENTRYPOINT.MAX_SNAPSHOT_BYTES + 1))
    with pytest.raises(ValueError, match="exceeds"):
        ENTRYPOINT.load_snapshot(snapshot)


def test_snapshot_loader_rejects_invalid_utf8(tmp_path: Path) -> None:
    snapshot = tmp_path / "assessment.yaml"
    snapshot.write_bytes(b"\xff\xfe")
    with pytest.raises(ValueError, match="UTF-8"):
        ENTRYPOINT.load_snapshot(snapshot)


def _argv(tmp_path: Path) -> list[str]:
    return [
        "--assessment-snapshot",
        str(tmp_path / "snapshot.yaml"),
        "--candidate-root",
        str(tmp_path),
        "--candidate-repository",
        "owner/repo",
        "--candidate-revision",
        "a" * 40,
        "--authority-root",
        str(tmp_path),
        "--authority-repository",
        "owner/authority",
        "--authority-revision",
        "b" * 40,
        "--authority-workflow-path",
        ".github/workflows/adoption-verifier.yml",
        "--github-token-env",
        "SNAPSHOT_TEST_TOKEN",
    ]


def test_entrypoint_delegates_to_canonical_and_reports_findings(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    (tmp_path / "snapshot.yaml").write_text("schema_version: 1\n", encoding="utf-8")
    captured: dict[str, object] = {}

    def fake_validate(assessment, **kwargs):  # noqa: ANN001, ANN003
        captured["assessment"] = dict(assessment)
        captured["repository"] = kwargs["candidate_repository"]
        return [object()]

    monkeypatch.setattr(ENTRYPOINT.canonical, "validate_external_adoption", fake_validate)
    monkeypatch.setattr(ENTRYPOINT.canonical.trusted_sources, "_verify_candidate_identity", lambda *a, **k: None)
    monkeypatch.setenv("SNAPSHOT_TEST_TOKEN", "token")

    code = ENTRYPOINT.main(_argv(tmp_path))
    assert code == 1
    assert captured["assessment"] == {"schema_version": 1}
    assert captured["repository"] == "owner/repo"


def test_entrypoint_refuses_missing_token(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("SNAPSHOT_TEST_TOKEN", raising=False)
    with pytest.raises(SystemExit):
        ENTRYPOINT.main(_argv(tmp_path))


def test_entrypoint_refuses_unreadable_snapshot(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(ENTRYPOINT.canonical.trusted_sources, "_verify_candidate_identity", lambda *a, **k: None)
    monkeypatch.setattr(ENTRYPOINT.canonical, "validate_external_adoption", lambda *a, **k: [])
    monkeypatch.setenv("SNAPSHOT_TEST_TOKEN", "token")
    code = ENTRYPOINT.main(_argv(tmp_path))
    assert code == 1

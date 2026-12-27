"""Validate the portable backlog skill and its behavioral corpus, not model behavior."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/backlog-architect"
TOOLS = ROOT / "skills/skill-architect/tools"


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, *args],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
        timeout=120,
    )


def test_backlog_package_passes_strict_audit() -> None:
    result = _run(
        str(TOOLS / "audit_skill.py"),
        str(SKILL),
        "--repository-root",
        str(ROOT),
        "--strict",
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_backlog_eval_corpus_passes_structural_validation() -> None:
    result = _run(
        str(TOOLS / "validate_skill_evals.py"),
        str(ROOT / "evals/skills/backlog-architect"),
    )
    assert result.returncode == 0, result.stdout + result.stderr

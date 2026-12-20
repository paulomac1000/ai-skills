"""Behavioural tests for the pristine-checkout guard (real git, real bash)."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "verify_pristine_checkouts.sh"

pytestmark = pytest.mark.skipif(
    os.name == "nt",
    reason="the pristine guard runs on the Ubuntu verifier job; Windows has no POSIX bash",
)


def _git(root: Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True, text=True)
    return result.stdout.strip()


def _repo(root: Path) -> str:
    root.mkdir(parents=True, exist_ok=True)
    _git(root, "init", "-q")
    _git(root, "config", "user.email", "t@example.invalid")
    _git(root, "config", "user.name", "t")
    (root / "file.txt").write_text("base\n")
    (root / ".gitignore").write_text("ignored.txt\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "base")
    return _git(root, "rev-parse", "HEAD")


def _run(tmp_path: Path, authority: Path, candidate: Path, a_head: str, c_head: str):
    env = os.environ | {
        "AUTHORITY_ROOT": str(authority),
        "AUTHORITY_HEAD": a_head,
        "CANDIDATE_ROOT": str(candidate),
        "CANDIDATE_HEAD": c_head,
        "RUNNER_TEMP": str(tmp_path),
    }
    return subprocess.run(["bash", str(SCRIPT)], env=env, capture_output=True, text=True, check=False)


def test_clean_checkouts_pass(tmp_path: Path) -> None:
    authority, candidate = tmp_path / "authority", tmp_path / "candidate"
    result = _run(tmp_path, authority, candidate, _repo(authority), _repo(candidate))
    assert result.returncode == 0, result.stderr


def test_modified_checkout_is_refused(tmp_path: Path) -> None:
    authority, candidate = tmp_path / "authority", tmp_path / "candidate"
    a_head, c_head = _repo(authority), _repo(candidate)
    (candidate / "file.txt").write_text("changed\n")
    result = _run(tmp_path, authority, candidate, a_head, c_head)
    assert result.returncode != 0 and "PRISTINE_FAIL" in result.stderr


def test_untracked_and_ignored_files_are_refused(tmp_path: Path) -> None:
    authority, candidate = tmp_path / "authority", tmp_path / "candidate"
    a_head, c_head = _repo(authority), _repo(candidate)
    (candidate / "untracked.txt").write_text("x\n")
    assert _run(tmp_path, authority, candidate, a_head, c_head).returncode != 0
    (candidate / "untracked.txt").unlink()
    (candidate / "ignored.txt").write_text("x\n")
    result = _run(tmp_path, authority, candidate, a_head, c_head)
    assert result.returncode != 0 and "PRISTINE_FAIL" in result.stderr


def test_corrupt_index_is_refused(tmp_path: Path) -> None:
    authority, candidate = tmp_path / "authority", tmp_path / "candidate"
    a_head, c_head = _repo(authority), _repo(candidate)
    index = candidate / ".git" / "index"
    index.write_bytes(b"not-an-index")
    result = _run(tmp_path, authority, candidate, a_head, c_head)
    assert result.returncode != 0 and "PRISTINE_FAIL" in result.stderr


def test_missing_checkout_is_refused(tmp_path: Path) -> None:
    authority, candidate = tmp_path / "authority", tmp_path / "candidate"
    a_head = _repo(authority)
    result = _run(tmp_path, authority, candidate, a_head, "0" * 40)
    assert result.returncode != 0 and "missing" in result.stderr


def test_shell_metacharacters_in_revision_are_not_executed(tmp_path: Path) -> None:
    authority, candidate = tmp_path / "authority", tmp_path / "candidate"
    a_head, c_head = _repo(authority), _repo(candidate)
    injected = tmp_path / "injected"
    payload = f"$(touch {injected})"
    result = _run(tmp_path, authority, candidate, a_head, payload)
    assert result.returncode != 0
    assert not injected.exists()
    bad = _run(tmp_path, authority, candidate, payload, c_head)
    assert bad.returncode != 0 and not injected.exists()


def test_wrong_revision_is_refused(tmp_path: Path) -> None:
    authority, candidate = tmp_path / "authority", tmp_path / "candidate"
    _repo(authority)
    _repo(candidate)
    result = _run(tmp_path, authority, candidate, "a" * 40, "b" * 40)
    assert result.returncode != 0 and "does not match" in result.stderr

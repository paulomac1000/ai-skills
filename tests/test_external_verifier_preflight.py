"""Regressions for the external verifier preflight (no shell, digest-pinned fetch)."""

from __future__ import annotations

import importlib.util
import io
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
        "external_verifier_preflight", SCRIPTS / "external_verifier_preflight.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


PREFLIGHT = _load()
GOOD_URL = "https://raw.githubusercontent.com/owner/repo/abc123/assessment.yaml"


class _Response(io.BytesIO):
    def __enter__(self) -> "_Response":
        return self

    def __exit__(self, *exc: object) -> bool:
        self.close()
        return False


class _Opener:
    def __init__(self, payload: bytes) -> None:
        self.payload = payload
        self.requests: list[str] = []

    def open(self, request, timeout=None) -> _Response:  # noqa: ANN001
        self.requests.append(request.full_url)
        return _Response(self.payload)


@pytest.mark.parametrize(
    ("url", "accepted"),
    [
        (GOOD_URL, True),
        ("https://gist.githubusercontent.com/u/1/raw/abc/f.yaml", True),
        ("http://raw.githubusercontent.com/o/r/a/f.yaml", False),
        ("https://evil.example.com/o/r/a/f.yaml", False),
        ("https://raw.githubusercontent.com.evil.test/o/r/a/f.yaml", False),
        ("https://user:pw@raw.githubusercontent.com/o/r/a/f.yaml", False),
        ("https://raw.githubusercontent.com:443/o/r/a/f.yaml", False),
        ("https://raw.githubusercontent.com/", False),
        ("file:///etc/passwd", False),
    ],
)
def test_url_allowlist(url: str, accepted: bool) -> None:
    if accepted:
        assert PREFLIGHT.validate_url(url) == url
    else:
        with pytest.raises(ValueError):
            PREFLIGHT.validate_url(url)


@pytest.mark.parametrize(
    ("value", "accepted"),
    [
        ("a" * 64, True),
        ("0123456789abcdef" * 4, True),
        ("A" * 64, False),
        ("a" * 63, False),
        ("a" * 65, False),
        ("g" * 64, False),
        ("a" * 64 + "\n", False),
        ("a" * 32 + " " + "a" * 31, False),
        ("", False),
    ],
)
def test_sha256_format_is_strict(value: str, accepted: bool) -> None:
    if accepted:
        assert PREFLIGHT.require_match(value, PREFLIGHT.SHA256, "assessment_sha256") == value
    else:
        with pytest.raises(ValueError):
            PREFLIGHT.require_match(value, PREFLIGHT.SHA256, "assessment_sha256")


def test_digest_mismatch_is_refused_before_write(tmp_path: Path) -> None:
    opener = _Opener(b"schema_version: 1\n")
    payload = PREFLIGHT.fetch_bounded(GOOD_URL, timeout=5, max_bytes=1024, opener=opener)
    digest = PREFLIGHT.digest_of(payload)
    assert digest == PREFLIGHT.digest_of(b"schema_version: 1\n")
    assert PREFLIGHT.fetch_bounded(GOOD_URL, timeout=5, max_bytes=1024, opener=opener) == payload
    with pytest.raises(ValueError):
        PREFLIGHT.require_match(digest.upper(), PREFLIGHT.SHA256, "assessment_sha256")


def test_modified_bytes_change_digest() -> None:
    original = PREFLIGHT.digest_of(b"schema_version: 1\n")
    assert PREFLIGHT.digest_of(b"schema_version: 2\n") != original


def test_empty_document_is_refused() -> None:
    with pytest.raises(ValueError, match="empty"):
        PREFLIGHT.fetch_bounded(GOOD_URL, timeout=5, max_bytes=1024, opener=_Opener(b"  \n"))


def test_oversize_document_is_refused() -> None:
    with pytest.raises(ValueError, match="exceeds"):
        PREFLIGHT.fetch_bounded(GOOD_URL, timeout=5, max_bytes=4, opener=_Opener(b"x" * 5))


def test_redirect_is_refused() -> None:
    from urllib.error import HTTPError

    class _Redirecting:
        def open(self, request, timeout=None):  # noqa: ANN001
            raise HTTPError(request.full_url, 302, "Found", {}, None)  # type: ignore[arg-type]

    with pytest.raises(ValueError, match="redirect"):
        PREFLIGHT.fetch_bounded(GOOD_URL, timeout=5, max_bytes=1024, opener=_Redirecting())


def test_identity_mismatch_is_refused() -> None:
    with pytest.raises(ValueError, match="mismatch"):
        PREFLIGHT.require_equal("owner/other", "owner/repo", "verifier_repository")
    PREFLIGHT.require_equal("owner/repo", "owner/repo", "verifier_repository")


def test_shell_metacharacters_stay_data(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    payload = b"schema_version: 1\n"
    opener = _Opener(payload)
    hostile = "https://raw.githubusercontent.com/o/r/$(touch /tmp/pwned)/a.yaml"
    monkeypatch.setattr(PREFLIGHT, "validate_url", lambda value: value)
    monkeypatch.setattr(PREFLIGHT, "fetch_bounded", lambda *a, **k: payload)
    output = tmp_path / "out.yaml"
    args = PREFLIGHT.argparse.Namespace(
        observed_repository="owner/repo",
        expected_repository="owner/repo",
        observed_revision="a" * 40,
        expected_revision="a" * 40,
        url=hostile,
        sha256=PREFLIGHT.digest_of(payload),
        output=str(output),
        max_bytes=1024,
        timeout=5,
    )
    assert PREFLIGHT.run(args) == output
    assert output.read_bytes() == payload
    assert not Path("/tmp/pwned").exists()

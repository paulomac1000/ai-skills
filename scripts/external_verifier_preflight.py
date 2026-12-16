#!/usr/bin/env python3
"""Preflight one external adoption dispatch.

Proves verifier identity, fetches an assessment snapshot from an allowlisted raw
host without following redirects, and enforces a dispatcher-supplied SHA-256 pin
plus a bounded size and timeout. Untrusted dispatch inputs are validated before
any request is issued; they are never interpolated into shell source.
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener
from collections.abc import Sequence

ALLOWED_HOSTS = frozenset({"raw.githubusercontent.com", "gist.githubusercontent.com"})
SHA256 = re.compile(r"^[0-9a-f]{64}$")
FULL_SHA = re.compile(r"^[0-9a-f]{40}$")
REPOSITORY = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
DEFAULT_MAX_BYTES = 2 * 1024 * 1024
MAX_BYTES_CEILING = 8 * 1024 * 1024


class _RejectRedirects(HTTPRedirectHandler):
    """Refuse redirects so the allowlisted destination cannot drift."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
        return None


def require_match(value: str, pattern: re.Pattern[str], label: str) -> str:
    if not isinstance(value, str) or pattern.fullmatch(value) is None:
        raise ValueError(f"{label} is not valid")
    return value


def require_equal(observed: str, expected: str, label: str) -> None:
    if not hmac.compare_digest(observed, expected):
        raise ValueError(f"{label} mismatch")


def validate_url(value: str) -> str:
    parsed = urlparse(value)
    if parsed.scheme != "https":
        raise ValueError("assessment_url must use https")
    if parsed.hostname not in ALLOWED_HOSTS:
        raise ValueError("assessment_url host is not allowed")
    if parsed.username is not None or parsed.password is not None:
        raise ValueError("assessment_url must not carry user information")
    if parsed.port is not None or parsed.netloc != parsed.hostname:
        raise ValueError("assessment_url must not carry a port or extra authority")
    if not parsed.path or parsed.path == "/":
        raise ValueError("assessment_url must identify a document")
    return value


def digest_of(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fetch_bounded(url: str, *, timeout: float, max_bytes: int, opener=None) -> bytes:
    opener = opener or build_opener(_RejectRedirects())
    request = Request(url, headers={"Accept": "text/yaml, application/yaml, text/plain"})
    try:
        with opener.open(request, timeout=timeout) as response:  # noqa: S310
            payload = response.read(max_bytes + 1)
    except HTTPError as exc:
        if 300 <= exc.code < 400:
            exc.close()
            raise ValueError("assessment_url redirected; redirects are not accepted") from exc
        raise ValueError(f"assessment fetch failed with HTTP {exc.code}") from exc
    except URLError as exc:
        raise ValueError(f"assessment fetch failed: {exc.reason}") from exc
    if len(payload) > max_bytes:
        raise ValueError(f"assessment exceeds {max_bytes} bytes")
    if not payload.strip():
        raise ValueError("assessment document is empty")
    return payload


def run(args: argparse.Namespace) -> Path:
    require_equal(args.observed_repository, args.expected_repository, "verifier_repository")
    require_equal(args.observed_revision, args.expected_revision, "verifier_revision")
    require_match(args.expected_repository, REPOSITORY, "verifier_repository")
    require_match(args.expected_revision, FULL_SHA, "verifier_revision")
    expected_digest = require_match(args.sha256, SHA256, "assessment_sha256")
    url = validate_url(args.url)
    if not 1 <= args.max_bytes <= MAX_BYTES_CEILING:
        raise ValueError("max-bytes is outside the accepted range")
    if not 1 <= args.timeout <= 120:
        raise ValueError("timeout is outside the accepted range")
    payload = fetch_bounded(url, timeout=args.timeout, max_bytes=args.max_bytes)
    observed_digest = digest_of(payload)
    if not hmac.compare_digest(observed_digest, expected_digest):
        raise ValueError("assessment digest does not match the pinned sha256")
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(payload)
    return output


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--observed-repository", required=True)
    parser.add_argument("--expected-repository", required=True)
    parser.add_argument("--observed-revision", required=True)
    parser.add_argument("--expected-revision", required=True)
    parser.add_argument("--url", required=True)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--max-bytes", type=int, default=DEFAULT_MAX_BYTES)
    parser.add_argument("--timeout", type=float, default=30.0)
    args = parser.parse_args(argv)
    try:
        output = run(args)
    except (OSError, ValueError) as exc:
        print(f"ERROR: external verifier preflight refused: {exc}", file=sys.stderr)
        return 1
    print(f"assessment snapshot verified: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

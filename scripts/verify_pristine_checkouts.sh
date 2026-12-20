#!/usr/bin/env bash
# Prove the authority and candidate checkouts stayed pristine for the whole run.
# All revisions arrive through the environment; nothing is interpolated into
# shell source, so dispatch input can never be executed as syntax.
set -euo pipefail

fail() {
  printf 'PRISTINE_FAIL: %s\n' "$1" >&2
  exit 1
}

require_sha() {
  local label="$1" value="$2"
  if [[ ! "$value" =~ ^[0-9a-f]{40}$ ]]; then
    fail "$label is not a 40-hex revision"
  fi
}

check_pristine() {
  local label="$1" root="$2" expected="$3"
  if [ ! -d "$root/.git" ]; then
    fail "$label checkout is missing"
  fi
  local head
  if ! head="$(git -C "$root" rev-parse HEAD)"; then
    fail "$label HEAD is unreadable"
  fi
  if [ "$head" != "$expected" ]; then
    fail "$label HEAD $head does not match $expected"
  fi
  local status
  if ! status="$(git -C "$root" status --porcelain=v1 --untracked-files=all --ignored=matching)"; then
    fail "$label git status failed"
  fi
  if [ -n "$status" ]; then
    fail "$label checkout is not pristine"
  fi
}

: "${AUTHORITY_ROOT:?}" "${AUTHORITY_HEAD:?}" "${CANDIDATE_ROOT:?}" "${CANDIDATE_HEAD:?}"
require_sha AUTHORITY_HEAD "$AUTHORITY_HEAD"
require_sha CANDIDATE_HEAD "$CANDIDATE_HEAD"
check_pristine authority "$AUTHORITY_ROOT" "$AUTHORITY_HEAD"
check_pristine candidate "$CANDIDATE_ROOT" "$CANDIDATE_HEAD"

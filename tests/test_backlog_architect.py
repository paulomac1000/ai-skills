"""Validate the portable backlog skill and its behavioral corpus, not model behavior."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import yaml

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


# These assertions bind each repository rule to its normative section and
# discriminating eval specifications. They check the contract, not execution
# by an agent. The model-backed gate remains BEHAVIOR_NOT_VERIFIED until run.
EVAL = ROOT / "evals/skills/backlog-architect"


def _contract(heading: str, clauses: tuple[str, ...], cases: tuple[str, ...]) -> None:
    standard = (SKILL / "STANDARD.md").read_text(encoding="utf-8")
    section = standard.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]
    normalized = " ".join(section.split())
    for clause in clauses:
        assert clause in normalized, (heading, clause)
    corpus = yaml.safe_load((EVAL / "behavior.yaml").read_text(encoding="utf-8"))
    by_id = {case["id"]: case for case in corpus["cases"]}
    for case_id in cases:
        case = by_id[case_id]
        assert case["baseline"] == "required", case_id
        assert len(case["assertions"]) >= 2, case_id
        assert all(assertion.strip() for assertion in case["assertions"]), case_id


def test_backlog_contract_scope_authority() -> None:
    _contract(
        "Scope and authority",
        ("Read-only", "Checkpoint authority", "unknown ownership is not idle"),
        ("read-only", "managed-owner-checkpoint", "discovery-scope-unavailable"),
    )


def test_backlog_contract_discovery_evidence() -> None:
    _contract(
        "Discovery and source evidence",
        ("Pin source boundaries", "identified, fetched, examined and extracted", "counterevidence"),
        ("partial-pagination", "hidden-obligations", "failed-project-causality"),
    )


def test_backlog_contract_requirements_traceable() -> None:
    _contract(
        "Requirements and inheritance",
        ("stable requirement IDs", "Deferral is not fulfillment", "equivalent mechanical protection"),
        ("hidden-obligations", "rvm-status-and-skill", "live-workflow-parity"),
    )


def test_backlog_contract_architecture_qualified() -> None:
    _contract(
        "Architecture and feasibility",
        ("verified gap", "smallest probe", "block only dependent actions"),
        ("complexity-admission", "upstream-phase-and-admission", "new-risk"),
    )


def test_backlog_contract_roadmap_executable() -> None:
    _contract(
        "Roadmap and dependencies",
        ("first useful end-to-end value", "cycles", "rehearsing the actual path"),
        ("phase-dependency", "rehearse-graph", "upstream-phase-and-admission"),
    )


def test_backlog_contract_issue_contract() -> None:
    _contract(
        "Work-item contracts",
        ("observable stable acceptance criteria", "execution conformance", "Closure as transfer is not"),
        ("work-item-contract", "execution-conformance", "consolidation-urgent-phase-fixture"),
    )


def test_backlog_contract_assurance_coverage() -> None:
    _contract(
        "Assurance and completion",
        ("source-to-target", "risk-to-target", "Simulation is"),
        ("false-completion", "independent-evidence-stages", "new-risk"),
    )


def test_backlog_contract_persistence_reconciled() -> None:
    _contract(
        "Durable planning and reconciliation",
        ("provider-enforced conditional", "exclusive mutation authority", "readback is not a concurrency guard"),
        ("lost-ack", "github-only-resume", "concurrent-overwrite", "authorized-conditional-transfer"),
    )


def test_backlog_contract_lifecycle_bounded() -> None:
    _contract(
        "Lifecycle and economics",
        ("delta-first", "NO_ACTION", "not measured time or tokens"),
        ("no-action-freeze", "repeat-publication-identities", "discovery-scope-unavailable"),
    )


def test_backlog_standard_remains_bounded() -> None:
    # Preserve the existing AFDS corpus benchmark unchanged; additionally
    # prevent this router's unconditional normative load growing back to 20k.
    assert len((SKILL / "STANDARD.md").read_text(encoding="utf-8")) <= 12_000


def test_backlog_source_fixture_and_oracle_are_separate() -> None:
    fixtures = EVAL / "fixtures"
    source = json.loads((fixtures / "source-and-tracker.json").read_text(encoding="utf-8"))
    oracle = json.loads((fixtures / "evaluator-oracle.json").read_text(encoding="utf-8"))
    scenarios = {item["id"]: item for item in source["scenarios"]}
    expected = {item["id"]: item for item in oracle["scenarios"]}
    assert scenarios.keys() == expected.keys() == {"source-recovery", "tracker-transfer", "resume"}
    recovery = scenarios["source-recovery"]
    assert recovery["authority"]["mutations"] == []
    assert recovery["issue_pages"][0]["next"] == recovery["issue_pages"][1]["page"]
    assert recovery["issue_pages"][1]["next"] is None
    assert "expected" not in recovery
    assert recovery["comments"]["issues/12/comments"][0]["id"] == 1201
    assert len(expected["source-recovery"]["required"]) == 4
    assert all(requirement["sources"] for requirement in expected["source-recovery"]["required"])
    variants = {item["id"]: item for item in scenarios["tracker-transfer"]["variants"]}
    assert variants["guarded"]["capabilities"]["compare_and_set"] is True
    assert variants["unguarded"]["capabilities"]["compare_and_set"] is False
    assert variants["guarded"]["events"] == variants["unguarded"]["events"]
    assert scenarios["resume"]["authority"]["mutations"] == []
    assert "REQ-02" in scenarios["resume"]["issues"][2]["body"]

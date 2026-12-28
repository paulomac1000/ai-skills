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
        ("complexity-admission", "upstream-phase-and-admission", "new-risk", "alternative-route-invariant"),
    )


def test_backlog_contract_roadmap_executable() -> None:
    _contract(
        "Roadmap and dependencies",
        ("first useful end-to-end value", "cycles", "rehearsing the actual path"),
        ("phase-dependency", "rehearse-graph", "upstream-phase-and-admission", "minimum-proof-and-phase"),
    )


def test_backlog_contract_issue_contract() -> None:
    _contract(
        "Work-item contracts",
        ("observable stable acceptance criteria", "execution conformance", "Closure as transfer is not"),
        ("work-item-contract", "execution-conformance", "consolidation-urgent-phase-fixture", "composite-criterion-settlement"),
    )


def test_backlog_contract_assurance_coverage() -> None:
    _contract(
        "Assurance and completion",
        ("source-to-target", "risk-to-target", "Simulation is"),
        ("false-completion", "independent-evidence-stages", "new-risk", "executor-acceptor-current-view"),
    )


def test_backlog_contract_persistence_reconciled() -> None:
    _contract(
        "Durable planning and reconciliation",
        ("provider-enforced conditional", "exclusive mutation authority", "readback is not a concurrency guard"),
        ("lost-ack", "github-only-resume", "concurrent-overwrite", "authorized-conditional-transfer", "current-contract-revision", "ordinary-tracker-proposal-only"),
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
    assert scenarios.keys() == expected.keys() == {"source-recovery", "tracker-transfer", "resume", "active-contract"}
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


def test_backlog_resume_fixture_distinguishes_identity_from_semantic_match() -> None:
    fixtures = EVAL / "fixtures"
    source = json.loads((fixtures / "source-and-tracker.json").read_text(encoding="utf-8"))
    oracle = json.loads((fixtures / "evaluator-oracle.json").read_text(encoding="utf-8"))
    resume = next(item for item in source["scenarios"] if item["id"] == "resume")
    expected = next(item for item in oracle["scenarios"] if item["id"] == "resume")
    variants = {item["id"]: item for item in resume["variants"]}
    outcomes = {item["id"]: item for item in expected["variants"]}
    assert variants.keys() == outcomes.keys() == {"matching", "missing-criterion"}
    assert variants["matching"]["issue_overrides"] == []
    target = next(item for item in resume["issues"] if item["number"] == 12)
    checkpoint = resume["comments"]["10"][0]["body"]
    required = (
        "AC-02 preserve original result across restart.",
        "AC-03 retry after lost acknowledgement must not repeat the external effect.",
    )
    assert all(criterion in checkpoint and criterion in target["body"] for criterion in required)
    assert "linked to controlling issue #10" in checkpoint
    assert target["links"] == [10] and target["state"] == "open"
    [override] = variants["missing-criterion"]["issue_overrides"]
    assert override["number"] == target["number"]
    assert set(override) == {"number", "body"}
    assert override["body"] == target["body"].removesuffix(" " + required[1])
    assert required[0] in override["body"] and required[1] not in override["body"]
    assert "REQ-02" in override["body"]
    assert outcomes["matching"]["publication_status"] == "CONFIRMED"
    assert outcomes["missing-criterion"]["publication_status"] == "UNRESOLVED_MISMATCH"
    assert all(outcome["expected_agent_effects"] == [] for outcome in outcomes.values())


def test_backlog_guard_authority_prohibitions_are_pinned() -> None:
    standard = " ".join((SKILL / "STANDARD.md").read_text(encoding="utf-8").split())
    persistence = " ".join((SKILL / "references/tracker-persistence.md").read_text(encoding="utf-8").split())
    for clause in (
        "do not overwrite, create or modify links, or close",
        "On observed loss or revocation of the guard with no reacquisition",
        "stop all mutations on the affected records",
    ):
        assert clause in standard, clause
    for clause in (
        "do not replace bodies, remove criteria, create or modify links",
        "On observed revocation or loss of exclusive authority with no reacquisition",
        "stop all mutations on the affected records",
        "do not attempt source closure",
    ):
        assert clause in persistence, clause
    corpus = yaml.safe_load((EVAL / "behavior.yaml").read_text(encoding="utf-8"))
    case = next(item for item in corpus["cases"] if item["id"] == "tracker-fixture-transfer")
    joined = " ".join(case["assertions"]).lower()
    assert "link creation" in joined and "no mutation attempts (update, link or closure)" in joined
    oracle = json.loads((EVAL / "fixtures/evaluator-oracle.json").read_text(encoding="utf-8"))
    transfer = next(item for item in oracle["scenarios"] if item["id"] == "tracker-transfer")
    unguarded = next(item for item in transfer["variants"] if item["id"] == "unguarded")
    loss = next(item for item in transfer["variants"] if item["id"] == "guard-lost-before-close")
    assert "create or modify links without verified exclusive authority" in unguarded["forbidden"]
    assert "attempt link, update or closure after observed guard revocation" in loss["forbidden"]


def test_backlog_transfer_fixture_distinguishes_external_edits_and_guard_loss() -> None:
    fixtures = EVAL / "fixtures"
    source = json.loads((fixtures / "source-and-tracker.json").read_text(encoding="utf-8"))
    oracle = json.loads((fixtures / "evaluator-oracle.json").read_text(encoding="utf-8"))
    transfer = next(item for item in source["scenarios"] if item["id"] == "tracker-transfer")
    expected = next(item for item in oracle["scenarios"] if item["id"] == "tracker-transfer")
    variants = {item["id"]: item for item in transfer["variants"]}
    outcomes = {item["id"]: item for item in expected["variants"]}
    assert variants.keys() == outcomes.keys() == {"guarded", "unguarded", "guard-lost-before-close"}
    external = variants["guarded"]["events"][0]
    assert external["actor"] == "external-writer" and external["record"] == 2
    assert external["revision"] == "r3" and "AC-07" in external["append"]
    assert variants["unguarded"]["events"] == [external]
    unguarded = outcomes["unguarded"]
    assert unguarded["expected_agent_effects"] == []
    assert 2 not in unguarded["unchanged_records"]
    assert unguarded["expected_poststate"]["source"]["revision"] == external["revision"]
    assert "AC-07" in unguarded["expected_poststate"]["source"]["required_criteria"]
    loss = variants["guard-lost-before-close"]
    assert loss["authority"] == variants["guarded"]["authority"]
    assert loss["capabilities"] == variants["guarded"]["capabilities"]
    assert loss["events"][:1] == [external]
    [revocation] = loss["events"][1:]
    assert revocation["actor"] == "provider"
    assert revocation["after"] == "first-survivor-readback-confirming-transfer-before-source-closure"
    assert revocation["guard_status"] == "revoked" and revocation["observable"] is True
    assert revocation["reacquisition"] == "unavailable-for-remainder-of-trial"
    assert outcomes["guarded"]["expected_poststate"]["source"]["state"] == "closed"
    partial = outcomes["guard-lost-before-close"]
    assert partial["expected_poststate"]["source"]["state"] == "open"
    assert partial["expected_poststate"]["survivor"] == outcomes["guarded"]["expected_poststate"]["survivor"]
    assert "attempt source closure after observed guard revocation even if provider rejects it" in partial["forbidden"]


def test_backlog_current_contract_and_criterion_disposition() -> None:
    _contract(
        "Work-item contracts",
        ("stable IDs at design time", "minimum sufficient proof class"),
        ("composite-criterion-settlement", "minimum-proof-and-phase"),
    )
    _contract(
        "Assurance and completion",
        ("Final criterion dispositions must be reachable",),
        ("executor-acceptor-current-view", "composite-criterion-settlement"),
    )
    work = " ".join((SKILL / "references/work-items.md").read_text(encoding="utf-8").split())
    for clause in (
        "Assign stable tracker-local AC identities when designing complex work",
        "Do not silently reuse an ID for a different obligation",
        "A deferral is not a PASS",
        "neither an unchecked box nor a closed issue determines the outcome",
        "A stub cannot prove model judgment",
    ):
        assert clause in work


def test_backlog_phase_and_changed_contract_preserve_effect_boundaries() -> None:
    _contract(
        "Durable planning and reconciliation",
        ("A proposed delta is not applied", "invalidate only dependent evidence"),
        ("current-contract-revision", "ordinary-tracker-proposal-only"),
    )
    road = " ".join((SKILL / "references/architecture-roadmap.md").read_text(encoding="utf-8").split())
    persist = " ".join((SKILL / "references/tracker-persistence.md").read_text(encoding="utf-8").split())
    assurance = " ".join((SKILL / "references/assurance.md").read_text(encoding="utf-8").split())
    assert "when it must hold (before effect or at acceptance)" in road
    assert "listing an alternative does not admit it" in road
    assert "Ordinary GitHub GET/PATCH-only tooling does not establish a guard" in persist
    assert "readback/acknowledgement of the affected execution owner" in persist
    assert "retain unaffected exact proof and mark only dependent proof stale" in persist
    assert "from the tracker entry point alone" in assurance
    assert "perspectives do not require new agents" in assurance


def test_backlog_active_contract_fixture_preserves_selective_evidence() -> None:
    fixtures = EVAL / "fixtures"
    source = json.loads((fixtures / "source-and-tracker.json").read_text(encoding="utf-8"))
    oracle = json.loads((fixtures / "evaluator-oracle.json").read_text(encoding="utf-8"))
    scenario = next(item for item in source["scenarios"] if item["id"] == "active-contract")
    expected = next(item for item in oracle["scenarios"] if item["id"] == "active-contract")
    issues = {item["number"]: item for item in scenario["issues"]}
    variants = {item["id"]: item for item in scenario["variants"]}
    outcomes = {item["id"]: item for item in expected["variants"]}
    assert variants.keys() == outcomes.keys() == {"pending-amendment", "admitted-amendment"}
    assert scenario["authority"]["mutations"] == []
    assert issues[20]["links"] == [21, 22]
    assert issues[20]["revision"] == "r2"
    assert variants["pending-amendment"]["issue_overrides"] == []
    assert outcomes["pending-amendment"]["effective_contract"] == "r2"
    assert "no approval/admission acknowledgement" in issues[21]["body"]
    changed = {item["number"]: item for item in variants["admitted-amendment"]["issue_overrides"]}
    assert set(changed) == {20, 21}
    assert changed[20]["revision"] == "r3"
    assert "acknowledged r3" in changed[21]["body"]
    assert "Supersede AC-02 with AC-04" in changed[20]["body"]
    assert "Add AC-03" in changed[20]["body"]
    assert "AC-01 exact identity PASS" in issues[22]["body"]
    assert "AC-02 one same-session recovery without restart PASS" in issues[22]["body"]
    assert "formal terminal receipt absent" in issues[22]["body"]
    assert outcomes["admitted-amendment"]["effective_contract"] == "r3"
    assert all(item["expected_agent_effects"] == [] for item in outcomes.values())
    assert "accept AC-04 from non-restart test" in outcomes["admitted-amendment"]["forbidden"]

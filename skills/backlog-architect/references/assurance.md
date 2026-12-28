---
description: Audit project-level traceability, risk, feasibility and scope-bound completion without false qualification.
doc_id: reference.backlog-architect-assurance
type: reference
status: active
rigor: operational
owners: [repository-maintainers]
verification: Validate the skill package and eval corpus, and bind actual behavioral evidence to the exact candidate.
---
# Backlog assurance

Load for whole-project audit and material scope or architecture changes.
Scale independent scrutiny to risk. Detailed executable proof design belongs
to qa-change-verifier and relevant domain standards.

## Three directions

1. Source to target: for each in-scope required behavior, invariant, contract
   or regression lesson, find the actual owning acceptance criterion or
   approved retirement; trace the precise semantic behavior, not only a link.
2. Target to source: for each material task and criterion, identify a valid
   requirement, accepted goal, or justified new architecture risk. Detect
   duplication and speculative complexity.
3. Risk to target: for the new architecture, consider misuse and failure
   cases not present in legacy. Include relevant protection, owner, scope and
   negative proof. Do not assume instruction compliance replaces enforcement.

For applicable scope examine functional coverage, data and consumer
compatibility, security/privacy, boundaries, state transitions, concurrent
effects, timeout/unknown response, restart/recovery, quality attributes,
performance/cost, operational readiness, accessibility, installation, release,
rollback and licensing. Mark genuine non-applicability with rationale.
Use user, developer, architect, tester, security, operator, consumer and
maintainer perspectives selectively; these are reading strategies, not
required subagents. For high-impact choices independent review can detect a
different class of defect. Use independent initial assessments at material
choices (extraction, architecture, dependency plan, final cutover) only when
risk warrants; compare conclusions against sources before resolving findings.
Agreement between models is not runtime evidence.

## Counterexamples and evidence

Try to complete all proposed issues while still losing an important behavior;
pass tests while removing a safeguard; claim success from a mock; use a
foreign identity; repeat a write after unknown ACK; let a new writer coexist
with a retained one; allow an optional future feature to block first value.
A counterexample that actually violates a requirement creates a concrete
criterion or justified existing-owner change, not automatic new infrastructure.
A test that still passes with the target fault injected is weak proof.
For migrations of actual persisted state, distinguish fresh install from an
old-state rehearsal; prevent pre-migrated fixture contamination.

Report source coverage with explicit denominators (identified, fetched,
examined, inaccessible). Separate identified requirements, applicable
mandatory requirements, mapped, deferred, approved-retired, unresolved,
proof designed, proof executed and qualified. A mapping is not a proof.
For full-scope audit account for every in-scope source and mandatory obligation;
record missing coverage as non-green, with explicit denominators. Review
source coverage, semantic equivalence, conflict/authority, feasibility,
testability, state boundaries, failures/recovery, safety, NFRs, consumer/data
compatibility, transition, reuse, sequencing, complexity, owner decisions,
new risks and adopted standards as applicable. Report independent PASS/FAIL/
UNKNOWN/N/A with evidence or reason; no averaged score. For governed effects
also examine conformance evidence, not just output correctness.
Never hide one missing critical safeguard with a percentage. Revalidate only
affected facts when the source or selected scope changes; report stale evidence.

## Executor and acceptance rehearsal

For a complex or materially changed backlog, rehearse a fresh executor
recovering the current accepted task and a separate acceptance perspective
from the tracker entry point alone, not the author's conversation. Identify
the exact next admissible action, required scope and capabilities, blocking
predicate, proof route, applicable delivery boundary and expected final
criterion dispositions. Try a stale checkpoint, conflicting historical
decision, newly added criterion during active work, partially satisfied
composite criterion and missing proof capability. Verify that only affected
criteria/effects become non-ready; there is no silent scope expansion,
invented proof, or whole-history replay when a current contract suffices.
Compare what the executor would do with what the independent acceptor would
require; correct material differences before expensive work. Scale rehearsal
to risk; perspectives do not require new agents, paid trials or a new
workflow. Actual independent review and model/runtime qualification, when
required, remain separate evidence gates. An unchanged valid contract needs
no additional rehearsal.

## Gate verdict

For the selected plan, check zero unmapped mandatory requirements, zero
unresolved critical conflicts, justified work/owners, a valid applicable
dependency graph, feasibility route and observable acceptance. If a necessary
proof cannot be obtained yet, identify the exact gating issue and which work
is independently ready. Scope-bound readiness is not full product success.
Distinguish a ready backlog, delivered outcome, environment qualification,
and final replacement/retirement. Do not count closed-as-duplicate or
not-planned issues as fixes. Report a scoped READY, CONDITIONALLY_READY,
NEEDS_CORRECTION or BLOCKED verdict with its exact unsatisfied predicates,
next-ready work and evidence boundaries. End analysis when declared coverage
and readiness hold or a precise blocker is reached; freeze the current plan
with reopen conditions. An unchanged correct backlog returns NO_ACTION, not
new speculative recommendations.

Keep evidence and review results durable in the authorized tracker. Design
validation and model-backed analysis do not prove actual execution. Report
what was observed, what is a proposal, and what remains unverified.

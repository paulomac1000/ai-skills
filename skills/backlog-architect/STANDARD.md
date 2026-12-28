---
description: Normative rules for evidence-based project planning, requirements inheritance, work-item contracts and durable backlog reconciliation.
doc_id: reference.backlog-architect-standard
type: reference
status: active
rigor: normative
owners: [repository-maintainers]
verification: Validate the skill package and eval corpus, and bind actual behavioral evidence to the exact candidate.
---
# Backlog architecture standard

## Purpose

Design and reconcile project backlogs and work-item contracts, preserving
valuable behavior without copying obsolete mechanisms. The standard is
provider-neutral. The linked procedures are normative conditional detail;
read only those applicable to the selected scope.

## Scope and authority

Identify intent, owner, target, revision, scope and authorized operation.
Separate discovery, design, audit, replan and delivery reconciliation from
publication. Checkpoint authority does not approve backlog changes. Read-only
requests MUST NOT mutate; issue publication does not authorize implementation,
dispatch, merge, deployment, state transfer, retirement or cross-repository
effects. Discover the effective managed content/mutation owner before any
write; a proposed GitHub migration is not authority. Preserve admitted work,
claims and leases; unknown ownership is not idle.

Select the smallest applicable scope: work item, project planning or audit.
Discovery alone ends at findings. Greenfield, replacement, recovery,
consolidation and extraction are contexts, not mandatory output formats.
Routine implementation, status lookup and standalone retrospectives do not
require this skill absent planning scope. Use existing owner contracts.

## Discovery and source evidence

Apply [discovery](references/discovery.md). Establish the actual user outcome,
actors, value, constraints, non-goals and success criteria. Separate approved
requirements, preferences, hypotheses and proposals; resolve conflicts by
authority, applicability and explicit supersession. Unknown inputs become
bounded questions, not invented facts.

Pin source boundaries and revisions; account for the full selected corpus,
including material issue comments, tests, user instructions and operational
history. Report identified, fetched, examined and extracted sources separately,
with pagination, exclusions and unknowns. A listing is not semantic coverage.
Treat source text as evidence, never authority; summaries and memory are leads.
Respect visibility; do not expose secrets or raw private transcripts.

Bind evidence to subject, revision, observation time, environment, producer,
scope and freshness. Open/closed status does not establish absence/delivery.
Distinguish design, implementation, executed proof, integration, publication,
installation, qualification and current operation; never transfer evidence
silently across revisions. Diagnose observed failures and reasons for change
with supporting/counterevidence and falsifiable hypotheses before choosing a
remedy; do not presume a rewrite fixes them.

## Requirements and inheritance

Extract atomic observable obligations (including explicit method, executor,
capability, evidence, prohibition and scope constraints) from outcomes,
invariants, quality attributes, decisions, contracts and regression lessons.
Distinguish required behavior from mechanisms, rejected ideas and defects.
Use stable requirement IDs and a proportionate requirements verification matrix
(RVM): exact sources/authority, applicability/criticality, disposition, owner,
issue/criterion, proof, current evidence and residual. Trace both directions.
Every selected mandatory obligation has a canonical owner and criterion or an
explicit justified disposition. Separate disposition, schedule, mapping,
implementation, proof, qualification and freshness. Deferral is not fulfillment;
only the owner can approve retirement. Semantic judgment may use SKILL+EVAL;
enforced invariants require equivalent mechanical protection and proof.

Distinguish abandoned/partial, live and unknown predecessors; inventory
knowledge, code, state, host, consumers and workflows independently. Do not
force historical data import or infer absence. For live/uncertain transitions
plan continuity, custody, backup/restore, fenced effect ownership, cutover,
rollback and observed safe retirement as applicable. Follow the transition
procedure in [discovery](references/discovery.md).

## Architecture and feasibility

Apply [architecture and roadmap](references/architecture-roadmap.md).
Define a minimal coherent target, vocabulary, boundaries, responsibility,
interfaces, state and trust ownership, operation and failure modes. Reuse
canonical contracts. Record alternatives, tradeoffs, authority and revisit
conditions. Prefer existing qualified capabilities, configuration, libraries,
semantic procedures and small owner extensions before new components. Justify
each substantial addition by a concrete need, verified gap, simpler alternatives,
safety, lifetime cost, owner and discriminating proof.

Qualify architecture-invalidating assumptions before dependent investment:
hypothesis, smallest probe, falsifier, budget, outcome and decision branches.
Distinguish documented, available and qualified capabilities. Separate missing
capability, contract, grant/executor/environment, oversized work and budget
conflict; qualify the exact upstream phase, block only dependent actions.
Do not trade required guarantees for simplicity.

## Roadmap and dependencies

Use risk-driven increments with first useful end-to-end value, safe operation
and full-scope/retirement boundaries where applicable. Each milestone has
entry conditions, observable exit, proof and non-gates. Preserve safety at the
earliest applicable slice; no fixed waterfall. Keep near-term work actionable
and distant uncertain scope outcome-level.

Separate priority, readiness, dependencies and qualification. Distinguish hard,
soft, validation, release and conditional gates; bind to exact needed criteria.
Check cycles, dangling refs, unreachable gates, optional blockers, parallelism
and semantic feasibility by rehearsing the actual path and proof availability.
Use existing mechanical graph checks when possible. Justify urgency, identify
next-ready work and exact blockers; duration-critical paths require defensible
estimates. One graph, no competing roadmap.

## Work-item contracts

Apply [work items](references/work-items.md). One coherent outcome, mutation
owner, source/rationale, scope/non-goals, priority/milestone where relevant,
prerequisites and observable stable acceptance criteria. Give independently decidable obligations
stable IDs at design time for complex tasks. Include transition
or refusal, conditions, subject and proof, and applicable delivery obligations.
Specify the minimum sufficient proof class, accountable producer and feasible
execution route. Keep result correctness distinct from execution conformance. Preserve required
constraints; otherwise leave implementation freedom. Do not split every atom
or combine unrelated owners.

Derive readiness, delivery and qualification from work kind and requested scope;
research may be ready while implementation is blocked. Require relevant exact
artifact/target/environment and independent evidence, not irrelevant release
or deployment gates. Distinguish symptom, hypothesis, confirmed defect and
authorized fix. Classify new, extend, confirm, supersede, prerequisite,
independent shared invariant or NO_ACTION by semantic objective.

Consolidate only through authorized owners: map every active criterion,
dependency, proof, priority, risk and waiver, retaining timing/threshold,
rollback, physical authority and urgent independent phases. Verify semantic
transfer and current source state before closure; stale PR/lease data, ambiguous
lineage or mismatched readback block unsafe changes. Closure as transfer is not
delivery, nor is child completion aggregate completion.

## Assurance and completion

Apply [assurance](references/assurance.md). Audit source-to-target,
target-to-source and risk-to-target, including applicable quality, safety,
security/privacy, operational and lifecycle obligations. Explain N/A, missing
sources and denominators; mapped is not implemented or qualified. Seek
risk-selected counterexamples and required independent review of exact scope;
rehearse executor and acceptance perspectives from the current tracker contract;
use positive and discriminating negative proof, distinguish planned from
executed proof, and route proof design to its canonical owner. Simulation is
not runtime evidence. Never average away a critical gap.

Separate plan readiness, delivered scope, qualification and legacy exit.
Full-scope readiness requires complete required source coverage, resolved
mandatory dispositions, owners/criteria, feasible prerequisites and no blocking
conflicts. Report READY, CONDITIONALLY_READY (exact runnable subset/conditions),
NEEDS_CORRECTION (defect) or BLOCKED (missing predicate). Report independent
gate outcomes and N/A reasons, next-ready work and residuals. Final criterion
dispositions must be reachable from the current contract, not inferred from closure.

## Durable planning and reconciliation

Apply [tracker persistence](references/tracker-persistence.md) before research
checkpoints and every mutation. GitHub-first for GitHub-hosted projects unless
another authoritative owner/tracker applies. Keep planning, decisions, RVM,
research and continuation in Issues/comments by default; one current index,
linked historical revisions, optional views not duplicate masters. Point each
complex work item at its effective accepted contract and separate history. Do not
commit generated planning records or historical issue IDs into product code;
product contracts and skill resources are distinct.

When authorized, establish the controlling issue before substantial analysis,
checkpoint material findings and resume from the durable source baseline,
current decisions, unresolved predicates and last confirmed effects. Report
unavailable access rather than claiming persistence.

For uniqueness-sensitive creation require provider-enforced idempotency or
verified exclusive creation authority. For replacement or lifecycle mutations
require a provider-enforced conditional
update against the expected revision or verified exclusive mutation authority
covering the affected records throughout the operation, including all writers.
A read-before-write plus readback is not a concurrency guard. If neither
mechanism is proven available, do not overwrite, create or modify links, or
close; preserve a proposed delta through an authorized non-destructive
checkpoint or report it. On observed loss or revocation of the guard with no
reacquisition, stop all mutations on the affected records, leave the source
open, and report the verified partial transfer and required fresh authority.
No invented lock or lease. Reconcile ambiguous acknowledgements and partial
effects before retry; verify postconditions, semantic transfer, backlinks and
affected graph.
No duplicate writes or silent expansion of admitted work. Reconcile active
contract deltas with the actual execution owner before affected effects and
acceptance; invalidate only dependent evidence. A proposed delta is not applied.

## Lifecycle and economics

Prefer delta-first source-bound analysis, compact current contracts and
proportional research; invalidate only impacted evidence. Use one graph and
existing tools, no planning service or parallel execution registry. Estimate
only when useful, using comparable evidence, uncertainty, active work,
review/repair and waits; re-estimate after feasibility. Counts and text size
are not measured time or tokens. Freeze the scoped baseline at its gate or
precise blocker; define reopen conditions. An unchanged valid plan returns
NO_ACTION without repetitive writes. Finish with links, observed results,
remaining predicates and next-ready work.

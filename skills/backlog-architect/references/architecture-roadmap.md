---
description: Choose an evidence-based minimal architecture and sequence feasible product milestones.
doc_id: reference.backlog-architect-architecture-roadmap
type: reference
status: active
rigor: operational
owners: [repository-maintainers]
verification: Validate the skill package and eval corpus, and bind actual behavioral evidence to the exact candidate.
---
# Architecture and roadmap

Load for whole-project design, scope changes, or disputed architecture and
sequencing decisions.

## Select the architecture

Use the smallest useful system context: actors, integrations and trust
boundaries; component responsibilities; source of truth for data/effects;
domain vocabulary and lifecycle for current scope; public contracts,
deployment and operation. Reference existing canonical contracts rather than
repeating their schemas. Explain how each significant choice meets user
outcomes and applicable quality attributes. For a complex domain, establish
names, IDs, units, states, transitions, terminal/unknown semantics and owners
before dependent contracts. Reuse an existing canonical vocabulary; for a
nontrivial domain create or extend it as an early deliverable, including aliases,
reason codes and distinctions among unknown, absent, failed and not required.
Keep its scope tied to the current milestone.

For every significant proposed component ask: is the need real and in scope?
Can configuration or an existing qualified feature suffice? Is a library,
plugin, semantic skill with behavioral proof, existing-owner extension or thin
adapter enough? What proves the gap, what new maintenance,
trust, resource, cost and failure burden follows, and who owns it? Compare
alternatives including repairing or not building. Consult real upstream
implementation, interfaces, tests, known defects, constraints, license and
support. Compare required semantics and safety before cost, include future
agent/context and operational costs, and reject sunk cost as a reason to retain
an architecture. Prefer simpler
options when they satisfy the same safety and behavior. Record accepted,
rejected, superseded or pending decisions with rationale and revisit trigger.

## Discriminating feasibility

Identify assumptions with high downstream consequence. Distinguish documented,
available-unqualified, qualified, unavailable, unknown and not-required.
Design the smallest safe actual probe, with hypothesis, exact subject,
environment/prerequisites, expected result, falsifier, bounded budget,
PASS/FAIL/UNKNOWN and branch-specific next decision. Example: prove native
scheduler delivery and restart/deduplication on one safe target before choosing
a custom worker. A missing grant is an admission blocker, not proof the API is
impossible. Separate missing platform capability (dependency/alternative),
unknown behavior (probe), missing executor/grant/host (admission or environment
preparation), oversized work (decompose), and budget conflict (owner/architecture
decision). Qualify the exact capability, version, target and needed phase;
never block the whole project on unrelated upstream scope. Separate safe
preparation/offline evidence from the authorized live experiment. No live or
destructive experiment without separate authorization.
For a changed or fallback route compare the original invariant family, trust
and state ownership, effect-time guarantees, proof equivalence and new risks.
Select the smallest sufficient probe with an independently observed negative
control where required. Identify non-substitutable gates, any canonical
substitute mechanism, authority, exact subject and later catch-up before use;
listing an alternative does not admit it. A failed gate does not waive it.

## Milestones and graph

Start with the minimum feasible end-to-end path to a user outcome. A common
sequence is feasibility, first useful slice, safe additional capability,
operational acceptance and later extensions, plus transition closure when
needed. Adapt names and stages; do not force every project to have M0-M5.
Specify what each exit proves, positive/negative proof where relevant, hard
entry conditions and explicit non-gates. Security required for a live write
belongs before that write. Earlier read-only value need not wait for optional
write or UI features.

Represent one graph using existing tracker relationships or concise references.
Mark hard execution prerequisites separately from soft preferences, validation
gates, release gates and conditional edges. For a prerequisite that only needs
one phase/criterion, name that exact predicate, producer, consumer action,
when it must hold (before effect or at acceptance), and observation required.
Do not require closure of the producer issue if its necessary predicate is
already independently established. Conversely a closed producer issue does
not imply a qualified installed capability. Validate the applicable hard
graph and each conditional branch: dangling links, cycles, impossible
dependencies, duplicate owners and hidden future-release gates. Surface work
that can safely proceed in parallel, including read-only discovery while
waiting for a host. Rehearse the minimum useful path in dependency order:
for each step enumerate the input capability, owner, authority, artifact and
proof needed, then check whether an earlier step or verified existing owner
supplies each. Repeat for critical production/cutover gates and conditional
branches. Walk both the first executable action and eventual acceptance boundary from
the perspective of the assigned capability/owner. Resolve apparent cycles
at the predicate level; if prerequisites really conflict, leave the affected
route non-ready while exposing independent work. This is a plan simulation,
not a runtime test. Use available mechanical
checks for cycles, missing IDs and orphan links; report any unavailable check.
Justify each high-priority item against its actual milestone and blocking
consequence, without inventing a priority taxonomy. Identify next-ready issues
and blocking predicates.
If durations are not measured/estimated with a basis, report a blocking
sequence rather than claiming a calculated critical path.

Derive views for first useful product, safe production and full scope (including
legacy exit where required) from the same graph. Each deferred requirement
retains a reason, owner and trigger or milestone; do not create a competing
roadmap. Make near-term items actionable; leave distant uncertain work as
bounded outcomes. Rebaseline on material new evidence, not every iteration.
If useful, estimate with ranges and comparable evidence; separate active
implementation, review/repair, qualification and waiting, and revisit after
feasibility. For a substantial uncertain project use optimistic, base and
conservative ranges with explicit assumptions, historical comparability,
repair/review/CI and operator overhead when known. No unsupported calendar
promises or time inferred from commit counts.

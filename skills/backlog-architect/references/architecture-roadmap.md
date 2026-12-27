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
before dependent contracts.

For every significant proposed component ask: is the need real and in scope?
Can configuration or an existing qualified feature suffice? Is a library,
plugin or thin adapter enough? What proves the gap, what new maintenance,
trust, resource, cost and failure burden follows, and who owns it? Compare
alternatives including repairing or not building. Consult real upstream
implementation, interfaces, constraints, license and support. Prefer simpler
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
impossible. No live or destructive experiment without separate authorization.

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
one phase/criterion, name that exact predicate. Validate the applicable hard
graph and each conditional branch: dangling links, cycles, impossible
dependencies, duplicate owners and hidden future-release gates. Surface work
that can safely proceed in parallel, including read-only discovery while
waiting for a host. Identify next-ready issues and blocking predicates.
If durations are not measured/estimated with a basis, report a blocking
sequence rather than claiming a calculated critical path.

Derive views for first useful product, safe production and full scope (including
legacy exit where required) from the same graph. Each deferred requirement
retains a reason, owner and trigger or milestone; do not create a competing
roadmap. Make near-term items actionable; leave distant uncertain work as
bounded outcomes. Rebaseline on material new evidence, not every iteration.
If useful, estimate with ranges and comparable evidence; separate active
implementation, review/repair, qualification and waiting, and revisit after
feasibility. No unsupported calendar promises or time inferred from commit
counts.

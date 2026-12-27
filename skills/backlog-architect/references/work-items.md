---
description: Author, audit, consolidate and safely reconcile individual executable work-item contracts.
doc_id: reference.backlog-architect-work-items
type: reference
status: active
rigor: operational
owners: [repository-maintainers]
verification: Validate the skill package and eval corpus, and bind actual behavioral evidence to the exact candidate.
---
# Work-item contracts

Load for individual issue design, backlog decomposition or scoped maintenance.
Use the current issue and adjacent owners; avoid whole-project discovery
unless the request actually calls for it.

## Minimal contract

Adapt this outline to the work kind, existing tracker taxonomy and scope.
Omit inapplicable headings rather than fill them with boilerplate.

- Outcome and why: one observable user or system result, exact source and current
  evidence, priority/milestone where meaningful.
- Scope and non-goals: affected repository/owner, boundaries, required
  constraints, known reuse and explicitly deferred behavior.
- Prerequisites and readiness: required phase or criterion, external capability,
  grant/environment and unresolved decisions; soft ordering separately.
- Acceptance: stable criterion identities, observable positive behavior and
  applicable negative controls; evidence method, subject and producer.
- Completion: appropriate work kind/delivery boundary, remaining risks,
  recovery/rollback when relevant, related decisions and evidence links.

Implementation criteria specify the result, not a named class or framework
unless the user requires it. A research task defines question, alternatives,
discriminating experiment/evidence, expected decision output and stopping
condition. An unknown capability becomes a feasibility task or a named
blocker, not a speculative implementation task. Avoid requiring PR, release,
or deployment for a pure decision. Do not assign new labels or owners merely
to impose a taxonomy.

## Readiness and composition

A single task is ready only when its goal, exact scope, owner, necessary
prerequisites and verification are sufficiently established for the next
action. For investigation the unresolved question can be the goal; for
implementation a missing required decision blocks it. An unavailable
environment may permit bounded offline work but not live acceptance.
Define how aggregate completion differs from completing a child or phase.

Group obligations with one coherent acceptance and mutation owner. Split
independent effects into owner tasks linked to an aggregate issue when useful.
Do not group unrelated defects merely because they share a subsystem or label.
Do not fragment every acceptance criterion into an issue.

## Reconcile existing work

Compare objective, current contract, existing criteria and evidence. Classify
new independent objective, extend, confirm, no action, superseded/absorbed,
prerequisite or independent shared invariant. For a consolidation, propose
survivor and source-to-target mapping of all active criteria, evidence,
dependencies, risks/waivers, priority and phase boundaries. Preserve urgent
phases independently deliverable and earlier accepted decisions. Review
actual active work/PR/lease state through its owner; no visible PR does not
prove no active claim. Unknown or active authority means defer unsafe
supersession and report the blocker.

Keep a compact normative body with history references, not a concatenation of
contradictory old bodies. Archive exact prior contract only once where needed.
Under authorized mutation follow tracker-persistence reconciliation: verify
target transfer before source close, link both directions, label closure as
supersession/duplicate rather than delivered fix, and verify state. Never
automatically close the aggregate after one phase or task.

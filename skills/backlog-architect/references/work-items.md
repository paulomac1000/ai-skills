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
  applicable negative controls; evidence method, subject and producer. State
  the expected transition or refusal, relevant initial state and observation.
  Record required method, executor, capability, constraint, evidence,
  verification, prohibition, scope and publication obligations where present.
  For governed effects separate result correctness from execution conformance.
- Completion: appropriate work kind/delivery boundary, remaining risks,
  recovery/rollback when relevant, related decisions and evidence links.

Implementation criteria specify the result, not a named class or framework
unless the user requires it. A research task defines question, alternatives,
discriminating experiment/evidence, expected decision output and stopping
condition. An unknown capability becomes a feasibility task or a named
blocker, not a speculative implementation task. Avoid requiring PR, release,
or deployment for a pure decision. Do not assign new labels or owners merely
to impose a taxonomy. For OSG/Steward-managed work use the currently deployed
requirement, readiness and finding-reporting contracts; the planning vocabulary
is a projection, not a new WorkSpec or runtime requirement ledger. If OSG is
actually in use, discover its installed explicit-user-task reconciliation and
reporting-to-project-steward guidance and existing READY/TRIAGE and
NEW/EXTEND/CONFIRM/NO_ACTION semantics; map proposals to those supported
contracts rather than inventing runtime states. Other hosts retain their own
contract. Never assume a guide or a pending upstream issue is deployed.

## Readiness and composition

A single task is ready only when its goal, exact scope, owner, necessary
prerequisites and verification are sufficiently established for the next
action. For investigation the unresolved question can be the goal; for
implementation a missing required decision blocks it. An unavailable
environment may permit bounded offline work but not live acceptance.
Define how aggregate completion differs from completing a child or phase.

Choose delivery predicates appropriate to the admitted work: research/decision
(question answered with evidence), documentation (validated current contract),
implementation (exact code/test acceptance), integration (actual interactions),
release (published exact artifact), deployment (verified target identity and
installed behavior), migration (state/consumer continuity), retirement (observed
safe withdrawal). Apply existing domain verification owners. Define DoR, DoD and
required qualification separately; use only applicable profiles, but do not
waive a required gate by relabeling the task. Include a bounded estimate and
uncertainty when useful.

Group obligations with one coherent acceptance and mutation owner. Split
independent effects into owner tasks linked to an aggregate issue when useful.
Do not group unrelated defects merely because they share a subsystem or label.
Do not fragment every acceptance criterion into an issue.

## Reconcile existing work

Separate the observed symptom from hypothesized cause and verified defect.
Add a material observation to the existing investigation or criterion when its
scope covers the symptom; do not assert root cause or create a competing fix
solely from correlation. For defects, investigations, verification, coordination
and implementation, use the actual work-kind and owner contracts. Preserve
specific deadlines, thresholds, refusal, rollback, grant and physical-action
boundaries. Before closing a source, verify the survivor's semantic transfer
against its current revision, not just linked IDs. If readback differs, an
already-closed source has ambiguous lineage, or PR/lease data is stale, stop
unsafe effects and reconcile with the actual owner. An unchanged retry must
not append duplicate history or reopen closed-as-transferred work.

Compare objective, current contract, existing criteria and evidence. Classify
new independent objective, extend, confirm, no action, superseded/absorbed,
prerequisite or independent shared invariant. If a contract itself is wrong,
propose an explicit revision, retained requirements and superseded criteria;
when evidence merely repeats known facts, CONFIRM only if it adds material
proof, otherwise NO_ACTION. For a consolidation, propose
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

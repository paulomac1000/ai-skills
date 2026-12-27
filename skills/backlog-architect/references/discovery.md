---
description: Recover project intent, source evidence and requirements for greenfield, successor and recovery planning.
doc_id: reference.backlog-architect-discovery
type: reference
status: active
rigor: operational
owners: [repository-maintainers]
verification: Validate the skill package and eval corpus, and bind actual behavioral evidence to the exact candidate.
---
# Discovery and inheritance

Load for whole-project design or an audit that must recover intent. Do not load
for a routine isolated issue whose relevant evidence is already known.

## Greenfield or sparse brief

Start with problem, beneficiaries, current alternatives and observable value.
Outline user journeys or system consumer flows; group capabilities by outcomes,
not technical layers. Distinguish must-have, preference, optional and
unresolved. Identify assumptions that could invalidate value, feasibility,
safety or adoption. Compare doing nothing, existing solutions, configuration and
a minimal new implementation. Use proportionate upstream research (actual
contracts, maintenance, license, costs) and propose smallest experiments for
unresolved high-impact questions. Do not invent a user persona, requirement or
business metric when not supplied; make reversible assumptions explicit.
Record the first useful scenario and what is deliberately outside it.

## Source inventory and coverage

For migration or recovery, establish source repositories, selected exact SHA,
relevant branches/PRs, and as-of issue/comment snapshot with complete available
pagination. Include source code and validators, negative tests and fixtures,
deployment/configuration and CI, open and closed issues and material comments,
reviews, releases, ADRs, incident reports, operative instructions, user briefs,
relevant commit history, authorized session exports/retrospectives, runtime
and actual consumer contracts. Include the current successor backlog. Treat
memory or another agent's summary as a lead, not independent evidence. Inventory data/workflows and operational custody separately
from code. For each category record denominator, identified, fetched,
examined, extracted, exclusions and unknowns. A file count or tree traversal
does not establish semantic examination. Process batches; checkpoint each
material result using the tracker persistence reference. Full-corpus and
selected-MVP coverage are different scopes.

For each finding record a source permalink/revision, assertion and scope.
Owner-accepted, proposed, superseded and unknown are authority states;
documented, implemented, test-defined, executed, integrated, published,
deployed, end-to-end qualified and currently live-observed are independent
evidence distinctions. They can coexist; neither a tag nor deployment proves
current use. Record exact subject, revision, observation time, scope, source
and invalidation conditions. Record closure reason
(completed, duplicate/transfer, canceled, unknown), later decision or
regression, actual deployment versus current runtime and unresolved conflicts.
Never choose a newer comment merely because it is newer.

## Diagnose the predecessor

For recovery or replacement, reconstruct the original user workflow, reason for
change and actual gap between desired and achieved value (including manual
steps, rework and cost). A successful predecessor may have no failure to
explain; do not invent one. Use an issue/comment or existing decision record for each
material causal finding: symptom and observation; hypothesis; supporting and
contradicting evidence; confirmed/refuted/unknown cause; discriminating probe;
proposed corrective decision. Check overbuilt scope, duplicate capabilities,
implementation failures, unrealistic tests, unavailable runtime/permissions,
operator intervention and repeated analysis without progress. Do not assume
architecture was the sole cause; do not turn unverified retrospective claims
into requirements. Link each material lesson to an actual changed constraint,
criterion or decision, or record why no action is justified.

## Extract and decide

Read recovery paths, state transitions, validators, authentication, uniqueness,
concurrency, negative tests and incident fixes, not merely feature headings.
Extract the externally relevant behavior from each; classify a historical
mechanism or workaround separately. For example, an old persistent operation
table may encode an invariant: after a response is lost, recover the original
operation identity and do not duplicate an effect. The replacement can use the
canonical provider's readback if it actually proves this invariant. The table
itself need not be ported.

Maintain a compact requirements verification matrix (RVM) in the tracker.
A row or linked record carries: stable REQ ID; exact source/revision, authority
and evidence grade; rationale and atomic observable obligation; applicability
and criticality; disposition and decision reference; owner and target issue/AC;
positive and discriminating negative proof (or reason not applicable);
implementation/evidence links, qualification and residual risk. Example:

| Requirement/source | Decision/owner/target | Verification/status |
| --- | --- | --- |
| REQ-01: no repeated effect after lost ACK; pinned negative test; required | REUSE proposed; provider owner; target issue AC-02 | Simulate loss after effect, observe same identity and one effect; mapped, not run, qualification unknown |

Use the existing project vocabulary. Example dispositions: REUSE, ADAPT/PORT,
SUPERSEDE_WITH_PROOF, SKILL+EVAL (semantic behavior only), TRANSFER,
OWNER_APPROVED_RETIRE, PENDING. Record DEFER as schedule/trigger, not fulfillment.
Track mapping, implementation, proof designed/executed, PASS/FAIL/UNKNOWN/N/A,
and current/stale/missing evidence separately. A proposed REUSE or replacement
is not qualified until proof exists. Link actual implementation and evidence
when available. Distinguish decision from qualification,
and defer from retirement. Keep pending questions open; no loss of mandatory
behavior without owner approval. Map newly introduced risks too. Multiple
sources can justify one requirement; multiple related requirements can map to
one coherent issue. Never force one row per old class or issue.

## Transition scope

Compare repair, refactor, consolidation, extraction, incremental replacement,
rewrite and no action against cost, actual consumers and value. For a failed
prototype, preserve lessons and applicable future goals without requiring
historical database or API parity. For a live or uncertain predecessor,
inventory retained functions, users, consumer contracts, endpoints, schedules,
data, identities/grants, pending effects, backups and ownership. Each retained
workflow needs a disposition, owning issue and acceptance. Separate code,
knowledge, data, host relocation, user cutover and retirement. Qualify state
transfer/restore and rollback as applicable; plan isolated acceptance, pilot or
read-only shadow if useful, cutover by consumer/workflow, target readback,
rollback triggers and retention. A shadow must not duplicate real effects.
Do not activate two writers or
notification senders for the same effect. A first useful new release is not
proof of safe legacy retirement. Archive or remove only with authorization
and observed required terminal state.

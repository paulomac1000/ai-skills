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
deployment/configuration, open and closed issues and material comments,
reviews, releases, ADRs, incident reports, authorized runtime and actual
consumer contracts. Inventory data/workflows and operational custody separately
from code. For each category record denominator, identified, fetched,
examined, extracted, exclusions and unknowns. A file count or tree traversal
does not establish semantic examination. Process batches; checkpoint each
material result using the tracker persistence reference. Full-corpus and
selected-MVP coverage are different scopes.

For each finding record a source permalink/revision, assertion and scope.
Owner-accepted, proposed, superseded and unknown are authority states;
documented, implemented, test-defined, executed, live-observed and independently
qualified are evidence distinctions. They can coexist. Record closure reason
(completed, duplicate/transfer, canceled, unknown), later decision or
regression, actual deployment versus current runtime and unresolved conflicts.
Never choose a newer comment merely because it is newer.

## Extract and decide

Read recovery paths, state transitions, validators, authentication, uniqueness,
concurrency, negative tests and incident fixes, not merely feature headings.
Extract the externally relevant behavior from each; classify a historical
mechanism or workaround separately. For example, an old persistent operation
table may encode an invariant: after a response is lost, recover the original
operation identity and do not duplicate an effect. The replacement can use the
canonical provider's readback if it actually proves this invariant. The table
itself need not be ported.

Maintain a compact requirements/verification map with REQ identity, exact
source and authority, observable obligation, applicability/criticality,
disposition, owner, target issue/AC, proof strategy, current evidence/status
and residual. Example disposition terms: reuse, adapt, replace, transfer,
defer, approved-retire, investigate. Distinguish decision from qualification,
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
transfer/restore and rollback as applicable; do not activate two writers or
notification senders for the same effect. A first useful new release is not
proof of safe legacy retirement. Archive or remove only with authorization
and observed required terminal state.

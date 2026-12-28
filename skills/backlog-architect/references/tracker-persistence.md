---
description: Persist project knowledge in the authorized tracker and reconcile GitHub-first publication without duplicate authority.
doc_id: reference.backlog-architect-tracker-persistence
type: reference
status: active
rigor: operational
owners: [repository-maintainers]
verification: Validate the skill package and eval corpus, and bind actual behavioral evidence to the exact candidate.
---
# Durable tracker persistence

Load before any authorized checkpoint, publication or reconciliation.
This is a planning policy, not a new provider client or runtime ledger.

## GitHub-first profile

For a GitHub-hosted project this is the default unless the owner explicitly
selects a different canonical tracker or a managed content owner applies.
Discover effective deployed authority before a checkpoint: a proposed move
of issue content to GitHub is not proof that direct GitHub mutation is allowed.
When authorized, locate or establish the tracking issue through that owner
before substantial research, then write bounded checkpoints as
findings emerge. Explicitly distinguish research checkpoint permission from
permission to apply the final proposed changes. When the target repository or
write authority is unknown,
return a bounded draft and the exact persistence blocker, not a local planning
file or an invented issue identity.

Use one canonical roadmap/tracking issue as the entry point: current goal,
scope, architecture summary, accepted decisions and precedence, milestone
exit predicates, current requirement/owner links, blockers and next action.
Use individual issues for actionable decisions, research and outcomes. A
small project can keep a compact requirement map in the roadmap or owning
issue. A large project can partition mappings and source inventory by
capability/owner into linked issues or bounded comments; link current
partitions from the index. Use stable requirement/criterion IDs in the
tracker, not product symbols. Store a decision once in its canonical issue
or comment, with status, rationale, source, authority, supersession and
revisit condition. Do not create a separate issue for every decision if an
existing owner can track it.

Use GitHub Milestones, native issue relationships and Projects as supported
views where useful; do not depend on unavailable features or duplicate
editable truth. Large evidence may be linked from an appropriate authorized
GitHub surface only with known access, retention, identity and privacy.
Actions artifacts can expire; preserve durable redacted conclusions and
references in issues. Do not post raw credentials, private transcripts or
sensitive payloads. Do not put generated plan files, RVM/CSV/JSON/MD dumps,
status logs or historical planning identifiers into application source or
code comments by default. Product-facing docs, actual contracts, executable
tests, and skill package resources are legitimate separately owned versioned
artifacts, not planning state.

A minimal controlling roadmap can use these sections, without creating
separate records for each field: current outcome and non-goals; current
architecture/decision index; source baseline and requirement coverage;
milestone gates and hard dependencies; unresolved risks and next-ready work;
last confirmed checkpoint. Link owning issues and current evidence instead of
copying their bodies. Scale to the project, not to the template.

## Checkpoint and resume

When scope authorizes tracker writes, checkpoint after material decisions,
source-analysis batches, feasibility results, publication stages and before
handoff/context rotation. A checkpoint is a small record:

- plan/issue identity and current source revisions/as-of snapshot;
- completed source/requirement scope and latest accepted decisions;
- new findings and coverage gaps, unresolved risks and exact blockers;
- current owner/criterion links, confirmed effects and pending/unknown writes;
- next bounded action and prerequisites.

Update the controlling index to the current checkpoint; for complex work
items keep the effective accepted contract and final criterion disposition
reachable from the issue entry point. Separate normative amendments, proposed
deltas, actual evidence and historical snapshots. Keep historical
snapshots linked rather than rehydrating them by default. On resume read
the canonical current issue, latest checkpoint, affected source revisions,
pending writes, relevant decision/requirement owners, then continue only
the next admitted scope. If source changed, invalidate impacted conclusions;
do not re-read unrelated historical corpora. An independent agent should be
able to resume from GitHub without the prior chat or local artifacts.
If write access is unavailable or scope is read-only, state exactly what
remains unpersisted, offer a publication-ready delta, and do not claim
durability or bypass the owner.

## Safe publication

Discover actual supported tracker APIs and permissions. If a managed execution
owner governs an issue, follow its current authorized route and revalidate
active work, revision and grant; GitHub content ownership does not confer
lease or execution authority. No parallel task registry or assumed provider
migration. Before mutation read current target and compare stable semantic
identity, issue state and expected revision. Use existing issue keys/criterion
IDs and supported provider deduplication. For creation of a unique canonical
record, require a provider-enforced unique/idempotent operation or verified
exclusive creation authority; two concurrent searches can both see absence.
When neither is available, propose the new record without creating duplicates.
Record intended postconditions.
For any overwrite or lifecycle transition (including source closure), require
a supported atomic compare-and-set against the expected revision, or verified
exclusive mutation authority covering all writers and records for the entire
operation. Verify the actual provider guarantee; a timestamp, repeated read,
user permission, local mutex or post-write readback alone is not a guard.
For multi-record transfer, guard the survivor against changes through source
closure and guard the source revision at closure; if this cannot be established,
leave source open and reconcile the partial transfer. On conflict, re-read and
rebase only within authorized scope, then retry with a fresh guard. Ordinary GitHub GET/PATCH-only tooling does not establish a guard. If no guard
is supported, do not replace bodies, remove criteria, create or modify links,
or close issues; preserve a proposed delta (not applied contract or new
execution grant) as an authorized append-only checkpoint (deduplicated via existing supported identity mechanism; otherwise
stop on ambiguous effect). On observed revocation or loss of exclusive
authority with no reacquisition, stop all mutations on the affected records
(including updates and links), leave the source open, and report the verified
partial transfer and required fresh authority; do not attempt source closure
or reuse the revoked authority. Do not invent a lock or assume GitHub or
Steward supports CAS.

For lost response, search/re-read using the stable identity and exact intended
postcondition before retrying; if uncertain, stop rather than create a
duplicate. For transfer, write and verify the survivor's active criteria and
lineage first, then authorized source supersession and backlinks; partial
effects remain explicit and are reconciled in order. Verify exact current
bodies, links, status and any required relationships by readback. Do not
claim a successful publication from tool acceptance alone. No automatic
implementation, merge, release, state transfer, issue closure or destructive
action follows from a planning checkpoint. Use the existing owner and
provider capability, not a new client or orchestration system.

## Change control and freeze

Analyze the current contract and changed sources; propose only material deltas
with retained requirements, affected owners and acceptance. Apply authorized
changes through the actual owner, verify affected graph/coverage and the
expected postconditions, then freeze the current planning revision. Link
superseded decisions and the verified current contract. Do not enlarge admitted
work without its supported revision path. Reopen only on material evidence,
changed intent or scope; NO_ACTION needs no repetitive issue/comment writes.

For an active task bind the expected accepted contract revision and current
execution owner/claim to the proposed new revision and criterion delta
(added, retained, superseded, moved and changed applicability). Detect existing
PRs/active consumers and unknown ownership through their actual owners. Do not
assume the new issue body automatically revises an admitted brief or grant.
Use the supported change path and readback/acknowledgement of the affected
execution owner before dependent effects or acceptance; otherwise retain the
proposal or unresolved delta, park only dependent work and report the wake
predicate. Rebind the current RVM and denominator; retain unaffected exact
proof and mark only dependent proof stale. Check that the independent acceptor
and executor use the same effective contract before closure. Keep prior
history reachable without concatenating it into current instructions. A
metadata edit, repeated request or changed issue count alone proves no
implementation or admission.

For checkpoint compaction preserve prior exact revisions once and verify semantic
preservation. Bound retrieval to changed sources and owner contracts. For
uncertain material estimates use comparable optimistic/base/conservative
ranges; include measured repair, review, wait, operator and qualification costs.
Do not infer token use or elapsed time from character or commit counts.

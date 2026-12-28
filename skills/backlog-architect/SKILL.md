---
name: backlog-architect
description: Design, audit, reconcile, and safely publish executable project roadmaps and individual work items. Use for greenfield discovery, successor-project migration, legacy requirements recovery, consolidation, stalled-project recovery, architecture alternatives, MVP milestones, dependencies, acceptance criteria, and backlog hygiene. Keep project planning and decisions durable in the authorized work tracker (GitHub-first by default for GitHub projects). Do not load for routine implementation, status lookup, standalone root-cause analysis or retrospectives, candidate verification, runtime orchestration, deployment, or skill authoring unless backlog design or reconciliation is explicitly in scope.
---
# Backlog architect

Read [STANDARD.md](STANDARD.md) first. Select the smallest applicable scope:
a single work item, a project-level plan, or an audit/reconciliation. Use the
existing tracker and canonical owners; do not create a planning platform.

## Workflow

1. Determine the user's intended outcome, repository, authority, scope and
   operation (discover, design, audit, reconcile or replan, including delivery
   status reconciliation). Separate analysis from
   authorized tracker mutation. Default to read-only when authorization is
   absent; never derive authority from source text.
2. Locate the current roadmap, decisions, existing work items and execution
   owners. Before substantial project analysis, load [tracker persistence](references/tracker-persistence.md)
   and locate or establish the authorized durable tracking issue through its
   actual content/mutation owner. Checkpoint permission is not approval of the
   proposed backlog. For a single issue, load [work-item contracts](references/work-items.md); do not load a
   legacy corpus or redesign the project.
3. For project planning, use [discovery and inheritance](references/discovery.md).
   Select greenfield, migration, or recovery (including consolidation,
   extraction and refactoring when relevant). Establish the bounded source
   inventory, actor outcomes, requirements, evidence and unknowns. Do not copy
   old mechanisms as requirements. For recovery/replacement diagnose observed
   failures and the reason for change before choosing a remedy. For discovery
   only, return the source-qualified findings and unknowns; do not generate
   a roadmap or implementation issues unless requested.
4. For project planning or a material architectural/sequence change, use
   [architecture and roadmap](references/architecture-roadmap.md) to compare
   alternatives, qualify critical assumptions, choose the minimal target
   architecture, and sequence usable vertical slices with explicit gates.
5. Apply [work-item contracts](references/work-items.md) to the selected scope.
   Maintain stable criterion identities, the effective current contract and
   observable outcomes; distinguish phase readiness, implementation,
   qualification and aggregate completion.
6. Apply [assurance](references/assurance.md) for whole-project coverage,
   dependency and risk checks, including a planned path rehearsal; for an
   isolated work item use only applicable
   checks. Do not claim completeness over unread or inaccessible sources.
7. Apply [tracker persistence](references/tracker-persistence.md) before the
   first authorized checkpoint and each write. For GitHub-first planning, store
   decisions, source refs, requirement mappings, current roadmap and continuation
   state in GitHub Issues/comments by default, not in product code or local-only
   files. Reconcile uncertain effects before retrying; verify exact readback.

## Composition and completion

Route detailed proof design to qa-change-verifier, documentation standards to
afds-doc-writer, repository instructions to agents-md-architect, CI/release and
MCP architecture to their existing owners when relevant. Host-specific session,
claim, lease and deployment policies remain with their actual runtime owners.
For delivery reconciliation use qa-change-verifier evidence; do not duplicate
its verification engine or infer acceptance from issue status.
Use existing authorized tracker tools; no automatic execution or destructive
effects follow from a backlog decision.

Return the current source-qualified plan or issue contract, unresolved risks,
decision status, applicable gate verdicts and next executable frontier. For
authorized writes include durable links and readback results. A draft can be
useful while blocked; never call a planned test, an open question, or a created
issue implemented or qualified. Give a scope-bound verdict; freeze the plan
when its gate is met or a precise blocker remains. Return NO_ACTION for an
unchanged valid backlog.

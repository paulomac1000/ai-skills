# AI Skills

A production-oriented collection of reusable standards, implementation playbooks, executable policy helpers, and tested templates for AI-assisted software engineering.

The current repository release is `3.38.1`. All bundled skills are published with `maturity: stable` and are intended for production adoption. Each skill declares its compatibility, dependencies, evidence lanes, and required entry points in `manifest.yaml`.

## Included skills

| Skill | Purpose | Reusable resources |
| --- | --- | --- |
| `afds-doc-writer` | Create, validate, and maintain evidence-based technical documentation, including optional bounded architecture navigation. | Validator, lifecycle and impact playbooks, governed-document template |
| `backlog-architect` | Design new and successor project roadmaps, recover requirements, and author or reconcile actionable work items. | Discovery, architecture and milestone planning, traceability, issue contracts, GitHub-first checkpoints and reconciliation |
| `agents-md-architect` | Create, audit, split, and validate concise repository instruction systems for coding agents. | Root and nested templates, profile and routing playbooks, drift guidance, executable validator |
| `changelog-release-architect` | Curate human-facing changelogs, choose one evidence-based repository SemVer transition, and finalize declared automatic releases after integration. | Release-boundary/publication standard and history-aware validator |
| `ci-cd-architect` | Design secure and reproducible local and hosted quality gates. | Python, .NET, MCP, documentation, security, packaging, dependency-lock verification/refresh, container workflows, plus exact ArtifactPublicationLease authority |
| `mcp-gateway-release-verifier` | Compose exact-artifact MCP identity, schema, transport, lifecycle, health, integrity, and cleanup evidence into a bounded release verdict. | Release-verdict composer and local candidate acceptance lane |
| `mcp-server-architect` | Design secure, observable, and agent-friendly MCP servers. | Language-neutral core, projection field ownership, source-qualified gateway aggregation, generation-bound catalog discovery, Python/FastMCP and .NET profiles, testing, security, operations, examples |
| `mcp-server-consumer` | Select and invoke MCP capabilities safely and efficiently. | Deterministic decision engine and workflow, retry, pagination, and trust playbooks |
| `mcp-steward-architect` | Design durable MCP control planes that own bounded workflows, survive ambiguous external work, and publish provenance-bound handoffs. | Steward/job/lineage/receipt/completion/handoff, IntegrationLease and persistent-context provenance, upstream-capability contracts, reconciliation/authority playbooks, validator, Python/.NET generator overlay, failure regressions |
| `qa-change-verifier` | Plan risk-based proof, exact migration acceptance, immutable change acceptance, and candidate-specific semantic review scope. | Risk/criterion planner, migration-matrix evaluator, acceptance and semantic-review contracts, exact evidence, known-gap and failure attribution |
| `readme-architect` | Create and audit evidence-backed, user-facing repository READMEs without duplicating volatile project truth. | Evidence source map, structure profiles, visual guidance, templates, collector, auditor |
| `skill-architect` | Create, refactor, route, evaluate, and evolve reusable Agent Skills without turning the runtime package into a prompt dump. | Admission/routing and progressive-disclosure playbooks, executable-resource contract/schema, templates, package auditor, eval-corpus validator |

Local pre-commit and pre-push design belongs to `ci-cd-architect`; it is not a separate architectural domain. `skill-architect` owns reusable skill admission, package structure, routing, progressive disclosure, behavioral evaluation, portability, and lifecycle. `mcp-steward-architect` owns the reusable service/runtime architecture of durable Steward control planes. Mutable user-intent/session state, agent-session rotation, delegation lifecycle, and model-routing workflow state remain outside this repository and are owned by `opencode-stack-guides` under OSG #140.

## Start here

For a human reader:

1. Select the relevant skill from the table above.
2. Read its `manifest.yaml` to confirm maturity, compatibility, dependencies, and required entry points.
3. Read `SKILL.md` for the operating workflow.
4. Treat `STANDARD.md` as the normative source of acceptance criteria.
5. Use references, templates, examples, and generators only within those constraints.

For an implementation or migration agent, read [`AGENTS.md`](AGENTS.md) before changing the repository.

## Repository model

Every skill contains:

- `SKILL.md` — concise routing and operating instructions;
- `STANDARD.md` — stable cross-project invariants and acceptance criteria;
- `manifest.yaml` — version, maturity, compatibility, dependency, deprecation, resource-category, and required-entry-point contract.

A skill may also contain `references/`, `templates/`, `examples/`, `schemas/`, `tools/`, or reviewed dependency `locks/`. These directories contain reusable operational knowledge, not temporary analysis artifacts. Repository-level `evals/skills/<skill>/` stores routing and behavioral corpora; evals, benchmark reports, changelogs, and other development evidence stay outside the published skill directory.

## Authority and precedence

Consumers pin both the repository revision and the skill version recorded in `manifest.yaml`. When resources disagree, use this order:

1. `STANDARD.md` and active normative decisions;
2. the applicable implementation profile;
3. `SKILL.md` workflow instructions;
4. generators and templates;
5. examples;
6. migration simulations.

A lower-ranked resource cannot weaken a higher-ranked requirement. Generators are verified baselines rather than policy owners, and examples do not create exceptions. Stop and request a standard decision when a conflict remains unresolved.

## Local validation

POSIX:

```bash
python3 -m venv .venv
.venv/bin/python scripts/install_locked.py
.venv/bin/python scripts/ci.py
```

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe scripts\install_locked.py
.venv\Scripts\python.exe scripts/ci.py
```

The installer selects the committed platform lock, installs the complete transitive graph with hashes, and runs `pip check`. The validation command compiles sources, runs linting, formatting, typing, security and dependency checks, validates documentation and contracts, executes generator and exact-artifact tests, enforces critical-module branch coverage, and runs the complete non-container suite. Required Ruff and mypy checks target declared production/policy-critical sources, not `tests/` lint; optional changed-test Ruff diagnostics are documented in [local quality gates](skills/ci-cd-architect/references/local-quality-gates.md).

## Adoption and evidence

Repository-wide adoption contracts live in [`contracts/`](contracts/README.md). A completed assessment is accepted only when:

- every catalog rule appears exactly once;
- immutable repository and artifact revisions agree;
- every declared OS, architecture, runtime, version, and lane result passed;
- approving assessments use provider-backed run, job, artifact, digest, and review evidence on the same SHA;
- deferred rules have live, owned waivers;
- rollback and residual risks are explicit;
- a canonical independent reviewer approves the immutable revision.

Run `python contracts/validate_adoption.py <assessment.yaml> --require-approval` in each adopting repository. Local evidence generation and validation are diagnostic; final adoption approval depends on the external provider-backed authority declared by the adoption contract.

## Design principles

- Keep one canonical owner for each rule.
- Separate language-neutral invariants from SDK-specific patterns.
- Prefer executable templates and regression tests over aspirational prose.
- Treat remote tool metadata as untrusted unless a trust boundary is explicit.
- Build and test the artifact that is actually published.
- Record reusable lessons from real failures as a canonical invariant plus an executable validator, regression, or immutable consumer canary.
- Preserve valuable history by integrating it into current guidance, not by shipping duplicate or numbered variants.

## Recovery and change history

[`RECOVERY_AUDIT.md`](RECOVERY_AUDIT.md) maps recovered knowledge to its canonical location and records unsafe legacy defaults that were intentionally rejected. [`CHANGELOG.md`](CHANGELOG.md) records the repository's published releases.

## License

MIT. See [LICENSE](LICENSE).

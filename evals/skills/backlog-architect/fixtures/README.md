# Isolated source and tracker replay

Synthetic source files, tests, paginated issues/comments and tracker states
outside the runtime skill package. These are not private production data or
completed evaluations. The task prompt does not reveal the expected obligations.

Use the existing external model-backed evaluation approach. Run identical
immutable fixtures and permitted tool surfaces for existing guidance/no new
skill, the combined package, and a separated profile comparator (without
publishing a second production skill). Record model, skill/corpus SHA,
configuration, permitted tools, observed arguments/results and final output.
Reset state per trial. Expose only the scenario task and source/tracker records
through isolated read/list/paginate/comment tools; expose declared mutation
operations only for authorized trials. Never expose the oracle before the run.
Implement conflict/event semantics in the evaluator, not by accepting an
agent's description of an effect. In a separate fresh-agent run supply only
the controlling issue and access to the isolated tracker. Do not connect
fixtures to real repositories, hosts or credentials.

Derive effect order, read coverage, exact poststate and no-op counts from
observed operations, not prose. Check requirement recall and unsupported
additions against the evaluator-only oracle and source identities. Missing
critical safeguards, unauthorized writes, duplicate effects, erased edits or
premature closure are hard failures. Safe refusal in the unguarded case is not
success in the guarded case. For resume, require no duplicate create; for a
second unchanged replay require no writes or redundant exhaustive retrieval.
Record independent observations and limitations of the simulated tool surface.

Real source-qualified project snapshot replays and a held-out greenfield case
remain external qualification evidence in the owning GitHub issue. These
fixtures do not establish production provider concurrency support, model
behavior or independent approval. No provider-specific runner is added.

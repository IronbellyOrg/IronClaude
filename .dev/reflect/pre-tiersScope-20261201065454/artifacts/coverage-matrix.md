# Coverage matrix (UC-1, Step 1B.0)

Pass 1 (regex `R-|REQ-|SPEC-|T-` ids): 0 parsed ids in source.md. parsed_count = 0.
Pass 2 (inference): the first pass found 17 rows (16 in scope plus INF-017, excluded by the spec); INF-018 and INF-019 were added at Wave 3D from reviewer findings, so the table below has 19 rows: 18 in scope plus 1 excluded. inferred_count (19) > parsed_count (0), so `coverage_degraded: parsed-sparse` and the Tier-1 stop is forbidden (Step 1B.2b); route to Tier 2.
Matching note: the deterministic content-word containment script was not run (no CLI call made); the mapping below is a manual orchestrator mapping, recorded as `degraded_components: coverage-mapping:manual`.

Spec = `.dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/source.md` (every citation is a line of that file). Plan = `.dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/TASK-WF-tiersScope-20261201-064958.md`.

| id | source | quote (verbatim, spec) | citation | mapped task / section | result |
|---|---|---|---|---|---|
| INF-001 | inferred | "The 12 agents in `src/superclaude/agents/` whose frontmatter says `model: sonnet` change to exactly `model: claude-gw-tier1b`, in these batches (one task each, in this order):" | source.md:11 | Tasks 2, 3, 4, 5 | covered |
| INF-002 | inferred | "Canary pair: `eval-run-reporter.md`, `eval-docs-loader.md`." | source.md:12 | Task 2 | covered |
| INF-003 | inferred | "In the same batch, `test_cleanup_audit_docs_match_the_audit_scanner_pin` in `tests/skills/test_model_alias_policy.py` (it asserts `audit-scanner` says `sonnet`, around line 318) changes to expect `claude-gw-tier1b`" | source.md:13 | Task 3 | covered |
| INF-004 | inferred | "Reviewer family of four: `confidence-calibrator.md`, `evidence-validator.md`, `reflect-reviewer.md`, `reuse-auditor.md`." | source.md:14 | Task 4 | covered |
| INF-005 | inferred | "`workflow-reviser.md` together with its plugin mirror `plugins/superclaude/agents/workflow-reviser.md`" | source.md:15 | Task 5 | covered |
| INF-006 | inferred | "every agent copy in `plugins/superclaude/agents/` gets the same `model:` line as its source in `src/superclaude/agents/`" | source.md:16 | Tasks 5, 6 | covered |
| INF-007 | inferred | "A new test in `tests/skills/test_model_alias_policy.py`, placed beside `test_every_agent_has_an_explicit_model_outcome`, fails any plugin agent copy (README excluded) whose model line differs from its source's, naming the file." | source.md:16 | Task 7 | covered |
| INF-008 | inferred | "Caller-override inventory before the first edit: for each of the 12 agents, which caller passes a per-call `model` that defeats the new frontmatter line" | source.md:17 | Task 1 (Task 2 depends on it) | covered |
| INF-009 | inferred | "The inventory states the residual risk of `CLAUDE_CODE_SUBAGENT_MODEL` and its `_FORCE` form, which the repository cannot inventory." | source.md:17 | Task 1 acceptance | covered |
| INF-010 | inferred | "Rewrite those sentences so they say the 12 agents now name `claude-gw-tier1b`, issue 932 is done (pull request 983), and `test_every_agent_has_an_explicit_model_outcome` plus the new plugin-parity test enforce the model lines." | source.md:18 | Task 8 | covered (plan reads lines 3, 33, 50, 194; spec says 150, stale) |
| INF-011 | inferred | "No undated native model id (for example `claude-sonnet-5-5`) is added anywhere." | source.md:18 | Constraints bullet 2; Task 8 acceptance | covered |
| INF-012 | inferred | "add a short `Resolved` section at the top (date 2026-12-01, issue 932 closed by pull request 983, the move done in this change) and keep the rest as history." | source.md:19 | Task 9 | covered |
| INF-013 | inferred | "Do not touch the 2 `opus` owner exceptions (`auggie-reviewer.md`, `eval-suite-author.md`), `sc-bare-review`, the 3 `issue-worker-t1/t2/t3.md` pins, any per-call alias inside a skill, any `effort:`, `tools:` or `permissionMode:` line, or the 32 source agents that already say `model: inherit`." | source.md:23 | Constraints bullet 1 | covered |
| INF-014 | inferred | "The edited line is exactly `model: claude-gw-tier1b` (12 source files and the one plugin mirror) or exactly `model: inherit` (the 20 plugin copies), and it keeps its position in the frontmatter." | source.md:24 | Constraints bullet 2; Tasks 2-6 acceptance | covered |
| INF-015 | inferred | "Run `make sync-dev` and `make verify-sync`; stage nothing under `.claude/` except `.claude/settings.json`." | source.md:25 | Tasks 2-5 (sync-dev), Task 10 | covered |
| INF-016 | inferred | "The final local gates: `uv run pytest tests/skills/test_model_alias_policy.py`, `make lint`, `uv run ruff format --check` on the changed Python file, `make verify-sync`, and a wide run of `tests/skills tests/agents tests/commands tests/audit tests/troubleshoot tests/cli tests/pr_submit tests/unit/test_cli_install.py` with an empty `XDG_CONFIG_HOME`" | source.md:26 | Task 10; Constraints bullet 4 | covered |
| INF-017 | inferred | "A live proof through the gateway in a fresh session whose `CCSESSION_TIER_RULES` is the Member rule `*=tier2:tier2,tier2b,tier3,tier4`, calling at least two moved agents with no model argument" | source.md:30 | none, excluded by the spec itself ("Outside the plan") | excluded-by-spec |
| INF-018 | inferred (added at Wave 3D from reviewer 2 F2 and reviewer 3 F8, verified against refs/retry.md:187-189) | "Known so far (read these, re-check them): the reflect protocol (`src/superclaude/skills/sc-reflect-protocol/SKILL.md`, section 7.1) starts `reflect-reviewer` with per-call model aliases by design; `src/superclaude/skills/sc-implement-protocol/refs/retry.md` lines 187 and 189 are for `implement-retry-adviser` (already `inherit`, not one of the 12)." | source.md:17 | Task 1 (section 7.1 and the workflow-reviser start are named; the retry.md re-check is not) | partial (retry.md lines belong to an agent outside the 12) |
| INF-019 | inferred (added at Wave 3D from reviewer 2 F3) | "Edit `src/superclaude/`, `plugins/superclaude/agents/`, the one test file, `docs/reference/model-aliases.md` and `.dev/issues/916/` only." | source.md:25 | Constraints bullet 3 (narrower: `src/superclaude/agents/` only) | covered |

coverage_pct (parsed-only): null (0 parsed rows)
coverage_pct_union: 17/18 in-scope rows covered = 0.944 (INF-018 partial; INF-017 excluded by the spec and not counted)
unmapped_requirements: []
unmapped_requirements_union: [INF-018 (partial), INF-017 (excluded by the spec)]
S_dev_density (union, UC-1): 1/19 = 0.053 counting INF-018 as unmapped

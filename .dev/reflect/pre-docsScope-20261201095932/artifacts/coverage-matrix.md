# Coverage matrix (UC-1, Step 1B.0)

Pass 1 (regex `R-|REQ-|SPEC-|T-` ids): 0 parsed ids in source.md. parsed_count = 0.
Pass 2 (inference): 13 rows, all in scope (INF-013 was first marked excluded by the spec; corrected at Wave 5, see its row), so inferred_count (13) > parsed_count (0): `coverage_degraded: parsed-sparse`, the Tier-1 stop is forbidden (Step 1B.2b), route to Tier 2.
Matching note: the deterministic content-word containment script was not run (no CLI call made); the mapping below is a manual orchestrator mapping, recorded as `degraded_components: coverage-mapping:manual`.

Spec = `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md` (every citation is a line of that file). Plan = `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md`.

| id | source | quote (verbatim, spec) | citation | mapped task / section | result |
|---|---|---|---|---|---|
| INF-001 | inferred | "Rewrite it so it says the issue workers, the issue judges and those 12 agents pin a picker ID, the two `opus` owner exceptions and any remaining alias agents name an alias, and the rest say `inherit`." | source.md:11 | Task 1 | covered |
| INF-002 | inferred | "Read the test first (allow-lists and the rule for ordinary agents) and state only what it enforces." | source.md:11 | Task 1 | covered |
| INF-003 | inferred | "Replace \"Sonnet\" with wording that stays true when the model changes, for example \"the model set in the agent file\" or plain \"audit agents\"." | source.md:12 | Task 3 | covered |
| INF-004 | inferred | "Eight lines in three files:" (SKILL.md 68, 95, 114; final-report.md 77, 78, 79; cleanup-audit.md 46, 56) | source.md:12 | Task 3 | covered |
| INF-005 | inferred | "Do NOT write a picker id (for example `claude-gw-tier1b`) in these files" | source.md:12 | Task 3, Constraints bullet 3 | covered |
| INF-006 | inferred | "Make it also reject \"Sonnet\" (same file list), update its docstring, keep the name. It must fail on the pre-edit text of item 2 and pass after it." | source.md:13 | Task 2 (red log), Task 3 (green) | covered |
| INF-007 | inferred | "make the sentence true: ordinary agents may also name a known ccsession tier picker id (the 12 agents above do), the issue workers and judges and the two `opus` exceptions are allow-listed, and the plugin copies carry their source's model line" | source.md:14 | Task 4 | covered |
| INF-008 | inferred | "Keep the last two sentences (the Agent call's `model` parameter and the rule for skills)." | source.md:14 | Task 4 | covered |
| INF-009 | inferred | "The plan must leave both sections as they are and the pull request description must list this as a decision for the owner." | source.md:15 | Task 5 (note file for the PR text); Constraints bullet 2 | covered |
| INF-010 | inferred | "Edit only the files named in items 1 to 4, and `.dev/issues/916/` for evidence." | source.md:19 | Constraints bullet 1 | covered |
| INF-011 | inferred | "Do not touch the 1020 branch, any agent file, any `model:` line, `effort:`, `tools:` or `permissionMode:` line." | source.md:21 | Constraints bullets 2 and 4 | covered |
| INF-012 | inferred | "Run `make sync-dev` and `make verify-sync`; stage nothing under `.claude/` except `.claude/settings.json`." and the local gates (`make lint`, `uv run ruff format --check`, the covering tests, empty `XDG_CONFIG_HOME`, `uv run --with ruff pytest`) | source.md:22-23 | Tasks 1, 2, 3, 4 acceptance; Constraints bullets 5 and 6 | covered |
| INF-013 | inferred | "Commit locally on `clayphi/issue-916-docs`. Do not push. Do not open a pull request. Do not merge." and the section "Outside the plan (done by the agent afterwards)" | source.md:24, 26-28 | none for the commit (the plan has no commit step; Constraints bullet 4 states no push). Corrected at Wave 5 after the debate: `source.md:24` is a Constraint, and `source.md:26-28` lists only the rebase, the gate re-run and the pull request, so the commit is not excluded by the spec; it cannot be a task (the executor archives after the last task and never commits without `--commit-tasks`), see merged finding M5 | partial (no push covered; commit has no home in the plan) |

coverage_pct (parsed-only): null (0 parsed rows)
coverage_pct_union: 12/13 in-scope rows covered = 0.923 (INF-013 partial; corrected at Wave 5 from 12/12 = 1.0 after the debate showed the commit is in scope)
unmapped_requirements: []
unmapped_requirements_union: [INF-013 (partial: the commit)]
S_dev_density (union, UC-1): 1/13 = 0.077 counting INF-013 as unmapped

# Plan citation checks (Wave 1A, UC-1)

Every `path:line` the plan makes about real code, read with Read, sed on the file, or Grep in this run (2026-12-01, HEAD 44e877319). Plan line numbers are in `TASK-WF-estimatorPlanSou-20261201-003358.md`.

| # | Plan claim (plan line) | Real code | Result |
|---|---|---|---|
| 1 | `acquire.py:31-36` holds the `from tools import ...` try/except fallback (plan:32) | `.dev/estimation/tools/acquire.py:31-36` | verified |
| 2 | registration after `observe` at `main.py:594-596`, pattern at `main.py:577-583`, `if __name__` follows (plan:55) | `src/superclaude/cli/main.py:577-598` | verified |
| 3 | group pattern `issue_pipeline/cli.py:57-59` (plan:55) | `@click.group(name="issue-pipeline")` at :57 | verified |
| 4 | `tests/cli/test_issue_pipeline_registered.py:10-15` (plan:55) | `test_issue_pipeline_group_is_registered` | verified |
| 5 | `SKILL.md:24-50` Files table; `SKILL.md:88` Wave 4 item (plan:68, 164) | table header at :26, rows to :50; item 5 at :88 | verified |
| 6 | `test_all_five_refs_exist` `:224-231`; `== 5` at `:248` and `:292` (plan:68) | exact | verified |
| 7 | `test_issue_protocol.py:160-164` needs "never pass the `model` parameter" in every ref (plan:68) | `test_spawn_rule_text_present` | verified |
| 8 | `test_issue_protocol.py:147-157` every file under refs, templates, scripts named in SKILL.md (plan:93, 133) | `test_every_named_path_exists_and_every_file_is_named` | verified |
| 9 | `test_issue_protocol.py:972-983` no `src/superclaude/` under the skill folder (plan:23, 84) | `test_no_source_tree_path_in_skill_files` | verified |
| 10 | `test_issue_protocol.py:878-927` pins (plan:68, 179) | both tests present, unedited text matches digest | verified |
| 11 | `claim.md:54-64`; insertion between `:62` and `:64`; rubric `:66-74`; step 3 at `:82` (plan:164, 176) | Wave 4 at :54, bullets :58-62, missing-file rule :64, rubric :66-74, step 3 :82 | verified |
| 12 | `claim.md:27` the issue JSON the orchestrator fetches (plan:128) | `gh issue view <N> --repo <R> --json ...` | verified |
| 13 | `scout-report.md:21-33` tables, `:35-38` First guesses (plan:128) | exact | verified |
| 14 | `issue-summary.md` 25 lines, `Complexity:` `:8`, `Effort estimate:` `:9` (plan:164) | file has 24 lines; `:8` and `:9` correct | verified, off by one on the line count (note) |
| 15 | `refs/tiers.md:11-15` tier table, "no fallback for T3 or T2" at `:42` (plan:141) | exact | verified |
| 16 | `issue-worker-t2.md:1-7` pin `claude-gw-tier2` (plan:141) | exact | verified |
| 17 | `ISSUE_WORKER_PINS` at `test_model_alias_policy.py:29-33`, tests `:83-101`, `:104-119` (plan:141) | exact | verified |
| 18 | `test_worker_contract.py:1886-1948` audit roots and write-verb scan, `:1894-1897` regex (plan:23, 98) | exact | verified |
| 19 | `install_hooks.py:42-99` `_FRESHNESS_SCRIPTS`; `Makefile:307-326` registration check (plan:151) | exact | verified |
| 20 | `block-bare-python.sh:9-14` fail-open contract (plan:151) | comment block at :9-14 | verified |
| 21 | `freshness-post-read.sh:13` uses `file_path` (plan:151) | `FILE_PATH=$(... .tool_input.file_path ...)` at :13 | verified |
| 22 | `tests/hooks/test_block_bare_python.py:21-47` subprocess pattern (plan:154) | `_run` and `_bash` helpers | verified |
| 23 | `origin_repo.py:1-30` header model; `test_issue_repo_resolution.py:15-21` load by path (plan:93) | exact | verified |
| 24 | `tests/issue_pipeline/test_brief.py:104-111` pinned strings (plan:164) | exact | verified |
| 25 | `tests/skills/test_issue_protocol.py:941-983` (plan:84) | `test_no_brace_placeholder` and `test_no_source_tree_path_in_skill_files` | verified |
| 26 | `find src/superclaude/skills -type d -name data` finds none (plan:79) | printed nothing | verified |
| 27 | five Task 1 test files and six Task 2 test files exist under `.dev/estimation/tools/` (plan:32, 44) | `ls` shows all eleven | verified |
| 28 | tools that stay need no moved module (plan:44) | `backtest_baseline.py:33` imports `findings_figures`; `transcripts.py:30` imports `build_dataset` | **false**, see B1 and B2 |
| 29 | `git diff --stat` shows no change under `.dev/estimation/evidence/` or `dataset/` (plan:38) | `git ls-files .dev/estimation` prints 0 files (the folder is untracked) | **cannot see changes**, see M2 |
| 30 | "`uv run python -I .dev/estimation/tools/findings_figures.py check` ... report 0 problems" (plan:36) | not run (UC-1 has no verification run) | unverified by policy |

Tests that must stay green, checked against the plan's edits: `test_issue_protocol.py:895-927` (Task 13 inserts a label before "Resolve the level `<L>`", `index()` order kept: ok), `test_brief.py:104-111` (no edit to `claim.md:61` or `issue-summary.md:10`: ok), `test_issue_t1_fallback.py` "no fallback for T3 or T2" (tiers row added above `:42`: ok), `test_model_alias_policy.py` (needs the new pin: Task 10 covers), `test_worker_contract.py` (no write verbs: Tasks 4, 6 cover; Task 11 hook is outside the audit roots), `tests/cli/test_install_hooks.py` (Task 11 covers), `tests/issue_watch/test_marker_contract.py` (reads `claim.md` and `claim-comment.md` markers: not touched).

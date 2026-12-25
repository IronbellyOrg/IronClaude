# Validation Report — Pass 2 (sample group 2)

**Date**: 2026-12-25
**Findings validated**: 23 / 23 sampled
**Sample rate**: 10% (as drawn by the orchestrator)

## Validation Results

### Finding 1: `scripts/cleanup.sh`
- **Original classification**: DELETE
- **Check 1 (Grep)**: PASS — `cleanup\.sh|scripts/cleanup|validate_pypi_ready` over the whole tree outside `.dev/` and `.claude-audit/` gives one hit, the script's own line 99.
- **Check 2 (Content)**: PASS — I read all 101 lines and the description matches, including the unprompted `*.bak`/`*.tmp` deletes at lines 66-70 and the quoted pattern at line 46.
- **Check 3 (Classification)**: PASS — no Makefile, `pyproject.toml`, workflow, pre-commit, docs or test reference exists, and `Makefile:73-78` (`make clean`) covers the same job.
- **Check 4 (Evidence)**: PASS with a note — the cited `CLAUDE.md:116` for `make clean` did not show in my grep (I found `README.md:203` and `Makefile:597` instead).
- **Check 5a (live wiring)**: PASS — the only folder scans of `scripts/` are `test_approved_guard.py:84` (`*.py` only) and `test_decide_pipeline_suite.py:737` (it does read `.sh`, but only looks for the numbers 20-22 and has no entry for this file), so removal breaks neither.
- **Overall**: CONFIRMED

### Finding 2: `tests/audit/fixtures/broken_registry.py`
- **Original classification**: DELETE
- **Check 1 (Grep)**: PASS — `broken_registry|audit[./]fixtures|fixtures/(consumer|unwired_callable|valid_registry|syntax_error)` finds only two test method names (`test_wiring_gate.py:375`, `test_eval_wiring_multifile.py:239`) and an unrelated ruff exclude for `syntax_error.py` (`pyproject.toml:176`).
- **Check 2 (Content)**: PASS — I read all 17 lines: two lookup tables, one pointing at an undefined name on purpose.
- **Check 3 (Classification)**: PASS — every `fixtures` path in `tests/audit/*.py` names a subfolder or `fix-cycles-rule.txt`; `FIXTURES` (`test_wiring_gate.py:43`) is used only at `:341` and `:352` with `project_with_providers`.
- **Check 4 (Evidence)**: PASS — all fields present and the stated gap (a hand-run whole-repo scan) is honest.
- **Check 5 (wiring)**: PASS — no inbound import or registry reference, importing it would raise `NameError`, and the wiring path marks its missing links as intended.
- **Overall**: CONFIRMED

### Finding 3: `tests/cli/eval/test_panel_slots.py`
- **Original classification**: MOVE
- **Check 1 (Grep)**: PASS — `tests/ci_support/timings.json:644` is the only outside reference.
- **Check 2 (Content)**: PASS — line 27 imports from `superclaude.cli.review.panel`, line 30 reads the `.dev/designs/...` spec, and nothing imports `superclaude.cli.eval`.
- **Check 3 (Classification)**: PASS — the code under test is not the eval package; `tests/cli/review/` does not exist and `tests/cli/reflect/test_panel_engine.py` does, as stated.
- **Check 4 (Evidence)**: PASS — target, fallback and references to update are named.
- **Overall**: CONFIRMED

### Finding 4: `tests/troubleshoot/e2e-backtest-scenarios.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — 0 hits for the file name in the live tree.
- **Check 2 (Content)**: PASS — I read all 50 lines; lines 4-8 say what the profile quotes.
- **Check 3 (Classification)**: PASS — `tests/troubleshoot/backtest/test_backtest_e1..e5.py` and `test_waiver_regreen.py` exist, I counted 30 top-level and 13 `backtest/` test files, and `src/superclaude/cli/prd/` is gone.
- **Check 4 (Evidence)**: PASS — five claims checked, each with a result.
- **Overall**: CONFIRMED

### Finding 5: `tests/skills/test_issue_research_runner.py`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — `test_issue_research_jev.py:19`, `timings.json:3140` and eleven per-test entries from `:6152` all confirmed.
- **Check 2 (Content)**: PASS — line 32 loads `.dev/issues/1104/research/run.py` at module level.
- **Check 3 (Classification)**: PASS — `run.py`, `score.py`, `finish.py` and `manifest.json` exist under `.dev/`, so a shipped test depends on archive code.
- **Check 4 (Evidence)**: PASS — only lines 1-50 were read, and the profile says so.
- **Overall**: CONFIRMED

### Finding 6: `docs/memory/patterns_learned.jsonl`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — exactly 3 hits, all in `docs/memory/README.md` (`:68`, `:105`, `:133`).
- **Check 2 (Content)**: PASS — one JSON line dated 2025-10-16, as described.
- **Check 3 (Classification)**: PASS — `README.md:72` and `:107` say to leave it in place, so FLAG and not DELETE is right.
- **Check 4 (Evidence)**: PASS — the unchecked glob loader is stated.
- **Overall**: CONFIRMED

### Finding 7: `docs/swarm/post-release-metrics.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — `post-release-metrics|OPS-006` hits only the file's own lines 3 and 165.
- **Check 2 (Content)**: PASS — placeholders at lines 123 and 127 confirmed.
- **Check 3 (Classification)**: PASS — the cited `.dev/releases/complete/MultiModelSwarm/` folder does not exist, and the contract fields are at `swarm/models.py:885-887`.
- **Check 4 (Evidence)**: PASS — four claims with results.
- **Overall**: CONFIRMED

### Finding 8: `docs/agents/pm-agent-guide.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — 0 hits for `pm-agent-guide`.
- **Check 2 (Content)**: PASS — line 5 points to `superclaude/agents/pm-agent.md`, and the "Auto" lines are at 112, 181, 209 and 235.
- **Check 3 (Classification)**: PASS — the same blocks are in `src/superclaude/agents/pm-agent.md` at 550, 622, 650 and 676 (the profile said 551; off by one, a note only).
- **Check 4 (Evidence)**: PASS — the unsearched scheduler is stated.
- **Overall**: CONFIRMED

### Finding 9: `docs/memory/reflect/deviation-patterns-issue-394-launch-level-hook.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — the slug appears only in the file's own heading, and the by-pattern loader is `sc-reflect-protocol/SKILL.md:601`.
- **Check 2 (Content)**: PASS — one review entry dated 2026-11-07 with three recurring plan defects.
- **Check 3 (Classification)**: PASS — no `issue-394*` folder exists under the worktrees folder on this host.
- **Check 4 (Evidence)**: PASS — fields are specific.
- **Overall**: CONFIRMED

### Finding 10: `docs/memory/reflect/deviation-patterns-issue-315-ccsession-name-prompt.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — 0 outside hits; `SKILL.md:601`, `:603` and `session-memory.md:94` confirmed (the cited `:607` is really `:611`, a note).
- **Check 2 (Content)**: PASS — one entry dated 2026-11-05 about the naming-question plan.
- **Check 3 (Classification)**: PASS — `validate_label` has 11 matches in `ccsession-tag/ccsession`, and no `issue-315*` worktree folder exists.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 11: `commands/sc-brainstorm.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — 0 hits for the file name; the root `commands` folder is read only by the scan list at `test_issue_worker_agents.py:799`.
- **Check 2 (Content)**: PASS — `/sc:sc:sc:brainstorm` at line 10 and `/sc:sc:design`, `/sc:sc:workflow` at line 119.
- **Check 3 (Classification)**: PASS — `src/superclaude/commands/brainstorm.md:3` describes a different multi-agent design.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 12: `docs/memory/token_efficiency_validation.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — the only inbound mention is `docs/memory/README.md:86`.
- **Check 2 (Content)**: PASS — line 6 is the "historical, never measured" banner; line references at 35, 46, 54 and 63 confirmed.
- **Check 3 (Classification)**: PASS — `plugins/superclaude/commands/pm.md` ends at line 112, so the cited ranges cannot exist.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 13: `tests/skills/test_implement_severity_replay.py`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — `timings.json:3024`, `G02-plan-implement.md:7` and `review_severity_cap_edits.yaml:441` confirmed.
- **Check 2 (Content)**: PASS — a grep for `^import |^from ` in the file returns nothing, so it imports nothing.
- **Check 3 (Classification)**: PASS — a test with no import and no file read cannot fail on a source change.
- **Check 4 (Evidence)**: PASS — I did not read the body beyond that grep.
- **Overall**: CONFIRMED

### Finding 14: `SECURITY.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — `SECURITY\.md` hits only `PROJECT_INDEX.md:87`, `PROJECT_INDEX.json:117` and the unrelated `DIRECTORY_STRUCTURE.md:128`.
- **Check 2 (Content)**: PASS — every cited line matches: 16, 20, 48, 178, 697, 711, 719, 726, 733, 735, 773-776, 780-781, 787, 794, 840, 842, 871.
- **Check 3 (Classification)**: PASS — the policy sends reports to the upstream maintainer and upstream repository, and the package is 6.5.0, not 4.1.x.
- **Check 4 (Evidence)**: PASS.
- **Repo rule note**: static mentions of the upstream repository are not a violation, but the file tells a reader to file advisories there, so the FLAG is the right outcome.
- **Overall**: CONFIRMED

### Finding 15: `commands/sc-test.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — 0 hits for `sc-test\.md`.
- **Check 2 (Content)**: PASS — heading `/sc:sc:sc:test` at line 10 and `/sc:sc:test` at line 20.
- **Check 3 (Classification)**: PASS — `src/superclaude/commands/test.md` exists as the successor.
- **Check 4 (Evidence)**: PASS — the missing body comparison is stated.
- **Overall**: CONFIRMED

### Finding 16: `agents/sc-technical-writer.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — `sc-technical-writer` appears only in the file's own `name:` line.
- **Check 2 (Content)**: PASS — the frontmatter name and description are as stated.
- **Check 3 (Classification)**: PASS — `src/` and `plugins/` both hold `technical-writer.md` with the same description, and the root `agents` scan is at `test_issue_worker_agents.py:798`.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 17: `docs/testing/master-51f0c9a1/user/D06-pr-submit.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `docs/testing/v6.4.0/user/D06-pr-submit.md:5` says it "stays as history", and the manifest names it at `:2618`.
- **Check 2 (Content)**: PASS — a hand-run guide for `/sc:pr-submit` at 6.1.0 metadata.
- **Check 3 (Classification)**: PASS — `pr-submit.md:49` (default 4, cap 6), the flags at `:8`, 8 scripts and `fsm.py` all confirmed.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 18: `plugins/superclaude/core/PRINCIPLES.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `test_cli_install.py:373` lists it, the folder scan is at `test_issue_worker_agents.py:795`, and `test_plugins_duplicate_resource_class_present` exists at `:860`.
- **Check 2 (Content)**: PASS — the file exists beside its `src` twin; I did not compare bytes, and neither did the profile, which says so.
- **Check 3 (Classification)**: PASS — a test pins it.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 19: `src/superclaude/cli/issue_watch/github.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — imported at `issue_pipeline/cli.py:20`, `claim_status.py:22` and `issue_watch/cycle.py:27`.
- **Check 2 (Content)**: PASS — it is the `gh` call layer.
- **Check 3 (Classification)**: PASS — live imports from several modules.
- **Check 4 (Evidence)**: PASS — the partial read is stated.
- **Check 5b (wiring path)**: PASS — declared at `:878`, registered at `:987`, invoked at `:902`, with `repo_role_holders` itself called at `:1086`.
- **Overall**: CONFIRMED

### Finding 20: `src/superclaude/cli/engine/workspace.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `engine/cli.py:46`, `:49`, `:230` and `tests/engine/test_workspace.py:141,166,530` confirmed.
- **Check 2 (Content)**: PASS — `run_workspace` at line 241 ticks each ready project.
- **Check 3 (Classification)**: PASS — a live caller exists.
- **Check 4 (Evidence)**: PASS.
- **Check 5b (wiring path)**: PASS — `find` at `:251`, default `:266-270`, call `:272`; `log` at `:252`, default `:262`; test registrations at `:236` and `:591`.
- **Overall**: CONFIRMED

### Finding 21: `docs/designs/orchestrator-mode-review-3.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `orchestrator-mode.md:9` names "`orchestrator-mode-review-1.md` to `-3.md`", and lines 11-13 list R3-B1 to R3-B3.
- **Check 2 (Content)**: PASS — verdict FAIL with three blocking findings.
- **Check 3 (Classification)**: PASS — the kept design still names its findings.
- **Check 4 (Evidence)**: PASS — the partial read (lines 1-50) is stated.
- **Overall**: CONFIRMED

### Finding 22: `docs/testing/v6.4.0/sysop/E20-post-release-resolve.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS with a note — the manifest names the file at `:3006`; `README.md:15` covers it only as the range "E13 to E20", not by file name.
- **Check 2 (Content)**: PASS — line 5 says "Five subcommands" and line 9 says "665 lines".
- **Check 3 (Classification)**: PASS — `resolve.py` now has eight `cmd_` functions at exactly the cited lines (174 to 1013).
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 23: `src/superclaude/cli/eval/suites/workflow_simple_plan_grading.yaml`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `suites/README.md:23` plus its own lines 3 and 37; the folder glob is at `commands.py:684`.
- **Check 2 (Content)**: PASS — header lines 19-24 say manual replay only, and S1 to S5 are as described.
- **Check 3 (Classification)**: PASS — it is found by the glob and listed, and `_NullLifecycleExecutor` is at `commands.py:1363`.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

## Summary
- **Total validated**: 23
- **Confirmed accurate**: 23 (100%)
- **Discrepancies found**: 0 (0%)
- **Discrepancy breakdown**: none
- **Critical fails**: 0. Both DELETE findings have no reference and no loader.

## Validation Status: PASS

## Recommendations
- Four citations are slightly off but the references are true; none changes a classification:
  - `scripts/cleanup.sh`: `CLAUDE.md:116` for `make clean` was not found by my grep; `README.md:203` documents it.
  - `pm-agent-guide.md`: successor block starts at `pm-agent.md:550`, not 551.
  - issue-315 reflect file: `SKILL.md:607` is really `:611`.
  - E20 guide: `README.md:15` names it by range only.
- The three sibling fixtures next to `broken_registry.py` (`consumer.py`, `unwired_callable.py`, `valid_registry.py`) had the same zero hits in my search; check that their profiles reach the same outcome.
- Not checked by me: byte equality of the two `PRINCIPLES.md` copies, the body of `test_implement_severity_replay.py` beyond its imports, whether GitHub settings show `SECURITY.md`, and worktree folders on other machines.

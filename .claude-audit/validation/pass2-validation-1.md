# Validation Report — Pass 2 (sample group 1)

**Date**: 2026-12-25
**Findings validated**: 24 / 24 sampled (the sample file does not give the total number of Pass 2 findings)
**Sample rate**: not computable from the sample file; 24 findings checked (4 DELETE, 12 FLAG, 8 KEEP)

"Live tree" below means `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `skills/`, `agents/`, `commands/`, `bin/`, the root files, `.github/`, `.pre-commit-config.yaml`, `.gitignore`, `.claude/settings.json`. No test was run (this agent has no shell).

## Validation Results

### Finding 1: `return-contract.yaml`
- **Original classification**: DELETE
- **Check 1 (Grep)**: PASS — the keys `completed_steps`, `resume_command`, `suggested_resume_budget` have 0 hits in `src/`, `tests/`, `scripts/`, `plugins/`; `remaining_steps` is only a local variable at `src/superclaude/cli/pipeline/executor.py:145-155`; the only root-path-shaped hit is `tests/sweep/test_probes_allowlist.py:3142`, which passes the name as a label with inline text and opens no file.
- **Check 2 (Content)**: PASS — the file is 17 lines, 12 completed steps, `outcome: SUCCESS`, exactly as described, and its step names appear only in `docs/testing/v5.0.0/`.
- **Check 3 (Classification)**: PASS — no Makefile, `pyproject.toml`, CI, pre-commit (the three pre-commit lines name `.dev/` copies only) or root-folder YAML loader touches it; every reader I found builds the path from an output or run folder.
- **Check 4 (Evidence)**: PASS — all fields present, the five loading patterns are ruled out and the caveat about the generic file name is stated honestly.
- **Overall**: CONFIRMED

### Finding 2: `superclaude`
- **Original classification**: DELETE
- **Check 1 (Grep)**: PASS — my own wider pattern (`./superclaude`, `bash|sh|exec|source superclaude`, `ROOT / "superclaude"`) over the live tree, Makefile, `package.json`, `*.sh`, `.github/`, `.pre-commit-config.yaml` and `.claude/settings.json` gives 0 real hits (the few matches are `src/superclaude` path strings and a virtualenv line).
- **Check 2 (Content)**: PASS — two lines, `#!/bin/bash` and `uv run superclaude "$@"`.
- **Check 3 (Classification)**: PASS — nothing loads it and the real entry point exists in `pyproject.toml`.
- **Check 4 (Evidence)**: PASS — pattern, scope, 0 count, successor and the unchecked item are all stated.
- **Overall**: CONFIRMED

### Finding 3: `tests/audit/fixtures/consumer.py`
- **Original classification**: DELETE
- **Check 1 (Grep)**: PASS — `consumer.py` in `tests/audit` hits only `test_wiring_gate.py:273` (a name written under a temporary folder) and the docstring at `fixtures/unwired_callable.py:19`; no hit for `fixtures.consumer`, `from .consumer` or `WiredProcessor` outside the two fixture files.
- **Check 2 (Content)**: PASS — 8 lines, imports `WiredProcessor` from the sibling and builds it with a callback.
- **Check 3 (Classification)**: PASS — `FIXTURES` in `test_wiring_gate.py` is used only with `project_with_providers` (lines 341, 352), no test walks the flat fixture folder, and `pyproject.toml:176` names only the sibling `syntax_error.py`.
- **Check 4 (Evidence)**: PASS — the inline successor at `test_wiring_gate.py:255-278` is real (read at 251-278).
- **Check 5a (Wiring guard)**: PASS — nothing imports this file; it only imports its sibling.
- **Overall**: CONFIRMED

### Finding 4: `tests/run_ledger/fixtures/run_create_stdout.json`
- **Original classification**: DELETE
- **Check 1 (Grep)**: PASS — `run_create_stdout` has 0 hits in the live tree and the root config files.
- **Check 2 (Content)**: PASS — 22-line raw capture with ids `e449c536…`, `run_e97be8837462`, `461adb9f…`, `9ec0b385…`.
- **Check 3 (Classification)**: PASS — `tests/run_ledger/test_hook.py:75,138` open only `posttooluse_run_create.json` by name, and every `iterdir` in that folder's tests is on a temporary folder.
- **Check 4 (Evidence)**: PASS — the successor claim is true: `posttooluse_run_create.json:13` carries the same payload as its `stdout` text.
- **Overall**: CONFIRMED

### Finding 5: `agents/sc-business-panel-experts.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — `CHANGELOG.md:359`, `docs/developer-guide/agent-dispositions.md:26` and `src/superclaude/cli/install_retired_data.py:32` all say what the profile claims, and no test pins this file by name.
- **Check 2 (Content)**: PASS — 247 lines, `name: sc-business-panel-experts`, nine-expert persona text.
- **Check 3 (Classification)**: PASS — a leftover of a removed agent with no `src/` or `plugins/` counterpart, correctly held at FLAG because the root has `.claude-plugin/plugin.json` and two tests scan the folder.
- **Check 4 (Evidence)**: PASS — fields complete and the unread range is declared.
- **Overall**: CONFIRMED

### Finding 6: `agents/sc-performance-engineer.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — no name pin in tests, scripts or CI; only the folder scans at `tests/skills/test_issue_worker_agents.py:798` and `tests/skills/test_review_severity_rule.py:28,39`.
- **Check 2 (Content)**: PASS — 48 lines against 59 in `src/superclaude/agents/performance-engineer.md`, which has `model: inherit` and `disallowedTools:` and the root copy does not.
- **Check 3 (Classification)**: PASS — stale duplicate, FLAG is right while the root-plugin question is open.
- **Check 4 (Evidence)**: PASS — shared evidence S1-S7 is specific and the profile admits it was not read line by line.
- **Overall**: CONFIRMED

### Finding 7: `PROJECT_INDEX.json`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — no hit in Makefile, `pyproject.toml`, CI or pre-commit; `README.md:225` names only the `.md` twin.
- **Check 2 (Content)**: PASS — 124 lines; line 5 says `4.3.5`, lines 62-71 list 8 core files, line 109 says 26 skills, all as quoted.
- **Check 3 (Classification)**: PASS — a stale snapshot with an owner decision recorded as open, so FLAG and not DELETE is correct.
- **Check 4 (Evidence)**: PASS — false and true claims are itemised with line numbers.
- **Overall**: CONFIRMED

### Finding 8: `agents/sc-refactoring-expert.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — same result as Finding 6: no name pin, folder scans only.
- **Check 2 (Content)**: PASS — 48 lines against 59 in the source agent, which has the two extra frontmatter lines.
- **Check 3 (Classification)**: PASS — stale duplicate, FLAG is right.
- **Check 4 (Evidence)**: PASS — complete, reading depth declared.
- **Overall**: CONFIRMED

### Finding 9: `agents/sc-python-expert.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — no name pin, folder scans only.
- **Check 2 (Content)**: PASS — I read all 48 lines; frontmatter has `name`, `description`, `category` only, against 59 lines with `model: inherit` in the source.
- **Check 3 (Classification)**: PASS — stale duplicate, FLAG is right.
- **Check 4 (Evidence)**: PASS — complete.
- **Overall**: CONFIRMED

### Finding 10: `docs/designs/surgical-remediation.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — the only live mentions are release-test records, including `docs/testing/v6.4.1/post-release-report.md:105` and `docs/testing/master-51f0c9a1/post-release-report.md:139`.
- **Check 2 (Content)**: PASS — line 5 says "proposed design (planning only, no code)", line 49 says "Changed by issue 1319", lines 83, 140, 159 still say "2 fix cycles".
- **Check 3 (Classification)**: PASS — the contradiction inside the file is real and the banner action is specific.
- **Check 4 (Evidence)**: PASS — complete, with unchecked items listed.
- **Overall**: CONFIRMED

### Finding 11: `agents/sc-requirements-analyst.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — no name pin, folder scans only.
- **Check 2 (Content)**: PASS — 48 lines against 58 in the source agent, which has `model: inherit`.
- **Check 3 (Classification)**: PASS — stale duplicate, FLAG is right.
- **Check 4 (Evidence)**: PASS — complete.
- **Overall**: CONFIRMED

### Finding 12: `commands/sc-business-panel.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — `tests/commands/test_help_text_fixes.py:17` lists the path and the test at lines 29-35 reads it.
- **Check 2 (Content)**: PASS — 113 lines, heading `/sc:sc:sc:business-panel`, frontmatter inside a code fence at lines 3-11.
- **Check 3 (Classification)**: PASS — deleting it now would fail a parametrized test, so FLAG with "drop line 17 first" is correct.
- **Check 4 (Evidence)**: PASS — both successors exist (`src/` and `plugins/` copies of `business-panel.md`).
- **Overall**: CONFIRMED

### Finding 13: `agents/sc-socratic-mentor.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — `/sc:socratic-clean-code`, `/sc:socratic-patterns`, `/sc:socratic` are at lines 157 and 266-268, and at 174 and 298-300 of the source agent; no `socratic*` command file exists in either command folder.
- **Check 2 (Content)**: PASS — 280 lines against 312 in the source.
- **Check 3 (Classification)**: PASS — stale duplicate with dead command names, FLAG is right.
- **Check 4 (Evidence)**: PASS — complete and specific.
- **Overall**: CONFIRMED

### Finding 14: `src/superclaude/cli/audit/dead_code.py`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — `\bdead_code\b` hits only `tests/audit/test_dead_code.py:5` and `tests/audit/test_benchmark.py:21`; no importer in `src/`.
- **Check 2 (Content)**: PASS — the hook filter at lines 38-51 and the substring match at line 115 are as described (file is 192 lines, the profile says 193: a note).
- **Check 3 (Classification)**: PASS — tests-only module, FLAG is correct and DELETE would break two test files.
- **Check 4 (Evidence)**: PASS — complete.
- **Check 5a (Wiring guard)**: not applicable (no DELETE).
- **Overall**: CONFIRMED

### Finding 15: `docs/guides/RELEASE-GUIDE-TEMPLATE.md`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — the only referrer is `docs/guides/RELEASE-GUIDE-INSTRUCTIONS.md:34`.
- **Check 2 (Content)**: PASS — bracketed placeholders from line 2 on, a pure template.
- **Check 3 (Classification)**: PASS — its fate depends on the instructions file, FLAG is right.
- **Check 4 (Evidence)**: PASS — complete, partial read declared.
- **Overall**: CONFIRMED

### Finding 16: `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/return-contract.yaml`
- **Original classification**: FLAG
- **Check 1 (Grep)**: PASS — the comment at `tests/swarm/test_bare_review_parity.py:199-201` names it, `test_bare_review_golden_regen.py:303` writes it, and the parity test reads only `bare-review-*.md` from the golden folder (line 297).
- **Check 2 (Content)**: PASS — 28 lines, `status: success`, 3 of 3 reviewers succeeded.
- **Check 3 (Classification)**: PASS — unread by any active test, FLAG is right; note the skipped regeneration test also asserts it exists at line 310.
- **Check 4 (Evidence)**: PASS — complete.
- **Overall**: CONFIRMED

### Finding 17: `plugins/superclaude/core/RULES.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/unit/test_cli_install.py:374` lists it, the test is at line 860, and `tests/skills/test_issue_worker_agents.py:795` lists the folder.
- **Check 2 (Content)**: PASS — 245 lines, same count as `src/superclaude/core/RULES.md`.
- **Check 3 (Classification)**: PASS — pinned plugin mirror, KEEP.
- **Check 4 (Evidence)**: PASS — complete; byte equality is honestly marked as inferred.
- **Overall**: CONFIRMED

### Finding 18: `docs/testing/v6.4.0/user/D06-pr-submit.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — in `src/superclaude/pr_submit/fsm.py` the five functions sit at 141, 614, 666, 722, 741, exactly as the profile says.
- **Check 2 (Content)**: PASS — line 9 of the guide cites 141, 613, 665, 692, 711.
- **Check 3 (Classification)**: PASS — version-pinned record whose cited code still exists.
- **Check 4 (Evidence)**: PASS — complete.
- **Overall**: CONFIRMED

### Finding 19: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at `SKILL.md:15,17` and `tests/skills/iteration_plan/test_driver.py:1`.
- **Check 2 (Content)**: PASS — `ALL_VERBS` at line 76, 28 `register(...)` calls, `add_args` declared at 128 and called at 223-224, `check qa` registered with `_prepare_qa_args` at 1616.
- **Check 3 (Classification)**: PASS — live driver.
- **Check 4 (Evidence)**: PASS — complete.
- **Overall**: CONFIRMED

### Finding 20: `docs/testing/v6.4.0/user/D01-install-upgrade-doctor.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `docs/testing/v6.4.0/README.md:14` covers D01 to D13, and `c-e2e-run.sh` and `c-e2e-transcript.txt` exist.
- **Check 2 (Content)**: PASS — install, upgrade and doctor guide pinned to 6.4.0, superseding the `master-51f0c9a1` guide at its line 7.
- **Check 3 (Classification)**: PASS — historic record, KEEP.
- **Check 4 (Evidence)**: PASS — complete; I did not recount the 46 command files.
- **Overall**: CONFIRMED

### Finding 21: `src/superclaude/cli/eval/suites/workflow_after_merge_rule.yaml`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `src/superclaude/cli/eval/commands.py:684` globs `*.yaml` in the suite folder and `suites/README.md:24` lists the file.
- **Check 2 (Content)**: PASS — cases A1 to A5, the "MANUAL REPLAY ONLY" header at lines 20-25, `name:` at line 36 equal to the stem.
- **Check 3 (Classification)**: PASS — loaded by folder listing, KEEP.
- **Check 4 (Evidence)**: PASS — complete.
- **Overall**: CONFIRMED

### Finding 22: `docs/testing/v6.4.0/sysop/E17-release.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — in `release.sh` the fork name is at line 37, `superclaude-org` at 39 and the pinned merge at 735, as claimed.
- **Check 2 (Content)**: PASS — the guide cites `release.sh:22-24` and `:581-584` (lines 10 and 14), so the drift claim is true.
- **Check 3 (Classification)**: PASS — the safety facts still hold, KEEP.
- **Check 4 (Evidence)**: PASS — complete.
- **Overall**: CONFIRMED

### Finding 23: `plugins/superclaude/modes/MODE_Brainstorming.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/unit/test_cli_install.py:400` lists it and `tests/skills/test_issue_worker_agents.py:797` lists the folder.
- **Check 2 (Content)**: PASS — 48 lines, flags `--brainstorm`, `--bs` at line 12, same line count as the `src/` twin.
- **Check 3 (Classification)**: PASS — pinned by a packaging test, KEEP.
- **Check 4 (Evidence)**: PASS — complete.
- **Overall**: CONFIRMED

### Finding 24: `tests/skills/api_error_coordinator_sim.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — imported at `tests/skills/test_api_error_recovery_run.py:29` and `tests/skills/test_api_error_detection_run.py:22`.
- **Check 2 (Content)**: PASS — docstring, contract path at line 26, and the `on_sweep` callback declared at 712, called at 719-720 and supplied at `test_api_error_recovery_run.py:217`.
- **Check 3 (Classification)**: PASS — in use by two discovered tests, KEEP.
- **Check 4 (Evidence)**: PASS — complete.
- **Overall**: CONFIRMED

## Summary
- **Total validated**: 24
- **Confirmed accurate**: 24 (100%)
- **Discrepancies found**: 0 (0%)
- **Discrepancy breakdown**: none
- **Critical fails**: 0 (all 4 DELETE findings are unreferenced by any loader, entry point, Makefile, CI workflow, pre-commit hook or doc that I could find)

## Validation Status: PASS

## Recommendations
- Notes only, none is a discrepancy: three line counts are one too high (`dead_code.py` 192 not 193, `iterplan.py` 1,961 not 1,962, `workflow_after_merge_rule.yaml` 295 not 296).
- When `tests/audit/fixtures/consumer.py` is deleted, fix or delete the sibling `unwired_callable.py` in the same change, because its docstring at line 19 names `consumer.py`.
- The skipped regeneration test `tests/swarm/test_bare_review_golden_regen.py:310` asserts the golden contract file exists; the Finding 16 profile lists only the write at line 303.
- Not checked by me: git history, `.dev/` mentions, and the count of 46 command files in Finding 20.

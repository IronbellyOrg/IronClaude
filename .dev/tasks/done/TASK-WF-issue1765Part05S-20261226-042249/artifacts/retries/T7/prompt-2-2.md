7ab9ab6c4c813646c99ff8e655b9e9ff977ab1b3
Review one task for spec compliance.

Task brief: 
## Task 7: Write the pull request notes, and check the ledger and the long records

Depends on: Task 6

Write `./artifacts/pr-notes.md` and `./artifacts/raw-records.md`. Source: Reference 1 "Risks"; rules R4 and R6; Reference 3, the coordinator's orders.

`./artifacts/pr-notes.md` holds:

- The notice for callers: exit 3 is new; a caller that treats every non-zero code as failure now stops on a partial run; the two known callers (the bare-review skill and the wizard's code list) are corrected in this change; `scripts/run_swarm_real_e2e.sh` never sees the exit code of `swarm run` (it only runs pytest on `tests/swarm/test_e2e_real_proxy.py`); a partial run would break the exit-0 assertions at lines 338, 369 and 386 of that test file (follow-up, review finding F5: these tests spend real tokens, were not run and are not changed).
- Every existing test changed under rule R4, by file and test name, with the reason (the 38 measured tests of Reference 3 and any other the suite showed).
- What is left as it is, on purpose: `swarm status` keeps its own rule; the background launcher exits 0 for "launched"; the branch with no result exits 0 and is not reachable for an accepted run; on resume the times describe the resumed attempt only; a failed start now prints the `status=` line after its own message.
- The follow-up list: each passage under `docs/swarm` outside the listed lines that the change makes wrong, found with `grep -n -i -E 'exit' docs/swarm/*.md` and read one by one; and the result of the README check of Task 6.
- The index of the failing and passing evidence files of Tasks 1 to 5.

The ledger check: list the test modules this work changed (`git diff --name-only -- tests/swarm`) and, for each, whether it carries the `imm` or `inv` marker (`grep -n -E 'pytestmark|pytest\.mark\.(imm|inv)'`). If a new test id sits in a marked module, add one keep row per id to `tests/ci_support/ledger.yaml` in the form of the existing rows (approver `COORD-IronClaude, 2026-12-26`) and raise the counts in `tests/ci_support/test_selection_check.py` line 1697. Run `make ci-check` either way.

`./artifacts/raw-records.md` lists every generated record of this work with more than 1000 lines, with its path and sha256, or says that there is none.

Acceptance criteria:
- [T7.AC1] `./artifacts/pr-notes.md` holds the five parts above, and each changed existing test is named with its reason.
- [T7.AC2] `make ci-check` passes, and `./artifacts/pr-notes.md` states whether any new test id is collected by two lanes and, if so, names the keep rows added.
- [T7.AC3] `./artifacts/raw-records.md` exists, and no file it lists is staged.

Global constraints: 
## Constraints

- Scope is deliverable D5 of the source only (findings C-0466, C-0467). No change for any other deliverable, no new command option, no new field in the job record or the result file. `swarm status` keeps its own exit rule (`src/superclaude/cli/swarm/commands.py` lines 3513 to 3514). The background launcher keeps exit 0 for "launched" (line 1544), and the interrupted exit 130 (line 2443) is not touched.
- Line numbers in this plan were read at commit `8188dc558`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only; Reference 3 holds the current ones.
- The exit codes and the two skill texts land in the same commit and the same pull request (source: "never separated").
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, or a patched `dispatch_wave1` (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-issue1765Part05S-20261226-031152 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing cases (review finding F6). Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares.
- Only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `make lint`, `make sync-dev` and `make verify-sync` (a skill file changes) and the full test run are the executor's gate before the single commit (rule R3). Only the `src/` side of a skill is staged; nothing under `.claude/` is staged.
- An existing test that pins exit 0 for a run that did not succeed is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4). Reference 3 of the source lists the 38 measured tests; a fake dispatch that returns no workers is changed to return successful workers, and its assertion is not weakened.
- Old job records (rule R5): nothing is added to `manifest.json`; `contract_version` stays `"1.0"`; resume never rewrites the job record.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6): under `docs/swarm` only the passages the source lists are corrected, each at its current line number and only when the code change makes it wrong (Task 6). A passage outside that list is never edited; Task 7 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` (approver `COORD-IronClaude, 2026-12-26`) and the raised counts in `tests/ci_support/test_selection_check.py` line 1697, in the same commit. This plan adds no test to such a module (Task 7 checks it).
- A generated record of more than 1000 lines is not committed; Task 7 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. The pull request text says "Refs #1765 (part 05)" and uses no closing word.

Start sha: 7ab9ab6c4c813646c99ff8e655b9e9ff977ab1b3
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md b/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md
deleted file mode 100644
index b28c0bd58..000000000
--- a/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md
+++ /dev/null
@@ -1,31 +0,0 @@
-# Notes for the pull request: issue 1765, part 05
-
-`swarm run` reports failed and partial runs in its exit code and records real times.
-
-## 1. Notice for callers
-
-<!-- TODO: written by Task 7 -->
-
-## 2. Existing tests changed (rule R4)
-
-<!-- TODO: written by Task 7 -->
-
-## 3. Left as it is, on purpose
-
-<!-- TODO: written by Task 7 -->
-
-## 4. Follow-up list (documents)
-
-### Result of the README check (Task 6)
-
-`docs/swarm/README.md` lines 126 to 137 were read against the new behaviour on 2026-12-26. No sentence there is wrong after the change, so the file is not edited:
-
-- "A marker means completion, not that every worker succeeded." Still true: `done.json` is written for `success`, `partial` and `failed` alike; only the exit code now differs.
-- "A missing proxy env contract fails the run at transport construction with a clear `missing: …` diagnostic and exit `1`; a new run then leaves `manifest.json`, a `return-contract.yaml` with `status: failed`, the final state ... and, unless switched off, `done.json`". Still true: the exit code stays 1. The run now also prints the line `swarm run: status=failed succeeded=0/<N>; see <path>` after its own message; the sentence does not say otherwise.
-- No sentence in the passage states an exit code for a partial run or says that a finished run exits 0.
-
-<!-- TODO: the other passages are listed by Task 7 -->
-
-## 5. Evidence files
-
-<!-- TODO: written by Task 7 -->

New file .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/raw-records.md (12 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/raw-records.md):
# Generated records of more than 1000 lines: issue 1765, part 05

Checked on 2026-12-26 over the plan package, the two archived plan packages of this part, the three review folders of this part under `.dev/reflect/` and the captured test logs under `.dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/`.

Two records have more than 1000 lines. Both stay out of the commit (the whole `.dev/reflect/` folder of this part is left untracked and unstaged):

| Path | Lines | sha256 |
|---|---|---|
| `.dev/reflect/pre-TASK-WF-issue1765Part05S-20261226032525/reviewer-briefs/reviewer-1.md` | 1766 | `ba1ecf64a158bde28c2f07d8bee6cf146ab60d62aa856d33213d573c98de2404` |
| `.dev/reflect/pre-TASK-WF-issue1765Part05S-20261226032525/reviewer-briefs/reviewer-2.md` | 1257 | `4f2a4239eac061f330427b939150f6bf568301baedf81cd617f51bd026a2c023` |

No file in the plan package or in the two archived packages has more than 1000 lines. The longest captured test log has 190 lines; the folder `.dev/evidence/` is ignored by git.

New file .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/t7-ci-check.md (15 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/t7-ci-check.md):
argv: make ci-check
exit code: 0
result: pass
complete: yes
summary: kind=command kept=8 of=8 truncated=no
raw: .dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/t7-ci-check-20261226T053318Z-d60b24b2.log sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75 bytes=396 lines=8 redactions=0
@@ raw 1-8 sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75
Checking the CI test selection...
uv run python scripts/ci_selection.py inventory > /dev/null
warning: exclusion path tests/sprint/test_property_based.py does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
uv run python scripts/ci_selection.py ledger --validate
ledger ok: 242 row(s)
uv run python scripts/ci_selection.py check --phase plan
check plan: ok
elapsed: 0.22 s

Codegraph context
index_state: fresh
checked_at: 2026-12-26T04:32:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md b/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md
deleted file mode 100644
index 269381ffd..000000000
--- a/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md
+++ /dev/null
@@ -1,87 +0,0 @@
-# Notes for the pull request: issue 1765, part 05
-
-`swarm run` reports failed and partial runs in its exit code and records real times.
-
-## 1. Notice for callers
-
-- Exit code 3 is new. `swarm run`, new and resumed, now exits 0 for status `success`, 3 for `partial` and 1 for `failed`. Before this change every run that finished exited 0.
-- A caller that treats every non-zero code as failure now stops on a partial run. A caller that needs the old behaviour reads `status` in `return-contract.yaml`, or accepts 3.
-- For codes 1 and 3 of a finished run, one line goes to the error output: `swarm run: status=<status> succeeded=<M>/<N>; see <contract path>`.
-- The two known callers are corrected in this change: the bare-review skill (`src/superclaude/skills/sc-bare-review/SKILL.md`, lines 41 to 44) and the wizard's code list (`src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md`, line 10).
-- `scripts/run_swarm_real_e2e.sh` never sees the exit code of `swarm run`: it only runs pytest on `tests/swarm/test_e2e_real_proxy.py`.
-- Follow-up (review finding F5 of the plan review): a partial run would break the exit-0 assertions at lines 338, 369 and 386 of `tests/swarm/test_e2e_real_proxy.py`. These three tests spend real tokens; they were not run and are not changed. The real end-to-end script was not run either.
-
-## 2. Existing tests changed (rule R4)
-
-Each of these pinned exit 0 for a run that did not succeed, or used a fake dispatch that returned no worker (a run with no successful worker is now `failed`, exit 1). No assertion is weakened except where the table says so.
-
-| File | Test or helper | Change | Reason |
-|---|---|---|---|
-| `tests/swarm/test_commands_run.py` | `test_run_cmd_spec_file_mode_invokes_preflight_and_dispatch`, `test_run_cmd_target_override_propagates_to_preflight` | the fake dispatch returns one successful worker per requested worker (new helper `_successful_workers`) | it returned no worker, which is now a failed run; the exit 0 assertion is kept |
-| `tests/swarm/test_commands_run.py` | `test_refactor_find_partial_handoff` | expected code is 1 for the failed cases and 3 for the partial case | it expected 0 for all three |
-| `tests/swarm/test_commands_run.py` | `test_completion_uses_reduced_status_and_order` | expected code follows the status (0, 3, 1) | it expected 0 for `partial` and `failed` |
-| `tests/swarm/test_swarm_run_inputs.py` | fixture `fake_dispatch`, used by `test_spec_file_mode_dispatches_end_to_end`, `test_stdin_mode_dispatches_end_to_end`, `test_lens_mode_dispatches_end_to_end` and `test_three_modes_resolve_to_equivalent_jobspec` | the fake dispatch returns successful workers | as the first row |
-| `tests/swarm/test_tmux_fallback.py` | `test_run_cmd_inline_default_succeeds_without_tmux` | the fake dispatch returns successful workers | as the first row |
-| `tests/swarm/test_raw_retention.py` | `test_fresh_run_raw_retention_at_contract_emission` | expected code is 1 for the three `parse_error` cases; the guard lets the exit of a finished run through | one worker fails there, so the run is failed |
-| `tests/swarm/test_parse_error_salvage.py` | helper `_run_job_with_one_parse_error`, as used by `test_run_with_salvage_off_keeps_the_parse_error` (`test_run_with_salvage_on_promotes_the_same_worker` uses it too and still expects 0) | expected code is 3 when the salvage is off | one worker keeps its parse error, so the run is partial. Not in the part text's list; the suite showed it. |
-| `tests/swarm/test_parse_error_salvage.py` | `test_resume_with_salvage_off_keeps_the_parse_error` | expected code of the resume is 3 | the resumed result is partial (2 of 3) |
-| `tests/swarm/test_bare_review_parity.py` | helper `_run_cli`, used by `test_cli_bodies_byte_match_frozen_golden`, `test_cli_contract_aggregate_status`, `test_cli_contract_per_slot_status_and_counts`, `test_cli_contract_suspect_and_adversarial_handoff` and `test_cli_contract_output_files_length` | expected code is 3 for the scenario `partial-with-timeout` | that scenario is partial |
-| `tests/swarm/test_resume_crash_recovery.py` | `test_resume_completion_policy_status_and_order` | expected code is 1 for the cases `False-0-*`, 3 for `False-2-*`, 0 for the others | it expected 0 for all |
-| `tests/swarm/test_battle_resume_20261120.py` | `test_two_partial_resumes_truthful_paths`, `test_saved_retention_toggle_between_partial_resumes` (12 cases) | accepted codes are `(0, 1, 3)` | the resumes there are partial; this is the one place where a set of codes is widened, as the part text orders ("accept `(0, 1)`; add 3") |
-| `tests/swarm/test_done_sentinel.py` | `test_failed_transport_build_ends_with_a_failed_result` | one more assertion: the `status=failed` line is the last line of the error output and names an existing file | strengthened, not loosened |
-
-## 3. Left as it is, on purpose
-
-- `swarm status` keeps its own rule (1 for partial and failed).
-- The launching process of a background run (`--detached`) exits 0 for "launched" and records no times; its child runs the command again and records its own.
-- The branch with no result exits 0 and prints nothing. It is not reachable for an accepted run, which always has a result.
-- On resume the three times describe the resumed attempt only; the first attempt's times are not reused.
-- A failed start (the transport cannot be built, or the model list is empty) still exits 1 and now prints the `status=failed` line after its own message. A plain refusal (it wrote no result) prints no `status=` line.
-- `reduce_wave3` is not changed; it already accepted the three time values.
-- The frozen expected output under `fixtures/` is not re-recorded; no comparison in `tests/swarm/test_bare_review_golden_regen.py` reads the three time fields.
-
-## 4. Follow-up list (documents)
-
-### Result of the README check (Task 6)
-
-`docs/swarm/README.md` lines 126 to 137 were read against the new behaviour on 2026-12-26. No sentence there is wrong after the change, so the file is not edited:
-
-- "A marker means completion, not that every worker succeeded." Still true: `done.json` is written for `success`, `partial` and `failed` alike; only the exit code now differs.
-- "A missing proxy env contract fails the run at transport construction with a clear `missing: …` diagnostic and exit `1`; a new run then leaves `manifest.json`, a `return-contract.yaml` with `status: failed`, the final state ... and, unless switched off, `done.json`". Still true: the exit code stays 1. The run now also prints the line `swarm run: status=failed succeeded=0/<N>; see <path>` after its own message; the sentence does not say otherwise.
-- No sentence in the passage states an exit code for a partial run or says that a finished run exits 0.
-
-### Passages outside the listed lines that the change makes wrong or incomplete
-
-Found with `grep -n -i -E 'exit' docs/swarm/*.md` and read one by one on 2026-12-26. They are outside the lines this pull request may correct (rule R6), so they are not edited here.
-
-| Place | Text now | What is wrong |
-|---|---|---|
-| `docs/swarm/operator-runbook.md` line 84 | "**Exit codes:** `0` dispatched · `1` preflight failed ... · `2` usage error" (for `swarm run`) | a dispatched run exits 0 only with status `success`; 3 (partial) and 1 for a failed run are missing |
-| `docs/swarm/operator-runbook.md` lines 230 to 231 | "**Exit codes:** as for `run` — `0` dispatched · `1` preflight/contract failure · `2` usage error." (for `--resume`) | the same |
-| `docs/swarm/README.md` lines 199 to 200 | "Exit codes follow a consistent convention: **0** success, **1** rule/contract failure, **2** usage error." | incomplete: `swarm run` also uses 3 |
-| `docs/swarm/user-guide.md` lines 14 to 15 | "Exit codes: **0** success, **1** rule/contract failure, **2** usage error." | incomplete: `swarm run` also uses 3 |
-
-Read and found still right: `docs/swarm/command-reference.md` lines 24 to 26, 36, 47, 54; `docs/swarm/README.md` lines 134, 149, 168; `docs/swarm/user-guide.md` line 63 (the practice run succeeds, exit 0), 188, 265 to 268, 341, 382, 534 to 540; `docs/swarm/runbook.md` lines 177, 228 to 229 (a run whose workers succeed exits 0); `docs/swarm/monitoring-patterns.md` line 162 (that is `swarm status`). The other hits need no change.
-
-### Other follow-up candidates (not documents under `docs/swarm`)
-
-- `src/superclaude/skills/sc-bare-review/SKILL.md` line 67: the table of failure cases says a partial result lists only successful files, but the result file lists every worker with its status. The line predates this change (Task 5 review, note F1.1).
-- `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md` lines 16 and 24 and `SKILL.md` line 131 of that skill say "exit 0" for the wizard's own practice run. That run uses the stub transport and must succeed, so the text stays right; it is listed only so that nobody extends it to real runs.
-- The plan's evidence command names the replaced package id (ending 031152) as owner. The saved runs are filed under the current package id (ending 042249), which the coordinator accepted on 2026-12-26.
-
-## 5. Evidence files
-
-All under `./artifacts/`; each is the Markdown summary of one captured test run (the raw log is in the ignored folder `.dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/`). Every run had the proxy key variable unset.
-
-| Task | Failing run before the change | Passing run after the change |
-|---|---|---|
-| 1 | `t1-fail.md` (line 189: 14 failed, 68 passed; lines 151 to 153 name the three cases that pass before the change) | `t1-pass.md` (line 8: 256 passed); `t1-refusals.md` (line 8: 92 passed, the two refusal files, unchanged) |
-| 2 | `t2-fail.md` (line 38: 3 failed, 3 passed; lines 32 to 34 name the 3-of-3 case and the two refused-resume cases as passing) | `t2-pass.md` (line 8: 314 passed, 4 skipped) |
-| 3 | `t3-fail.md` (line 51: 3 failed) | `t3-pass.md` (line 8: 186 passed, 2 skipped) |
-| 4 | `t4-fail.md` (line 54: 6 failed) | `t4-pass.md` (line 8: 263 passed, 5 skipped) |
-| 5 | `t5-fail.md` (line 16: 1 failed) | `t5-pass.md` (line 8: 151 passed) |
-| 6 | none (documents only) | `t6-guide.md` (line 8: 39 passed, the test that follows the user guide) |
-
-## 6. Test ids and the two lanes
-
-None of the ten test modules this work changed carries the `imm` or `inv` marker (`grep -n -E 'pytestmark|pytest\.mark\.(imm|inv)'` over `git diff --name-only -- tests/swarm` has no hit), and no new test was added to a marked module (`tests/swarm/test_inv007_empty_pool.py` is unchanged). So no new test id is collected by two lanes, no keep row is added to `tests/ci_support/ledger.yaml`, and the counts in `tests/ci_support/test_selection_check.py` stay 219 keep rows of 242. `make ci-check` ended with "ledger ok: 242 row(s)" and "check plan: ok" on 2026-12-26 (saved run: `./artifacts/t7-ci-check.md`).
diff --git a/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/raw-records.md b/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/raw-records.md
deleted file mode 100644
index 4d97d1cb0..000000000
--- a/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/raw-records.md
+++ /dev/null
@@ -1,12 +0,0 @@
-# Generated records of more than 1000 lines: issue 1765, part 05
-
-Checked on 2026-12-26 over the plan package, the two archived plan packages of this part, the three review folders of this part under `.dev/reflect/` and the captured test logs under `.dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/`.
-
-Two records have more than 1000 lines. Both stay out of the commit (the whole `.dev/reflect/` folder of this part is left untracked and unstaged):
-
-| Path | Lines | sha256 |
-|---|---|---|
-| `.dev/reflect/pre-TASK-WF-issue1765Part05S-20261226032525/reviewer-briefs/reviewer-1.md` | 1766 | `ba1ecf64a158bde28c2f07d8bee6cf146ab60d62aa856d33213d573c98de2404` |
-| `.dev/reflect/pre-TASK-WF-issue1765Part05S-20261226032525/reviewer-briefs/reviewer-2.md` | 1257 | `4f2a4239eac061f330427b939150f6bf568301baedf81cd617f51bd026a2c023` |
-
-No file in the plan package or in the two archived packages has more than 1000 lines. The longest captured test log has 190 lines; the folder `.dev/evidence/` is ignored by git.
diff --git a/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/t7-ci-check.md b/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/t7-ci-check.md
deleted file mode 100644
index 6bc82edfe..000000000
--- a/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/t7-ci-check.md
+++ /dev/null
@@ -1,15 +0,0 @@
-argv: make ci-check
-exit code: 0
-result: pass
-complete: yes
-summary: kind=command kept=8 of=8 truncated=no
-raw: .dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/t7-ci-check-20261226T053318Z-d60b24b2.log sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75 bytes=396 lines=8 redactions=0
-@@ raw 1-8 sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75
-Checking the CI test selection...
-uv run python scripts/ci_selection.py inventory > /dev/null
-warning: exclusion path tests/sprint/test_property_based.py does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
-uv run python scripts/ci_selection.py ledger --validate
-ledger ok: 242 row(s)
-uv run python scripts/ci_selection.py check --phase plan
-check plan: ok
-elapsed: 0.22 s

Earlier blocking findings of this start (empty on the first review): 
(In these lines W is /home/coder/workspaces/worktrees/IronClaude/issue-1765 and P is W/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts, as the earlier reviewers wrote them. F1.1, F1.2 and F1.3 were marked resolved by the review before this one; F2.1 is the one finding the last fix addressed.)
F1.1 sev=blocking trigger=B1 ac=T7.AC1 at=P/pr-notes.md:28 anchor="each changed existing test is named with its reason" ; "Every existing test changed under rule R4, by file and test name, with the reason" chk=y,n,n,y family=unnamed-tests fix=Name the nine tests in the table rows, and say the fixture's 4 users include `test_three_modes_resolve_to_equivalent_jobspec`. covers="by file and test name" first=A1 origin=new: Three table rows give a shared helper or setup function and a count instead of test names (pr-notes.md lines 23, 26, 28).
F1.2 sev=blocking trigger=B2 ac=T7.AC1 at=P/pr-notes.md:64 anchor=W/docs/swarm/user-guide.md:173 chk=n,y,n,n family=false-statement fix=Replace the last sentence with "The other hits need no change." first=A1 origin=new: The notes say "The other hits speak of other commands or of milestone exits." Some unlisted hits are about `swarm run` itself (`W/docs/swarm/user-guide.md:173` and `:414`, `W/docs/swarm/operator-runbook.md:72`). Those three passages are still correct.
F1.3 sev=blocking trigger=B2 ac=scope at=P/raw-records.md:12 anchor=W/.dev/tasks/archive/TASK-WF-issue1765Part05S-20261226-041617/artifacts/prior-findings.md:235 chk=n,y,n,n family=false-number fix=Name that file with 235 lines as the longest, or drop the parenthesis. first=A1 origin=new: The file says the longest file in the current and two archived plan folders is `artifacts/old-plan.md` with 203 lines. `prior-findings.md` has 235 lines and the current plan file has 205.
F2.1 ac=T7.AC1 at=P/pr-notes.md:16 anchor=W/tests/swarm/test_done_sentinel.py:306 chk=n,y,n,n family=false-statement fix=Start the sentence with "Except the last two rows, each of these": The notes say "Each of these pinned exit 0 for a run that did not succeed, or used a fake dispatch that returned no worker". This is false for the last two table rows. The failed-transport test asserted exit 1 (`W/tests/swarm/test_done_sentinel.py:306`). The two battle-resume tests accepted 0 or 1, and their fake dispatch returns a worker (`W/tests/swarm/test_battle_resume_20261120.py:174`). Each row's own reason is correct.
F2.1 sev=blocking trigger=B2 ac=T7.AC1 at=P/pr-notes.md:16 anchor=W/tests/swarm/test_done_sentinel.py:306 chk=n,y,n,n family=false-statement fix=Start the sentence with "Except the last two rows, each of these" first=A1 origin=late: The notes say "Each of these pinned exit 0 for a run that did not succeed, or used a fake dispatch that returned no worker". This is false for the last two table rows. The failed-transport test asserted exit 1 (`W/tests/swarm/test_done_sentinel.py:306`). The two battle-resume tests accepted 0 or 1, and their fake dispatch returns a worker (`W/tests/swarm/test_battle_resume_20261120.py:174`). Each row's own reason is correct.
(New findings of this review are numbered from F2.3.)

Saved-probe re-check hit locations (may be empty): 
Saved-probe hit locations after the fixes (locations to re-check, not evidence that a criterion is met):
family unnamed-tests: artifacts/pr-notes.md lines 23, 26, 28 and 30
family false-statement: artifacts/pr-notes.md lines 16 and 64
family false-number: artifacts/raw-records.md line 12


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.

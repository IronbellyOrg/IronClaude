6f66b5fffddd9f8c0967789758a0ae4fbb979675
Review one task for spec compliance.

Task brief: 
## Task 10: Write the pull request notes and the list of large generated records

Depends on: Task 9

Write `./artifacts/pr-notes.md` with these parts:

- What changed, in plain words.
- The behaviours that now refuse a run that used to start (no folder on any transport; empty recipe; recipe `custom`; a `custom-py` style recipe name, which goes through the ordinary lookup, finding N2; the refused file-name templates; an `output.dir` that names a file), each with its message.
- Every existing test that was changed and why (rule R4), among them the three cases of `test_completion_not_fabricated_without_terminal_reduction`, the two fixtures of `tests/swarm/test_custom_prompt_dir.py`, the constant in `tests/swarm/test_force_relens.py`, `tests/swarm/test_tmux_detached.py` line 808, `tests/swarm/test_e2e_user_guide.py` line 694 (Review 2 finding F3) and the `fresh` mode in `tests/swarm/test_resume_crash_recovery.py`.
- Where this work is narrower than the sub-issue text (finding B4): on resume the recipe is checked only when a worker remains to be sent and the rebuilt recipe is not empty, so that older job records still resume (rule R5) (the same skip happens with `--force-relens` on a `custom` lens, whose live recipe is empty: the workers are called and the formatting step is skipped, as today; Review 2 finding F7); and the empty-model-list ending applies only when that is the only first-check failure (finding M8). The failed ending for missing proxy settings covers only the default variable names: a proxy job that names its own variables and leaves one unset is still refused by the first checks, with no result, state or completion file (Review 2 finding F6).
- The document passages corrected, the listed ones left alone, and, as follow-ups for the coordinator, each unlisted passage the change makes wrong and what is wrong in it (finding B2): `docs/swarm/README.md` lines 132 to 136, `docs/swarm/user-guide.md` lines 350 to 353, `docs/swarm/observability-procedure.md` lines 163 to 182, `docs/swarm/oq-resolutions.md` lines 121 to 123, and any other one found while building.
- The limits of a reused output folder (finding M6), as notes with no behaviour change: a failed start replaces the older job's result file, because the folder claim blocks only simultaneous use and is released at exit (`commands.py` lines 116 to 120); a later resume there can count the older job's worker files as finished when that job used the same lens name and file-name layout (`commands.py` lines 2525 to 2597); a background run returns before its child removes the older `done.json`, so a caller that waits for `done.json` the way `docs/swarm/monitoring-patterns.md` lines 68 to 70 and 80 to 82 describe sees the older file at once. `docs/swarm/README.md` line 129 advises a fresh folder per job. A plain refusal by the first checks for an empty model list together with another failed rule also replaces the older job's result file while the older state file and `done.json` stay, so `swarm status` then shows the older job as failed; this happens today (Review 2 finding F4).
- The limits left on purpose (the `dispatching` state after a crash or Ctrl-C, a refused resume keeps earlier files, no completion file when the result file cannot be written; a template with a digit directly before `{model_slug}` can pass the file-name check although it has a clash, which needs more than 100 workers and is still refused at resume by the ambiguity error; Review 2 finding F8).
- Read, not run (finding N2): an empty `--output` value may arrive as `.` (`commands.py` lines 1548 and 1833). A possible difference between the lens name a first run and a resume use for an older record is a follow-up note only.
- Any other behaviour the sub-issue text does not name, in its own section.

Write `./artifacts/raw-records.md`: one line per file under this package that has more than 1000 lines, with its line count and sha256; such a file is kept out of the commit. When there is none, the file says so and gives the command that was used to count.

Acceptance criteria:
- [T10.AC1] `./artifacts/pr-notes.md` holds every part listed above; each changed test is named with its file, and each follow-up document passage with its file and lines.
- [T10.AC2] `./artifacts/raw-records.md` exists and every file it lists is absent from `git diff --cached --name-only`.
- [T10.AC3] Start state: none, launch path unchanged: src/superclaude/cli/swarm/commands.py:1675

Global constraints: 
## Constraints

- Scope is deliverable D4 of the source only (findings C-0388, C-0462, C-0464). No change for any other deliverable, no new command option, and no change of an exit code other than the ones the source names (exit codes in general belong to deliverable D5).
- This plan replaces a first plan that failed its review. Reference 3 of the source lists that review's findings; each one is built into the task it belongs to and is named there by its id (B1 to B4, M1 to M10, N1, N2).
- Order: deliverables 01, 02 and 03 are merged, so nothing waits. This work may run beside deliverable 06 only.
- Line numbers in this plan were read at commit `34bcf5b39`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only.
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, a patched `dispatch_wave1`, or the real transport builder with the proxy variables unset or set to dummy values and the send step replaced (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the source gives, unless the task says it passes today. A case that passes today is its own test. The failing output and the passing output are saved under `./artifacts/`.
- "Pass" for a test file or a test command means no failure and only the skips the test files themselves declare (`tests/swarm/test_tmux_detached.py` and `tests/swarm/test_resume_crash_recovery.py` skip some cases on every machine).
- Moves first (rule R8): Task 1 and the first half of Task 3 are pure moves. After each, one run of `uv run pytest tests/swarm` is saved before behaviour changes.
- Apart from those runs, only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect` (the transport call path changes) and `make lint` are the executor's gate before the single commit (rule R3).
- Lesson 1 of the last pull request: the code that builds the model pool has a first-run form (`run_cmd`) and a resume form (`_run_resume_branch`). Task 6 tests both with the real builder `_resolve_run_transport_factory`, not only with a replaced one.
- Lesson 2 of the last pull request: a generated record of more than 1000 lines is not committed. Task 10 lists each such file with its sha256 in `./artifacts/raw-records.md` and the list is checked before the commit.
- Old job records (rule R5): this work adds no field to the job record. `contract_version` stays `"1.0"`. Resume never rewrites `manifest.json`. A record written before deliverable 03, whose rebuilt recipe is empty, still resumes (Task 5).
- An existing test that pins the faulty behaviour is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4).
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6), one rule: under `docs/swarm` only the passages the sub-issue lists are corrected, each at its current line number and only when the code change makes it wrong (Task 9). A passage outside that list is never edited, also when the change makes it wrong; Task 10 names each such passage in `./artifacts/pr-notes.md` as a follow-up for the coordinator.
- Left alone on purpose and said so in `./artifacts/pr-notes.md`: after a crash or Ctrl-C the state stays `dispatching` (resume works from it); a resume refused before it starts keeps the earlier files; a failure while writing the result file still produces no completion file.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.

Start sha: 6f66b5fffddd9f8c0967789758a0ae4fbb979675
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md b/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md
deleted file mode 100644
index e1e27768e..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md
+++ /dev/null
@@ -1,72 +0,0 @@
-# Notes for the pull request text: issue 1765, part 04
-
-## Existing tests whose expectation changed
-
-### Task 2: a run with no output folder is refused (exit 2)
-
-- `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[no-output]`: the job file named a folder and only `--output` was left out. The case now also empties `output.dir` and expects exit 2 (it was exit 0); it still expects no `done.json`.
-- No other test ran `swarm run` without any folder and expected a dispatch: after the change the whole `tests/swarm` folder passes with only the case above edited (`./artifacts/t2-swarm.log`, 3448 passed, 23 skipped). No test was deleted.
-- Tests that pass a job file with `output.dir` and no `--output` (for example `tests/swarm/test_swarm_run_inputs.py::test_spec_file_mode_dispatches_end_to_end`) are unchanged; such a run now writes its job record and state into that folder.
-
-### Task 3: the file-name template check
-
-- `tests/swarm/test_preflight.py::test_public_surface`: the expected set of public names grows by `RULE_FILENAME_TEMPLATE` (the new rule name). Nothing was taken out of the set and no other existing test was edited for this task.
-
-### Task 4: the recipe and the next-command template are checked before any model call
-
-- `tests/swarm/test_custom_prompt_dir.py`, the lens fixture (line 76) and the job fixture (line 371): both sent the unregistered recipe name `custom-v1` through `run_preflight`. They now use the registered name `passthrough`. The four tests of that file that failed with the new recipe rule pass again; none of them is about the recipe.
-- `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[no-recipe]`: an empty recipe expected exit 0. It now expects exit 1 and the rule name `normalization.recipe` in the output; it still expects no `done.json`. The expression for the expected exit code was shortened, because no case of this test expects exit 0 any more.
-- `tests/swarm/test_preflight.py::test_public_surface`: the expected set grows by `RULE_RECIPE` and `RULE_NEXT_COMMAND_TEMPLATE`.
-- No other existing test started a job with an empty or unregistered recipe: the first run of the whole `tests/swarm` folder after the change (`./artifacts/t4-swarm-first.log`) failed in exactly the five tests named above (four in `test_custom_prompt_dir.py`, one in `test_commands_run.py`).
-
-### Task 5: the same two checks on resume, before the earlier `done.json` is removed
-
-- `tests/swarm/test_force_relens.py` line 88: the constant `MUTATED_RECIPE` was `verdict-only-v1`, a name that is not registered (the registered name is `verdict_only_v1`). `test_cli_resume_force_relens_uses_live_lens` sends every worker again with that recipe and expects exit 0, so the resume would now be refused. The constant is now `verdict_only_v1`; this is the only edit in that file, and the test's own assertions compare with the constant and are unchanged.
-- No other existing test was edited for this task: the whole `tests/swarm` folder passes (`./artifacts/t5-swarm.log`, 3485 passed, 23 skipped).
-
-### Task 6: a new run whose transport cannot be built ends with a failed result
-
-- `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[transport]`: it expected no `done.json`. It now expects a `done.json` that says `failed` and points to a result file that exists. The exit code (1) is unchanged. The other three cases still expect no `done.json`.
-- `tests/swarm/test_tmux_detached.py::test_detached_missing_server_settings_are_seen_only_by_the_child`: the last assertion expected no `done.json` after the background child stopped. It now expects a `done.json` that says `failed` and points to a result file that exists.
-- `tests/swarm/test_e2e_user_guide.py::test_openai_compat_missing_env_fails_at_transport_construction`: the last assertion expected no result file. It now expects the result file with `status: failed`. Its docstring was corrected to match.
-- No other existing test was edited: the whole `tests/swarm` folder passes (`./artifacts/t6-swarm.log`, 3491 passed, 23 skipped) and `tests/cli/reflect` passes (`./artifacts/t6-reflect.log`, 440 passed).
-- The refusal for too few models (`ModelPoolTooSmallError`) is reached with the real builder in `tests/swarm/test_done_sentinel.py::test_failed_start_for_too_few_models_writes_no_key_and_no_address`: the job names no real model and the environment offers one model for several workers. A marker key and a marker address are in the environment during that test and appear in none of the three files.
-
-### Task 7: an empty model list alone ends the run with a failed result
-
-- No existing assertion was edited for this task. The seven test files that read the result file of an empty model list pass unchanged (`./artifacts/t7-pass.log`, 217 passed), and the whole `tests/swarm` folder passes (`./artifacts/t7-swarm.log`, 3497 passed, 23 skipped). No existing test ran `swarm run` with an empty model list and read the file it wrote.
-- `tests/swarm/test_inv007_empty_pool.py` line 244 (`workers_failed == 0`) tests the unchanged function `emit_env_missing_contract` called directly and stays as it is. In `swarm run` the same file now counts one failed worker per requested worker when the empty model list is the only failed rule.
-- The `preflight` case of `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction` passes unchanged (`./artifacts/t7-pass.log`).
-- A direct call of `run_preflight` (and the background parent's check, which runs with an empty folder name) still writes the hand-written file or nothing, as before.
-
-### Task 8: an accepted new run removes an older `done.json`
-
-- `tests/swarm/test_resume_crash_recovery.py::test_resume_overlap_preservation_at_each_boundary`, last assertion on the completion file: for the mode `fresh` it required that the older `done.json` is still there while the workers are called (`observed == [mode == "fresh"]`). It now requires for every mode that no older `done.json` is there (`observed == [False]`). The two `fresh` cases failed before the change and pass after it; the four resume cases pass before and after (`./artifacts/t8-fail.log`, `./artifacts/t8-pass.log`).
-- No other existing test was edited: the whole `tests/swarm` folder passes (`./artifacts/t8-swarm.log`, 3500 passed, 23 skipped).
-- When the older `done.json` is removed, the new job record (`manifest.json`) is already written, because the first checks write it. If the removal fails for a reason other than a missing file, the run stops with exit 1 before any state file is written, and the new job record stays in the folder beside the older `done.json`.
-- A run refused by the first checks leaves an older `done.json` unchanged (`tests/swarm/test_done_sentinel.py::test_refused_run_keeps_an_older_completion_file`). The refusals by the folder check and by the claim of a folder in use happen earlier in the same function and are not tested again here.
-
-## Document passages (Task 9)
-
-Line numbers are those before this change (commit `34bcf5b39`).
-
-Corrected:
-
-- `docs/swarm/command-reference.md` lines 22 to 26 (the sentence "When `--output` is set and the spec names a normalization recipe"): now says the folder comes from `--output` or the job's `output.dir`, a run with neither is refused with exit 2, and a job without a registered recipe is refused with exit 1.
-- `docs/swarm/command-reference.md` line 45 (the `--output` row): no longer says a run without it writes nothing; says the job's `output.dir` is used and a run with neither is refused with exit 2.
-- `docs/swarm/command-reference.md` line 68 (the exit code 1 row): names the three new refusals (recipe, file-name template, next-command template) and the two failed starts that exit 1 with a failed result file, the final state and `done.json`.
-- `docs/swarm/command-reference.md` lines 274 to 276, inside the listed passage 272 to 277 (when no completion file is produced): "Early errors" became "A refused run"; added the two failed starts that do produce one, and that an accepted new run removes an older `done.json`.
-- `docs/swarm/user-guide.md` lines 186 to 188: no longer says to always pass `--output` or that a run without it writes nothing.
-- `docs/swarm/user-guide.md` row 537 (it began "`run` exits 0 but no files on disk"): that situation no longer exists; the row now shows the refusal message and exit 2.
-- `docs/swarm/README.md` lines 147 and 148.
-- `docs/swarm/operator-runbook.md` lines 71 and 72.
-
-Left alone:
-
-- `docs/swarm/user-guide.md` row 540 (it begins "No `done.json` after a run"): its three causes (completion file switched off, no durable output, a failure before the result and final state were written) are still causes of a missing `done.json`, so the row is not false. It does not mention the two failed starts that now do write one; that is an omission, not a wrong sentence.
-
-Not listed, so not changed here, and wrong or incomplete after this change (follow-ups for the coordinator, with the ones the plan names for the last section of these notes):
-
-- `docs/swarm/command-reference.md` line 69 (the exit code 2 row): its list of usage errors does not name the new refusal of a run without an output folder.
-- `docs/swarm/command-reference.md` lines 278 to 280 ("Preflight also writes `return-contract.yaml` ... a failure contract alone is not a completion marker"): still true when the empty model list comes with another failed rule; when it is the only failed rule the run now also gets the final state and `done.json`.
-- `docs/swarm/user-guide.md` row 538 (it begins "`cannot construct 'openai_compat' transport`"): the row does not say the run now leaves a failed result file and `done.json`.

New file .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/raw-records.md (19 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/raw-records.md):
# Large generated records of this package

No file under this package has more than 1000 lines, so nothing is kept out of the commit for its size.

Command used to count (run in the repository root):

    find .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119 -type f -exec wc -l {} + | awk '$1>1000 && $2!="total"'

The five longest files when this list was written:

- .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/retries/T3/prompt-2-2.md: 844 lines
- .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/retries/T3/prompt-2-1.md: 790 lines
- .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/retries/T2/prompt-2-1.md: 693 lines
- .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/retries/T3/prompt-3-1.md: 664 lines
- .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/retries/T3/prompt-1-1.md: 620 lines

The three archived plan folders of this part under .dev/tasks/archive/ were counted the same way:

none of their files has more than 1000 lines.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T21:20:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md b/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md
deleted file mode 100644
index d3f69ae7e..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md
+++ /dev/null
@@ -1,163 +0,0 @@
-# Notes for the pull request text: issue 1765, part 04
-
-## What changed, in plain words
-
-`swarm run` (the command that sends one review job to several models) no longer calls any model when the results could not be kept, and every accepted run that runs to its end now leaves a final state (after a crash or Ctrl-C the state can still stay at `dispatching`).
-
-- A run needs an output folder before anything else. The folder comes from `--output` or from `output.dir` in the job file. A run with neither is refused.
-- Three things are checked by the first checks (the checks that run before any model is called), where they used to fail only after the models had answered: the recipe (the rule that formats the answers), the file-name template for the worker files, and the template for the recommended next command. A resume makes the recipe and next-command checks again, before it removes the earlier completion file.
-- A new run that was accepted but cannot build its transport (the part that talks to the model server), and a new run whose only failed first check is an empty model list, now end like every other run: a result file that says `failed` and counts every requested worker as failed, the state `terminal`, and the completion file `done.json` when the job allows it. The exit code stays 1.
-- An accepted new run removes an older `done.json` in its folder before it writes any state, as resume already did. A refused run leaves it.
-
-## Runs that are now refused and used to start
-
-| What the job has | Exit | Message |
-|---|---|---|
-| No output folder: no `--output` and no `output.dir` (any transport, any input mode) | 2 | `swarm run: no output folder; pass --output <dir> or set output.dir in the job file` |
-| An `output.dir` that names an existing file | 1 | `swarm run: cannot use output folder <dir>: <the system's error>` |
-| An empty recipe name | 1 | rule `normalization.recipe`: `normalization.recipe is empty. Registered recipe names: <list>.` |
-| The recipe name `custom` | 1 | rule `normalization.recipe`: `normalization.recipe is 'custom', which is registered but cannot be used as a recipe. Registered recipe names: <list>.` |
-| A recipe name that is not registered, a `custom-py:` style name included (it goes through the ordinary lookup) | 1 | rule `normalization.recipe`: `normalization.recipe '<name>' is not a registered recipe that can be used. Registered recipe names: <list>.` |
-| A file-name template that cannot name the worker files (for example an unknown placeholder or a name outside the folder) | 1 | rule `output.filename_template`: `output.filename_template '<template>' cannot name the worker files (<error>). The standard template is '<standard>'.` |
-| A file-name template that gives two workers the same file name | 1 | rule `output.filename_template`: `output.filename_template '<template>' gives two workers the same file name. The standard template is '<standard>'.` |
-| A file-name template with which a file of one worker fits the pattern of another | 1 | rule `output.filename_template`: `output.filename_template '<template>' lets a file of worker <i> fit the file-name pattern of worker <j>. The standard template is '<standard>'.` |
-| A next-command template that cannot be rendered | 1 | rule `recommended_next_command_template`: `recommended_next_command_template cannot be rendered (<error>). Write placeholders as {name} and a literal brace as {{ or }}.` |
-
-On resume the recipe and next-command refusals use the same messages and exit 1; the earlier files stay as they were.
-
-## Existing tests whose expectation changed
-
-### Task 2: a run with no output folder is refused (exit 2)
-
-- `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[no-output]`: the job file named a folder and only `--output` was left out. The case now also empties `output.dir` and expects exit 2 (it was exit 0); it still expects no `done.json`.
-- No other test ran `swarm run` without any folder and expected a dispatch: after the change the whole `tests/swarm` folder passes with only the case above edited (`./artifacts/t2-swarm.log`, 3448 passed, 23 skipped). No test was deleted.
-- Tests that pass a job file with `output.dir` and no `--output` (for example `tests/swarm/test_swarm_run_inputs.py::test_spec_file_mode_dispatches_end_to_end`) are unchanged; such a run now writes its job record and state into that folder.
-
-### Task 3: the file-name template check
-
-- `tests/swarm/test_preflight.py::test_public_surface`: the expected set of public names grows by `RULE_FILENAME_TEMPLATE` (the new rule name). Nothing was taken out of the set and no other existing test was edited for this task.
-
-### Task 4: the recipe and the next-command template are checked before any model call
-
-- `tests/swarm/test_custom_prompt_dir.py`, the lens fixture (line 76) and the job fixture (line 371): both sent the unregistered recipe name `custom-v1` through `run_preflight`. They now use the registered name `passthrough`. The four tests of that file that failed with the new recipe rule pass again; none of them is about the recipe.
-- `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[no-recipe]`: an empty recipe expected exit 0. It now expects exit 1 and the rule name `normalization.recipe` in the output; it still expects no `done.json`. The expression for the expected exit code was shortened, because no case of this test expects exit 0 any more.
-- `tests/swarm/test_preflight.py::test_public_surface`: the expected set grows by `RULE_RECIPE` and `RULE_NEXT_COMMAND_TEMPLATE`.
-- No other existing test started a job with an empty or unregistered recipe: the first run of the whole `tests/swarm` folder after the change (`./artifacts/t4-swarm-first.log`) failed in exactly the five tests named above (four in `test_custom_prompt_dir.py`, one in `test_commands_run.py`).
-
-### Task 5: the same two checks on resume, before the earlier `done.json` is removed
-
-- `tests/swarm/test_force_relens.py` line 88: the constant `MUTATED_RECIPE` was `verdict-only-v1`, a name that is not registered (the registered name is `verdict_only_v1`). `test_cli_resume_force_relens_uses_live_lens` sends every worker again with that recipe and expects exit 0, so the resume would now be refused. The constant is now `verdict_only_v1`; this is the only edit in that file, and the test's own assertions compare with the constant and are unchanged.
-- No other existing test was edited for this task: the whole `tests/swarm` folder passes (`./artifacts/t5-swarm.log`, 3485 passed, 23 skipped).
-
-### Task 6: a new run whose transport cannot be built ends with a failed result
-
-- `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[transport]`: it expected no `done.json`. It now expects a `done.json` that says `failed` and points to a result file that exists. The exit code (1) is unchanged. The other three cases still expect no `done.json`.
-- `tests/swarm/test_tmux_detached.py::test_detached_missing_server_settings_are_seen_only_by_the_child`: the last assertion expected no `done.json` after the background child stopped. It now expects a `done.json` that says `failed` and points to a result file that exists.
-- `tests/swarm/test_e2e_user_guide.py::test_openai_compat_missing_env_fails_at_transport_construction`: the last assertion expected no result file. It now expects the result file with `status: failed`. Its docstring was corrected to match.
-- No other existing test was edited: the whole `tests/swarm` folder passes (`./artifacts/t6-swarm.log`, 3491 passed, 23 skipped) and `tests/cli/reflect` passes (`./artifacts/t6-reflect.log`, 440 passed).
-- The refusal for too few models (`ModelPoolTooSmallError`) is reached with the real builder in `tests/swarm/test_done_sentinel.py::test_failed_start_for_too_few_models_writes_no_key_and_no_address`: the job names no real model and the environment offers one model for several workers. A marker key and a marker address are in the environment during that test and appear in none of the three files.
-
-### Task 7: an empty model list alone ends the run with a failed result
-
-- No existing assertion was edited for this task. The seven test files that read the result file of an empty model list pass unchanged (`./artifacts/t7-pass.log`, 217 passed), and the whole `tests/swarm` folder passes (`./artifacts/t7-swarm.log`, 3497 passed, 23 skipped). No existing test ran `swarm run` with an empty model list and read the file it wrote.
-- `tests/swarm/test_inv007_empty_pool.py` line 244 (`workers_failed == 0`) tests the unchanged function `emit_env_missing_contract` called directly and stays as it is. In `swarm run` the same file now counts one failed worker per requested worker when the empty model list is the only failed rule.
-- The `preflight` case of `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction` passes unchanged (`./artifacts/t7-pass.log`).
-- A direct call of `run_preflight` (and the background parent's check, which runs with an empty folder name) still writes the hand-written file or nothing, as before.
-
-### Task 8: an accepted new run removes an older `done.json`
-
-- `tests/swarm/test_resume_crash_recovery.py::test_resume_overlap_preservation_at_each_boundary`, last assertion on the completion file: for the mode `fresh` it required that the older `done.json` is still there while the workers are called (`observed == [mode == "fresh"]`). It now requires for every mode that no older `done.json` is there (`observed == [False]`). The two `fresh` cases failed before the change and pass after it; the four resume cases pass before and after (`./artifacts/t8-fail.log`, `./artifacts/t8-pass.log`).
-- No other existing test was edited: the whole `tests/swarm` folder passes (`./artifacts/t8-swarm.log`, 3500 passed, 23 skipped).
-- When the older `done.json` is removed, the new job record (`manifest.json`) is already written, because the first checks write it. If the removal fails for a reason other than a missing file, the run stops with exit 1 before any state file is written, and the new job record stays in the folder beside the older `done.json`.
-- A run refused by the first checks leaves an older `done.json` unchanged (`tests/swarm/test_done_sentinel.py::test_refused_run_keeps_an_older_completion_file`). The refusals by the folder check and by the claim of a folder in use happen earlier in the same function and are not tested again here.
-
-## Document passages (Task 9)
-
-Line numbers are those before this change (commit `34bcf5b39`).
-
-Corrected:
-
-- `docs/swarm/command-reference.md` lines 22 to 26 (the sentence "When `--output` is set and the spec names a normalization recipe"): now says the folder comes from `--output` or the job's `output.dir`, a run with neither is refused with exit 2, and a job without a registered recipe is refused with exit 1.
-- `docs/swarm/command-reference.md` line 45 (the `--output` row): no longer says a run without it writes nothing; says the job's `output.dir` is used and a run with neither is refused with exit 2.
-- `docs/swarm/command-reference.md` line 68 (the exit code 1 row): names the three new refusals (recipe, file-name template, next-command template) and the two failed starts that exit 1 with a failed result file, the final state and `done.json`.
-- `docs/swarm/command-reference.md` lines 274 to 276, inside the listed passage 272 to 277 (when no completion file is produced): "Early errors" became "A refused run"; added the two failed starts that do produce one, and that an accepted new run removes an older `done.json`.
-- `docs/swarm/user-guide.md` lines 186 to 188: no longer says to always pass `--output` or that a run without it writes nothing.
-- `docs/swarm/user-guide.md` row 537 (it began "`run` exits 0 but no files on disk"): that situation no longer exists; the row now shows the refusal message and exit 2.
-- `docs/swarm/README.md` lines 147 and 148.
-- `docs/swarm/operator-runbook.md` lines 71 and 72.
-
-Left alone:
-
-- `docs/swarm/user-guide.md` row 540 (it begins "No `done.json` after a run"): its three causes (completion file switched off, no durable output, a failure before the result and final state were written) are still causes of a missing `done.json`, so the row is not false. It does not mention the two failed starts that now do write one; that is an omission, not a wrong sentence.
-
-Not listed, so not changed here, and wrong or incomplete after this change (follow-ups for the coordinator, with the ones the plan names for the last section of these notes):
-
-- `docs/swarm/command-reference.md` line 69 (the exit code 2 row): its list of usage errors does not name the new refusal of a run without an output folder.
-- `docs/swarm/command-reference.md` lines 278 to 280 ("Preflight also writes `return-contract.yaml` ... a failure contract alone is not a completion marker"): still true when the empty model list comes with another failed rule; when it is the only failed rule the run now also gets the final state and `done.json`.
-- `docs/swarm/user-guide.md` row 538 (it begins "`cannot construct 'openai_compat' transport`"): the row does not say the run now leaves a failed result file and `done.json`.
-
-## Not covered: where this work is narrower than the part text
-
-The coordinator accepted these four as the plan words them (plan approval message `msg_7f67e22573f0` of 2026-12-25, received through the worker inbox; it is not stored in a file of this repository): "accepted as the plan words them, because each keeps older job records working or stays inside the part's file list."
-
-1. On resume the recipe is checked only when a worker remains to be sent and the rebuilt recipe is not empty, so that older job records still resume. The same skip happens with `--force-relens` on a `custom` lens, whose live recipe is empty: the workers are called and the formatting step is skipped, as before.
-2. The failed ending for an empty model list applies only when that is the only failed first check. Together with any other failed check the run stays a plain refusal: the hand-written result file, no state file, no `done.json`.
-3. The failed ending for missing proxy settings covers the default variable names only. A proxy job that names its own variables and leaves one unset is still refused by the first checks, with no result, state or completion file.
-4. Document passages outside the part's list stay unedited and are named below as follow-ups.
-
-The corrected limit of the file-name check (the plan's wording "needs more than 100 workers" was too strong): for each pair of workers the check tries only two sample model names, `slot` and the other worker's two-digit number followed by `-x`. A clash that needs another model name is not found. Such a clash can happen with two workers when a model name starts with a single digit and a hyphen and the template puts a digit directly before `{model_slug}`, and it can happen with more than 100 workers. Resume still refuses such a clash with its ambiguity error. Passing the check does not prove that resume can read every file back.
-
-## Document passages not in the list that this change makes wrong (follow-ups for the coordinator)
-
-Line numbers are those at commit `34bcf5b39`.
-
-- `docs/swarm/README.md` lines 132 to 136: says a missing proxy setting ends the run "writing only `manifest.json` + `.swarm-state.json`". A new run now also writes a failed result file and, when the job allows it, `done.json`, and the state is `terminal`.
-- `docs/swarm/user-guide.md` lines 350 to 353: says "the execution log and a return contract are **not**" written in that case. The result file is now written.
-- `docs/swarm/observability-procedure.md` lines 163 to 182 (Recipe 1, env-missing): the symptom "no `return-contract.yaml`" and the sentence that the state file will not reach `preflight_ok` no longer describe a run that cannot build its transport (it has a result file and the state `terminal`) or a run whose only failed check is an empty model list.
-- `docs/swarm/oq-resolutions.md` lines 121 to 123: lists `workers_failed=0` for the empty-model-list result. In `swarm run` the file now counts every requested worker as failed when the empty list is the only failed check; a direct call of the first checks still writes 0.
-- `docs/swarm/command-reference.md` line 69, lines 278 to 280, and `docs/swarm/user-guide.md` row 538: see the section "Document passages (Task 9)" above.
-- Four passages say that early errors leave no new completion file: `docs/swarm/README.md` lines 128 to 129, `docs/swarm/monitoring-patterns.md` lines 9 to 10, `docs/swarm/observability-procedure.md` lines 109 to 110 and `docs/swarm/user-guide.md` lines 425 to 426. That is now wrong for two early failures: a new run that cannot build its transport, and a new run whose only failed first check is an empty model list, do write `done.json` (with the status `failed`) when the job allows it. A program that waits for the file will see it in those two cases. The same wording in `docs/swarm/command-reference.md` was in the part's list and is corrected.
-- The passages that tell the reader to use a `custom-py:` recipe name: `docs/swarm/lens-catalog.md` lines 129 and 135 to 153, and `docs/swarm/user-guide.md` lines 505 to 525 (the example is at line 514). Such a name goes through the ordinary lookup and is now refused by the first checks when the lookup does not find it. From reading the lookup (not run), such a name already failed before this change, but only after the models had answered.
-- `docs/swarm/command-reference.md` line 26 and `docs/swarm/README.md` line 10 say a run writes `merged.md`; that does not hold when fewer workers succeed than the status floor or in the `raw` and `normalize` modes. This was already so before this change.
-
-## Limits of a reused output folder (notes, no behaviour change)
-
-- A failed start replaces the older job's result file, because the claim on a folder blocks only simultaneous use and is released at exit.
-- A later resume in that folder can count the older job's worker files as finished when that job used the same lens name and file-name layout.
-- A background run returns before its child removes the older `done.json`, so a caller that waits for `done.json` the way `docs/swarm/monitoring-patterns.md` lines 68 to 70 and 80 to 82 describe sees the older file at once. `docs/swarm/README.md` line 129 advises a fresh folder per job.
-- A plain refusal by the first checks for an empty model list together with another failed rule also replaces the older job's result file while the older state file and `done.json` stay, so `swarm status` then shows the older job as failed. This already happened before this change.
-- A failed start names only this run's own files in its result (`artifacts`), never an older job's log or job record.
-
-## Limits left on purpose
-
-- After a crash or Ctrl-C the state file can stay at `dispatching`.
-- A refused resume keeps the earlier files.
-- No completion file is written when the result file cannot be written.
-- The file-name check has the sampling limit described under "Not covered".
-- With `--detached`, the launching process refuses an empty model list itself (its check runs with an empty folder name) and writes nothing.
-- A resume that cannot build its transport is refused with exit 1 and keeps every earlier file; it does not get the failed ending.
-- A first run whose job names real models has its worker count lowered to the usable names by the first checks, so the too-few-models refusal of the transport builder is reached on a first run only when the job names no real model and the environment offers fewer models than workers.
-
-## Read, not run
-
-- An empty `--output` value may arrive as `.` (read in `src/superclaude/cli/swarm/commands.py`: the option definition and the place where the value is copied into the job); no test runs it.
-- A possible difference between the lens name a first run and a resume use for an older record is a follow-up note only.
-- The two refusals for an older `done.json` that cannot be removed (in the empty-model-list ending and at the start of an accepted run) match the plan on reading; no test makes `done.json` unremovable.
-
-## Other behaviour the part text does not name
-
-- The resume code and the new file-name check share one function for the worker-file patterns (`preflight.worker_file_patterns`); resume behaves as before.
-- The error raised by the first checks (`PreflightError`) has one new optional attribute, `env_missing_job`, set only when the hand-written result file for an empty model list was written.
-- In `swarm run`, the result file of the empty-model-list ending is built by the same code as every other result file, with the two keys `reason: env-missing` and `preflight_failures` added. Its other fields follow the ordinary format (for example `artifacts.state_path` is filled and `output_files` holds one failed record per worker).
-- The result file of a failed start has an empty `recommended_next_command`.
-- A folder name of spaces only counts as no folder; a valid name keeps its spaces.
-
-## Follow-ups from the task reviews (none blocks this change)
-
-- The description of the function that builds a job for `--lens` in `src/superclaude/cli/swarm/commands.py` still says the first checks report a missing `output.dir`; that was already untrue before this change.
-- No background test covers a job whose `output.dir` key is absent (one covers an empty value).
-- A template with a leading `./` and a subfolder (for example `./runs/{lens}-{index:02d}-{model_slug}.md`) is accepted, but resume finds none of its worker files and would send every worker again; the moved resume code already behaved this way.
-- The new public name `RULE_FILENAME_TEMPLATE` sits out of alphabetical order in the export list of `preflight.py`.
-- When the check runs without an output folder (the launching process of a background run), a template that leaves the folder is refused with a text that names the placeholder folder `/swarm-output`.
-- The file-name check compares every pair of workers (about 0.5 s at 100 workers, 4.6 s at 300, measured by a reviewer).
-- One test each for an older `done.json` that cannot be removed (a folder in its place): the empty-model-list ending and the start of an accepted run.
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/raw-records.md b/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/raw-records.md
deleted file mode 100644
index b26d2e6d0..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/raw-records.md
+++ /dev/null
@@ -1,19 +0,0 @@
-# Large generated records of this package
-
-No file under this package has more than 1000 lines, so nothing is kept out of the commit for its size.
-
-Command used to count (run in the repository root):
-
-    find .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119 -type f -exec wc -l {} + | awk '$1>1000 && $2!="total"'
-
-The five longest files when this list was written:
-
-- .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/retries/T3/prompt-2-2.md: 844 lines
-- .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/retries/T3/prompt-2-1.md: 790 lines
-- .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/retries/T2/prompt-2-1.md: 693 lines
-- .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/retries/T3/prompt-3-1.md: 664 lines
-- .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/retries/T3/prompt-1-1.md: 620 lines
-
-The three archived plan folders of this part under .dev/tasks/archive/ were counted the same way:
-
-none of their files has more than 1000 lines.

Earlier blocking findings of this start (empty on the first review): 
F2.1 sev=blocking trigger=B2 ac=T10.AC1 at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md:8 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/commands.py:2451 chk=n,y,n,n family=overclaim-before-behaviour fix=Say that some of these faults showed only after the models had answered or only on resume, and that others did not fail at all first=A2 origin=late: an empty recipe and some file-name templates completed a run before this change: Line 8 says the recipe and the file-name template "used to fail only after the models had answered". An empty recipe did not fail. The result step is skipped when the recipe is empty (commands.py:2451) and the run exited 0, as line 43 of the same notes says. A template with no worker number, such as `{lens}-{model_slug}.md`, also renders without error on a first run (commands.py:1238). A reader of the pull request text would conclude that no run that used to work is now refused.

Saved-probe re-check hit locations (may be empty): 
Saved-probe hit locations after the repair (locations to re-check, not evidence that a criterion is met):
family overclaim-before-behaviour: pr-notes.md line 8 now says that some faults showed only after the models had answered or only on resume and that others did not fail at all (an empty recipe, a file-name template without a worker number); the heading "Runs that are now refused and used to start" is unchanged
family followup-passages (targeted by the earlier fix pass): the section "Document passages not in the list that this change makes wrong"
family overclaim-final-state (targeted by the earlier fix pass): pr-notes.md line 5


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

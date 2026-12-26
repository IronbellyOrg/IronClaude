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
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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

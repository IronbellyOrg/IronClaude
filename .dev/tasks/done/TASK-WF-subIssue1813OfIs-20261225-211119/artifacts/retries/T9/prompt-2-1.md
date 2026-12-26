79f678aa39ed4965ad5ce6349b6da43a04c92860
Review one task for spec compliance.

Task brief: 
## Task 9: Correct the listed document passages this change makes wrong

Depends on: Task 8

Each passage is read before it is edited, and only a sentence the code change makes wrong is changed (rule R6 and the document rule under Constraints). The sub-issue's list, with where each passage is at commit `34bcf5b39` (finding B2):

- `docs/swarm/command-reference.md`: the passage "When `--output` is set and the spec names a normalization recipe" (listed 23 to 26, the sentence starts at line 22), line 45 (the `--output` row: "without it, a spec-file run dispatches but writes nothing"), line 68 (the exit code 1 row) and the passage on when no completion file is produced (listed 273 to 276, today lines 272 to 277).
- `docs/swarm/user-guide.md`: the sentence "A spec-file run without `--output` dispatches but writes nothing to disk" (listed 188, today lines 186 to 188). The listed 532 is today's table row 537, the row that begins "`run` exits 0 but no files on disk": it is found by that text and corrected. The listed 535 is today's row 540, the row that begins "No `done.json` after a run": it is found by that text, compared with the new behaviour and edited only if it is then false. Today's rows 532 to 536 are not the listed ones and are not touched.
- `docs/swarm/README.md` lines 147 and 148 ("The `--output` flag is what wires these artifacts").
- `docs/swarm/operator-runbook.md` lines 71 and 72 ("without it, a spec-file run dispatches but writes nothing").

The corrected sentences say: the folder comes from `--output` or from `output.dir`; a run with neither is refused with exit 2; a bad recipe, file-name template or next-command template is refused by the first checks with exit 1; a run that cannot build its transport, or whose only first-check failure is an empty model list, ends with a failed result file, the final state and the completion file. A listed passage the change does not make wrong is left alone and named in `./artifacts/pr-notes.md`.

No other passage under `docs/swarm` is edited. The ones known to become wrong are named for Task 10, not changed here: `docs/swarm/README.md` lines 132 to 136, `docs/swarm/user-guide.md` lines 350 to 353, `docs/swarm/observability-procedure.md` lines 163 to 182 and `docs/swarm/oq-resolutions.md` lines 121 to 123.

Acceptance criteria:
- [T9.AC1] `git diff --stat -- docs/swarm` shows no file other than the four above, and every changed line belongs to a passage of the list above; there is no other change under `docs/swarm`.
- [T9.AC2] `./artifacts/pr-notes.md` says for each listed passage whether it was corrected or left alone, with the reason for each one left alone.
- [T9.AC3] The tests that read these documents (`tests/swarm/test_e2e_user_guide.py` and any test under `tests/` that greps `docs/swarm`) pass.
- [T9.AC4] Start state: none, launch path unchanged: src/superclaude/cli/swarm/commands.py:1675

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

Start sha: 79f678aa39ed4965ad5ce6349b6da43a04c92860
Diff against the start snapshot: 
diff --git a/docs/swarm/README.md b/docs/swarm/README.md
index ba1d73ec5..4c6b3a5fd 100644
--- a/docs/swarm/README.md
+++ b/docs/swarm/README.md
@@ -144,8 +144,8 @@ transport construction with a clear `missing: …` diagnostic and exit `1`, writ
 > [User Guide §8](user-guide.md#8-resuming-a-partial-job) and
 > [Command Ref → run artifacts](command-reference.md#run-artifacts).
 
-The `--output` **flag** is what wires these artifacts. A spec-file run *without*
-`--output` dispatches but writes nothing to disk.
+These artifacts go to the folder named by `--output` or, when the flag is left out, by
+the job's `output.dir`. A run with neither is refused with exit 2.
 
 ---
 
diff --git a/docs/swarm/command-reference.md b/docs/swarm/command-reference.md
index 81dcd2313..c4c030634 100644
--- a/docs/swarm/command-reference.md
+++ b/docs/swarm/command-reference.md
@@ -20,8 +20,10 @@ superclaude swarm run [OPTIONS] [SPEC_PATH]
 ```
 
 Run a swarm job: **Wave 0 preflight → Wave 1 dispatch → Wave 2 normalize → Wave 3
-reduce**. When `--output` is set and the spec names a normalization recipe (every bundled
-lens does), the run writes the per-worker outputs, `merged.md` and
+reduce**. The output folder comes from `--output` or, when the flag is left out, from the
+job's `output.dir`; a run with neither is refused with exit 2. A job must name a registered
+normalization recipe (every bundled lens does); a job that does not is refused by preflight
+with exit 1. A run that reaches its workers writes the per-worker outputs, `merged.md` and
 `return-contract.yaml` before it marks the job `terminal` — see
 [README](README.md#what-a-run-emits) and [Run artifacts](#run-artifacts).
 
@@ -42,7 +44,7 @@ lens does), the run writes the per-worker outputs, `merged.md` and
 | `--lens` | TEXT | Shortcut: dispatch with the named lens, expanding its defaults (system/user prompts, recipe, worker count, line cap, next-command template). Requires `--target` + `--output`. |
 | `--resume` | TEXT | Resume a prior job from its manifest (requires `--output` pointing at the original job dir). Skips workers whose `*.meta.json` reports `status=success`. Mutually exclusive with `SPEC_PATH` / `--stdin` / `--lens`. |
 | `--target` | PATH | Override `target.path` on the resolved spec. Required with `--lens`. |
-| `--output` | DIR | Output directory. **Wires all observability artifacts** — without it, a spec-file run dispatches but writes nothing. Required with `--lens` / `--resume`. |
+| `--output` | DIR | Output directory for all run files. Without it, a spec-file or `--stdin` run uses the job's `output.dir`; a run with neither is refused with exit 2. Required with `--lens` / `--resume`. |
 | `--transport` | `stub`\|`openai_compat` | Override `transport.kind`. `stub` (default for `--lens`) = in-process, no network. `openai_compat` = real T2 proxy. Spec-file and `--stdin` runs use the spec's `transport.kind`; when the spec omits it the default is `openai_compat` (a scaffolded spec sets `stub`). |
 | `--reviewers` | INT | B-1 override of the bare-review reviewer (worker) count. Integer in the inclusive range `[2, 4]` (legacy `t2_preflight.sh` AC-1.4 invariant). Omitted → lens default (3 for bare-review) preserved; `workers.models` is resized to match so the INV-005 model-pool guard admits the requested count. |
 | `--target-line-cap` | INT | B-2 override of the target truncation line cap (legacy `t2_preflight.sh --target-line-cap`, default `4000`). Omitted → lens default (4000 for bare-review) preserved. Threads through to `target.truncation.line_cap`. |
@@ -65,7 +67,7 @@ lens does), the run writes the per-worker outputs, `merged.md` and
 | Code | Condition |
 |---|---|
 | `0` | Job ran to `terminal` (stub or proxy). stdout ends `swarm run: dispatched job (mode=…, workers=N, results=N)`. The run status (`success` / `partial` / `failed`) is in `return-contract.yaml`; read it with [`swarm status`](#swarm-status). |
-| `1` | Preflight failed (e.g. `imm4.target_too_small`; `inv007.env_missing`). Structured rule block on stderr. Output dir **not** created on IMM-4 failure. |
+| `1` | Preflight failed (e.g. `imm4.target_too_small`; `inv007.env_missing`; a recipe that is not registered, `normalization.recipe`; a refused file-name template, `output.filename_template`; a refused next-command template, `recommended_next_command_template`). Structured rule block on stderr. Output dir **not** created on IMM-4 failure. Also exit `1`, but with a failed `return-contract.yaml`, the `terminal` state and `done.json` (when the job allows it): a new run that cannot build its transport, and a new run whose only preflight failure is an empty model list (`inv007.env_missing`). This does not hold for `--resume` (a resume that cannot build its transport exits `1` and keeps the earlier files) or for the launching process of `--detached` (it refuses an empty model list and writes nothing). |
 | `2` | Usage error (unknown lens, conflicting input modes, `--detached` without tmux). |
 | `130` | Interrupted with Ctrl-C during a `--tui` run (the terminal is restored and the dispatch thread drained first). |
 
@@ -271,9 +273,15 @@ contains the four observability files, the per-worker outputs, `merged.md`,
 **Completion ordering and policy.** Foreground runs persist the contract, then terminal
 state, then atomically publish `done.json`. Detached launchers only start the child;
 the child owns those writes. `runtime.on_completion.write_done_sentinel` defaults to
-`true`; explicit `false` suppresses only the completion marker. Early errors, absent
-completed reduction, and failed contract or terminal-state persistence do not produce
-a new marker. Use a fresh per-job output directory to avoid reading an old marker.
+`true`; explicit `false` suppresses only the completion marker. A refused run (usage
+error or preflight refusal), absent completed reduction, and failed contract or
+terminal-state persistence do not produce a new marker. Two failed starts of a new run do
+end with a failed contract, the terminal state and the marker: a new run that cannot build
+its transport, and a new run whose only preflight failure is an empty model list. A resume
+that cannot build its transport is refused and keeps the earlier files, and the launching
+process of `--detached` refuses an empty model list and writes nothing. An accepted new
+run removes an older `done.json` in its folder before it writes any state; a refused run
+leaves it. Use a fresh per-job output directory to avoid reading an old marker.
 [`swarm kill JOB_ID --output DIR`](#swarm-kill) retains its separate
 `terminal_status=killed` marker with an empty `contract_path`. Preflight also writes
 `return-contract.yaml` (`status: failed`, `reason: env-missing`) on the INV-007
diff --git a/docs/swarm/operator-runbook.md b/docs/swarm/operator-runbook.md
index 575e3fb39..7a560afe6 100644
--- a/docs/swarm/operator-runbook.md
+++ b/docs/swarm/operator-runbook.md
@@ -68,8 +68,8 @@ uv run superclaude swarm run --lens bare-review --target src/foo.py --output out
 > set in a spec file (validated only for `--lens custom`). See the
 > [run reference](./command-reference.md#swarm-run).
 
-- `--output DIR` wires all observability artifacts — **without it, a spec-file
-  run dispatches but writes nothing**. It is required with `--lens` and
+- `--output DIR` names the run folder; without it a spec-file run uses the job's
+  `output.dir`; **with neither, the run is refused (exit 2)**. It is required with `--lens` and
   `--resume`.
 - `--detached` launches inside a `tmux` session `swarm-<job_id>`; exits `2` if
   tmux is unavailable (no silent inline fallback). See
diff --git a/docs/swarm/user-guide.md b/docs/swarm/user-guide.md
index abf540f3e..98843eaeb 100644
--- a/docs/swarm/user-guide.md
+++ b/docs/swarm/user-guide.md
@@ -183,9 +183,9 @@ uv run superclaude swarm run /tmp/job.json --output /tmp/job-out --transport stu
 swarm run: dispatched job (mode=spec-file, workers=2, results=2)
 ```
 
-Note `mode=spec-file` and `workers=2` (your override). **Always pass `--output` on the
-command line** — observability artifacts key off the `--output` flag, not the spec's
-`output.dir`. A spec-file run without `--output` dispatches but writes nothing to disk.
+Note `mode=spec-file` and `workers=2` (your override). The run files go to the folder
+named by `--output` or, when the flag is left out, by the spec's `output.dir`. A run with
+neither is refused with exit 2 before any model is called.
 
 ---
 
@@ -534,7 +534,7 @@ only** — no scoring, deduping, or reordering (AC-011).
 | `validate` passes but `run` fails preflight | `validate` is schema-only; IMM-4 / INV-005 / INV-007 and `injection_guard.template_close_marker` are preflight rules. | Run `swarm run` to exercise preflight; don't treat `validate` as a full gate. |
 | `injection_guard.template_close_marker` (exit 1) | The prompt template has `{target_content}` but no close marker after it (checked while the guard is on). | End the target block with `<<<END TARGET>>>` or the close marker the job declares in `target.delimiters.close`. |
 | Unknown lens (exit 2) | Typo, or `--lens custom` to `scaffold` (no defaults to expand). | Use a registry name (`validate-lenses` lists them); for custom prompts, write a spec file with `"lens": "custom"` and a `custom_prompt_dir` field (§9). |
-| `run` exits 0 but no files on disk | Spec-file mode without the `--output` **flag**. | Always pass `--output <dir>`; the flag (not `spec.output.dir`) wires artifacts. |
+| `swarm run: no output folder; pass --output <dir> or set output.dir in the job file` (exit 2) | Neither the `--output` flag nor the spec's `output.dir` names a folder. | Pass `--output <dir>` or set `output.dir` in the spec; either one receives the run files. |
 | `cannot construct 'openai_compat' transport … incomplete; missing: …` (exit 1) | `openai_compat` with `T2ProxyUrl` / `T2ProxyKey` / `T2Model0*` slots unset. | Export the [env contract](#6a-set-the-env-contract); the `missing:` list names exactly what's absent. |
 | `--detached` exits 2 | tmux not installed / nested in tmux. | Install tmux, or run inline (no `--detached`). |
 | No `done.json` after a run | Completion policy disabled, no durable output, or execution failed before reduction and terminal-state persistence completed. | Check effective `runtime.on_completion.write_done_sentinel`, the output directory, `.swarm-state.json` and `return-contract.yaml`; an enabled completed reduction should publish a marker. See [README](README.md#what-a-run-emits). |

Codegraph context
index_state: fresh
checked_at: 2026-12-25T21:20:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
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
diff --git a/docs/swarm/command-reference.md b/docs/swarm/command-reference.md
index 391eb5cf8..c4c030634 100644
--- a/docs/swarm/command-reference.md
+++ b/docs/swarm/command-reference.md
@@ -23,7 +23,7 @@ Run a swarm job: **Wave 0 preflight → Wave 1 dispatch → Wave 2 normalize →
 reduce**. The output folder comes from `--output` or, when the flag is left out, from the
 job's `output.dir`; a run with neither is refused with exit 2. A job must name a registered
 normalization recipe (every bundled lens does); a job that does not is refused by preflight
-with exit 1. The run writes the per-worker outputs, `merged.md` and
+with exit 1. A run that reaches its workers writes the per-worker outputs, `merged.md` and
 `return-contract.yaml` before it marks the job `terminal` — see
 [README](README.md#what-a-run-emits) and [Run artifacts](#run-artifacts).
 
@@ -67,7 +67,7 @@ with exit 1. The run writes the per-worker outputs, `merged.md` and
 | Code | Condition |
 |---|---|
 | `0` | Job ran to `terminal` (stub or proxy). stdout ends `swarm run: dispatched job (mode=…, workers=N, results=N)`. The run status (`success` / `partial` / `failed`) is in `return-contract.yaml`; read it with [`swarm status`](#swarm-status). |
-| `1` | Preflight failed (e.g. `imm4.target_too_small`; `inv007.env_missing`; a recipe that is not registered, `normalization.recipe`; a refused file-name template, `output.filename_template`; a refused next-command template, `recommended_next_command_template`). Structured rule block on stderr. Output dir **not** created on IMM-4 failure. Also exit `1`, but with a failed `return-contract.yaml`, the `terminal` state and `done.json` (when the job allows it): a run that cannot build its transport, and a run whose only preflight failure is an empty model list (`inv007.env_missing`). |
+| `1` | Preflight failed (e.g. `imm4.target_too_small`; `inv007.env_missing`; a recipe that is not registered, `normalization.recipe`; a refused file-name template, `output.filename_template`; a refused next-command template, `recommended_next_command_template`). Structured rule block on stderr. Output dir **not** created on IMM-4 failure. Also exit `1`, but with a failed `return-contract.yaml`, the `terminal` state and `done.json` (when the job allows it): a new run that cannot build its transport, and a new run whose only preflight failure is an empty model list (`inv007.env_missing`). This does not hold for `--resume` (a resume that cannot build its transport exits `1` and keeps the earlier files) or for the launching process of `--detached` (it refuses an empty model list and writes nothing). |
 | `2` | Usage error (unknown lens, conflicting input modes, `--detached` without tmux). |
 | `130` | Interrupted with Ctrl-C during a `--tui` run (the terminal is restored and the dispatch thread drained first). |
 
@@ -275,9 +275,11 @@ state, then atomically publish `done.json`. Detached launchers only start the ch
 the child owns those writes. `runtime.on_completion.write_done_sentinel` defaults to
 `true`; explicit `false` suppresses only the completion marker. A refused run (usage
 error or preflight refusal), absent completed reduction, and failed contract or
-terminal-state persistence do not produce a new marker. Two failed starts do end the run
-with a failed contract, the terminal state and the marker: a run that cannot build its
-transport, and a run whose only preflight failure is an empty model list. An accepted new
+terminal-state persistence do not produce a new marker. Two failed starts of a new run do
+end with a failed contract, the terminal state and the marker: a new run that cannot build
+its transport, and a new run whose only preflight failure is an empty model list. A resume
+that cannot build its transport is refused and keeps the earlier files, and the launching
+process of `--detached` refuses an empty model list and writes nothing. An accepted new
 run removes an older `done.json` in its folder before it writes any state; a refused run
 leaves it. Use a fresh per-job output directory to avoid reading an old marker.
 [`swarm kill JOB_ID --output DIR`](#swarm-kill) retains its separate

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=docs/swarm/command-reference.md:70 anchor=src/superclaude/cli/swarm/commands.py:3105 chk=n,y,n,n family=failed-start-overbroad fix=Say "a new run (not `--resume`)" at line 70 and at lines 278-280, and that a resume that cannot build its transport exits 1 and keeps the earlier files first=A1 origin=new: The text says a run that cannot build its transport ends with a failed result file, the final state and `done.json`. `swarm run --resume` exits 1 there before writing anything, so an older `done.json` stays with its old status.
F1.2 sev=blocking trigger=B2 ac=scope at=docs/swarm/command-reference.md:280 anchor=src/superclaude/cli/swarm/commands.py:1469 chk=n,y,n,n family=failed-start-overbroad fix=Say at lines 70 and 280 that with `--detached` the launching process refuses an empty model list and writes no result file and no `done.json` first=A1 origin=new: The text says a run whose only first-check failure is an empty model list ends with those files. With `--detached`, the launching process runs the checks with an empty folder name and exits 1 with nothing written.
F1.3 sev=blocking trigger=B2 ac=scope at=docs/swarm/command-reference.md:26 anchor=src/superclaude/cli/swarm/commands.py:2248 chk=n,y,n,n family=terminal-without-outputs fix=Say "A run that reaches its workers writes the per-worker outputs, ..." first=A1 origin=new: The rewritten sentence says the run writes the per-worker outputs and `merged.md` before it marks the job `terminal`. A failed start (transport cannot be built, or empty model list) marks the job `terminal` with no per-worker output and no `merged.md`.

Saved-probe re-check hit locations (may be empty): 
Saved-probe hit locations after the fix (locations to re-check, not evidence that a criterion is met):
family failed-start-overbroad: the search for "cannot build its transport" and "empty model list" in the four documents hits docs/swarm/command-reference.md line 70 (the exit code 1 row) and lines 279 to 283 (the completion passage); both now say "a new run" and name the resume and the launching process of a background run as exceptions
family terminal-without-outputs: the search for "writes the per-worker outputs" hits docs/swarm/command-reference.md line 26, which now begins "A run that reaches its workers"; it also hits docs/swarm/README.md line 10, a line this task did not change and that is not in the task's list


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

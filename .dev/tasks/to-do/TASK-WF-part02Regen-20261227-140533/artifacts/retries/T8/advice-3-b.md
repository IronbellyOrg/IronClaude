model: gpt-6.1-sol family: gpt rung: T1 launch: sonnet family-fallback: no GPT spawn path verified

outcome: ready

| AC | why earlier attempts missed it | change |
|---|---|---|
| T8.AC1 | Not missed; the review marks it met (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:11`). | Restore its two test changes from the failed attempt unchanged. |
| T8.AC2 | The run record reported the wrong error count and did not name the failing test (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:21`). | Rerun both clones. Copy pytest's own final line into the record and name failures (`-rfE`). Do not compute counts separately. |
| T8.AC3 | The list and the "how each one skips" grouping were not checked against the run's own output (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:16`, `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:17`). | Build the list and the grouping from the skip messages of the rerun (step 8). |
| T8.AC4 | Met (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:14`). Only the issue launcher's header comment is stale (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:20`). | Restore the launcher change and add the two missing git commands to that comment. |
| T8.AC5 | Each guard was placed by hand before one chosen folder creation. Earlier writes in the same command got through (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:18`), and whole writers were never visited (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/src/superclaude/cli/review/telemetry.py:450`, `/home/coder/workspaces/worktrees/IronClaude/issue-1442/src/superclaude/cli/swarm/preflight.py:1096`). | One guard at the moment of writing, for every `superclaude` Python process. Separate checks only where that cannot reach. |

differs-by: refuse at the file operation itself, using one Python audit hook (a callback Python runs before each file operation) switched on when a `superclaude` process starts a command, instead of a check before each chosen folder creation.

**Design answer.** One guard can replace the per-site guards for all Python code inside a `superclaude` process. It cannot cover standalone installed scripts, library code called without the command, or writes by git, claude or tmux child programs. The repository already uses this hook technique as a write guard (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/src/superclaude/cli/review/decide/eval/decide_arm.py:204-218`).

steps:

1. **Restore from the failed attempt:**
   - `cli/dev_submodule.py` and the changes to `evidence/spool.py`, `evidence/cli.py`, `decide/invoke/shadow.py`, `sweep/commands.py` and `orca_worktree.py`.
   - All its test changes and `tests/unit/test_dev_submodule_readers.py`, but delete `WRITERS` and `test_each_writer_checks_before_it_creates_a_folder`.
   - Do not restore any other `require_fetched(...)` insertion.

2. **Add the guard to `src/superclaude/cli/dev_submodule.py`:**
   ```python
   class DevUnfetched(click.UsageError, PermissionError): ...   # require_fetched raises this
   _WRITE = os.O_WRONLY | os.O_RDWR | os.O_CREAT
   _active = 0; _installed = False

   def _audit(event, args):
       if not _active: return
       if event == "open":
           if not (args[2] or 0) & _WRITE: return
           target = args[0]
       elif event in ("os.mkdir", "sqlite3.connect"): target = args[0]
       elif event in ("os.rename", "os.link", "os.symlink"): target = args[1]
       else: return
       if not isinstance(target, int): require_fetched(os.fsdecode(target))

   @contextlib.contextmanager
   def guard(): ...   # add the hook once; raise _active on entry, lower it on exit
   ```
   - Being also an `OSError` means existing `except OSError` handlers still work, so optional writes are skipped instead of crashing.
   - The guard is active only while a command runs. Test fixtures that write plain files into an unfetched `.dev` keep working.
   - `sqlite3.connect` creates files without an `open` event, hence its own entry (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/src/superclaude/cli/review/telemetry.py:544`).

3. **Switch it on at each process start:**
   - `cli/main.py` group `main`: add `@click.pass_context` and `ctx.with_resource(guard())`. This covers the console command, `-m superclaude.cli.main` and the detached swarm child.
   - `cli/engine/worker.py` `main()`: wrap the body (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/src/superclaude/cli/engine/worker.py:197`). The worker is also started through `-c` (line 72), so the `__main__` block alone is not enough.
   - `__main__` blocks of `estimate/{acquire,build_dataset,rebuild,survey,table,transcripts}.py` and `review/decide/eval/canary.py`: wrap, importing inside the block.
   - Exempt `pragmatic_helper.py`, which writes only a source file.
   - Add a test that parses every module under `cli/` with `ast`, finds real `__main__` blocks, and requires the guard or a named exemption. Parsing skips the one inside a string in `decide/eval/freeze.py`.

4. **Library writers with no process start:** call `require_fetched` before the folder creation at `src/superclaude/pr_submit/run_log.py:87` and `:435`, and `src/superclaude/pr_submit/contract_setup/writer.py:38` and `:100`. Add one behaviour test for each file.

5. **Standalone installed scripts** cannot import the package. Give each a small copy of the unfetched check before its first write, with a behaviour test each, then `make sync-dev` and `make verify-sync`:
   - `skills/sc-issue-protocol/scripts/estimate_filter.py:509`
   - `skills/sc-issue-protocol/scripts/estimate_lookup.py:1690`
   - `skills/sc-issue-protocol/scripts/jev_trial.py:302`
   - `skills/sc-implement-protocol/scripts/unattended_report.py:1185`

6. **Behaviour tests through the real command**, each against the unfetched clone, asserting a non-zero exit and an empty `.dev`:
   - `asks decide build` with `--out-root` inside `.dev`.
   - `eval run` (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/src/superclaude/cli/eval/commands.py:1872`).
   - `review telemetry append`.
   - Foreground `swarm run`.
   - Also unit-test the guard: folder creation, write open, `os.replace` into `.dev` and `sqlite3.connect` are refused; reads and a fetched `.dev` are allowed; nothing is refused after exit.

7. **List every writer in `t8-dev-readers.md`.** Paths below are under `src/superclaude/`.

   Covered by the guard, in files the attempt changed (name the function):
   - `cli/asks/decide_commands.py`: `build_command` (its lock file and run folder) and `_append_result`.
   - `cli/asks/decision_store.py`: `_save_evidence` and the ledger mirror copy.
   - `cli/contract.py` `keep`; `cli/init_lite.py` `_atomic_write`.
   - `cli/review/handoff_cmd.py`: `_make_dirs` and `prepare`.
   - `cli/swarm/commands.py`: detached launch and `kill`; `cli/swarm/state.py` `write_state`.
   - `cli/eval/artifact_layout.py`; `cli/review/grader_eval/runner.py` `_append_new`.
   - `cli/reflect/{commands,config}.py`; `cli/estimate/{visibility,collect}.py`; `cli/issue_pipeline/approval_record.py`.
   - `cli/evidence/spool.py` and `cli/sweep/commands.py` keep their explicit checks too.

   Covered by the guard, in unchanged files:
   - `cli/review/telemetry.py:450-451` and `:544`.
   - `cli/swarm/preflight.py:1096` and `:1542`, `cli/swarm/normalize.py:273`, `cli/swarm/reduce.py:350`.
   - `cli/eval/commands.py:1872` and `:1899`.
   - `cli/review/handoff/accept.py:460`, `cli/review/decide/eval/evidence.py:260`, `cli/review/decide/eval/canary.py:42` and `:92`, `cli/review/grader_eval/freeze.py:229`.
   - `cli/issue_pipeline/handoff.py:574`.

   Not changed, with the reason:
   - `skills/sc-workflow-protocol/scripts/remediate.py:541` and `skills/sc-implement-protocol/scripts/archive_workspace.py:472` need an existing package, so they never create the first file.
   - `scripts/reflect_stage0a_replay.py:858-886`, `scripts/reflect_cluster_pairs.py:500` and `scripts/reflect_consumer_inventory.py:483` default into `.dev` only if the package folder already exists. `scripts/reflect_shadow_exit.py:404` writes only to a given `--out`.

8. **Fix the test list.**
   - Add `tests/skills/test_issue_estimate_record.py:501` (needs `.dev` files, has its own skip).
   - Add `tests/skills/test_issue_estimate_filter.py:738-740` (reads ignore rules).
   - Move `tests/review/test_review_manifest.py:173` and `tests/dev_archive/test_core.py:584` to the "own skip" group.
   - Also list `tests/pipeline/test_release_gate_validation.py:130` (skips for a path outside this checkout) and `tests/docs/test_post_release_docs.py:40-46` (reads `.dev` only if present).
   - In `tests/conftest.py`, narrow `"is absent"` to `"registry is absent"`. It currently tags an unrelated tmux skip (`tests/swarm/test_tmux_detached.py:117`) with the fetch command.

9. **Rerun and check.** A skip that reads only "`.dev` is not fetched" was handled by the missing-file hook. A skip with the test's own reason plus that suffix is the "own skip" group. Every file in the skip table must appear in the list, and no `.dev` skip may be left without the fetch command.

I ran nothing. `ctx.with_resource` and the two-parent exception class rest on my knowledge of click and Python, so the step 6 tests must confirm them. A git or claude child that writes into `.dev` before the parent creates any folder would still get through; I did not trace every child process.

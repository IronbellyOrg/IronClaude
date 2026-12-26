model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T6.AC1 | The too-few-models test was rewritten after the code change was in place, and only its earlier version has a saved failing run (review-2.md:12). The delivered test uses the real builder (attempt-2.diff:313-336). Only the after-change run covers that version (extras-2.log:5-18). | Write every test in its final form and lint it before `commands.py` is touched. Save the failing run, then make the passing run from byte-identical test files. Both logs carry the sha256 of those files. |
| T6.AC2 | Not missed: marked met (review-2.md:6), with 265 passed and 6 skipped (extras-2.log:17). | Keep the same three changed assertions. Run the five files and `tests/cli/reflect` again after the code change. |
| T6.AC3 | Not missed: marked met (review-2.md:8). The marker checks are at attempt-2.diff:333-336. However, this is the test with no failing run in its delivered form (review-2.md:12). | Use the real-builder version from the first draft and never write the replaced-builder version. No product code change beyond attempt 2. |
| T6.AC4 | Not missed: marked met (review-2.md:10). | Put the same code back in `run_cmd`: attempt-2.diff:86-91, 103-121 and 129-131. |

differs-by: The test files are frozen by sha256 before the first edit of `commands.py`, and the failing and passing logs must show the same hashes. Earlier attempts let a test change after its failing run without making that run again.

steps:
1. Start from the reverted state. Confirm that `_finish_failed_start` does not exist in `src/superclaude/cli/swarm/commands.py`. Do not edit that file before step 6.

2. Add the start tests to `tests/swarm/test_done_sentinel.py` exactly as in attempt-2.diff:160-336. The too-few-models test must be the version at attempt-2.diff:313-336: placeholder names in the job, one environment model, real builder. `tests/swarm/test_model_pool_guard.py:117-151` already reaches the same refusal this way.

3. Add the resume test to `tests/swarm/test_resume_crash_recovery.py` from attempt-2.diff:369-421, with one change. Replace the `_retry_one(out)` call (attempt-2.diff:411) by really removing one worker's files, as `tests/swarm/test_resume_context.py:1285-1289` does. This also closes the note at review-2.md:13.
   ```python
   removed = [path for path in out.iterdir() if "-01-" in path.name]
   assert removed
   for path in removed:
       path.unlink()
   ```
   Keep the `before = _artifact_bytes(out)` line after the removal.

4. Change the three existing assertions now, before the code: attempt-2.diff:143-151, 345-346 with 354-357, and 430-434. Then run `uv run ruff format` and `uv run ruff check` on the five test files, so that no later formatting changes their bytes. If the formatter touches lines outside this task, undo those lines before going on.

5. Freeze the tests and save the runs from before the change.
   - Run `sha256sum` on the five test files. Put its output at the top of `./artifacts/t6-fail.log` and `./artifacts/t6-resume-today.log`.
   - For `t6-fail.log`, run the five new start cases and the three changed cases by name, with `-v`, using `env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider`.
   - Check that each new start case fails because `return-contract.yaml` is missing, not on an earlier assertion or a setup error. If one fails for another reason, correct the test and repeat steps 4 and 5.
   - For `t6-resume-today.log`, run the resume test alone. It must pass. Name it in `t6-fail.log` as passing today.
   - If the background case is skipped on this machine, say so in the log.

6. Only now edit `commands.py`. Add the helper as in attempt-2.diff:9-76. Move the import and the `inline_job` line above the transport build (attempt-2.diff:86-91 and 129-131). Add the call in the `except` block (attempt-2.diff:100-121). Leave `_run_resume_branch` alone.

7. Save `./artifacts/t6-pass.log`.
   - Put a fresh `sha256sum` of the five test files at the top. It must equal the one in `t6-fail.log`.
   - Run the same named cases as in step 5 plus the resume test, with `-v`.
   - Then run the five whole files listed at extras-2.log:6.
   - Run `tests/cli/reflect` with `T2ProxyKey` unset and save it as `./artifacts/t6-reflect.log`. Run ruff on the paths at extras-2.log:2.

8. Apply this rule until the task is accepted, including during any fix after a review: if one of the five test files changes, all three logs are out of date and must be made again.
   - Make the before-change runs outside the checkout. Unpack the start snapshot named first at review-2.md:1 with `git archive` into a new temporary folder, and copy the five current test files over it.
   - Run from that folder with `PYTHONPATH=<copy>/src` and `uv run --project <checkout>`.
   - First print `superclaude.__file__` with the same settings and confirm that it points into the copy. Otherwise the run would test the changed code.
   - Do not use `git stash`, and do not revert the checkout for this.

9. Write the Task 6 part of `./artifacts/pr-notes.md` again.
   - Name the three changed tests and the reason for each.
   - Say that the too-few-models refusal is reached with the real builder, using placeholder names and one environment model.
   - Leave out any general sentence about which jobs can or cannot reach that refusal. The task does not need one.
   - Quote test counts only from logs made in this attempt.

10. Before handing over, compare the hashes in the three logs with the files on disk, and check that every new test name appears in the right log. I had read-only tools: nothing here was run, and the changed setup in step 3 and the outside-copy command in step 8 come from reading only.

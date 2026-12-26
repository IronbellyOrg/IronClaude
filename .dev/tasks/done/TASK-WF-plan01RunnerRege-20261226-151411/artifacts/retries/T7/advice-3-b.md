model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no GPT model can be started through the Agent tool on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T7.AC1 | The last review marks it met (review-2.md:2). The block is on task scope: the copy at attempt-2.md:203 raises when the revised copy is the plan file (review-2.md:7). An error there leaves `run_steps` and skips the record (attempt-2.md:232-237). | Keep all accepted scenario tests. Read the revised copy before writing the plan file, so the second review runs. Put one error boundary around the whole step sequence. |
| T7.AC2 | Marked met, but the test calls the helper and does not feed the runner a contract (review-2.md:3, attempt-2.md:346-349). | Keep that test. Add one run through `run_job` with the key only at the top level. |
| T7.AC3 | Marked met (review-2.md:4). | Keep `JobSession` and its test as they were (attempt-2.md:51-80 and 374-390). |
| T7.AC4 | Marked met (review-2.md:5). | `run.py` is created again and reads no runtime id at start. |
| T7.AC5 | Marked met (review-2.md:6), but those runs do not cover the new tests. | Capture both evidence files again, the failing run before `run.py` exists. |

differs-by: Each step's record is opened before its session starts, one boundary around the whole step sequence turns any error into a `step-failed` record, and `run.json` is written before `collect`. Earlier attempts listed error types call by call (attempt-2.md:101, attempt-2.md:109), added the record only after the contract check (attempt-2.md:168-169) and wrote `run.json` after `collect` (attempt-2.md:233-235).

steps:
1. Write `tests/test_steps.py` first, with `run.py` absent. Keep every test of attempt-2.md:245-390. For the token in attempt-2.md:376, which the summary redacted, use the constant `GH` from `tests/test_sandbox.py:16`. Let the helper `job` accept an optional `fault` and return an empty command list when `standin-claude.log` is missing.

2. Move the wrapper of attempt-2.md:337-340 into a small helper, so several tests can change files after a step. Any change aimed at review 1 must first check that `.dev/job/2-review-1/return-contract.yaml` exists, because the wrapper also runs after the plan step.

3. Add these tests:
   - **Plan named as its own revised copy:** use `review-fail-once` and rewrite `revised_copy` in review 1's contract to the plan path. Assert the commands are plan, review 1, review 2, then the build with review 2's report.
   - **Key only at the top level:** use `review-fail-once`, delete the `stoprule:` line and unindent `revised_copy`. Assert two commands and the reason `no revised copy`.
   - **Errors nobody listed (three cases):** in each, assert that `run.json` exists, the last step is `step-failed` with the reason shown, no later session started, and no `job-*` folder is left.
     - `JobSession.start` raises `OSError`: reason `session raised OSError`.
     - `run.read_contract` raises `KeyError`: reason `contract check raised KeyError`.
     - The plan's folder is deleted after review 1 of `review-fail-once`: reason `hand-over to the next step raised FileNotFoundError`.
   - **Unreadable contract:** extend the too-deep test with the text `worker_status: !!bool maybe`. The YAML reader raises `KeyError` for it, which the list at attempt-2.md:109 does not catch. Expect "not readable" in the reason.
   - **Unusable name:** add `"\udc80.md"` to the names at attempt-2.md:352. Such a name cannot be encoded for the prompt (src/superclaude/cli/pipeline/process.py:191) or for `run.json` (src/superclaude/cli/review/decide/eval/runner_env.py:162).
   - **Failed collection:** make `sandbox.collect` raise `OSError` and pass `fault` as a `Path`. Assert that the error still surfaces, that `run.json` exists with three steps, and that the job folder is gone.

4. Capture the failing run into `./artifacts/t7-red.md` with the exact command form of plan constraint line 23. Do this before writing any code.

5. Create `run.py` again from attempt-2.md:18-238, with the changes in steps 6 to 9. Keep the commands, stop rules, reason texts and `JobSession` unchanged.

6. Open the record first. Inside the step function, append a record with `exit` and `seconds` set to `None`, `status` `step-failed` and `reason` `session`, then build and start the session. After `wait`, set `exit`, `seconds` and `reason="contract check"`, then call `read_contract`. Last, set the final `status` and `reason` (`None` when the check passed).

7. Move the step sequence into `_send_steps(box, steps, *, live, scenario)` and make `run_steps` the only boundary:
   ```python
   steps = []
   try:
       _send_steps(box, steps, live=live, scenario=scenario)
   except Exception as error:  # what a session wrote can make any call raise; the record must survive
       traceback.print_exc()
       where = steps[-1]["reason"] or "hand-over to the next step"
       steps[-1].update(status="step-failed", reason=f"{where} raised {type(error).__name__}")
   return steps
   ```
   Record only the error's type: `run.json` is not redacted, and the message may hold session text. Do not catch `BaseException`.

8. Make three changes where session values are used:
   - **Copy:** replace `shutil.copyfile` with `data = revised.read_bytes()`, then `target = box.repo / plan_path`, `target.unlink(missing_ok=True)` and `target.write_bytes(data)`. This needs no special case for the same file or a hard link, and it does not write through a link left at the plan's own path.
   - **Names:** in `_inside`, replace the white-space test with `" " in name or not name.isprintable()`. Keep the leading-dash test and the existing `except`.
   - **YAML:** in `_mapping`, catch `Exception` around the single read-and-parse call. Keep its reason text.

9. In `run_job`, write `run.json` straight after `run_steps`, then call `collect`, with `remove` still in `finally`. This is also the order Task 8 states (plan line 171). Store `fault` as `str(fault)` or `None`, because a `Path` cannot be written as JSON.

10. Capture the passing run into `./artifacts/t7-green.md` with the same command form. Then run the whole suite and `uv run ruff check` on the suite folder, as in extras-2.md:1 and extras-2-2.md:1. Add no time limits, lock, cost fields or command line: those belong to Task 8.


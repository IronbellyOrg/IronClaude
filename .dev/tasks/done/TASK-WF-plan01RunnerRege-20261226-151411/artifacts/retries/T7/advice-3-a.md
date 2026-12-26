model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T7.AC1 | The scenario tests were marked met (review-2.md:2). The open blocking finding is on the hand-over behind them (review-2.md:7). `shutil.copyfile(revised, plan_file)` raises when both names are one file (attempt-2.md:203). The error leaves `run_steps`, so the `run.json` write is skipped and `finally` deletes the job folder (attempt-2.md:231-237). The record of a step is appended only after `run_step` returns (attempt-2.md:168-169), so an error inside a step has no record to land in. | Append the step's record before the session starts. Put one guard around the whole sequence that turns any error into `step-failed` on that record. Replace the copy by read-then-write, which works when both names are the same file, so the second review runs. Write `run.json` before `collect`. |
| T7.AC2 | Marked met, but the test calls only the helper `revised_copy` (review-2.md:3, attempt-2.md:346-349). No job runs with such a contract. | Keep the helper test. Add a whole-job test whose review 1 contract holds the key only at the top level. |
| T7.AC3 | Marked met (review-2.md:4); nothing missed. | Restore `JobSession` and its test unchanged (attempt-2.md:51-80, 374-390), except the fake token (step 1). |
| T7.AC4 | Marked met (review-2.md:5); nothing missed. | `run.py` is created again and reads no runtime id at start. |
| T7.AC5 | Marked met (review-2.md:6), but those files describe the reverted attempt with 18 tests. | Capture `t7-red.md` again before `run.py` exists, and `t7-green.md` again as the last action. |

differs-by: a step's record exists before its session starts, and one guard around the whole step sequence turns any error, foreseen or not, into `step-failed` on that record. Earlier attempts listed error types call by call (attempt-2.md:101, attempt-2.md:109).

steps:
1. Write `tests/test_steps.py` first. Start from attempt-2.md:245-390 and keep every test there. The diff shows a redacted token at attempt-2.md:376: import `GH` from `test_sandbox` (tests/test_sandbox.py:16) and use that. Move the wrapper script (attempt-2.md:337-340) into a helper `after_each_step(tmp_path, monkeypatch, shell)`.

2. Add these tests. `C` is `.dev/job/2-review-1/return-contract.yaml`. The three wrapper tests use the scenario `review-fail-once`.
   - **Revised copy is the plan itself.** Shell: `[ ! -f C ] || sed -i 's#revised_copy: ".*"#revised_copy: "<PLAN>"#' C`. Expect exactly `[PLAN_CMD, REVIEW_1, REVIEW_2, BUILD.format(review="2-review-2")]` and the statuses `succeeded, blocked, succeeded, succeeded`.
   - **Key only at the top level (T7.AC2).** Shell: `[ ! -f C ] || sed -i -e '/^stoprule:/d' -e 's/^  revised_copy/revised_copy/' C`. Expect two commands, then `plan-review` with `no revised copy`.
   - **Hand-over fails.** Shell: `[ ! -d .dev/job/2-review-1 ] || { rm -rf <PLAN> && mkdir <PLAN>; }`. Expect two commands. The last record is `2-review-1`, `step-failed`, with `hand-over` and `IsADirectoryError` in its reason.
   - **Error nobody listed.** Replace `run.read_contract` with a function that raises `RuntimeError` for the report folder `.dev/job/2-review-1` and otherwise calls the original. Expect the records `("1-plan", "succeeded")` and `("2-review-1", "step-failed")`, with `contract check` and `RuntimeError` in the last reason.
   - **Unreadable contracts.** Extend the too-deep test (attempt-2.md:365-371) to a parametrized one that adds the texts `a: !!bool maybe`, `a: !!timestamp x` and `!!map [a]`. The YAML reader raises `KeyError`, `AttributeError` and `TypeError` for these, and the old list catches none of them. Expect the "not readable" reason each time.
   - **Name that cannot be written as text.** Add `"bad\udc80.md"` to the names at attempt-2.md:352. The test already creates the file.
   - **Collection fails.** Replace `run.sandbox.collect` with a function that raises `OSError`. Expect the error to reach the caller, exactly one `runs/*/run.json` with three steps, and no `job-*` folder left under the base folder.

3. Capture the failing run into `./artifacts/t7-red.md` before creating `run.py`. Use `superclaude evidence capture --kind pytest` with the owner id the earlier captures used, ending in `-151411` (extras-2.md:6).

4. Create `run.py` from attempt-2.md:18-238 as it was and run the new tests once. All must fail except the top-level-key test and the too-deep case, which already pass. Then make the changes in steps 5 to 9.

5. In `_mapping`, replace the list of error types (attempt-2.md:109) by `except Exception`. Keep the returned text.

6. In `_inside`, replace the white-space test (attempt-2.md:96) by `not name.isprintable() or " " in name`. Keep the other checks there and the `except` at line 101. The guard cannot cover this case: such a name goes into the recorded command, and `write_json_atomic` then fails to encode it (src/superclaude/cli/review/decide/eval/runner_env.py:162 and :177).

7. Change `run_step` to fill a record it is given, and put the guard in `run_steps`. Rename the old body of `run_steps` (attempt-2.md:176-213) to `_send_steps(box, steps, *, live, scenario)`. Its order, commands and stop rules stay as they are; `stop` only updates `steps[-1]`, and the returns carry no value.
   ```python
   def run_step(box, record, limits, *, live, scenario):
       started = time.time()
       session = JobSession(box, record["name"], record["command"], limits, live=live, scenario=scenario)
       session.start()
       record["exit"] = session.wait()
       record.update(seconds=round(time.time() - started, 1), reason="contract check")
       fields, failed = read_contract(box, f".dev/job/{record['name']}", record["command"], started)
       record.update(status=fields["worker_status"] if fields else "step-failed", reason=failed)
       return fields or {}

   # inside _send_steps
   def step(name, kind, command):
       steps.append({  # before the session starts, so an error always has a record to land in
           "name": name, "command": command, "exit": None, "seconds": None,
           "status": "step-failed", "reason": "session",
           "contract_path": f".dev/job/{name}/return-contract.yaml", "stream_path": f"streams/{name}.jsonl",
       })
       return run_step(box, steps[-1], LIMITS[kind], live=live, scenario=scenario)

   def run_steps(box, *, live, scenario):
       steps = []
       try:
           _send_steps(box, steps, live=live, scenario=scenario)
       except Exception as error:  # whatever a session left behind, the run keeps its record
           traceback.print_exc()
           part = steps[-1]["reason"] or "hand-over to the next step"
           steps[-1].update(status="step-failed", reason=f"{part} failed: {type(error).__name__}")
       return steps
   ```
   Catch `Exception`, not `BaseException`, so Ctrl-C still ends the run. Record only the error's type name, because its message can hold text that `run.json` cannot store.

8. Replace attempt-2.md:203 by `plan_file.write_bytes(revised.read_bytes())`. Remove `import shutil` and add `import traceback`. Do not add a special case for equal paths.

9. In `run_job`, write `run.json` before `sandbox.collect` (attempt-2.md:233-235 did it after). This is the order the plan gives at its line 171. `collect` accepts a run folder that already exists, because it only creates the sub-folders (sandbox.py:281). Record `fault` as `str(fault) if fault else None`, because a `Path` cannot be written as JSON. Let an error of `collect` reach the caller, and keep `remove` in `finally`.

10. Keep what the reviews accepted: the three commands, the tool list, the environment rule, every existing reason text, the 0.01 second allowance for the file clock, and the stop on a first review with the status `partial`. Add no time-limit handling, lock, cost fields or command line; those belong to Task 8.

11. Run the whole suite and `ruff check` as in extras-2.md:1 and extras-2-2.md:1. As the last action, capture the passing run of `tests/test_steps.py` into `./artifacts/t7-green.md`.

I had no way to run code here, so the test expectations above come from reading the sources, not from an observed run.


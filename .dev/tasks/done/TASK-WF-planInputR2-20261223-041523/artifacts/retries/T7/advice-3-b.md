model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no GPT spawn path verified

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T7.AC1 | Not missed: marked met at artifacts/retries/T7/review-2.md:4. There is one weak spot. The packing test adds up only the index lines and leaves out the description (artifacts/retries/T7/attempt-2.diff:316), and the description's share is rounded down (artifacts/retries/T7/attempt-2.diff:87). | Round the description's share up, and test the size of the state that is really sent (steps 4 and 8). |
| T7.AC2 | The reviewer marked it met (artifacts/retries/T7/review-2.md:5), but both blocking findings sit in this behaviour (artifacts/retries/T7/review-2.md:9, artifacts/retries/T7/review-2.md:10). The usage check runs only when `shape` is non-empty (artifacts/retries/T7/attempt-2.diff:21), so `{}` and `[1]` skip it. The totals start at zero for both counts (artifacts/retries/T7/attempt-2.diff:143), so an unreported count looks measured. The tests locked in similar errors: `[1]` is expected to be invalid (artifacts/retries/T7/attempt-2.diff:249), and a failed call is expected to have an input total of 0 (artifacts/retries/T7/attempt-2.diff:338). That is why 71 tests passed (artifacts/retries/T7/extras-2.log:3). | One reader for every reply that arrives, with an unconditional usage check first. Totals start empty. An unfinished attempt has input total `None`, not 0 (steps 1, 3, 5, 8). |
| T7.AC3 | Not missed: marked met at artifacts/retries/T7/review-2.md:6. The structure is fragile, because reserving the price and sending are separate acts repeated at two call sites (artifacts/retries/T7/attempt-2.diff:54-59, artifacts/retries/T7/attempt-2.diff:160-164). Attempt 1 forgot one of them (artifacts/retries/T7/review-1.md:8). | One function reserves and sends. The probe and the arm both use it (step 2). |
| T7.AC4 | Not missed: marked met at artifacts/retries/T7/review-2.md:7. However, the total is also computed for unfinished attempts, with 0 standing in for a missing Jev count (artifacts/retries/T7/attempt-2.diff:68-73). | Compute the total only for a finished attempt (step 3). |
| T7.AC5 | Not missed: marked met at artifacts/retries/T7/review-2.md:8, and the start state is given at source.md:17. | No change. |

differs-by: every reply body that arrives, whatever its shape, goes through one reader (`jev_outcome`) that first and unconditionally asks which usage counts were reported, and every stored figure comes only from that answer, so an absent count stays absent. Attempt 1 checked usage after the shape, and attempt 2 checked it first but behind a shape condition.

steps:
1. In `run.py`, split `call_jev` the way `claude_outcome` is already split from `call_claude`. Keep the checks before sending. Put only `http_post` in the `try`, with the existing exceptions still giving `infra`. Then return `jev_outcome(raw, model, questions, seconds)`:
   ```python
   def jev_outcome(raw: bytes, model: str, questions: dict, seconds: float) -> Call:
       """Turn an arrived reply into a record; its usage figures are read before all else."""
       try:
           reply = json.loads(raw)
       except ValueError:
           reply = None
       reply = reply if isinstance(reply, dict) else {}
       usage = reply.get("usage")
       usage = usage if isinstance(usage, dict) else {}
       tokens = {
           name: usage[f"{name}_tokens"]
           for name in ("input", "output")
           if type(usage.get(f"{name}_tokens")) is int
       }
       call = Call("ok", tokens=tokens, seconds=seconds)
       call.served = [reply["model"]] if reply.get("model") else []
       if len(tokens) != 2:
           call.status, call.reason = "unavailable", "a usage count is missing"
           return call
   ```
   After that, in this order:
   - Answers that are not a mapping of mappings give `invalid`.
   - A missing or out-of-range probability gives `invalid`.
   - A different returned model gives `unavailable`.

   Delete the old usage check at the end. A body that is not JSON now becomes `unavailable` instead of `infra`, because it is a reply without usage. Both statuses are asked again on a rerun.
2. Next to `call_jev`, add the constant `JEV_SPENT = "the Jev spend limit is reached"`, `reserve_spend` (reuse attempt-2.diff:124-137) and `send_jev(ctx, conf, requests) -> list[Call] | None`:
   - If a Jev variable is unset, return `[call_jev(conf, *r) for r in requests]`. This records the reason, sends nothing and adds no price.
   - If `reserve_spend` refuses, return `None`.
   - Otherwise run `call_jev` over the requests in a pool of `parallel_calls`.

   In `cmd_probe`, replace the direct call with `jev = (send_jev(ctx, conf, [(state, question)]) or [Call("unavailable", JEV_SPENT)])[0]`. Nothing else may call `call_jev`.
3. In `finish_attempt`, after the total time, set `attempt["input_total"]`:
   - If the status is in `FINISHED`, it is input plus cache write plus cache read plus `attempt.get("jev_tokens", {}).get("input", 0)`.
   - Otherwise it is `None`. The counts that were reported stay visible in `tokens` and `jev_tokens`.
4. Add `jev_batches` and `jev_request` (reuse attempt-2.diff:84-121), with `start = len(description_text) // 4 + 1`.
5. Add `add_jev`. It adds one to `calls`, then for each reported name does `total[name] = total.get(name, 0) + value` on `attempt["jev_tokens"]`, and adds new ids to `attempt["jev_served"]`. `arm_jev` creates these as `{}` and `[]`. Never fill in a missing name.
6. Add `jev_screen` with at most two rounds:
   - Build the requests and call `send_jev`.
   - On `None`, set `attempt["stop"] = True` and raise `Unfinished("unavailable", JEV_SPENT)`. `cmd_measure` already saves the record and then stops.
   - Add every call with `add_jev` before judging any status.
   - Raise `Unfinished` on any `infra` or `unavailable` call.
   - Collect the flagged numbers at `jev_threshold`. Ask only the invalid batches once more and count them in `retries`.
   - Raise `Refused` after a second invalid round.
7. Add `write_screen_replies`, `arm_jev` and `ARMS["jev"] = arm_jev` (reuse attempt-2.diff:185-223, plus the two empty containers from step 5). Keep the real `build_shortlist.py`, then `judge_and_merge` with the baseline model. For `s10k`, return after the screen and set `found` to `None`.
8. Update `tests/skills/test_issue_research_runner.py`:
   - **Rows of `test_jev_failures_are_recorded`:** expect `unavailable` for `[1]`, `{}`, a body without usage, `usage: [1]`, a bad probability without usage, and an otherwise valid reply with only `input_tokens`. Keep the two wrong-shape rows as `invalid` by giving them both counts.
   - **Reader:** `jev_outcome(b"<html>", ...)` is `unavailable` with empty `tokens`.
   - **`jev` fixture:** replace `drop_usage` with a settable `usage` mapping.
   - **Failed-call test:** use three cases: timeout (`infra`, stored `{}`), empty usage (`unavailable`, `{}`), and only `input_tokens` of 1000 (`unavailable`, `{"input": 1000}`). In each, `input_total is None`, `retries == 0`, `found is None` and the judge is not called.
   - **New test, invalid twice with usage:** probability 1.5 for issue 10 gives status `invalid`, one retry, and 2000 Jev input tokens both in `jev_tokens` and in `input_total`.
   - **Packing:** use a long description, build each request with `jev_request`, and check at most 128 questions and `sum(map(len, state.values())) / 4 <= 24_000`.
   - **Carry over from attempt-2.diff:** the threshold and judge test, the spend total across `freeze --replace`, the probe spend test and the `s10k` test.
   - **Missing variable:** the probe leaves `jev-spend.json` unchanged.
9. Run `uv run pytest tests/skills/test_issue_research_runner.py -q`, then `uv run ruff check` and `uv run ruff format --check` on both files. Search `run.py` for `call_jev(` and confirm that only its definition and `send_jev` contain it.

Paths in the table are relative to /home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/. The code to change is /home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/issues/1104/research/run.py and /home/coder/workspaces/worktrees/IronClaude/issue-1104/tests/skills/test_issue_research_runner.py.

Not checked: I ran no tests. One risk is left alone because it belongs to Task 5: a Claude call that hits its turn limit is marked invalid even when its usage is missing, so a finished record could undercount judge tokens.

model: claude-opus-5-5 family: claude rung: top launch: opus

outcome: ready

| AC | why earlier attempts missed it, with citations | change |
|---|---|---|
| T7.AC1 | Not missed: marked met at `.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/review-2.md:4`. One weak spot: the size check adds up only the index lines and leaves out the description (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/attempt-2.diff:316`). | Keep the packing, flag rule and screen replies. Round the description's share up and test the size of the state really sent (steps 5 and 11). |
| T7.AC2 | Marked met, but both open findings sit here. The usage check is skipped when the reply is empty or not an object (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/attempt-2.diff:21`). Attempt 2 kept an old test row that expects that wrong result (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/attempt-2.diff:249`). Totals start at zero for both names, so an unreported count is stored as 0 (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/attempt-2.diff:143`). | Check usage first on every reply that arrives, with no exception. Start the totals empty and add only reported names (steps 2, 6, 9 and 10). |
| T7.AC3 | Not missed: marked met at `.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/review-2.md:6`. One gap: the arm adds the price without checking the Jev variables (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/attempt-2.diff:160`), while the probe checks them first (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/attempt-2.diff:54-55`). Requests that are never sent would use up the limit. | One helper adds the price and sends; the probe and the arm both use it (steps 3, 4 and 7). |
| T7.AC4 | Not missed: marked met at `.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/review-2.md:7`. The total is also computed for unfinished attempts, with 0 for a missing Jev count (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/attempt-2.diff:68-73`), and a test expects that 0 (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/attempt-2.diff:338`). | Give a total only to a finished attempt; otherwise it stays `None` (step 8). |
| T7.AC5 | Not missed: marked met at `.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/review-2.md:8`. | None. |

differs-by: The usage check is the first decision on every reply body that arrives, whatever its shape, and no old test row counts as a reason for an exception. Attempt 1 checked the shape first. Attempt 2 checked usage first but exempted empty and non-object replies.

steps:
1. Change only `.dev/issues/1104/research/run.py` and `tests/skills/test_issue_research_runner.py`, under `/home/coder/workspaces/worktrees/IronClaude/issue-1104`. Take code from attempt-2.diff wherever a step says "as in attempt 2".

2. In `call_jev`, keep only `http_post` in the existing `try`, with the same exceptions still giving `infra`. Replace everything after it, up to the probability loop, with:
   ```python
   call = Call("ok", seconds=time.monotonic() - started)
   try:
       reply = json.loads(raw)
   except ValueError:  # a body that is not JSON reports no usage either
       reply = None
   reply = reply if isinstance(reply, dict) else {}
   usage = reply.get("usage")
   usage = usage if isinstance(usage, dict) else {}
   call.tokens = {
       name: usage[f"{name}_tokens"]
       for name in ("input", "output")
       if type(usage.get(f"{name}_tokens")) is int
   }
   call.served = [reply["model"]] if reply.get("model") else []
   if len(call.tokens) != 2:
       call.status, call.reason = "unavailable", "a usage count is missing"
       return call
   if reply.get("model") != model:
       call.status, call.reason = "unavailable", "the returned model differs"
       return call
   answers = reply.get("answers")
   if not isinstance(answers, dict) or any(
       not isinstance(answer, dict) for answer in answers.values()
   ):
       call.status, call.reason = "invalid", "the reply has the wrong shape"
       return call
   ```
   Keep the probability loop, then `return call`. Delete the old model and usage checks at the end. The model check moves up so that a reply from another model with a bad probability is `unavailable`, as source.md requires for any call served by a different id (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/source.md:102`).

3. Add `reserve_spend` as in attempt 2. Next to `call_jev`, add the constant `JEV_LIMIT = "the Jev spend limit is reached"` and this helper:
   ```python
   def send_jev(ctx: Ctx, conf: dict, requests: list) -> list[Call] | None:
       """Count the price, then send. None: the limit is reached and nothing was sent."""
       ready = all(os.environ.get(name) for name in JEV_VARS)  # else call_jev sends nothing
       if ready and not reserve_spend(ctx, conf, requests):
           return None
       with ThreadPoolExecutor(conf["settings"]["parallel_calls"]) as pool:
           return list(pool.map(lambda r: call_jev(conf, *r), requests))
   ```

4. In `cmd_probe`, build `state` and `question` as in attempt 2. Then use `jev = (send_jev(ctx, conf, [(state, question)]) or [Call("unavailable", JEV_LIMIT)])[0]`.

5. Add `jev_batches` and `jev_request` as in attempt 2, but start each batch at `len(description_text) // 4 + 1`.

6. Add `add_jev`. It adds one to `calls`. For each reported name it does `total[name] = total.get(name, 0) + value` on `attempt["jev_tokens"]`. It adds new ids to `attempt["jev_served"]`. It never fills in a missing name.

7. Add `jev_screen` as in attempt 2, with these points:
   - Send each round through `send_jev`. Test the result with `is None`, because an empty list is not a refusal.
   - On `None`, set `attempt["stop"] = True` and raise `Unfinished("unavailable", JEV_LIMIT)`. `cmd_measure` already saves the record and then stops.
   - Pass every call of the round to `add_jev` before raising for any `infra` or `unavailable` call.
   - Ask only the invalid batches again, once, and count them in `retries`. Then raise `Refused`.

8. In `new_attempt`, add `"input_total": None`. At the end of `finish_attempt`, only when `attempt["status"] in FINISHED`, set it to input plus cache write plus cache read plus `attempt.get("jev_tokens", {}).get("input", 0)`. Unfinished attempts keep their reported counts in `tokens` and `jev_tokens`.

9. Add `write_screen_replies`, `arm_jev` and `ARMS["jev"] = arm_jev` as in attempt 2. Right after `new_attempt()`, `arm_jev` sets `jev_tokens` to `{}` and `jev_served` to `[]`. For `s10k` it returns after the screen and sets `found` to `None`.

10. Update the rows of `test_jev_failures_are_recorded`. Let the fake return `state.jev["raw"]` unchanged when that key is set.
    - Keep `invalid`: 129 questions, probability 1.5, and the two wrong-shape bodies (`{"q0": 0.5}` and `[1]` as answers). Give those two bodies both counts and `"model": "jev-1.14.0"`.
    - Expect `unavailable`:
      - bodies `[1]` and `{}`, and raw `b""` and `b"<html>"`
      - answers without usage, and `usage: [1]`
      - a valid reply with only `input_tokens`
      - probability 1.5 without usage, and probability 1.5 from another model
    - Keep the timeout and the cut-off body as `infra`.

11. Add the arm tests:
    - **Carry over from attempt 2:** probe spend, threshold and judge input, spend total across `freeze --replace`, and `s10k`. In the `jev` fixture, replace `drop_usage` with a settable `usage` mapping.
    - **Packing:** keep the 128, 128, 44 case. With a 4,000-character description and the 300 long lines, expect batches of 91, 91, 91, 27. For each, `sum(map(len, state.values())) / 4 <= 24_000` on the state from `jev_request`.
    - **Failed calls**, each with `input_total is None`, `found is None`, no retry and no judge call:

      | reply | status | `jev_tokens` |
      |---|---|---|
      | timeout | `infra` | `{}` |
      | usage `{}` | `unavailable` | `{}` |
      | only `input_tokens` 1000 | `unavailable` | `{"input": 1000}` |
      | only `output_tokens` 7 | `unavailable` | `{"output": 7}` |

    - **Invalid twice with usage:** probability 1.5 for issue 10 gives status `invalid`, 2 calls, 1 retry, `jev_tokens` of `{"input": 2000, "output": 14}` and `input_total` 2000.
    - **Variable unset:** with `JEV_API_URL` removed, `measure` gives `infra` and `jev-spend.json` does not exist.

12. Run `uv run pytest tests/skills/test_issue_research_runner.py -q`, then `uv run ruff check` and `uv run ruff format --check` on both files. Search `run.py` for `call_jev(`: only its definition and `send_jev` should match.

**A body that is not JSON:** make it `unavailable`. The start state and attempt 2 record it as `infra`. The task and source.md say a reply without usage figures is `unavailable` and name no exception for its format (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/source.md:107`). HTTP errors, timeouts and cut-off bodies stay `infra`, because no complete reply arrived. Both statuses are asked again on a rerun, so no pair is lost. Both earlier answers were right on this.

**Where the first earlier answer (a) is wrong:**
- It gives an input total whenever any Jev input count was reported. If one of two requests times out, the other's count would look like the whole total.
- It treats a stop at the spend limit as "Jev was not asked", which gives a total of 0.
- It says the old long-line test does not prove the 24,000 limit. It does: 128 such lines would come to 32,128 and fail that test. What the test misses is the description.

**Where the second earlier answer (b) is weak:** I found no error in its Jev logic, and steps 3, 5 and 8 follow it. Its separate `jev_outcome` function is not needed. Both answers leave the model check after the probability check, which step 2 corrects.

Not checked: I only read the code and ran no tests, so the expected numbers are worked out by hand. One risk is left alone because it belongs to Task 5: a Claude call that hits its turn limit is marked `invalid` even without usage, so a finished total could be too low. Task 9's scorer must read an `input_total` of `None` as "not measured".

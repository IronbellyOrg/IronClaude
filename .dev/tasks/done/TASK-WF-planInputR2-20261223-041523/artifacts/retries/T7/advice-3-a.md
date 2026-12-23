model: claude-opus-5-5 family: claude rung: top launch: opus

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T7.AC1 | Not missed: met at `/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/review-2.md:4`. Its long-line test never proves that the 24,000 limit is what splits the batches (`/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/attempt-2.diff:313-316`). | Rebuild the packing, the flag rule and the screen replies as they were. Make the long-line test assert the exact batch sizes. |
| T7.AC2 | The reviewer marked it met, but both open findings are about missing usage. The usage check is skipped for an empty or non-object reply (`/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/attempt-2.diff:21`), and a test row fixed that wrong result in place (`/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/attempt-2.diff:249`). The totals start at zero for both names, so an unreported count is stored as 0 (`/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/attempt-2.diff:143`). | Check usage first with no exception. Start `jev_tokens` empty and add only reported names. Test partial, empty, non-object and non-JSON replies. |
| T7.AC3 | Not missed: met at `/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/review-2.md:6`. Attempt 1 left the probe question out of the total (`/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/review-1.md:8`); attempt 2 fixed that. | Keep the behaviour. Send the probe and the arm through one helper that reserves the price before sending. |
| T7.AC4 | Not missed: met at `/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/review-2.md:7`. The total still reads a missing Jev count as 0 (`/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/attempt-2.diff:72`). | Keep the separate `jev_tokens` and the sum. Set `input_total` to `None` when Jev was asked but reported no input count. |
| T7.AC5 | Not missed: met at `/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T7/review-2.md:8`. | None. |

differs-by: The usage check is the unconditional first decision on every completed reply, whatever its shape. Attempt 1 checked the shape first, and attempt 2 exempted empty and non-object replies.

steps:
1. Work only in `/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/issues/1104/research/run.py` and `/home/coder/workspaces/worktrees/IronClaude/issue-1104/tests/skills/test_issue_research_runner.py`. Reuse the parts of attempt-2.diff that the steps below do not change.

2. In `call_jev`, separate sending from parsing.
   - Keep `http_post` in the existing `try`, with the same `infra` results for HTTP errors, timeouts and cut-off bodies.
   - Parse afterwards: `try: reply = json.loads(raw)`, `except ValueError: reply = None`. A completed reply that is not JSON has no usage either, so it must reach the usage check.

3. Still in `call_jev`, apply the checks in this order.
   - Build `shape` and `call.tokens` as attempt 2 did.
   - Use `if len(call.tokens) != 2:` with no `shape and`. Set `unavailable` with "a usage count is missing" and return.
   - Then check the answers' shape (`invalid`), each probability (`invalid`) and the returned model (`unavailable`).
   - Delete the old usage check at the end of the function.

4. Put `reserve_spend` (as in attempt 2) next to `call_jev`, and add `ask_jev(ctx, conf, requests) -> list[Call] | None`.
   - If both `JEV_VARS` are set and `reserve_spend` returns false, return `None` and send nothing.
   - Otherwise run `call_jev` over the requests in a `ThreadPoolExecutor` of `parallel_calls`.
   - With a variable unset, `call_jev` sends nothing, so nothing is added to the total.

5. In `cmd_probe`, replace the direct Jev call with `ask_jev(ctx, conf, [(state, question)])`. Use its first result, or `Call("unavailable", "the Jev spend limit is reached")` when it returns `None`.

6. Add `jev_batches` and `jev_request` as in attempt 2.

7. Add `add_jev`. It counts the call, then does `total = attempt.setdefault("jev_tokens", {})`, even when nothing was reported. For each reported name it does `total[name] = total.get(name, 0) + value`. Keep `jev_served`.

8. Add `jev_screen` as in attempt 2, but send each round through `ask_jev`.
   - On `None`, set `attempt["stop"] = True` and raise `Unfinished("unavailable", "the Jev spend limit is reached")`.
   - Record all calls with `add_jev` before raising for `infra` or `unavailable`.
   - Retry only the invalid batches, once, then raise `Refused`.

9. Add `write_screen_replies`, `arm_jev` and `ARMS["jev"] = arm_jev` as in attempt 2. `s10k` stops after the screen with `found` set to `None`. The unchanged scripts already accept an empty shortlist.

10. In `cmd_measure`, keep the start-state code that saves the record and then raises `Stop` when `attempt["stop"]` is set. If the start state lacks it, add it.

11. In `finish_attempt`, set the input total from reported counts only:
    ```python
    jev = attempt.get("jev_tokens", {"input": 0})  # absent: Jev was not asked
    claude = sum(attempt["tokens"][n] for n in ("input", "cache_write", "cache_read"))
    attempt["input_total"] = claude + jev["input"] if "input" in jev else None
    ```

12. Update the `test_jev_failures_are_recorded` rows.
    - Add `USAGE` to the two bad-answer rows that should stay `invalid`, as attempt 2 did.
    - Expect `unavailable` for bodies `[1]`, `{}` and `None`, for the two bad-answer bodies without usage, and for a bad probability without usage.
    - Let the fake return raw bytes through a `raw` key, and expect `unavailable` for `b""` and `b"<html>"`. Keep `cut_off` as `infra`.

13. Restore attempt 2's Jev tests for the probe spend, threshold and judge input, spend total across a new freeze, and `s10k`. Make these changes:
    - In the packing test, assert that the long lines give batch sizes `[95, 95, 95, 15]`.
    - Replace the fixture's `drop_usage` with a settable `usage` dictionary.
    - Test the four failures below, each with `found is None` and no judge call.

    | failure | status | `jev_tokens` | `input_total` |
    |---|---|---|---|
    | timeout | `infra` | `{}` | `None` |
    | usage `{}` | `unavailable` | `{}` | `None` |
    | only `input_tokens` 1000 | `unavailable` | `{"input": 1000}` | 1000 |
    | only `output_tokens` 7 | `unavailable` | `{"output": 7}` | `None` |

14. Add two short tests.
    - Probability 1.5 with full usage gives status `invalid`, 2 calls, 1 retry and `jev_tokens` of `{"input": 2000, "output": 14}`.
    - `measure` with `JEV_API_URL` unset gives `infra` and creates no `jev-spend.json`.

15. Run `uv run pytest tests/skills/test_issue_research_runner.py -v` and `uv run ruff check .dev/issues/1104/research tests/skills/test_issue_research_runner.py`. This advice comes from reading only; I ran no tests. Task 9's scorer must treat an `input_total` of `None` as not measured.

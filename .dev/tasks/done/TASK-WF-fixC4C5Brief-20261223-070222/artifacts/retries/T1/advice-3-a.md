model: claude-opus-5-5 family: claude rung: top launch: opus

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Met (review-2.md:7). The own-result rule is at attempt-2.diff:157-162 and Orca's three notices are at attempt-2.diff:78-82. | Keep the rule. Run the new tests on the unchanged code too, and replace `t1-before.log` with that output (step 6). |
| T1.AC2 | Unmet (review-2.md:14). At attempt-2.diff:165-168 a reply id is remembered only when it closes a question. A reply read while nothing is open is forgotten, and its second showing closes a newer question. The only "reply before the ask" test shows the reply once (attempt-2.diff:342). Two more holes have the same cause. (a) `--all` and `--peek` results are never looked at (attempt-2.diff:150-151), yet a peek leaves the message unread (src/superclaude/cli/sweep/inbox_source.py:4-5). So peek, ask, ordinary check closes a question newer than the reply. (b) The ask is added to `waiting` (attempt-2.diff:161-162) before replies in the same result are read (attempt-2.diff:163-164). So for `check && ask` in one command, an old reply printed above the receipt closes the new question. | At the first sight of a reply id, in any check result, store the set of questions waiting at that moment. Only those questions can ever be answered by that id (steps 1 to 3). |
| T1.AC3 | Met, as changed by the run's instruction (review-2.md:9). The background notice counts as "sent" with or without `--wait` (attempt-2.diff:70-74), and a plain own result still answers (attempt-2.diff:158-160). | No change. Do not add a `--wait` test to the code. |
| T1.AC4 | Met (review-2.md:10). Reply text is checked only against Orca's notices (attempt-2.diff:112-116), with a test at attempt-2.diff:316. | No change. Do not apply `_PENDING_RESULT` to reply text. |
| T1.AC5 | Met (review-2.md:11). `_settled_by` reads the shared function for dispatch asks only (attempt-2.diff:29-30), with a test at attempt-2.diff:205-229. | No change. The function still returns tool use id to record uuid, so the fix reaches `_settled_by` by itself. |
| T1.AC6 | Met (review-2.md:12). The free tests passed (extras-2.log:3) and lint passed (extras-2.log:1). | Keep all signatures. Rerun the three test folders and lint after the change. |

differs-by: Which questions a reply may answer is fixed when its id is first seen in any check result (`--all`, `--peek` and failed ones included), not worked out from the questions open when an ordinary check shows it.

steps:
1. Edit only `_bash_answers` and the descriptions in `/home/coder/workspaces/worktrees/IronClaude/issue-1332/src/superclaude/cli/sweep/asks.py`. Replace the set `checks` with `checks: dict[str, bool] = {}`. For every `orchestration check` command store `checks[tid] = not _OLD_MESSAGES.search(command)`, so `--all` and `--peek` checks are recorded but may not answer. Replace `used` with `can_answer: dict[str, set[str]] = {}`, commented "reply id -> asks waiting when it was first seen".
2. In the result branch, before the existing `if tid in asked:` block, register replies printed above the ask's own receipt:
   ```python
   sent = _SENT.search(text)
   if tid in asked and tid in checks and sent:
       # printed above the receipt: read before this question went out
       for mid in _reply_ids(text[: sent.start()]):
           can_answer.setdefault(mid, set(waiting))
   ```
   Use `sent` in the existing block in place of its two `_SENT.search(text)` calls. Its logic stays the same.
3. Replace the reply loop with this. The `setdefault` must run for every check result, before any test of whether a question is open:
   ```python
   if tid in checks:
       for mid in _reply_ids(text):
           open_asks = can_answer.setdefault(mid, set(waiting)) - answered.keys()
           if checks[tid] and not b.get("is_error") and open_asks:
               can_answer[mid] = set()  # one reply answers once
               answered[max(open_asks, key=asked.__getitem__)] = record["uuid"]
   ```
   Do not simply mark an id as used when `--peek` or `--all` shows it. A reply peeked at after the question must still answer it when an ordinary check delivers it.
4. Update the `_bash_answers` docstring and the module's opening description. Say that a reply counts only for questions already out when it was first seen, and that it answers once. Keep the wording that fixed the earlier findings: a failure does not answer, and a failed ask never gets a reply.
5. Add tests to `/home/coder/workspaces/worktrees/IronClaude/issue-1332/tests/sweep/test_asks.py` with the existing helpers (`_sent`, `_checked`, `_open`, `REPLY`, `RECEIPT`, `CHECK`, `ORCA_ASK`):
   - Seen before the ask: for each first command `CHECK`, `CHECK + " --peek"` and `CHECK + " --all"`, the records check(`REPLY`), sent ask, ordinary check(`REPLY`) leave `["toolu_X"]`. In the same test, a further ordinary check holding `REPLY` plus a new reply `msg_3` gives `[]`.
   - Seen between two asks: sent `toolu_1`, `--peek` check(`REPLY`), sent `toolu_2`. Assert both are listed. Then an ordinary check(`REPLY`) leaves `["toolu_2"]`.
   - One command doing both: `CHECK + " && " + ORCA_ASK` with result `REPLY + "\n" + RECEIPT` stays listed. `ORCA_ASK + " && " + CHECK` is still listed with `RECEIPT` alone, and is gone with `RECEIPT + "\n" + REPLY`.
   - Leave the existing tests as they are.
6. Refresh the evidence in `/home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-fixC4C5Brief-20261223-070222/artifacts/`. Export `src` at the start commit (review-2.md:1) to a new temporary folder and put that `src` first on `PYTHONPATH`. Confirm that `superclaude.__file__` points there, then run `uv run pytest tests/sweep/test_asks.py tests/asks/test_decision_cursor.py -p no:cacheprovider` into `t1-before.log`. Every new test function must fail there. Do not use `git stash` or overwrite the working files.
7. On the changed code run `uv run pytest tests/sweep tests/asks tests/paid -q -p no:cacheprovider` into `t1-after.log`, then `uv run ruff check src/superclaude/cli`. Do not use `--paid-run`.
8. Report these limits and do not fix them here:
   - "First seen" covers only the records passed in, so a reply first shown before the transcript tail, or in an earlier read by the ledger's forward reader, looks new.
   - An `ask --wait` whose own result is Orca's give-up text still settles the ask, because the plan's exceptions for the own result do not list it.
   - An ask and a check chained in one command, both with `--json`, stay open, because two JSON documents together do not parse.
   - This advice comes from reading the code. No test was run.

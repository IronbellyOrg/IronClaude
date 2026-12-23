model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no GPT launch path on this install

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Met: `review-2.md:7`. Two rare inputs could still close an unanswered question. (a) The notice filter needs the whole sentence (`attempt-2.diff:112-116`), so an Orca notice cut off by Claude Code's large-output preview counts as a reply. (b) A JSON message with no body becomes the text "None" and counts too (`attempt-2.diff:108`). | Do not count the last plain message of a result that starts with `<persisted-output>`. Count a JSON reply only when its body is a string. Keep the existing tests. |
| T1.AC2 | Missed: `review-2.md:14`. The code skips a reply when no question is open, before it stores the id (`attempt-2.diff:164-169`). The same reply shown again then closes a newer question. Repeats are normal: a delivery is "replayed until `--ack`" (`src/superclaude/core/WORKER-CONTRACT.md:141`). Two more routes have the same fault. Ids seen in `--all` or `--peek` results are never remembered (`attempt-2.diff:150-151`). In one command that runs `check` and then `ask`, the ask is marked waiting before the older reply is read (`attempt-2.diff:157-169`). | When an id first appears in any check result, store which asks were waiting then. Only those asks can ever be answered by it. Read the check part of a result before the ask part. |
| T1.AC3 | Met as changed by the run instruction: `review-2.md:9`. A background notice never answers, with or without `--wait` (`attempt-2.diff:70-74`). | No change. Do not bring back a `--wait` exception. |
| T1.AC4 | Met: `review-2.md:10`. The pending-result pattern is not applied to reply text (`attempt-2.diff:112-116`), and a test covers it (`attempt-2.diff:316`). | No change. |
| T1.AC5 | Met: `review-2.md:11`, `attempt-2.diff:29-30`. | No change in `decision_ingest.py`: it calls the shared function, so it gets the fix. |
| T1.AC6 | Met: `review-2.md:12`, `extras-2.log:3`. | Keep all signatures and rerun the three test folders. |

differs-by: A reply can answer only the asks that were already waiting when its message id first appeared in any check result, instead of whichever ask is open when the reply is read.

steps:
1. Edit only `_reply_ids`, `_bash_answers` and the descriptions in `/home/coder/workspaces/worktrees/IronClaude/issue-1332/src/superclaude/cli/sweep/asks.py`, plus the tests. Keep the rest of attempt 2.
2. Add `_MSG_ID = re.compile(r"\bmsg_\w+")`. Make `checks` a dictionary that holds every `orchestration check` command: `checks[tid] = not _OLD_MESSAGES.search(command)`. True means an ordinary check.
3. Replace `used` with `could_answer: dict[str, set[str]] = {}`. Put this block before the `if tid in asked:` block, and delete the old reply loop:
   ```python
   if tid in checks:
       open_now = waiting - answered.keys()
       for mid in _MSG_ID.findall(text):
           could_answer.setdefault(mid, open_now)
       if checks[tid] and not b.get("is_error"):
           for mid in _reply_ids(text):
               still = could_answer.get(mid, set()) - answered.keys()
               if still:
                   answered[max(still, key=asked.__getitem__)] = record["uuid"]
                   could_answer[mid] = set()
   ```
   Ids are stored for `--all`, `--peek`, failed and cut results too, but only an ordinary, successful check settles anything. A message without a `msg_` id never settles.
4. In `_reply_ids`, plain branch: if `text.lstrip().startswith("<persisted-output>")`, drop the last entry of `found`, with a one-line comment that the preview may cut it. In the JSON branch, also require `isinstance(m.get("body"), str)`.
5. Update the module description and the `_bash_answers` description to say that a reply answers the latest ask still open among those already out when the reply was first seen, once. Two earlier blocking findings were about descriptions that did not match the code, so compare each sentence with the code.
6. Add these tests to `/home/coder/workspaces/worktrees/IronClaude/issue-1332/tests/sweep/test_asks.py`:
   - check(reply), sent ask, check(same reply): still listed. Run it for plain and JSON.
   - `--peek` check(reply), sent ask, ordinary check(same reply): still listed. Repeat with `--all`.
   - Sent ask, `--peek` check(reply): still listed. Then ordinary check(same reply): gone.
   - Sent ask 1, `--peek` check(reply), sent ask 2, ordinary check(same reply): only ask 2 is listed.
   - One Bash command running `check` then `ask`, whose result holds an old reply and then the send receipt: still listed, also after that reply is repeated. A later check with a new reply id: gone.
   - Sent ask, then a `<persisted-output>` plain result whose last message is a notice cut before its known sentence: still listed. With a complete reply before that cut message: gone.
   - Sent ask, then a JSON `Re: Question` message without an id, and one without a body: still listed.
7. Run the new tests against the source files as they were at the start commit `ab05727ba1868cb063a23b8b712e8b10597a321e`, without a bare `git stash`. Save the output of all Task 1 tests in `/home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-fixC4C5Brief-20261223-070222/artifacts/t1-before.log`. Each new test must fail there.
8. Run `uv run pytest tests/sweep tests/asks tests/paid -q -p no:cacheprovider` with no paid flag, save it as `t1-after.log` in the same folder, then run `uv run ruff check src/superclaude/cli`.

Not checked: I ran no tests, and the code above is untested. Remaining risks:
- With two questions open, a late reply to the older one still closes the newer one, because the plan's rule matches by order and not by thread.
- A reply first seen before the part of the transcript being read cannot be remembered.
- A reply printed by the same command that sent the ask leaves that question open, which is the safe side.

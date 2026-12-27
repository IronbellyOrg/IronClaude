model: gpt-6.1-sol family: gpt rung: T1 launch: sonnet family-fallback: no GPT spawn path; owner ruling keeps retry advisers on sonnet

outcome: ready

The review finding is supported. The entry builder copies the served model name and the reply identifier into the entry as it reads them, and the row check rejects a text that is empty or only spaces. Only those two fields need a tidy-up step.

`P` below is `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10Request-20261227-163514`. `F` is `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove`.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Not missed; met (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10Request-20261227-163514/artifacts/retries/T1/review-2.md:4). | None. Keep the test. |
| T1.AC2 | Not missed; met (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10Request-20261227-163514/artifacts/retries/T1/review-2.md:5). | None. Keep the counter guard where counters are read. The row check accepts negative whole numbers (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:31-33), so it cannot replace that guard. |
| T1.AC3 | Not missed; met (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10Request-20261227-163514/artifacts/retries/T1/review-2.md:6). | None. A blank identifier now also becomes null. |
| T1.AC4 | Not missed; met (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10Request-20261227-163514/artifacts/retries/T1/review-2.md:7). | None to the choice of name. A chosen name that is blank is stored as null, never as the requested model. |
| T1.AC5 | Not missed; met (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10Request-20261227-163514/artifacts/retries/T1/review-2.md:8). | None. |
| T1.AC6 | The identifier is taken if it is any string (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10Request-20261227-163514/artifacts/retries/T1/attempt-2.md:70-71). The served name is taken as logged (same file:87-88, 96). Both go out unchanged (same file:96, 99). The row check rejects blank text for both (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:36-38, 257, 262). The row test writes only a normal entry and one with nothing found (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10Request-20261227-163514/artifacts/retries/T1/attempt-2.md:195-198). The test helper also silently drops an empty identifier (same file:125). | One step over the finished entry turns a blank served name or reply identifier into null. One test covers both. |
| T1.AC7 | Not missed; met (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10Request-20261227-163514/artifacts/retries/T1/review-2.md:10). | Save the new failing and passing runs beside the old ones. |

differs-by: the entry is built first, then one step matches its two optional text fields to the row check's blank-text rule. No guard is added where each field is read, and `formats.py` does not change.

steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py`, change the helper's `if message_id else {}` to `if message_id is not None else {}`. Without this, the empty-identifier case tests nothing.
2. Add this one test to the same file, before touching the code:
   ```python
   @pytest.mark.parametrize("blank", ["", "  "])
   def test_a_blank_identifier_or_served_name_is_null_and_the_row_is_written(tmp_path, blank):
       found = entry(attempt(tmp_path, stream(message_id=blank), log=served() + served(blank)))
       assert (found["reply_id"], found["served_model"]) == (None, None)
       row = baseline().records()[1][0]
       formats.write_records(tmp_path / "rows.jsonl", "ftd-repeat-row/1", [{**row, "calls": [found]}])
   ```
3. Run `uv run pytest /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py -q`. Both new cases must fail. Save the run as `P/artifacts/t1-red-2.md`.
4. In `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py`, have `attempt_entry` assign its dictionary to `entry` instead of returning it directly, then add:
   ```python
   # the row check takes no blank text: a served name or an identifier with nothing in it is unknown
   for key in ("served_model", "reply_id"):
       entry[key] = entry[key] if (entry[key] or "").strip() else None
   return entry
   ```
5. Change nothing else in the entry:
   - Step, ask and requested model come from the caller, so a bad one should still fail the row check.
   - The attempt number comes from the folder name (/home/coder/workspaces/worktrees/IronClaude/issue-1671/src/superclaude/cli/review/decide/eval/runner_supervisor.py:563).
   - The seconds are written by the supervisor as a rounded number (same file:711).
6. Keep the coordinator's rule for choosing the served name as it is. If the first differing line has no name, the result is null, even when a later line names another model.
7. Run `uv run pytest /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove -q -p no:cacheprovider` and `uv run ruff check /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove`. Save the passing run as `P/artifacts/t1-green-3.md`.

I ran nothing, and I left the non-blocking note about how the stream is split into lines alone. One untested edge remains: a reply identifier containing half of a two-part Unicode character would pass the row check but fail when the file is written (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:396). A real program is very unlikely to send one, so I added no handling.

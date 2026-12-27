pick: advice-3-b.md; runner-up: none; reason: only passing answer
## Task 1: Turn a saved attempt into a call entry

Acceptance criteria:
- A stream with 2 plain and 5,000 cached input tokens gives counters that add to 5,002 input.
- A stream with no usage, or with one counter absent or not a whole number of 0 or more, gives null for that counter and never 0.
- A stream with no `assistant` message identifier gives a null `reply_id`; an attempt with no stream file gives null counters and identifier.
- The served model is null when `proxy.log` has no served line, also when the stream names a model.
- An attempt without `complete.json`, with only `stdout.jsonl.part`, gives an entry with `timed_out` false, `seconds` null and what the partial stream holds.
- Each returned entry passes the `_CALL` check inside a repeat row written with `formats.write_records`.
- `./artifacts/t1-red.md` and `./artifacts/t1-green.md` hold the failing and passing runs.

Steps:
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

differs-by: the entry is built first, then one step matches its two optional text fields to the row check's blank-text rule. No guard is added where each field is read, and `formats.py` does not change.

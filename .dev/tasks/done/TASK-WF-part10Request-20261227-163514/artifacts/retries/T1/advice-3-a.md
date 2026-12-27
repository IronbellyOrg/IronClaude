model: claude-opus-5-6 family: claude rung: top launch: sonnet

outcome: ready

Both earlier attempts copied two texts into the entry without checking that a row can hold them: the reply identifier and the served model name. Attempt 1's review recorded the empty served name only as a note (`notes.md:2`). Attempt 2 changed only the two file descriptions (`approach-2.md:5`). The finding is supported by the code, so there is nothing to dispute.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Not missed, met (`review-2.md:4`). | None. |
| T1.AC2 | Not missed, met (`review-2.md:5`). | None. |
| T1.AC3 | Met for an absent identifier (`review-2.md:6`), but any text is accepted, including a blank one (`attempt-2.md:70-71`). | Keep an identifier only if a row can hold and write it, else null. |
| T1.AC4 | Not missed, met (`review-2.md:7`). | Keep null when there is no served line. |
| T1.AC5 | Not missed, met (`review-2.md:8`). | None. |
| T1.AC6 | Unmet (`review-2.md:9`, `review-2.md:11`). Raw texts go into the entry (`attempt-2.md:71`, `attempt-2.md:96`), and the only row test uses good values (`attempt-2.md:195-198`). | One small helper for both texts, plus one test that writes the rows. |
| T1.AC7 | Not missed, met (`review-2.md:10`). | Save new failing and passing runs for the new test. |

differs-by: one rule, "can a row hold and write this text?", applied to both texts taken from files. It covers blank texts and also a half of a two-part character code (a "lone surrogate", such as `\ud800` in the stream's JSON). The row check accepts that value, but the file write then crashes (`/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:394-396`).

**Every field of the entry**

`formats.py` below is `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py`.

| Field | Can a bad value reach it? |
|---|---|
| reply identifier | Yes: blank or lone surrogate. Fixed by step 2. |
| served model | Yes: a served line with no name, or only unusual white space (`/home/coder/workspaces/worktrees/IronClaude/issue-1671/src/superclaude/cli/review/decide/eval/evidence.py:54-56`). Fixed by step 2. |
| four token counters | No. Anything but a whole number of 0 or more is already null (`attempt-2.md:74-75`). |
| seconds, time-limit flag | No. The supervisor writes a rounded number (`/home/coder/workspaces/worktrees/IronClaude/issue-1671/src/superclaude/cli/review/decide/eval/runner_supervisor.py:710-717`). The flag is always true or false (`attempt-2.md:79`). |
| attempt number | No. The supervisor numbers folders from 1 (`runner_supervisor.py:492` and `:563`, same folder as above). |
| step, ask, requested model | These are the caller's own arguments. A wrong one should fail at the write (`formats.py:250-256`), so do not turn it into null. |

steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py`, first change the `stream()` helper from `if message_id else {}` to `if message_id is not None else {}`. Without this, an empty identifier is silently left out of the stream (`attempt-2.md:125`) and the test proves nothing. Then add:
   ```python
   @pytest.mark.parametrize(
       ("message_id", "log", "served_model"),
       [
           ("", served(""), None),
           ("  ", served() + served("\x0c"), None),
           ("\ud800", served("") + served("other"), "other"),
       ],
   )
   def test_a_blank_or_unwritable_name_is_null_and_the_row_is_written(tmp_path, message_id, log, served_model):
       found = entry(attempt(tmp_path, stream(message_id=message_id), log=log))
       assert (found["reply_id"], found["served_model"]) == (None, served_model)
       row = baseline().records()[1][0]
       formats.write_records(tmp_path / "rows.jsonl", "ftd-repeat-row/1", [{**row, "calls": [found]}])
   ```
   Run the tests before touching the code and save the failing run as `./artifacts/t1-red-2.md`. All three new cases should fail.
2. In `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py`:
   - Add the helper:
     ```python
     def _name(value):
         """`value` if a row can hold and write it (not blank, no lone surrogate), else null."""
         if isinstance(value, str) and value.strip() and value.encode(errors="replace").decode() == value:
             return value
         return None
     ```
   - In `_counted`, replace the identifier test and assignment with:
     ```python
     if event.get("type") == "assistant" and isinstance(message, dict):
         reply_id = _name(message.get("id")) or reply_id
     ```
   - In `attempt_entry`, set the served model with:
     ```python
     "served_model": next(filter(_name, differing), None) if differing else (model if lines else None),
     ```
     Keep the `differing` list unfiltered. A blank line beside a good one must give null, not the requested model. A blank line beside another model's name gives that name, which matches the coordinator's "first served name that differs".
3. Run `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider` and `uv run ruff check .dev/eval-workspaces/exp-find-then-disprove`. Save the passing run as `./artifacts/t1-green-3.md`. Do not overwrite the earlier run files.
4. Do not change anything under `ftd/` except `calls.py`. Leave the line-splitting note (`review-2.md:12`) unfixed and recorded.

The files I cite by short name are in `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10Request-20261227-163514/artifacts/retries/T1/`: `attempt-2.md`, `review-2.md`, `approach-2.md` and `notes.md`.

I ran nothing, so the expected failures and passes are from reading the code. One risk remains from the unfixed note: if the real program writes a rare line-break character (U+2028) unescaped inside a reply, that line is split and all four token counts become null. The fix is `.split("\n")` instead of `.splitlines()`, if the coordinator wants it in scope.

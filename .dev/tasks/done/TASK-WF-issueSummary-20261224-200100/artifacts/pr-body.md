A background job notice no longer turns one worker question into two in the three reported cases, and two more ways of collecting an answer now settle their question.

Refs IronbellyOrg/IronClaude#1700

## What changes

- A question file written around a background job notice is joined with the question that names it.
- The decision ledger records one question when a job notice sits between a question and its printed copy. Its saved position file gains one field per shell question (`hides_copy`).
- A question command's own output settles the question only when it holds an answer: empty output, a timeout, a receipt, a failure or an Orca notice leaves it open.
- An answer read from a finished background job's output file (a whole `Read` or `cat`, exit code 0) settles the question.
- The output of `ask --resume msg_<id>` settles the question that was sent under that id.

## Still open

- A printed question is recorded twice when it is read before the shell command it repeats, or when a question file and its command are read in separate passes.
- A question command that printed nothing is not settled by a later check reply; it stays open.
- A later check reply is not compared with an answer that a resume returned.
- A shell question saved before this change has no `hides_copy` field, so its printed copy can be recorded once more after the upgrade.

## Merge order

Issue 1685 changes the same folder and had not merged when this was tested (commit 8fdfc4e95), so whichever of the two changes merges second must run `tests/sweep` and `tests/asks` with both changes in.

## Testing

New tests in `tests/sweep/test_asks.py` and `tests/asks/test_decision_cursor.py` were run before and after each change.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

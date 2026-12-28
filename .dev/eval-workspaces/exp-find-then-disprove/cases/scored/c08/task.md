# Task

Keep the summary file's permissions when the list is added

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py`, `_atomic_write` (called only by `cmd_append`) writes through a `mkstemp` file, which is owner-only, and moves it over the summary. Copy the target's permission bits to the temporary file with `shutil.copymode` before `os.replace`. Add a test to `tests/skills/test_issue_allowed_files.py`. Source: "Adding the list to an issue summary sets that file's permissions to owner-only".

Constraints:
- Change code, text and tests only. Run no model eval, no `eval_allowed_files.py run` without `--dry-run`, and no other paid model call.
- The study folder `.dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407/` is read only: do not edit, re-lock or re-score anything in it. Its lock check failing after this change is expected.
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`. Never edit or stage `.claude/`, never run `superclaude install` and never copy files into `~/.claude`.
- Do not change `src/superclaude/agents/issue-allowed-files.md` (its body is pinned by a hash) or `src/superclaude/skills/sc-issue-protocol/refs/allowed-files.md`.

Acceptance criteria:
- After `append`, a summary that had mode `0o644` or `0o640` still has that mode; the test fails without the change.
- A refused or failed `append` still writes nothing and leaves no temporary file.

# Task

Replace the whole-file handed-off filter with adjacency-only removal

Covers: REQ-1612001

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`, function `cmd_append` (lines 554 to 592 before the change): delete the list comprehension that follows `record = _handed_off_lines(Path(args.criteria))` (lines 578 to 583), which drops every line equal to `_HANDED_HEADER` or matching `_HANDED_LINE` across the whole target. In the `if blocks:` branch, build the set of line indexes to drop from each `(start, end)` pair of `find_blocks(lines)`: the block lines themselves plus the contiguous run of lines starting at `end + 1` whose text (after `rstrip("\r\n")`) equals `_HANDED_HEADER` or matches `_HANDED_LINE`, stopping at the first line that is neither. Skip a line when its index is in that set, and keep the existing rule that the new block is written where the first old block stood. Leave the `else` branch (no block in the target) removing nothing. Keep `record = _handed_off_lines(...)` and the insertion of `_HANDED_HEADER` and the carried records directly after the new block. `find_blocks` already ignores fenced code, so fenced text is never adjacent to a block. The only callers are `build_parser` (`append.set_defaults(func=cmd_append)`) and `main` (`args.func(args)`); neither changes.

Constraints:
- The only product file changed is `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`; the only test file changed is `tests/skills/test_issue_criteria.py`. The development copy under `.claude/` is refreshed by `make sync-dev` and is never staged or edited by hand.
- `_handed_off_lines`, `_HANDED_HEADER`, `_HANDED_LINE`, the record format and the JSON summary printed by `append` (`status`, `items`, `replaced`, and `handed_off` when a record is carried) stay unchanged.

Acceptance criteria:
- Running `append` with a source that has no records on a target holding a fenced handed-off example and an unrelated record leaves both lines in the file, and the printed summary keeps its keys `status`, `items`, `replaced` (and `handed_off` only when a record is carried).
- `_handed_off_lines`, `_HANDED_HEADER`, `_HANDED_LINE`, `render_block`, `find_blocks` and `check_block` are unchanged, and `build_parser` and `main` are not edited.

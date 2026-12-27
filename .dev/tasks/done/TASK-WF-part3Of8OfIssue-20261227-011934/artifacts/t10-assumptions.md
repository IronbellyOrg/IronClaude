# Task 10: the four assumptions about GitHub (section 8 of the design)

Counted from the saved files of the last run with `/tmp/ic1673/p9/assume.py` (local reads only).

| Assumption | Mark | Items checked | What the rule asks |
|---|---|---|---|
| The issue timeline gives dated assigned, unassigned, closed, reopened and cross-referenced events | confirmed | issues 842, 599, 1387 (`t10-hand-check.md`): 18 of 18 facts agree | the three compared cases agree |
| The last edit time of an issue's and a pull request's text can be read | confirmed | issues: 109 edited (326, 331, 339 among them), 271 never edited (289, 290, 313); pull requests: 149 edited (378, 457, 479), 449 never edited (353, 373, 385) | 3 edited and 3 never edited, at least one issue and one pull request among the edited |
| The commits and per-commit files of a pull request closed without a merge can still be read | confirmed | pull requests 439, 464, 1761, 1850, 1933 (`t7-trial-unmerged.md`): 5 of 5 came back | every tried one came back, at least 3 tried |
| A long commit list or file list can be shown complete | not confirmed | the 14 trial lists (folders `raw/trial-*`): 2 with more than 100 entries read complete (105 and 192 entries), 0 incomplete | 3 or more of the first kind and none of the second |

## The event types of the first assumption

Seen in the three cases: `assigned`, `closed`, `cross-referenced`. Not seen, so not tested by the hand check: `unassigned`, `reopened`.

## The long-list assumption

A list that GitHub cuts short without a sign cannot be told apart from a complete one in this part.

The fallback of the design's table now applies: the collector's own rule per item (a list that stops on a page limit is marked incomplete and treated as unreadable, never as empty). No saved value is changed. The numbers:

| Number | Value |
|---|---|
| lines of `prs.jsonl` whose `text_last_edited` is `null` | 0 |
| lines of `cases.jsonl` whose `text_edited_after_t` is `null` | 0 |
| trial lists marked incomplete | 0 |

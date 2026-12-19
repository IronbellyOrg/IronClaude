# Description given to /sc:issue --create

Raise the issue watcher's daily claim cap from 6 to 50 launches per rolling 24 hours (owner decision in chat, 2026-12-01).

Context. The watcher (`superclaude issue-watch run-all`, run every minute by cron) stops launching claim sessions after `DAY_CAP = 6` launches in a rolling 24 hours (`src/superclaude/cli/issue_watch/cycle.py` line 36; `record.DAY_CAP_WINDOW` = 24 hours in `src/superclaude/cli/issue_watch/record.py`; counted by `day_cap_count`). On 2026-12-01 it launched six claims between 05:11 and 05:25 UTC (issues 590, 755, 771, 774, 790, 816) and from then on skipped every other approved issue with the decision reason `day_cap` (about 195 such decisions in the audit log `~/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl`, for issues such as 792, 819, 837 and 409). The next slot would only free at 05:11 UTC the next day. The owner decided to raise the cap to 50.

What to do. Change the constant to 50 and update everything that states or tests the number 6: the watcher designs and docs that name the cap (search `docs/designs/` for "day cap" and "6"), the tests in `tests/` that pin it (search for `DAY_CAP`, `day_cap`), and the status output that prints "day cap used". Keep the cap itself, its rolling 24 hour window and the `day_cap` skip; only the number changes. Do not change how launches are counted (that is a separate bug, filed as the "blocked claim counts as a launch" issue).

Related: 770 and 772 (watcher hand off and stage flow), 816 (W8: alert after three bad cycles), 819 and 820 (watcher follow-ups), 534 (follow-ups of the read-only sweep).

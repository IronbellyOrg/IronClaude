| # | Finding | Verdict (KEEP / DROP / LINE-OFF) | What you saw (one sentence, with the line number) | Correct range if LINE-OFF |
|---|---|---|---|---|
| 1 | F1 | KEEP | Line 92 is Task 5's `fit_budget` step 1, which drops worktree rows from the end until `rest_bytes` plus the document fits `limit`. | |
| 2 | F1 | KEEP | Line 97 contains "drops every row" ("A second fixture whose `rest_bytes` alone exceeds the budget drops every row"). | |
| 3 | F1 | KEEP | Line 162 contains the quote ("keeps `progress` rows for the first worktrees") in Task 9's 100 x 235 x about 86 B fixture check. | |
| 4 | F1 | KEEP | source.md 205 gives step (1), which drops `progress.worktrees[]` rows from the end, and the 1.75 MiB budget. | |
| 5 | F1 | KEEP | source.md 401 (D-002) gives the fixture size: about 86 B per entry, 235 entries per worktree, 100 worktrees. | |
| 6 | F2 | KEEP | Line 69 has the four-task fixture (two complete, one blocked, one untouched) and "phase `running`". | |
| 7 | F2 | KEEP | source.md 188 has "`blocked` (any blocked task and none running)". | |
| 8 | F3 | KEEP | Line 218 has "optional root `progress` holding the consumed progress object (the fields `parse_consumer` keeps...)". | |
| 9 | F3 | KEEP | Line 92 defines `parse_consumer` as tolerant: it validates only known fields and ignores unknown ones, which supports "the fields parse_consumer keeps". | |
| 10 | F3 | KEEP | source.md 248 has "an optional root `progress` holding the document unchanged". | |
| 11 | F3 | KEEP | `snapshot_dict` (192-231) builds the root keys with no `progress` key. The `View` fields it reads are `sweep_state`, `sweep_age_seconds`, `questions` and the collection meta. | |
| 12 | F3 | KEEP | Line 6 has `"additionalProperties": false` at the snapshot root, so a new root field must be declared. | |
| 13 | F4 | KEEP | Line 156 describes the step 2 cut: it empties the `packages` list and adds `packages_omitted`. | |
| 14 | F4 | KEEP | Line 161 contains "only `progress` and the new `packages_omitted` key of a cut `worktrees[]` entry differ". | |
| 15 | F4 | KEEP | source.md 401 says each cut list is emptied and the entry gets one new key `packages_omitted`, which confirms the emptied list is a third difference. | |
| 16 | F5 | KEEP | Line 225 contains "known worktrees over discovered". | |
| 17 | F5 | KEEP | merged-requirements.md 275 has "Known: Fully measurable active worktrees over active plus unknown worktrees". | |
| 18 | F5 | KEEP | source.md 115 lists the project fields (`activeWorktrees`, `unknownWorktrees`, `omittedWorktrees`, `finishedOrIdleWorktrees`, `tasks`, `stageCounts`). None is `discovered`. | |
| 19 | F6 | KEEP | Line 99 contains "an AST test in `tests/test_progress.py`" and the claim that the constants are assigned only in `progress.py`. | |
| 20 | F6 | KEEP | export.py line 20 is `SCHEMA_VERSION = 1`. | |
| 21 | F6 | KEEP | engine/cli.py line 24 is `SCHEMA_VERSION = 1`. | |
| 22 | F7 | KEEP | Line 31 says `reason` is a closed enum and lists `worktrees[]` fields with no `reason` field. | |
| 23 | F7 | KEEP | Line 84 has an unknown worktree row with reason `unread` (acceptance criterion of Task 4). | |
| 24 | F7 | KEEP | Line 108 has `_failed_worktree` attaching `unknown_worktree(reason)` with reason `unread` or the existing unscanned reason. | |
| 25 | F7 | KEEP | source.md 116 lists the `worktrees[]` fields, and none is a reason. | |
| 26 | F7 | KEEP | source.md 118 lists exactly 11 `reason` values, and `unread`, `no-evidence` and the unscanned text are not among them. | |
| 27 | F8 | KEEP | Line 76 contains "the helper `unknown_worktree(reason)`" with only a reason argument. | |
| 28 | F8 | DROP | Line 156 describes `to_json` and the progress key. It says nothing about `worktreeKey`, `label`, sort position or how a None progress row is identified, so it does not support the identity claim. | |
| 29 | F8 | KEEP | source.md 87 shows `WorktreeFacts` carries `worktree_key` and `label`, which `unknown_worktree(reason)` is not given. | |
| 30 | F8 | KEEP | source.md 201 has "Order for display: blocked rows first, then stage index, then `worktreeKey`". | |
| 31 | F9 | KEEP | Line 189 puts the 30 s rule in `parse_sweep` and says `Collector._read_sweep` caches the whole `SweepRead` by folder, inode, modification time and size. | |
| 32 | F9 | KEEP | Line 196 has the 31 s / 29 s acceptance check, which sits in the `parse_sweep` task. | |
| 33 | F9 | KEEP | sweepfile.py 268 is `def parse_sweep(data: bytes, file_name: str \| None = None)`, which has no clock argument. | |

Totals: kept 32, dropped 1, line-off 0

I did not re-check claims that rest on files outside the cited ranges. One example is the "ten modules assign SCHEMA_VERSION" count, where I only confirmed two assignments. Row 28 is the one judgement call: the line is on topic but silent on identity.

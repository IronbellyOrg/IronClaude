Status: complete

# Fix log: review r2-1 applied to design-spec.md and release-pieces.md

Backups: `review-r2/design-spec-before-r2-fix.md`, `review-r2/release-pieces-before-r2-fix.md`. Code lines re-read before citing: `refs/claim.md` 40 to 47 and 111 to 114, `commands/issue.md` 66 to 70, `refs/labels.md` 1 to 15, `docs/designs/issue-watcher-setup.md` 340 to 369, `WORKER-CONTRACT.md` 424 to 433, `predicates.py` 299 to 314, `tests/skills/test_issue_prepare.py` 48 to 59 and 238 to 282.

| Finding | Status | Places edited | Note |
|---|---|---|---|
| R2-1 part 1 (condition (f)) | applied | design 11.1 "When `approved` is written" (new (f)); 11.2 "Why this skill is different" and the `set_approved()` bullet ((a) to (g); `plan-writes` plans no row for a story failing (d), (f) or (g), listed as "start left to a person", not a failure); 11.1 `ready-check` closing paragraph; section 7 `hard` kind; Q16 overview, decision 2 "Yes"; Q17 recommendation; section 18 risk row "One approval line starts agents" | A failed blocker read is unknown, not free; the brief and `escalations` list "start left to a person: waits for <prerequisite>". The clause that the watcher does not retry a refused launch was left out (the review traced it only partly); the `E-BLOCKED` reason alone carries the rule |
| R2-1 part 2 (`ready-check` row `blocked`) | applied | design 11.1 `ready-check` intro, table (header "last row: the claim's check", new row `blocked`), paragraph below (a blocker added after `live` fails the wave; a story held back before `approved` is not checked and not a failure); section 8 `ready-check` verb row; G13 row; 11.2 last bullet; section 12 `E-ITER-WATCH-NOT-READY` entry | `E-ITER-WATCH-NOT-READY` covers `blocked` only for a story this run approved; condition (f) or (g) is never that code |
| R2-1 part 3 (`live`, data file, brief) | applied | design section 8 `live` row (assignees, open blockers by the claim's read, a refused read recorded `unknown`, the state of `hard` prerequisites); section 8 library list and section 9 data files (`release-pieces.json`: `blocked` as the skill's own skip word); section 11 watcher paragraph and section 9 `approval-brief.md` checker cell ("stories held back because they wait for an open prerequisite") | |
| R2-1 part 4 (tests) | applied | design section 14 `test_release_order.py` (open blocker, `after-dependency` with open prerequisite, failed blocker read, each beside a passing case), `test_ready_check.py` (`blocked`; held-back story listed, not failed), `test_approved_guard.py` ((a) to (g)) | |
| R2-1 part 5 (release-pieces.md) | applied | release-pieces row 16 (value cell, read-back cell, design-section cell); row 20 (`blocked`); section 1 "Watcher launch" row (the claim's blocker check as a watcher-route check, `refs/claim.md:46`; pieces column "and no open blocker"); section 3 item 3 (new (e)) | Counts unchanged: 36 codes, 14 gates, 10 write kinds, 13 apply-plan columns (check script: PASS) |
| M-2 coordinator running | applied | design section 11 watcher paragraph; section 9 `approval-brief.md` checker cell; section 7.1 opening paragraph (row 24 named); release-pieces new row 24 | Cited lines re-read: setup guide line 356, `WORKER-CONTRACT.md` line 428 |
| M-3 assignee set exactly the owner | applied | design 11.1 new condition (g); `ready-check` closing paragraph; 11.2 `set_approved()` bullet; section 14 `test_release_order.py` and `test_approved_guard.py` | `predicates.py` lines 301 to 313 re-read |
| M-4 GitHub clock and repair | applied | design 11.1 condition (b) (`Date` header of a fresh events read at least one whole second past the event time); section 12 `E-ITER-WATCH-NOT-READY` entry (repair of setup guide line 350, text for the person, never a skill action); section 14 `test_release_order.py` | Setup guide line 350 re-read |
| M-5 `Plan approval: yes` | applied | design 7.1 rule 3 (third trigger dropped, reason stated); Q18 recommendation; release-pieces row 8 | Grep: no `Plan approval` left in the design |
| M-8 card facts drive the level | applied | design section 18 risk row "Text injected inside a worker's own stub"; section 9 `approval-brief.md` checker cell; section 11 watcher paragraph; section 7.1 reason paragraph | The four facts: kind, size, gate, architecture change |
| M-1 | recorded, not applied | design section 18 "Follow-up candidates from the review" | As the brief asked |
| M-6 | recorded, not applied | same table | As the brief asked |
| M-7 | recorded, not applied | same table | As the brief asked |
| M-9 | recorded, not applied | same table | As the brief asked |
| M-10 | recorded, not applied | same table | As the brief asked |
| M-11 | recorded, not applied | same table | As the brief asked |
| N-1 | applied | design 11.2 (two places), section 14 `test_approved_guard.py`, Q17 research: `lines 50 to 57` changed to `lines 257 to 260` | release-pieces section 3 item 3 already cites `:240-281` correctly; left |
| N-2 | applied | design section 8 "Why a stub filled with Edit" first bullet | No longer gives "fails on a missing file" as a reason; says the guard requires an existing stub |
| N-3 | applied | design section 15 opening paragraph | "31 verb names in [REQ 7.5] (32 with `ready-check`, as the design check script counts them)" |
| N-4 | not applied | none | Not in the brief's list of notes to apply |
| N-5 | applied | design section 18 risk row "Issue or pull request text carries instructions" | "which is found after the wave and stops the run" |
| N-6 | applied | design 7.1 "Two launch routes"; Q19 research; release-pieces section 1 paragraph | The command's clash is for `worktree` and `full`; `--pipeline none` is accepted, so one route per story is the design's choice for it. The story file's `Launch route` text (section 9) is unchanged |
| N-7 | applied | release-pieces row 9 "Who may write it" | Writer-owns-it clause, pointing to design section 11.2 |
| N-8 | applied | release-pieces section 1 "Manual claim" row | Now cites `refs/claim.md:40-47` for the checks and `refs/labels.md:7` for "changes no label, type or field" |
| N-9 | applied | design section 6 "Where the team file lives"; section 14 `test_config.py` | `config_path`: absolute or beginning with `~/`, nothing relative; a relative one is `E-ITER-CONFIG-INVALID` |
| Review-state line | applied | design line 3 | Revision 2 plus one fix applied; fresh final review pending |
| Check run | done | none | `check_design_vs_requirements.py`: `Result: PASS` (15 checks; codes 36, gates 14, verbs 32). No name set changed (`blocked` is a skip word, not a verb, code, config field or data file), so `added-by-design.json` is unchanged. Em and en dashes: 0 in both files. Issue-number mentions: identical before and after in both files |

Status: complete

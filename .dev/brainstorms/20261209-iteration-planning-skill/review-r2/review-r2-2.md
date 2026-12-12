Status: complete

# Review r2-2: final independent review of revision 2 (after the R2-1 fix)

## Verdict

PASS. 0 blocking findings, 4 medium findings (follow-up candidates), 6 notes.

R2-1 is closed in substance: condition (f), the `blocked` word, the `live` read, the data file, the brief paragraph, the tests and release-pieces rows 16 and 20 are all present and agree with each other. I found no new blocking defect created by the fix cycle. The one place where the fix reads loosely (the `after-dependency` tier clause of condition (f)) is Medium, because the first half of (f) states the rule exactly and the section 7 definition of `hard` agrees with it.

## Scope checked

- Read in full: `design-spec.md` (1060 of 1060 lines, in 6 reads), `release-pieces.md` (55 lines, 24 rows), the revision brief (46 lines), `review-r2/review-r2-1.md` (188 lines), `review-r2/fix-log-r2-fix.md` (37 lines). Diffed the fix-cycle change against `review-r2/design-spec-before-r2-fix.md` (168 diff lines, 54 added); I judged the current text, not the diff.
- Code read in the worktree (HEAD `8ba750f63`), read-only, independent of the earlier reviewer's list: `cli/issue_watch/predicates.py` (278 to 447), `cycle.py` (35, 36, 47, 55, 1500 to 1530, 1600 to 1700), `launch.py` (68 to 112, 190 to 232), `github.py` (78 to 91, 747, 1408 to 1422), `cli/issue_pipeline/claim_status.py` (76 to 204), `complete.py` (56 to 105), `sc-issue-protocol/refs/claim.md` (36 to 52, 108 to 115), `scripts/issue_prepare.py` (34 to 56, 745 to 845), `scripts/estimate_lookup.py` (1823 to 1881), `agents/issue-estimator.md` (1 to 24), `commands/issue.md` (69, 70), `refs/prepare.md` (73), `core/WORKER-CONTRACT.md` (22 to 26, 58 to 66, 424 to 432), `docs/designs/issue-watcher-setup.md` (344 to 368), `tests/skills/test_issue_prepare.py` (250 to 262), and `merged-requirements.md` lines 195 to 202, 270 to 293, 335 to 340, 414.
- Counts recomputed from the text: 36 codes (2+10+3+5+1+4+6+4+1), 14 gates, 10 write kinds (8 default on, 2 off), 13 apply-plan columns (counted from the `plan-writes` row), 15 waves (0 to 13 plus R), 32 verbs (script), 24 release-pieces rows, 18 refs, 9 scripts, 6 data files, 30 template files (26 without the 4 check lists). All agree wherever they recur.
- Stale-text greps over the design: `Plan approval` (0 hits as a trigger; only the rule 3 and Q18 sentences saying no story-file line counts), `six write`, `35 codes` (only in the "35 plus one is 36" sentences), `four write` (only about `/sc:issue --prepare`'s four setup writes), `return-text`, `judge model`, `returned text` (0 hits), heartbeat (only the DV7 deletion statements), `/home/` (line 9 only, the grounding line), em and en dashes (0 in both files). The remaining "rows 1 to 23" hits sit next to the sentence that row 24 was added after review.
- Section names cited in the last column of `release-pieces.md`: all eight distinct names resolve to real headings or bold paragraphs of the design (1 "What it never does", 7.1, 11 "Never written", 11 "Board writes", 11 "The watcher paragraph of the brief", 11.1, 11.2, 19).
- Check script run: `uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"` printed `Result: PASS` (15 checks: sections 1 to 19 in order; waves 15; verbs 32; templates 25; gates 14; codes 35 plus 1 equal 36; config fields 38; HND max 16; added data files; REQ pointers; no dash; no placeholder; grounding line).
- Tool engagement: Read 33 | Grep 12 | Glob 0 | Bash 6 | web 0. Unchecked: none. Unverifiable (marked UNVERIFIED by the design itself, not re-verifiable offline): whether a frontmatter hook honours `onFailure: block` or `bypassPermissions`, whether every call carries `agent_id`, and whether the issue-field-values POST sets `Approved` on a real issue.

## R2-1 closed?

Yes. Part by part, against the current text:

| Part of the fix | Where | Result |
|---|---|---|
| Condition (f) of 11.1 | design line 580 (and (g) at 581) | Present. Reads `blocked_by` as the claim does; a failed read is unknown, not free; the story gets every other piece and no `approved` row; brief and `escalations` name it. Matches `refs/claim.md:46` (open blocker gives `E-BLOCKED` for every `--pipeline` value; a failed read lets the claim go ahead). |
| `blocked` in `ready-check` | 11.1 table row and paragraph (593 to 607); verb row 360; G13 (501); section 12 (642) | Present. Labelled "this skill's word, not a watcher skip word". A story held back before `approved` is "not checked here and not a failure"; a blocker that appears after `live` fails the wave. Consistent in all five places. |
| `live` row | section 8 line 355 | Reads open blockers by the claim's read; a refused read recorded `unknown`; the state of each `hard` prerequisite. Present. |
| Data file | section 8 line 380 and section 9 line 480 | `blocked` listed as the skill's own skip word. Present. |
| Brief paragraph | section 11 line 527 and the `approval-brief.md` checker cell (461) | "Stories held back because they wait for an open prerequisite" and the coordinator-running sentence. Present. |
| Tests | section 14 lines 727, 728, 730 | `test_release_order.py` (open blocker, `after-dependency` with open prerequisite, failed read, each beside a passing case), `test_ready_check.py` (`blocked`; held-back story listed, not failed), `test_approved_guard.py` ((a) to (g)). Present. |
| release-pieces rows 16 and 20, section 1 "Watcher launch" row, section 3 item 3 (e), new row 24 | `release-pieces.md` lines 14, 39, 43, 47, 53 | Present and agree with the design. |

Does the fix create a new problem? I checked each question the brief raised.

- **A story held back for ever.** A story with a `hard` prerequisite in this iteration is always held back at release time, because that prerequisite is still open when the release runs. Nothing in the skill re-approves it later. This is the intended behaviour (the design says "start left to a person") and it is implementable: `plan-writes` plans no `approved` row and every other piece is written. The defined next step is thin: the brief and `escalations` name the story once; no durable list remains after the run, and the story file does not say it is waiting. See M-1. Not blocking: the request asks that the release write every piece the infrastructure requires and not start a story the claim would refuse; both hold.
- **A `hard` prerequisite in the same iteration that the plan approves at the same time.** Clear: the prerequisite gets `Approved` (if its own conditions hold), the dependent does not. The order between stories does not matter for correctness, because (f) reads the prerequisite's state as open until it is closed, not whether it was approved in this run.
- **Interaction with the blocked-by write kinds being off by default.** Consistent. With the kinds off, (f) is the only thing keeping a `hard` prerequisite first (the design says so). With them on, the link is written at order 4 and (f) still holds `approved`, so the link only affects a later hand approval, which the claim then refuses until the blocker closes. No contradiction.
- **Interaction with `ready-check` and `E-ITER-WATCH-NOT-READY`.** The code means "a story this run approved that the watcher would skip, or that now has an open blocker or a failed blocker read". It is never raised for a story held back by (f) or (g). Stated the same way in 11.1, section 12 and G13.
- **Race between `live` and the write.** `live` runs again before the first write (G11) and `apply` re-evaluates every condition at the write; a blocker that appears in between leaves the row unwritten and the story listed. A blocker that appears after the `Approved` write fails the wave through `ready-check`. See M-4 for what a person can do then.

## Release pieces: all 24 rows still covered?

Yes. Each row names a section that exists and says what the row says; the `file:line` cells I re-read (about 40) are right.

| Rows | Design section | Covered? | Note |
|---|---|---|---|
| 1, 5, 6 | 11.1 order 1 and 2, `ready-check` | yes | none |
| 2 | 11.1 order 3, condition (g) | yes | row 2 does not mention (g); Note N-2 |
| 3 | 11.1 order 5, "Names resolved live" | yes | none |
| 4, 11 to 15, 22, 23 | 11 "Never written" | yes | Priority and milestone stay out on evidence (no reader in `cli/issue_watch/` or `cli/issue_pipeline/`) |
| 7, 8 | 7.1, 11.1 order 6 and 7 | yes | rule 3 now reads only card gate and architecture change, as release-pieces row 8 says |
| 9 | 11.1 conditions (a) to (g), 11.2 | yes | row 9 value cell omits (f) and (g); Note N-2 |
| 10, 17 | 11.1 "Nothing changes after the approval" | yes | `predicates.py:410-432` re-read |
| 16 | 11.1 order 4 and condition (f) | yes | R2-1 closed |
| 18 | 11.2 "The watcher's approver rule" | yes | none |
| 19 | 11.1 "The trigger-label cap" | yes | none |
| 20 | 11.1 `ready-check` | yes | `blocked` present |
| 21 | 19 | yes | handed off |
| 24 | 11 watcher paragraph of the brief; 7.1 opening paragraph | yes | duty of a person, not written; `WORKER-CONTRACT.md:428` and setup guide `:356` re-read and right |

## Blocking findings

None.

I tested the three blocking grades against the fix cycle and the whole design:

- DECISION: no named decision, number, destination or acceptance check rests on a false or unsupported statement. Every count the text states equals its table (36, 14, 15, 10, 13, 32, 24). Every release-pieces citation I re-read matches the code.
- MISSING: every required deliverable of the brief is present: `release-pieces.md` with 24 rows and the required columns; the ten write kinds, config fields, plan columns, order, read-back, codes, gates, templates, tests and increments; the Pipeline level rule with the per-run override; the explicit resolution of the `--prepare` conflict with its failing check; the keep-or-remove ruling on Priority and milestone; the team-file flag and pointer (D-C); the worker-writes-a-file rule (D-A) with the five B3-1 edits.
- SAFETY: nothing is written to GitHub before the approval line (the `intake` probe is a read; only `apply --approved` writes). `Approved` is written only by `set_approved()`, from the writer's account whose person is the approver, after every other piece is verified and after a whole second past the trigger label's event (checked on GitHub's clock), never on an issue already approved, never on the writer's own stories, never with an open blocker, an open `hard` prerequisite or a second assignee, and no comment or body edit is made at any time. No worker can return text with no file. The guard design (preflight, install-folder hashes, `onFailure: block`, corrected risk rows, preflight test file) is intact in sections 8, 14, 15 and 18. No literal person, login, organization, repository, branch or home path appears in text meant for the skill (the example config uses invented values; the only `/home/` is the grounding line). The fork rule is carried (`E-ITER-REPO-REFUSED`, `test_gh.py`, registration item 15). No em or en dash.

## Medium findings (follow-up candidates)

Real weaknesses on which no named decision, required step or safety boundary rests. None fails the review.

- **M-1. A held-back story has no durable next step.** Conditions (f) and (g) leave a story with the label, level and Status but no `Approved`. The brief and `escalations` name it once, in the run folder. The story file (HND-16, `story.md` row) says only "Launch route: watcher. Do not claim it by hand", and `--status` does not list held-back stories. The owner reading the story file is not told that the story waits for a person's `Approved`, and nobody is told when. Evidence: design lines 457, 580, 581, 607. One-line fix: have `status` list every story held back by (f) or (g) with its prerequisite or leftover logins, and say in the story file's launch-route line for such a story "start left to the approver: set `Approved` after <prerequisite> closes".
- **M-2. The `after-dependency` clause of condition (f) is wider than the rule it supports.** Condition (f) says a story "in the `after-dependency` tier whose prerequisite is not closed" is held. In REQ the tier is the result of selection rule 14 with fit `needs-dependency` (`merged-requirements.md` line 338), which is not defined as `hard` only, while section 7 says only a `hard` edge keeps `Approved` back (line 264). A story whose only open edge is `partial` or `planned-order` could be held by the tier clause although a start check in its story file covers it. Fix: write "a story whose `hard` prerequisite is not closed" and drop the tier clause, in 11.1 (f), `test_release_order.py` and release-pieces row 16.
- **M-3. A fail-closed blocker read holds every story, with no per-run override.** If the dependencies endpoint is not served or not readable for a repository (the case `refs/claim.md:46` calls "could not run"), every story there gets no `approved` row. The design says so and the brief lists them, which is safe, but the approver has no ruling to accept "blocker check could not run" for a run. Fix: add a closed `blocker-read-ok` approver ruling, or state in the brief that the approver must set `Approved` by hand for those stories.
- **M-4. No repair text for an approved story that turns out `blocked`.** Section 12 gives the person the setup guide's repair (clear and set `Approved` again) for `events_incomplete` and `approval_before_trigger`, but nothing for `blocked`. Per `cycle.py:1631-1642`, a launch whose claim wrote no marker leaves an entry in `launched` or `unknown` that is skipped as `already_dispatched`, so a story approved just before a blocker appeared may not start by itself when the blocker closes (partly traced: the re-arm paths are operator resets and a person's move to `Implement`, `cycle.py:1527`). Fix: add one sentence to the `E-ITER-WATCH-NOT-READY` entry: for `blocked`, a person moves the Status to `Implement` after the blocker closes, or resets the watcher's entry.

## Notes

- N-1. Design line 3 still says "A fresh final review is pending". Update it after this review (one sentence).
- N-2. `release-pieces.md` row 9 value cell lists three reasons for no `approved` row (the line drops it, approver rule not verified, already approved) and not (f) or (g); row 2 does not mention (g); section 3 item 3 lists (a) to (e) only. The design's 11.1 is complete; the table lags. Add "an open blocker or prerequisite, or a second assignee" to row 9.
- N-3. The `story.md` text "a manual launch would block the watcher's claim" (design line 457, pinned by HND-16) overstates what the command refuses: only `worktree` and `full` clash; `--pipeline none` is accepted (`commands/issue.md:70`). Section 7.1 states this correctly; the pinned story text does not. Say "a manual launch at worktree or full".
- N-4. `check_design_vs_requirements.py` is meaningful for what it checks: section order, the six name sets (waves, verbs, templates, gates, codes, config fields), added-by-design names, `[REQ n.n]` pointers, dashes, placeholders and the grounding line, and its result agrees with my hand counts for codes, gates, waves and verbs. It does not compare the other counts the text states (10 write kinds, 13 columns, 24 rows) with their tables, nor the section names in release-pieces.md's last column. Those hold by hand (checked), but a later edit could break them silently.
- N-5. Section 15 says "26 templates" and the script counts 25 REQ 8.2 templates; the 26 is the design's own count without check lists (7+5+13+1). Harmless, but say which.
- N-6. Condition (g) says the assignee set is "read back just before the write"; (f) says only that `live` reads. Both are re-evaluated at write time by `apply` (all conditions must hold), so behaviour is the same; make (f) say "read just before the write" as (b), (c) and (g) do.

## Verified claims

Each read on 2026-12-10 in the worktree, all true unless marked. Chosen to differ from the earlier reviewer's list where I could.

1. `predicates.py:371-375`: an approval second equal to an approval-off or a trigger second gives `events_incomplete`; `:393-396`: no trigger event gives `events_incomplete`; approval at or before the latest trigger event gives `approval_before_trigger`. The whole-second rule of condition (b) is right. The Date-header wait is sound: a fresh read whose Date second exceeds the label's second bounds every later approval second.
2. `predicates.py:301-313`: `is_intended_owner` is true only when the assignee set is exactly the one login; else `unassigned` or `assigned_other`. Condition (g) is right.
3. `predicates.py:410-432`: the freeze covers issue body times, comments by anyone but the watcher login, and `renamed` events; an equal time counts as changed.
4. `predicates.py:435-442`: the six acting Statuses `Research, Spec, Plan, Implement, Debug, Ready`.
5. `predicates.py:282-298`: static ids first, then a launch account is refused unless `launch_by_role`, then the role rule. 11.2's account is right. `claim_status.py:157-158` also counts the signed-in account as a launch account, which supports the writer-owns-it rule.
6. `cycle.py:1514-1521`: `Ready` with Pipeline `None` or empty is `ready_level_none`; an `Implement` item has its own `implement_source_check` (the design never writes `Implement`).
7. `cycle.py:35, 36, 47, 55`: `MAX_LAUNCHES_PER_CYCLE = 1`, `DAY_CAP = 50`, `DISCOVERY_WARN = 80`, `DEFAULT_TRIGGER_LABEL = "issue-watch:trigger"`; `github.py:747` `DISCOVERY_BOUND = 100`, `:1416-1417` `truncated` at 100 or more.
8. `cycle.py:1631-1642` and `:1650-1652`: a `launched` or `unknown` entry with no claim marker is skipped as `already_dispatched`; the assignee check follows. The watcher has no blocked-by read (0 hits in `cli/issue_watch/` in the earlier review's grep, and nothing in the paths I read).
9. `launch.py:84` ship gate is `True`; `:99-106` `PIPELINE_ARGS`; `:193-228` the claim prompt: a `Ready` item needs a Pipeline other than `None` or empty, otherwise `ValueError`; the prompt has no `--stage` for `Ready`.
10. `refs/claim.md:46`: the blocker check runs before the first write, `E-BLOCKED` on any open blocker for every `--pipeline` value and on a re-claim, a failed read continues with a printed line. `:113`: the level rule (bug `full`; feature simple or medium and 16 hours or less `full`; complex or over 16 hours `worktree`; unreadable facts `worktree`), and `--prepare` defaults to `none`.
11. `claim_status.py:80-87`: five gates (approval, assignee, labels, edited-since-approval, state); the Status never decides. `:123-128` the labels word; `:149-167` approval from events and the approver snapshot.
12. `complete.py:60-68` `END_STATUS` and `:93-96` the `Ready` to `In progress` move needing the option (`status_option_missing` otherwise).
13. `issue_prepare.py:36-47` status words and refused words; `:750-841`: Pipeline written before Status, nothing written for an approved issue, Status only from empty or `Backlog` (`:821`).
14. `refs/prepare.md:73` and `commands/issue.md:69-70`: `--prepare` never writes `Approved`; `E-PREPARE-READY-NEEDS-LEVEL`; `E-PREPARE-PIPELINE-CLASH` only for explicit `worktree` or `full`, `--pipeline none` accepted.
15. `docs/designs/issue-watcher-setup.md:350` (clear, wait, set `Approved` again), `:356` (a coordinator must be running before you approve any issue), `:358-362` (assign, label, wait, approve).
16. `WORKER-CONTRACT.md:24` (never-as-worker list), `:60-64` (the three confirmation channels), `:428` (coordinator duties only for watcher-claimed issues; nothing starts for a project while its coordinator is down).
17. `tests/skills/test_issue_prepare.py:257-260`: the `Approved` argument scan (read-only projection only).
18. `estimate_lookup.py:1823-1880` `preflight()` and `issue-estimator.md:5-13` (four tools, one `PreToolUse` hook): the design's guard preflight is modeled on them with every deviation stated.
19. `github.py:82-87`: `Approved` equal to `Yes` is read as a pseudo label from `issue_field_values`.
20. `merged-requirements.md:199, 335, 414`: the card has an architecture-change field whose `none` value the light-profile tags use; rule 3 of section 7.1 reads a real card field.
21. Counts: 36 codes, 14 gates, 10 write kinds, 13 columns, 15 waves, 32 verbs, 24 rows, 18 refs, 9 scripts, 6 data files (sections 4, 5, 8, 9, 10, 12 and the script agree).

Confidence: Verified 5 of 5 review tasks (R2-1, fix-cycle edits, 12 or more code claims (21 listed), safety and scope, check script) | Unverifiable 3 (the design's own UNVERIFIED hook facts and the POST) | Unchecked 0 | Confidence 100 percent of what the tools can reach. Tool engagement: Read 33 | Grep 12 | Glob 0 | Bash 6.

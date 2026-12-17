# Verification, round 2: Skill A, planning (`/sc:iteration-plan`), increment I-2c

Status: complete. Verifier: supervised verifier for the general IronFlow coordinator, 15 Dec 2026. Checked commit `2d8b6c667e9e89d11c2286744fa654f2a5a9f33f` on `clayphi/iteration-plan-build-i2` (the pushed head; `git ls-remote` agrees), diff `5e8705024..2d8b6c667`. Read-only on every worktree, branch, GitHub and `~/.claude`; every command ran against exports under `/tmp/verify-planning-i2c/` (`head`, `base`). No pull request was looked for or touched.

## Verdict: FAIL

Round-1 findings are fixed, the caps are still gone, every repo check passes, and the three code changes (the `~` run path, the task-id collision, `E-ITER-USAGE`) work and are tested. What fails is the standard you set: "any rule table that still omits a condition the code enforces is Blocking". Many rule tables and rule sentences still do. I had three independent read-only reviewers (one per group of refs, each reading every row against the whole function it names); they reported 95 findings in all (18 + 27 + 50). I re-read the cited code and ref lines in a clean export for 24 of the findings that carry weight, and all 24 hold (section 3, table B). The remaining findings are reviewer-reported and not re-read by me (table U); I do not claim them as verified, but the pattern is clear and the verified set alone is enough to fail.

In plain words: I-2c fixed what round 1 named (M1 to M9 and the wording notes) and the code items 7 to 9. But the builder's "drift sweep" claim, that all sixteen refs were read sentence by sentence and cell by cell against their code, is not supported by the files: an independent read of the same refs finds at least 24 more wrong or incomplete statements, in refs the sweep said it had checked (review, cards, links, assign, dependencies, themes, intake, apply, approve, return-contract, select, map and the `SKILL.md` error table). Three of them are the very omissions the builder's own final reviewer listed and left unfixed (`refs/return-contract.md:7`, `refs/approve.md:10`, `refs/apply.md:18`).

Coordinator decision, one only: the sweep cannot be trusted as a builder self-check. Yes: run a second I-2d increment in which each ref row and sentence is checked by a reader who did not write it, working from tables B and U below (fix the text, not the code; the open code questions in section 8 go to the owner), then verify again. No: accept the refs as they are and record that the Blocking rule was not met; nothing else in the increment needs changing.

Two corrections to my own round-1 report (`verification-planning.md`), found while running this round:
1. Round 1's mutation probe kept its backup copies as `<file>.orig` inside the skill folder. The layout test then failed for every mutation in that folder, so "15 of 15 caught" is not proof for the mutations in `SKILL.md` and `refs/`. Round 2 reran it with backups outside the tree (section 2); the figure that holds is 12 of 14 effective mutations caught by the test meant to catch them, 2 not caught.
2. For a few seconds while I tested, some files in the export the reviewers were reading were changed by that probe (one reviewer saw a stray `.orig`). I re-read every line I rely on after the files were restored and compared byte for byte with the commit; findings not re-read are marked as such.

## 1. Round-1 findings: fixed or explained

| Round-1 id | Required | Found at `2d8b6c667` | Result |
|---|---|---|---|
| M1 MAP-25 | four more failure conditions | `refs/map.md:50` lists task id form, person has a story, merge across people, "stories of the tasks are the stories of the plan"; matches `mapcheck.py:517-579` | fixed |
| M2 MAP-26 | two more conditions | `refs/map.md:51` has listed theme keeps reason `listed`, `other` takes `none` or `approver-choice`; matches `:581-612` | fixed |
| M3 MAP-13 | light-profile condition | `refs/map.md:40` names it and says the `shared-scope` exclusion is not tested (code builds the helper with an empty set) | fixed |
| M4 rule 16 | "a selection row that is out" | `refs/select.md:28` says so, adds "not closed" and the owner-added exception; matches `selection.py:244-259` | fixed |
| M5 `person` ruling | approver or cited source | `refs/assign.md:59` says so; more conditions of that ruling are missing (table B, B9) | fixed as asked |
| M6 run folder | default run root, `--config` refused | in `SKILL.md:28, 31, 36`, `refs/intake.md:20`, the command Options row and the user guide row; `config.py:21` agrees | fixed (the user guide Output line `:505` still says only "the config's `run_root`", Note) |
| M7, M8, N6 design | patched in place | both design copies carry the same 40-line change (`diff` of the two files shows only the known copy-header differences); DV15 row lists rules 9 and 10; section 14 names the three checks | fixed |
| M9 `check_skill_md` | second assert can fail | `tests/skills/test_iteration_plan_protocol.py:176-180` takes the installed path out first; a failing case is at `:1127-1130`; my probe M5 (drop the project path sentence) fails the intended test | fixed |
| N1 MAP-23 | author is the approver | `refs/map.md:48` | fixed |
| N2 `quiet_seconds` | wording | `refs/cards.md:7` | fixed |
| N3 omissions | built-in tags, rule 5, Status Backlog, `person` | `person` and the light tags are in; the Status `Backlog` exception is still missing from `SKILL.md:50` (table B, B13) | partly fixed |
| N4 "router" | wording | no `router` and no "layout and size" left in the tests, command or skill | fixed |
| N11 `argument-hint` | lists every flag | `commands/iteration-plan.md:9` lists `--take-over`, `--amend-config`, `--refresh`; a test pins it (probe M7) | fixed |

## 2. I-2c brief items 1 to 9

| Item | Found | Result |
|---|---|---|
| 1 rule tables from the code, each added condition pinned | `MAP_CONDITIONS`, `SELECT_CONDITIONS`, `ASSIGN_PHRASES`, `REF_PHRASES`, `SKILL_PHRASES` with a paired negative per phrase (`test_iteration_plan_protocol.py:1516-1650`); probes M6, M11, M12 fail the intended test | done for the rows round 1 named; other rows still drift (section 3) |
| 2 run folder | `SKILL.md`, `refs/intake.md`, command, user guide state the default run root; probes M8, M9 caught; probe M10 (drop it from `refs/intake.md`) is **not** caught, so the intake ref is not pinned | done, one gap (Medium, M-1) |
| 3 design wording | see section 1 | done |
| 4 `check_skill_md` | see section 1 | done |
| 5 wording | see section 1 | done |
| 6 drift sweep | ledger `drift-sweep-i2c.md` exists (241 lines, first line `Status: complete`); the sweep missed the drifts in section 3 | **not met** |
| 7 `~` run path | `state.py:80-81` expands with `os.path.expanduser` before resolving; the guard is unchanged; three tests; probe M1 fails `test_state.py` | done |
| 8 task-id collision | the id join is kept; `workmap.py:307-317` no longer stores a second pair over the first and adds a problem naming both pairs, so `build map` fails; test `test_map.py:328` fails without it (probe M2). The config loader already refuses every colliding config including the fixed `other` feature (`config.py:430-439`). The brief asked for "an unambiguous join" and "update the design text in place if the format is the contract": the builder kept the format, recorded the question for the owner and patched the design text | explained deviation (Medium, M-2) |
| 9 `E-ITER-USAGE` | row in `data/error-codes.json`, `SKILL.md:129`, design section 12; 38 codes everywhere; probe M4 fails the both-ways test. `E-ITER-ROUTE-MISSING` kept and recorded as an open question | done (the row's exit and wave are wrong in two cases, table B, B12) |

Corrected mutation probe (`/tmp/verify-planning-i2c/mutate.sh`, scratch export only, backups outside the tree, files compared byte for byte with the commit afterwards): control passes; caught by the intended test: no `~` expansion, task id overwrite, `dir=` removal, `E-ITER-USAGE` row removal, project command path removal, rule 16 wording, `argument-hint`, Options default root, `SKILL.md` default root, MAP-25 and MAP-26 phrases, `E-ITER-CYCLE` wave. **Not caught:** the default run root removed from `refs/intake.md` (M10) and the "wait codes print no block" sentence removed from `refs/return-contract.md` (M15). Probe M14 did not change the file (my pattern was wrong) and is not counted.

## 3. Rule tables against the code (the Blocking test)

Method. Three `reflect-reviewer` agents on the export, each reading every row, cell and sentence of its refs against the whole function it names and listing every condition the code enforces: (1) `refs/map.md`, `refs/select.md`; (2) `refs/assign.md`, `dependencies.md`, `themes.md`, `links.md`, `review.md`, `cards.md`; (3) `SKILL.md` (Inputs, Term, Rules, waits, return contract, the 38 error rows), `refs/intake.md`, `snapshot.md`, `apply.md`, `approve.md`, `publish.md`, `refresh.md`, `handoffs.md`, `return-contract.md`, the command and the user guide. They also listed what they compared with no drift: all 38 error rows equal `data/error-codes.json` field by field; select rules 1, 2, 4 to 15; MAP-1, 3 to 6, 8, 9, 11 to 18, 20, 23 to 26; assign rules 1 to 4 and 6, 7 and the eight split rows; the light profile; the five hard-edge sources; the approval line grammar; the journal states; the nine return keys. This is a reduced form of `/sc:reflect` (no adversarial merge, no per-card calibration, no evidence-validator agent; executor class unknown); promotion and remediation were not run. Their full text was delivered as messages to me and is summarised, not copied, below.

Table B: re-read by me in the clean export (ref line, then code line). Each is a rule sentence or table row that omits or misstates a condition the code enforces, so each is Blocking under your rule.

| id | Ref line | Code line | What is wrong |
|---|---|---|---|
| B1 | `refs/return-contract.md:7` (Close step 1) | `closeout.py:222-257` | Escalation list names only the first unended wave and unbuilt waves. The code also lists the wave 10 approval wait, unresolved blocking review rows, each failed, interrupted, drifted or restricted write, each story the watcher would skip, and the board counts when any is not clean. (Builder's own final reviewer reported this; left unfixed.) |
| B2 | `refs/approve.md:10` (step 4) | `review.py:23-28, 233-268` | The `E-ITER-REVIEW-CAP` wait is said to need an unresolved `safety`, `data-loss` or `missing-requirement` row; an unreadable row also counts (strictest kind). `SKILL.md:113` has it, the ref does not. (Left unfixed by the builder.) |
| B3 | `refs/apply.md:18` (rule on `approved`) | `apply.py:477-488, 449-458, 434-448` | Not stated: a row an earlier run verified is read again (`already-correct` if still approved, `drift` if not) and a settled row is never written again. (Left unfixed by the builder.) |
| B4 | `refs/select.md:15` (rule 3) | `selection.py:164-165` | "an include also lifts the older-iteration rule": the code returns `owner-added` at once, so an include skips rules 4 to 14 (milestone, umbrella, close-candidate, stale, hold, too-large, not-now and the rest); only rules 15 and 16 can still put it out. |
| B5 | `refs/map.md:37` (MAP-10) | `mapcheck.py:212` | "never decides a gate" is tested only when the story's gate is not `none`. |
| B6 | `refs/select.md:39` | `rulings.py:250-259` | `exclude`, `gate`, `card`, `person` and `umbrella-real-work` are said to be recorded by "the approver, or the session with a cited source"; when the approver records one, the approver's quoted words are required too (exit 4 without). |
| B7 | `refs/review.md:10` (`check qa`) | `review.py:38-196`, `iterplan.py:2025-2052` | Refusal list omits: missing `## Findings block` heading, a line that is not a JSON object, a missing, badly formed or repeated finding id, a bad severity, a non-boolean `blocking`, an empty or over-300-character claim, an anchor outside 12 to 200 characters, a `prior` with a status other than resolved, open, regressed, a `prior` saying open or regressed with no finding on that row's text, a changed loop hash, a candidate or plan hash differing from the stub. |
| B8 | `refs/links.md:19` | `intake.py:287-318` | Lists `E-ITER-NO-REVIEW-ENGINE` as a wave 4 stop; it is raised only at intake (wave 0). |
| B9 | `refs/assign.md:16` (`dependency` tag) | `assignment.py:67-71` | Says a hard prerequisite "is still open"; the code counts any state that is not `closed` as unmet, including no state. |
| B10 | `refs/dependencies.md:38` | `workmap.py:148-159` | Lanes are said to be built from the `merge-scope` pairs; a pair orders two stories only when that closes no cycle, otherwise it is silently skipped. |
| B11 | `refs/themes.md:12` | `themes.py:254-258` | A config-listed theme "is never placed in another feature"; the code also requires the reason `listed` for it. |
| B12 | `SKILL.md:129, 136, 137, 132` and `data/error-codes.json` | `iterplan.py:309-317`, `intake.py:105-112, 154, 190, 53-59` | `E-ITER-REPO-RENAMED` is listed for waves "0, 10, 11" but raised only in `read_repositories` (wave 0). `E-ITER-PROJECT-FIELD` says "a Project field or option the config names is missing"; it is raised only when the Project does not resolve or the Iteration field is absent (a missing Status, Pipeline or Approved field only makes a repository not watcher-ready). `E-ITER-GH-AUTH` says "or lacks a scope"; only `gh auth status` is checked. `E-ITER-USAGE` exit 2: a bad table or key (`TablesError`, `KeysError`) prints that code with exit 1. |
| B13 | `SKILL.md:15, 50, 179`, command `:71`, `refs/apply.md:9` | `writeplan.py:405-410`, `apply.py:208-216` | "A value already set is never overwritten, except a `move` ruling's Iteration and an `assignee-remove` login": the Status is written over `Backlog` too. `refs/apply.md:9` states the `Backlog` case and then repeats "two rulings are the only exceptions". |
| B14 | `refs/intake.md:28`, `:3` | `iterplan.py:552-640`, `:565-574` | "Each prints the result block": the intake verb never sets a block (only `status` does), so a session following the ref prints none and must call `status --stop <code>`. "With `--run` it is the file recorded in the run": a `--config` given on the command line wins. |
| B15 | `refs/approve.md:7` | `iterplan.py:1770-1780` | "The message lists each difference": the printed line carries only the count and the first difference; the full list goes to the receipt and `live/<stamp>.json`. |
| B16 | `SKILL.md:28` and the Term rows | `closeout.py:92-99, 417-421`, `iterplan.py:2548` | `status --run` "prints where the run resumes": stdout has `wave=` and `next=`; "Resume at wave N (reason)" is only inside `status/<stamp>.md`; `state.py:597, 947` and `qa.py:85` document a `NEXT wave=` line that no code prints. `SKILL.md:119` says the block is printed "for `status --final` and for `status --stop`"; a plain `status --run` prints it too. |

Table U: reviewer-reported omissions or wrong statements that I did not re-read (so not claimed as verified; each is Blocking if it holds). Ids are the reviewers' (MS = map/select, AL = assign/links group, IA = intake/apply group).

| id | Ref line | Claim |
|---|---|---|
| MS-D1 | `refs/map.md:22` | every MAP check can also fail with "the check could not read the map" (`mapcheck.py:621-637`) |
| MS-D2 | `map.md:34` MAP-7 | tests every PLAN.md line holding the story's reference, not only its row |
| MS-D5 | `map.md:49` MAP-22 | substring match, so a 3-character branch name fails on any word containing it; overviews have no allowed place |
| MS-D13 | `select.md:34-35` | guarantees say "any issue" is out with `no-writer` or `behind-left-out`; rules 15 and 16 act only on issues still in |
| AL-D2, D3 | `assign.md:30, 31` | rule 5 depends on pair order; rule 6 ties break by theme name and count only selected stories |
| AL-D4 | `assign.md:59` | a `theme-owner` ruling needs a key and an active person; assign ignores one whose person is not active |
| AL-D9 | `dependencies.md:39` | drift covers every plan-facts column except `evidence`, not only open blockers (`live.py:32, 125-145`) |
| AL-D10 | `themes.md:8-14` | `check buckets` also needs a `### Theme:` block, one each of `feature`, `feature_reason`, `evidence`, no fill marker, a recorded stub, text outside the markers equal to the stub |
| AL-D13, D14 | `links.md:5, 11` | candidate pairs come only from four card fields, `#n` in the same repository, backtick names of 5 or more characters; the refused gate verbs and nouns are many more than "lifts, clears, grants, sets or decides" |
| AL-D16, D17, D18 | `cards.md:7` | `check cards` also refuses a missing machine line, a repository differing from the key's, a badly formed `answered` link, a gate question with a bad answer, a bad overlap item; "only other keys" is true only for three key lists; the status flip is also refused after the 20-minute worker deadline (`worker_deadline_minutes`, named nowhere in the refs) |
| AL-D19, D20, D21 | `cards.md:1-5, 17` | batches are grouped by repository and cut at 14 issues; a replacement worker id must match `[A-Za-z0-9][A-Za-z0-9._-]{0,63}`; preflight also refuses duplicated or unwrapped front matter, a missing or repeated `hooks` key, an unreadable copy |
| AL-D25, D26, D27 | `review.md:13, 19, 7` | "unreadable" also covers a missing round or reviewer entry; `accept-findings` takes `<target>:<id>` for links or plan and needs the target's state `escalate`; the cap also trips on ESCALATE and the plan cap check runs first |
| IA-D2 | `SKILL.md:51` | defaults `iteration-clickup` and `pr-submit` are hard-coded (`config.py:23-24`) while the text says the skills come only from config |
| IA-D4, D7 | `SKILL.md:119`; command `:40`, guide `:491` | `--status` "read-only": it writes `status/<stamp>.md` and tightens permissions on every open |
| IA-D11-D23 | error rows | `E-ITER-REPO-REFUSED`, `RUN-NOT-FOUND`, `SNAPSHOT-COUNT`, `OVERWRITE-REFUSED`, `LIVE-STALE`, `REVIEW-STALE`, `APPROVAL-REFUSED` and `-STALE`, `RUN-LOCKED`, `GH-READ` are each raised in more waves or cases than the table's wave and "when" cells say; the review-cap wait bullet at `SKILL.md:113` omits `apply --approved`; the `ruling approve` bullet at `:49` omits six refusals |
| IA-D25, D26 | `return-contract.md:21, 3, 27` | the `board` count mapping is not stated (`drift` and `failed` both count as `mismatches`; `left-alone` and `intent` count nowhere); the exit codes and fixed `next` texts of `status --stop` are not stated |
| IA-D27 to D32 | `intake.md:5, 10-12, 19, 28` | the config refusals (placeholder text, pointer form, 64 KiB, exactly one approver, writer is the approver, access map complete, light profile, release object, link write kinds) are not all listed; approver rule results `no` and `unknown` are wider; watcher-ready also needs the three Pipeline levels and the Approved option; a malformed identity file; umask 077 and run folder permissions; `intake --run` re-reads everything |
| IA-D33 to D35 | `apply.md:10, 18, 24, 28-29` | `approved` needs the label's event time and GitHub's clock; a 403 or 404 on a write reads as `restricted`; a timed-out write is re-read, never repeated; four failed-before-call cases; the target iteration; `E-ITER-WRITE-FAILED` wins over `-DRIFT` |
| IA-D36 to D40 | `SKILL.md:39`, command `:34-37`, `intake.md:20`, `approve.md:10`, `handoffs.md:9` | more preflight refusals; `--take-over` puts unfinished jobs back to stubs; `run_root` may be relative to the current folder; links ledger rows also count at the cap; any file already under `handoff/` joins the plan hash |

The reviewers also listed 28 notes (wording that changes no condition); they are not repeated here.

Pinned-phrase tests cannot see this class (they check that a sentence is present, not that it matches the code; the design says so in its risk row), so every test passes while these drifts stand.

## 4. Sweep for the cap

Commands (read-only, `git grep` over the tracked files at `2d8b6c667`): the brief's exact pattern (1,802 raw hits, `/tmp/verify-planning-i2c/sweep1-raw.txt`), a supplementary pattern (`127`, `87-line`, `200-line`, `60-line`, `25 lines`, `line cap`, `fits the`, `at most N lines`, `MAX_UNBUILT`) and a file-count pass (`at most N files|refs|scripts|templates`, `MAX_FILES`, `file count`, `18 refs`, `len(refs) ==`) over the skill folder, command, its two test files, the return-contract test and the design.

Result: 0 violations, nothing new since round 1. The hits that remain on this skill state that no limit applies (`docs/designs/sc-iteration-plan.md:43` D13, `:76` DV14, `:96`), or name a product limit on data (`E-ITER-THEME-TOO-LARGE` at `SKILL.md:148`, `data/error-codes.json:153`, `scripts/lib/themes.py:70`; `gh.py:69` is the exit code 127 of a missing program), or are history under `.dev/` (design reviews, finished plan packages including the new I-2c package, which states DV14 only to withdraw the cap). Other skills' real limits (`tests/skills/test_coordinator_protocol.py:26, 30`, `Makefile:435` architecture lint, `cli/` code) are not this skill's and stay. No file-count cap and no count assert that acts as a ceiling. No `src/superclaude/` path in the installed skill, refs or command.

## 5. Repo checks

Run in a scratch export of the commit (`/tmp/verify-planning-i2c/head`, `uv sync --extra dev`; HOME redirected for the test runs). Script `/tmp/verify-planning-i2c/run-checks.sh`, logs `/tmp/verify-planning-i2c/logs-head/`. Nothing failed, so there was nothing to compare with the base.

| Check | Result |
|---|---|
| `make sync-dev` then `make verify-sync` | pass ("All components in sync") |
| `make lint-architecture` | pass, 0 errors, 5 warnings (`brainstorm.md`, `reflect.md`, `spec-panel-stoprule.md`, `spec-panel.md`, `troubleshoot.md`); none is a file this commit changes; the iteration command is 101 lines |
| `uvx ruff@0.15.20 check` and `format --check` on the changed tests and the skill scripts | pass |
| the same on `src/ tests/` (what CI runs) | pass, 1,335 files already formatted |
| `tests/skills/test_worker_contract.py` | 1,252 passed |
| `tests/skills/test_turn_end_marker.py` | 11 passed |
| `tests/skills/test_iteration_plan_protocol.py` and `test_iteration_plan_return_contract.py` | 324 passed |
| `tests/commands/test_iteration_plan_command.py` | 55 passed |
| `tests/hooks/test_iterplan_guard_lists.py` and `test_iterplan_worker_guard.py` | 22 passed |
| `tests/skills/iteration_plan` (whole folder) | 1,091 passed, 2 skipped |
| the eight names the ClickUp tests import | all eight present in `tests/skills/test_iteration_plan_protocol.py` (checked by name; the ClickUp tests were not run) |

I did not run `tests/cli/test_install_hooks.py` (it installs hooks) or the ClickUp skill's tests.

## 6. Builder's report against the files

Report: `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2c.md` at the commit.

| Claim | Evidence | Supported |
|---|---|---|
| Branch starts from `5e8705024`, one commit on top, pushed, no pull request | `git rev-parse` and `git ls-remote origin` give `2d8b6c667`; log shows `5e8705024` below it | yes |
| Plan `TASK-WF-buildI2CRequest-20261215-062230`, 17 tasks, archived to `done/`; first plan replaced after one blocking finding | package is under `.dev/tasks/done/`; the first is under `.dev/tasks/archive/` | yes (the per-task reviews were not read) |
| Items 1 to 5 (tables, run folder rows, design wording, M9, wording) | sections 1 and 2 | yes, with the gaps in section 3 |
| Item 7, `~` expansion, guard kept strict, three tests that fail without it | `state.py:80-81`, guard untouched, probe M1 | yes |
| Item 8, collision detected and both pairs named, id format kept | `workmap.py:307-317`, `test_map.py:328`, probe M2; loader refusal at `config.py:430-439` | yes; a deviation from the brief, recorded |
| Item 9, `E-ITER-USAGE` in JSON, table, tests; 38 everywhere | probe M4; design sections 12 and 14 say 38 | yes |
| Only code changes are items 7, 8, 9 and `dir=` | `git diff --stat` over `scripts/` shows `iterplan.py` (+4), `state.py`, `workmap.py` only | yes |
| "All sixteen refs and the code-behaviour sentences of `SKILL.md` were read sentence by sentence and cell by cell against the code" | section 3: at least 24 re-read statements in those refs and `SKILL.md` still differ from the code | **no** |
| "Six read-only checker agents listed candidate drifts per group of refs; I re-read every cited code range before changing a sentence" | not checkable; the result shows what the pass did not catch | not supported by outcome |
| `E-ITER-CYCLE` data row changed from waves "3, 7" to "3" | `data/error-codes.json:145` and `SKILL.md:147`; the design records it in DV15; the builder lists it as an open question | yes; it narrows data to match the code instead of stopping, as the brief says to stop when the code is wrong against the design (Note) |
| `make verify-sync`, `lint-architecture` (0 errors, 5 warnings), ruff on 1,335 files | rerun, same numbers | yes |
| Full set 2,809 passed, 2 skipped | my groups: 1,252 + 11 + 324 + 55 + 22 + 1,091 = 2,755 (the rest is `tests/cli/test_install_hooks.py`, which I did not run, and overlap between my groups) with the same 2 skipped | partly checked |
| "No path under `.claude/` is staged" | `git diff --stat` of the commit lists no `.claude/` path | yes |
| The builder's final-review notes list four known omissions (`return-contract.md:7`, `user guide :505`, `approve.md:10`, `apply.md:18`) | all four still read as the notes say | yes, and they were left unfixed |
| Open questions for the owner (nine) | each matches the code I read (`status --final` deletes the lock; `E-ITER-ROUTE-MISSING` raised nowhere, confirmed by grep; MAP-13 and MAP-14 skip the `shared-scope` exclusion) | yes |

## 7. Findings

Blocking (rule: a rule table or rule sentence that omits or misstates a condition the code enforces; plus a report claim the files do not support):
- B1 to B16 in section 3, table B. Re-read by me.
- C1: the builder's report claim of a complete sentence-by-sentence sweep (section 6). What changes if corrected: the claim is withdrawn or the sweep is redone.
- U1: every row of table U is Blocking if it holds; it was reported by an independent reviewer, not re-read by me. Evidence of the pattern: all 24 re-read findings held, none was a false alarm.

Medium (a real defect that nothing named rests on):
- M-1: `refs/intake.md:20` (run root default) is not pinned by any test; probe M10. Same for the "wait codes print no block" sentence at `refs/return-contract.md:3` (probe M15). A later edit can drop either and all tests pass.
- M-2: item 8 was met by detection, not by the unambiguous join the brief asked for (explained; the owner decision is in the report). A map built from a config the loader would refuse still cannot lose a story.
- M-3: `scripts/lib/selection.py:337-348` against `mapcheck.py:59` (reviewer MS-D7): MAP-2 reads the issue state from `keys.tsv`, `select` the state after the live read, so an issue reopened since the snapshot could be selected and then fail MAP-2. This is a code question, not a ref drift; not tested by me.
- M-4: `data/vocabulary.json:383-392` lists no `person` ruling under wave 5 although `select` reads it (rule 15), so a `person` ruling does not mark wave 5 stale (reviewer MS code-side note; not tested by me).
- M-5: `state.py:597, 947` and `qa.py:85` document a `NEXT wave=` line that no code prints.

Note:
- `docs/user-guide/commands.md:505` Output line says "under the config's `run_root`" without the default.
- The 28 wording notes of the reviewers (section 3).
- `SKILL.md:15` says `dir=` is `<run root>/<run-id>`; it is the resolved real path (`state.py:81`), which differs textually under a symlinked root.
- The data row `E-ITER-CYCLE` narrowing (section 6).

What would change if corrected: B1 to B16 and table U are text edits in the refs, `SKILL.md`, the command and `error-codes.json` cells (the both-ways test then needs the same edit in the table); no code changes. M-3 and M-4 go to the owner with the nine open questions already in the builder's report.

## 8. What I could not verify

- The reflect run is a reduced form (section 3); the findings in table U and the reviewers' notes were not re-read by me line by line (in table B, the clause of B12 that a missing Status, Pipeline or Approved field only makes a repository not watcher-ready, and the `.code`-less `E-ITER-USAGE` exit are the reviewer's reading of `intake.py:239-283`; I re-read the raise sites at `:154, 190` and the exit code path); the reviewers' no-drift lists are their word, not re-checked.
- Reviewer coverage gaps they named: `refs/` statements about the `superclaude review` engine flags (`merge`, `ledger revise|verdict|defer`), the prompt templates and qa-check lists, `workers.end_check`, `selection.iteration_moves`, `planrecord.py`, `templates/build/status.md` and `approval-brief.md` were not read by any of us. The reviewer for assign, dependencies, themes, links, review and cards did not open the engine commands.
- `tests/cli/test_install_hooks.py` and the ClickUp skill's tests were not run; the eight imported names were checked by name only.
- The builder's per-task reviews, the first plan's failed review and its repair route: only the archived packages exist; not audited.
- Whether the three mutation windows changed anything a reviewer read: I compared the restored files with the commit and re-read each line I rely on; a reviewer finding that rests on a line I did not re-read could in theory carry a mutation artifact. One reviewer saw a stray `.orig` file once; the export has none now.
- The calibrated confidence of a blind re-grade was not run this round (no per-card calibration).

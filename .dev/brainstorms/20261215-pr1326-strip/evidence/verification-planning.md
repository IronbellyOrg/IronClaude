# Verification: Skill A, planning (`/sc:iteration-plan`), increment I-2b

Verifier: supervised verifier for the general IronFlow coordinator, 15 Dec 2026. Read-only on every worktree, branch, GitHub and `~/.claude` (every command ran against an export of the commit under `/tmp/verify-planning-i2b/`; the build worktree was only read with `git show`, `git grep`, `git diff` and `gh ... view/list`).

Checked: branch `clayphi/iteration-plan-build-i2`, pushed head `5e8705024ac6d338f80ac2f628f3170b416c8079` (one commit on top of base `a3be2d49694257c846d704f33aeea0c6851fe210`: "feat(iteration-plan): I-2b, size caps withdrawn and the skill aligned to the SC skills"). The head was not pushed when I started; I waited for it (about 26 minutes) and checked only the pushed commit. No pull request exists for the branch (`gh pr list`, empty).

## Verdict: PASS

No finding is Blocking. There is no remaining cap, no section the exemplars have that is missing, no claim in the builder's report that the files contradict in a way a reader would act on, and no failing check. The change leaves 9 Medium findings and 11 Notes. Eight of the Medium ones are of one kind: a reference file or design row that is true but incomplete, or one cell that reads differently from the code; the ninth is a test assert that cannot fail and was already in the base. None of them is a cap. Details in section 6.

One disagreement you should know about: the blind calibrator that re-graded my merged findings (section 1) would grade M1 to M6 and M9 as Blocking, on the reading that a rule table which omits a condition the code enforces is a missing required behaviour. I did not take that grade. The brief defines Blocking as a remaining cap, a missing exemplar section, a report claim the files do not support, or a failing check the change caused, and none of the seven is any of those; the scripts decide every case the tables describe, and a person following a short row still gets the full message from the failing check. If you want the stricter reading, the verdict becomes FAIL on those seven and the fix is the small follow-up commit described next.

What this means in plain words: the size limits are gone from every tracked file that states a limit on this skill, the skill now has the sections the exemplar skills have, and the checks the change touched pass. The part I would not call finished is the "tables written from the code" work: a careful reader found 4 map rows that leave out conditions the code enforces, 1 selection rule whose wording is wider than the code, 1 wrong sentence about who may record a `person` ruling, and the run-folder default is not written down. They are cheap to correct and none of them changes behaviour.

Coordinator decision, one only: finding M6 (the default run folder is never stated, so a session that resumes a run cannot build the run folder path from the skill text alone) is the one I would fix before a pull request opens. I graded it Medium because the text says plainly what is missing and a wrong guess ends in the harmless `E-ITER-RUN-NOT-FOUND`; if you read "say how the run folder is found" as required behaviour, it is Blocking. Yes: M6 and the other Mediums are fixed in one small follow-up commit on this branch before the pull request. No: they go into the pull request as known follow-ups and nothing else changes.

## 1. Check 1: /sc:reflect (post-execution deviation audit, UC-2)

Run as `--mode post --spec planning-inputs/spec.md --diff planning-inputs/i2b.diff --no-promote`, output under `reflect-planning/` in this folder (stub-first `REPORT.md`, `audit.log`, `artifacts/input-snapshot.yaml`, `reviewer-briefs/`, `reviewer-cards/merged-card.md`, `return-contract.yaml`, `calibration.md`). Spec = the audit's change list (section 4, items 1 to 10) plus the revised design, verbatim. Work = the I-2b commit, exported with `git archive` so the reviewers read files and never the live worktree.

How it was run, stated honestly (it is a reduced form of the full protocol, as the ClickUp check was): Tier 1 grounding and the cap, exemplar and claim checks were done by me; Tier 2 was two read-only `reflect-reviewer` agents on different model classes (sonnet on the skill folder against the code, opus on the command, tests, design and the builder's report), each with its own brief. Their answers were cut off once by the tool; I asked for the rest and got it in full. I re-read every cited line of the merged findings myself (the evidence step), ran one blind calibration pass on the merged card with a third class (haiku), and merged the two cards by hand. The adversarial merge skill, the per-card calibration and the evidence-validator agent were not run; `merge_method` is therefore a manual merge, not `adversarial`. The executor's model class is unknown, so the anti-self-confirmation guarantee is weakened. Promotion (Wave 7) and remediation were suppressed.

Result by the skill's taxonomy: Authorized expansion 1, Necessary deviation 1, Drift 18 (9 Medium, 9 Note; three of them, N2, M9 and N11, were already in the base), Regression 0. Calibrated confidence: 0.73 (citation grounding 0.88, coverage completeness 0.78, classification clarity 0.54, risk surface 0.70, actionability 0.75; below the 0.85 line, so the run is marked partial). Its per-finding confidences are 0.85 to 1.00 for every factual finding except N2 (0.40), N6 (0.55), N9 (0.64) and N7 (0.73); its spot-checks of M1 to M6 and N5 against the code agreed with mine. Where it disagreed with me on a grade: it wants M1 to M6 and N5 Blocking and M7, M8 Note; I moved N5 to Medium (a test assert that cannot fail is a real defect in substance; it became M9, and the id N5 is not used) and kept the others as graded, for the reason in the verdict. It also noted that N2 is not a defect (the text says "quiet", not that this is a data key) and that the "default team file only" part of M6 is an inference, not something the code states; I kept N2 as a Note and softened M6 below. The calibrator's full text is in `reflect-planning/calibration.md`.

Per item of the change list:

| Item | Required | Found |
|---|---|---|
| 1 | `SKILL.md`: purpose, `## Inputs`, spawn form and retry rule, `## Files of this skill`, `## Return contract`, `## Error handling` | Met. Sections at `SKILL.md:21, 41, 54, 84, 108, 117, 121, 165, 176`; file table equals the folder both ways; 37 error rows equal `data/error-codes.json`. |
| 2 | Term table: `<run dir>` absolute with `~` expanded; `<run-id>`; `--session` | Met (`SKILL.md:34-39`). The default run root is missing (M6). |
| 3 | Delete `refs/files.md` and `refs/errors.md` | Met. 16 refs remain; no reference to the two names anywhere in `src/`, `tests/`, `docs/`, `plugins/`. |
| 4 | `refs/select.md` 16 rules, `refs/map.md` 26 checks, written from the code | Met in form. Selection rules 1 to 15 equal `selection.py`; 22 of 26 map rows equal their `map_<n>` body. Drifts M1 to M4. |
| 5 | assign, dependencies, approve, apply, cards and the three pointers | Met. Assign rule 7 corrected; seven assign slugs and eight split slugs equal the data; five hard-edge sources equal `selection.py:353-383`; write-plan rules in words only. Drifts M5, N2, N3. |
| 6 | Command: `## Options`, `## Examples`, no Required Input, no `--wave`, no `--unattended` | Met (`commands/iteration-plan.md:30-52`; nine sections in the design's order; Boundaries equal to Will Do and Will Not Do). |
| 7 | User guide section: Options and Examples | Met (`docs/user-guide/commands.md:481-503`, same seven flags and forms). |
| 8 | Tests: remove size constants, asserts and three negatives; add the checks, each with a negative | Met. Ten new checks exist and each can fail (15 of 15 single breaks in my mutation probe were caught, section 4). Two wording leftovers (N4) and one vacuous assert carried over from the base (M9). |
| 9 | Run `test_worker_contract.py` and `test_turn_end_marker.py` | Met, both pass (section 4). |
| 10 | Design: D13 row, DV14, DV15, size rows, counts | Met in both design files. Two rows stale (M7, M8). |
| Mandatory 1 to 6 | Absolute `<run dir>`, `<run-id>`, run-folder lookup, tables from code, words-only in approve and apply, one read of every ref sentence against its code | 1, 2, 4, 5 met; 3 partly (M6); 6 was done for the tables the builder named but missed the drifts above. |

## 2. Check 2: sweep for the cap

Commands (read-only, over the commit's tracked files, `git grep` at `5e8705024`): the brief's exact pattern, then a supplementary pattern (`127`, `87-line`, `200-line`, `60-line`, `25 lines`, `line cap`, `budget`, `router`, `fits the`, `line limit`, `at most N lines`, `MAX_UNBUILT`), then a file-count pass (`at most N files|refs|scripts|templates`, `MAX_FILES`, `file count`, `18 refs`, `len(refs) ==`). Raw output: `reflect-planning/artifacts/sweep-pass1-raw.txt` (1,792 lines; almost all history).

Result: 0 violations. Every hit falls in one of five groups.

| Group | Hits | Verdict |
|---|---|---|
| The skill's own surface (skill folder, command, its two test files, `tests/skills/iteration_plan`, `docs/designs/sc-iteration-plan.md`, user guide section, `design-spec.md`, `result.md`, `CHANGELOG.md`) | `docs/designs/sc-iteration-plan.md:43, 76, 96` and `design-spec.md:45, 78, 98` (D13 "No line limit applies to any of these files", DV14 "No size limit"), `result.md:33` ("no line limit, DV14"): they state that there is no limit or name the voided one. `SKILL.md:147`, `data/error-codes.json:146`, `scripts/lib/themes.py:70` (`E-ITER-THEME-TOO-LARGE`, a theme of too many issues), `config.py:319`, `journal.py:30`, `review.py:131`, `state.py:45` (an id of 24 or 64 characters, a claim of 300): product limits on data, not on a file. `design-spec.md:488` and the shipped copy `:486` (`maxTurns`): the worker's turn budget. | Fine. No violation. |
| Tracked history of the iteration skill under `.dev/` | `merged-requirements.md` (7), `seed-brief.md` (3), `review*/design-spec-before-*.md` (about 13 each), `nested/adversarial-1/**`, `design-parts/*`, and the finished plan packages under `.dev/tasks/done/` and `.dev/tasks/archive/` (I-1, I-2, I-2b) | Frozen history. DV14 says the requirements file "stays as written; the design wins", and a finished package cannot be edited (`E-PLAN-CHANGED`). The I-2b plan itself states the caps only to withdraw them (`...031052.md:20, 54-70, 228`). Fine, but see N6 for one wording point. |
| Other skills' own real limits | `tests/skills/test_coordinator_protocol.py:26, 30, 163, 341` (`MAX_REF_LINES = 25`, `MAX_SKILL_LINES = 200`), `tests/skills/test_git_protocol.py:292`, `Makefile:435` (`lint-architecture` Check 3/4, the real repo limit on commands: warn above 200, error above 500), `src/superclaude/cli/audit/escalation.py:23`, `pr_submit/fsm.py:381`, `cli/observe/render.py`, `cli/sweep/probes.py:2191`, `cli/estimate/acquire.py:181`, and about 30 documents or test comments of other products | Leave. Not this skill, and they are real. |
| Unrelated text | `CHANGELOG.md:74, 318, 321, 335, 756` (a round cap, loopback ports, a version string), `S/refs/assign.md:38` and `S/refs/themes.md:11` ("fits the profile", "fits the feature's meaning"), `docs/user-guide/commands.md:723` (the `/sc:sweep` section's own size limits) | Fine. |

File-count pass: no file-count cap and no count assert that acts as a ceiling. The ref set in `check_layout` (`tests/skills/test_iteration_plan_protocol.py:138-141`) is a named list that must equal the folder in both directions, which the design calls a completeness check. The counts in the tests (4 waits, 9 return keys, 37 codes) are the product's own rules.

One related check: no `src/superclaude/` path in the installed `SKILL.md`, refs or command (the repo rule for installed files); 0 hits. (`S/` below means `src/superclaude/skills/sc-iteration-plan-protocol/`.)

## 3. Check 3: comparison with the exemplars

Compared the headings and content of the skill, command, refs and tests with `sc:issue`, `closeout`, `workflow`, `implement`, `pr-submit`, `post-release`, `troubleshoot`, `reflect` (and `coordinator` and `git`, the models the audit named). Heading lists were read with `grep` in this checkout; `SKILL.md` and the command were read in full.

| What the exemplars have | Iteration skill at the commit |
|---|---|
| Files table in `SKILL.md` (issue `:24`, closeout `:28`, coordinator `:19`) | Present, `SKILL.md:54`, compared with the folder in both directions by a test. |
| Error table in `SKILL.md` (issue `:186`, closeout `:74`, coordinator `:85`) | Present, `SKILL.md:121`, 37 rows, compared with the JSON in both directions. |
| Rules as tables or numbered rules | Rules are bullets in `SKILL.md:41`; the 16 selection rules, 26 map checks, 7 assign rules and 8 split rules are tables in the refs. This matches revised-design 2.2. |
| Inputs, Required Input (issue, workflow, implement, pr-submit) | `## Inputs` with a command-form table and a Term table (`SKILL.md:21-39`). |
| Return contract (issue `:126`, closeout `:70`, pr-submit `:255`) | `## Return contract` (`SKILL.md:117`), nine keys, detail in `refs/return-contract.md`. |
| Will Do and Will Not Do (closeout, coordinator, issue, pr-submit, troubleshoot) | Present (`SKILL.md:165, 176`), word for word equal to the command's Boundaries by test. |
| Options and Examples in the command (7 of 8 exemplars have Options; issue, closeout, workflow, post-release, troubleshoot, reflect have Examples) | Present (`commands/iteration-plan.md:30, 42`); the user guide has both. |
| Tests of structure with paired negatives (coordinator, closeout) | Present: ten new checks, 16 paired negatives in the command test, many in the protocol test; the mutation probe caught 15 of 15 breaks. |
| A "Workers and the spawn rule" section and a "Repository and GitHub call rules" section (issue, closeout) | Not present as sections. The spawn call form and retry rule are in `## Rules` (`SKILL.md:46-47`), and the write limits are in Rules (`:50`) and Will Not Do. Revised-design section 5 deliberately did not take these as sections ("the session makes no repository call itself"). Note N12. |

Is anything the cap squeezed still missing? No section. The content gaps are the ones in section 6 (M1 to M6). Is anything over-long with no reason? Sizes at the commit: `SKILL.md` 184 lines (it holds the 37-row error table and the file table), command 101 lines (below the `make lint-architecture` warning at 200; the same check warns on five other commands), refs 12 to 67 lines each (519 in all). Those sizes follow from the content. The only repetition worth a Note is that the "never write over a set value" rule appears four times (N10).

## 4. Check 4: repo checks

Run in a scratch export of the commit (`/tmp/verify-planning-i2b/head`, `uv sync --extra dev` there; HOME redirected for the test runs). Script: `/tmp/verify-planning-i2b/run-checks.sh`; logs `/tmp/verify-planning-i2b/logs-head/`. Nothing failed, so there was nothing to compare with the base commit.

| Check | Result |
|---|---|
| `make sync-dev` then `make verify-sync` | pass ("All components in sync"; `sc-iteration-plan-protocol`, `iterplan-worker.md`, `iteration-plan.md`, `iterplan-worker-guard.sh` listed) |
| `make lint-architecture` | pass, 0 errors, 5 warnings: `brainstorm.md` (214 lines), `reflect.md` (315), `spec-panel-stoprule.md` (481), `spec-panel.md` (488), `troubleshoot.md` (226). None is a file this change touches; the iteration command is 101 lines. The builder said it had not compared the warnings with the base; they are all other commands and the commit changes no other command. |
| `uvx ruff@0.15.20 check` and `format --check` on the two changed test files | pass (2 files already formatted) |
| the same on `src/ tests/` (what CI runs) | pass, 1,335 files already formatted (the number the builder logged) |
| `tests/skills/test_worker_contract.py` | 1,252 passed |
| `tests/skills/test_turn_end_marker.py` | 11 passed |
| `tests/skills/test_iteration_plan_protocol.py` and `test_iteration_plan_return_contract.py` | 147 passed |
| `tests/commands/test_iteration_plan_command.py` | 46 passed |
| `tests/hooks/test_iterplan_guard_lists.py` and `test_iterplan_worker_guard.py` | 22 passed |
| `tests/skills/iteration_plan` (the whole folder) | 1,087 passed, 2 skipped |

The builder's whole-set figure (2,619 passed, 2 skipped, `t18-full.log:110`) equals my groups (2,565 passed) plus `tests/cli/test_install_hooks.py` (54 tests, in the builder's log tail), with the same 2 skipped. I did not run `test_install_hooks.py` (it installs hooks) nor the ClickUp skill's tests.

Mutation probe (my own addition, scratch copy only, one break at a time, restored after each; `/tmp/verify-planning-i2b/mutate.sh`, result in `/tmp/verify-planning-i2b/logs-head/mutations.txt`): the control passed; all 15 breaks failed a test: drop the `E-ITER-CYCLE` error row, drop the MAP-13 row, rename a path in the file table, add a ref the table does not name, renumber selection rule 3, change a reason word, add a `REQ 7.8` citation to a ref, blank a Term meaning, rename `## Return contract`, change an exit cell, add `--wave` to an example, drop `## Examples`, drop an Options row, use an unknown flag in an example, add a Required Input section. Not caught, by design: a changed condition that keeps its id and words (the revised design says so in its risk row), which is why the table drifts in section 6 exist.

## 5. Check 5: the builder's report against the files

Report: `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2b.md` at the commit. Every claim read against the commit:

| Claim | Evidence | Supported |
|---|---|---|
| Branch starts from `a3be2d496`, no pull request, pushed | `git rev-parse 5e8705024^` = `a3be2d496...`; `gh pr list --head clayphi/iteration-plan-build-i2` is empty; origin head is the commit | yes |
| PR 1326 (I-1) is a separate branch | `gh pr view 1326`: head `clayphi/iteration-plan-build-i1`, open | yes |
| 18 tasks, each `compliant`, `FINAL: pass` | `progress.md` of the done package: T1 to T18 `complete verdict=compliant`, then `FINAL: pass` | yes |
| `SKILL.md` is 184 lines | `wc -l` = 184 | yes |
| 16 refs remain; `files.md` and `errors.md` deleted; no `.claude/` path staged | 16 files in `refs/`; the commit lists 0 paths under `.claude/` | yes (the stale local copies cannot be seen in an export) |
| 37 codes in a table generated from the JSON | 37 rows, equal to `data/error-codes.json` (a test compares both ways) | yes |
| Term table: `<run dir>` absolute with `~` expanded; `<run-id>`; `--session` fallback | `SKILL.md:36-38` | yes |
| `select.md` 16 rules; `map.md` 26 checks, lane-order bullet, write-intents bullet; MAP-21 "durations only" | read against `selection.py` and `mapcheck.py`; MAP-21 uses `TIME_FIGURE` only | yes in form; five rows incomplete or wider than the code (M1 to M4, N1) |
| `assign.md` rewritten, ids equal `assign_rules` and `split_rules` | seven and eight slugs equal `vocabulary.json:343-361` | yes; one wrong sentence (M5) |
| `dependencies.md` kind table, five sources, corrected sentences | five sources equal `selection.py:353-383`; two columns added (N8) | yes |
| `approve.md` write plan in words only; `apply.md` loses two citations; `cards.md` around `## The worker loop`, three pointers name it | read; no Approved write text; no `REQ n` | yes |
| Command: seven flags, seven examples, nine sections in order, Will and Will Not unchanged | `commands/iteration-plan.md`; the commit has no hunk in Boundaries | yes |
| User guide has Options and Examples with the same flags and forms | `docs/user-guide/commands.md:481-503` | yes |
| Both test files lost every size constant, assert and negative | reviewer 2 and my grep: gone; the remaining counts are product rules | yes |
| 16 paired negatives in the command test | 7 Options cases plus 9 Examples cases | yes |
| Eight names the ClickUp tests import are unchanged and import | the ClickUp worktree imports `DENY_BRANCHES, DENY_NAMES, _files, _frontmatter, _rel, _section, _table_rows` (protocol test) and `LITERAL_PATTERNS` (`test_api_facts.py:15`): eight distinct names; none is touched by the commit | yes (their tests were not run) |
| Design: D13 row with the driver clause word for word; DV14; DV15; matching departures rows; "18 refs" to "16 refs"; `result.md` lost the 127 and 60 clause | read in both design files; `result.md:33` lost "100 lines at most" as well | yes, except the DV15 departures row (M7) and the section 14 description (M8) |
| `verify-sync` passes; `lint-architecture` 0 errors 5 warnings; ruff 0.15.20 passes on 1,335 files | rerun, same numbers | yes |
| 2,619 passed, 2 skipped | reproduced as 2,565 plus the 54 of `test_install_hooks.py`, 2 skipped | yes (the 54 not rerun) |
| "The final search finds no size-limit text" | my sweep, section 2 | yes |
| "DV15 differences: selection rules 4, 7, 9, 10 and 13, map checks 12, 25, 26, the lane order" | `design-spec.md:79` | yes in the paragraph; the table row at `:99` still says 4, 7, 13 (M7) |
| Eight tasks and Task 15 needed one fix cycle; task reviews by fresh reviewers; the first plan failed with three blockers | artifacts under `.dev/tasks/done/.../artifacts/retries/` | not checked (process history, not a deliverable) |

No claim is contradicted. Two are only partly true (M7, and the "tables written from the code" claim, where five rows are incomplete).

## 6. Findings

Grades as the brief and the reflect skill define them: Blocking would change a named decision, required behaviour or acceptance check, or a required item is missing, or a safety boundary breaks; Medium is a real defect that nothing named rests on; Note is wording or form. Paths are repo-relative; `S/` is `src/superclaude/skills/sc-iteration-plan-protocol/`; `DS` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (its shipped copy `docs/designs/sc-iteration-plan.md` has the same text two lines earlier). Every line below was re-read by me. The full evidence is in `reflect-planning/reviewer-cards/merged-card.md`.

Blocking: none.

| id | Grade | File:line | Evidence | What changes if corrected |
|---|---|---|---|---|
| M1 | Medium | `S/refs/map.md:50` | The MAP-25 row leaves out four failures the code raises: a task whose person has no story, a task id that is not `<feature>-<person>`, a merge across people, "the stories of the tasks are not the stories of the plan" (`S/scripts/lib/mapcheck.py:537-547`) | the row lists four more conditions |
| M2 | Medium | `S/refs/map.md:51` | MAP-26 says "the reason none belongs to other only"; the code also fails a listed theme not carrying reason `listed` and a theme in `other` with a reason other than `none` or `approver-choice` (`mapcheck.py:596-606`) | two more conditions in the row |
| M3 | Medium | `S/refs/map.md:38` | MAP-13 names active, write access and capabilities; the code calls `assignment.is_candidate`, which also applies the light profile (`mapcheck.py:279`, `assignment.py:117`) | the row gains the light-profile condition |
| M4 | Medium | `S/refs/select.md:28` | Rule 16 says a hard prerequisite "is open and is out of the plan"; the code skips any prerequisite that is not a row of the selection (`selection.py:246-250`), so an open outside blocker never puts a story out | the cell says "is a selection row that is out" |
| M5 | Medium | `S/refs/assign.md:59` (and `:26`) | "`person` ... Both are approver rulings"; `S/data/vocabulary.json:39-46` lists `person` under approver-or-cited, so the session may record it with a cited source | `person` reads as approver or cited source |
| M6 | Medium | `S/SKILL.md:28, 31, 36`; `S/refs/intake.md:20`; command Options row for `--resume` | Revised design section 3, item 3 asks the `--resume` and `--status` rows to say how the run folder is found. They say "find the run folder"; the default run root `~/.local/state/superclaude/iteration-plan/runs` (`S/scripts/lib/config.py:21`) is written nowhere in the skill text, and the text does not say what a resuming session should do for the run root (an inference, not a stated rule: `--config` is refused with `--resume`, so the only team file left to read is the default one). The plain sentence about a non-default team file is present and true (`SKILL.md:36`; no resolver exists, `state.py:108-111` takes only a path) | the rows gain the default and the rule; a wrong guess now ends in `E-ITER-RUN-NOT-FOUND`, nothing unsafe |
| M7 | Medium | `DS:99`; `docs/designs/sc-iteration-plan.md:97` | The DV15 paragraph (`DS:79`) lists selection rules 4, 7, 9, 10, 13; the DV15 row of the departures table says "4, 7 and 13", and the report says the matching rows were patched | the row gains rules 9 and 10; a builder who reads the table first misses two departures |
| M8 | Medium | `DS:866`; `docs/designs/sc-iteration-plan.md:864` | The section 14 description of the protocol test names the select, map, assign, split and citation checks and leaves out `check_loop_pointers`, `check_terms_defined`, `check_copied_values` | the description gains three checks; nothing that runs changes |
| M9 | Medium (already in the base) | `tests/skills/test_iteration_plan_protocol.py:176-179` | in `check_skill_md` the second `assert` is a substring of the first, so the project command path in `SKILL.md` is never actually checked: deleting the sentence that names `.claude/commands/sc/iteration-plan.md` would not fail the test. The same text is at the base (`:177-180`), and revised-design 4.2 says to keep this assert, so the builder kept it; the command test does it right by removing the installed path first (`test_iteration_plan_command.py:100-102`). A test that cannot fail on the thing it names is a real defect, so not a Note; the id N5 is not used | the project path becomes pinned |
| N1 | Note | `S/refs/map.md:48` | MAP-23 omits that the author must be the approver (`mapcheck.py:497-499`) | wording |
| N2 | Note | `S/refs/cards.md:7` | "`quiet`, 90 seconds": the data key is `quiet_seconds` (`S/data/thresholds.json:2`); carried over from the base | wording |
| N3 | Note | `S/refs/assign.md:16, 30`; `S/refs/apply.md:9`; `S/refs/select.md:39` | built-in tags omitted ("any other tag a team declares"); rule 5 ignores partners placed by rule 5; "not set" omits Status Backlog (`writeplan.py:409`); the ruling list omits `person` | wording |
| N4 | Note | `tests/skills/test_iteration_plan_protocol.py:130, 525, 808, 814, 1027` | the section comment still says "layout and size"; four names or docstrings still say "the router" | wording |
| N6 | Note | `DS:78, 79, 1072, 1206` | DV14 ends "(the rule below)" and not the spec's "(`DS:79`)"; DV15 lists rule 7 twice and out of order; the Q12 text points to a title that is no longer in the file; the risk row adds a standing duty the spec did not ask for | wording |
| N7 | Note | `tests/skills/test_iteration_plan_protocol.py:446-450` | `check_copied_values` compares route words both ways; the spec asks only that a copied value is in the JSON. Stricter, not weaker | none |
| N8 | Note (Necessary deviation) | `S/refs/dependencies.md:12-19` | the kind table gained "In the cycle check" and "In lanes" columns; it fits `themes.py:34-39` and `workmap.py:32` | none |
| N9 | Note (Authorized expansion) | `DS:79` | DV15 records rules 9 and 10 and a second rule-7 difference. Allowed by revised-design section 3, item 4 ("every difference goes to DV15") | none |
| N10 | Note | `S/SKILL.md:15, 50, 178`; command `:71` | the "never write over a set value" rule appears four times; only Will Not Do and the Boundaries must match by test | fewer repeats |
| N11 | Note | `src/superclaude/commands/iteration-plan.md:9` | `argument-hint` lacks `--take-over`, `--amend-config`, `--refresh`, which Usage and Options list; the same in the base | wording |
| N12 | Note | `S/SKILL.md` | no separate "Workers and the spawn rule" or "Repository and GitHub call rules" sections as `sc:issue` and `sc:closeout` have; the content is in Rules and Will Not Do, and the design left them out on purpose | optional |

The open items the builder and the design already list (`E-ITER-USAGE` not in the error table, `E-ITER-ROUTE-MISSING` raised nowhere, which side of a requirements-versus-code difference is right, where the commits land) are unchanged and are not findings of mine.

## 7. What I could not verify

- The two stale `.claude/` copies that the builder says it removed: `.claude/` is not in an export; the commit stages no `.claude/` path.
- `tests/cli/test_install_hooks.py` and the builder's single full-set run: not re-run (the arithmetic fits, section 4). The ClickUp skill's own tests: not run (a different worktree).
- `S/refs/intake.md`, `snapshot.md`, the link and review ref bodies and `publish.md` against their code, and `apply.md` against `apply.py` beyond its two reworded bullets: not read line by line. The four drifts the audit already knew were fixed; I found six more in what I did read, so more may exist in what I did not.
- The builder's per-task review artifacts and the claim that eight tasks needed one fix cycle: not read.
- Whether the first plan's failed review and the repair route happened as described: only the archived packages exist; not audited.
- The reflect run is a reduced form of the protocol (section 1): no adversarial merge, per-card calibration or evidence-validator agent; the executor class is unknown. The calibrated confidence rests on one haiku pass.
- A line-by-line comparison of the two 1,200-line design files beyond the hunks of this commit. Older differences exist (for example the person name versus "the owner" in the D12 row and Q11); they predate I-2b.

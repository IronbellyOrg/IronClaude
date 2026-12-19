Status: complete except two open items: the work package is not archived (final review returned issues about saved review prompts), and three bot findings are left open by the cap (see "Pull request" and "Not verified")

# Result: strip the iteration ClickUp skill and finish it

Written by the supervised builder for the general IronFlow coordinator session. Worktree `iteration-clickup-build-c2`, branch `clayphi/iteration-clickup-build-c2`, issue 1360. Brief: `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/strip-and-finish-clickup.md`. Pull request 1481 is open (see "Pull request").

## In plain words

Background: the `/sc:iteration-clickup` skill (it builds the ClickUp items of one iteration from a planning run) was 10,614 lines of script and 28,906 lines of tests, and it created nothing in ClickUp. It is now about 2,940 lines of script and 3,030 lines of tests, and it creates the items.

What each answer does: No answer needed. The coordinator reviews, then orders the pull request (`/sc:pr-submit --monitor 3`) and the one rerun of the dry run on the planning skill's real plan. Until that rerun, the real plan is untested here.

Risks: a real create (not a dry run) has never been run against ClickUp, by order. Everything it does is tested on a stateful fake of ClickUp and on a dry run against live reads.

The dry run on the planning skill's real plan is done (see "The dry run and the fixes"): it found one real mismatch (the planning skill's `other` feature), fixed in this pull request.

## What was stripped

- Scripts: `inputs.py`, `texts.py`, `state.py`, `journal.py`, `approvals.py` (and the old `preview.py`, rewritten smaller). Contract checks on plan files, planning-skill test imports, the planning worker request (`E-CLK-NEEDS-PLAN-SKILL`), receipts and receipt import, iteration records, the shared iteration key folder, run lock and take-over, the API facts file and its test, the probe command, the planted-token tests and the no-write scanners. One check stays that the token is never printed (in `test_flow.py` and the protocol test).
- Skill data and text: `data/` (api-surface, error-codes, jargon, vocabulary), `refs/intake.md`, `refs/preview.md`, `refs/return-contract.md`, `templates/build/`, `templates/prompts/`, `templates/record.md`, `templates/texts.md`.
- Tests: every old test and helper file under `tests/skills/iteration_clickup/`, `tests/skills/test_iteration_clickup_return_contract.py`, and the fixtures no test reads (recorded, golden, receipts, result, handoff for iteration 3, the per-story files, `team-full.json`). No broken-copy tests and no test per error code are left (the owner ruled them out; one reviewer asked for one anyway and the answer was that the owner ruled it out).
- Records: the brainstorm folder `.dev/brainstorms/20261210-iteration-clickup-skill/` (102 files) and the 1,356-line design page `docs/designs/sc-iteration-clickup.md` (replaced by a 38-line page, as the model skills do).

## What was finished

The skill creates the items on the approver's exact line (issue 1360 acceptance criteria):

- `apply` makes one feature item per feature and one task item per person and feature, each task with one assignee, the iteration's due date and its feature as parent, and the Department drop-down. Item text is written by the session from a template (`texts --prepare`, fill, `texts --check`).
- Each created item is read back (name, parent, status, priority, tags, due date, assignees, Department) and any difference is reported; a run with a difference ends `partial`, never "complete".
- A plain record file is written before and after each create. A lost reply is recorded `unknown`; a rerun looks the task up by name under its parent. A create that cannot be found stops with `E-CLK-UNCERTAIN` and is resent only with `--resend <item key>`.
- The previous iteration's items are settled only as approved: close with a comment, comment only, already correct, or leave. The comment is posted before the status change, nothing is deleted, and no time-entry path is ever called, so logged time is kept. Hand-made tasks are listed with offered actions `h-01` and on and are changed only when their id is in the approved line.
- Approval line: `approved <code> <words>` where a word is `create`, `settle` or `h-NN`. A wrong line, a stale code or a person who is not the approver writes nothing.
- `--plan-run <dir> --iteration <id>` and `--resume <run id>` work; the planning skill's close calls the first form. No "not built in this version" sentence is left for anything now built. Not built, by the owner's order: reassignment of old items to a new person (unresolved stories leave their old item and are listed) and ruling files.

## The dry run and the fixes

Which run this is: a rehearsal, because the planning builder's real dry-run plan did not exist yet. It used the real team file, live ClickUp and live GitHub, read only, plus `apply --dry-run`. A rerun on the planning skill's real plan follows (see the plain-words section).

- Setup: the real team file `~/.config/superclaude/iteration-clickup.json` was made (mode 600, kept; it holds the real workspace, list, field and person ids, which are not recorded here). The plan was a small made-up plan (2 features, 3 tasks, 10 real IronClaude issue numbers); the previous iteration was the real Iteration 4 handoff folder (124 stories).
- Steps run in order: `intake`, `read`, `derive`, `texts --prepare`, fill, `texts --check`, `preview`, `apply --dry-run` with a dry-run approval line (recorded only in the run folder, marked `"dry_run": true`).
- Live reads: 367 ClickUp tasks and 124 GitHub issues, 0 GitHub failures.
- Previous-iteration review: 22 old items found. 5 features and 12 tasks get close with a comment (this matches the real Iteration 4 shape of 5 features and 12 tasks); 4 tasks and 1 feature that are older, already-closed placeholders get a comment only. No unresolved story.
- Hand-made tasks: 47 related tasks listed, 94 offered actions.
- `apply --dry-run`: 44 listed calls (5 creates, then comments and closes), `writes_sent=0`. No ClickUp write and no GitHub write of any kind happened.
- What it found: the text check refused my one-sentence filler (correct; two sentences passed). Nothing in the scripts failed against live data. Earlier rehearsals and reviews found and fixed these before this run: the task order in the Iteration 4 replay, the Department drop-down compared by option id or order index, the preview now printing the exact approval lines, the result block printed on every stop, `--resend` accepting the key the stop prints, a closed old item with an unresolved story now left alone, and plan refusals naming the story, task or person.
- Things to expect on the real run: the hand-made list is long (94 offers), and closed older-iteration items that link previous stories get a comment. `due_local_time` (10:00) and the person ids `clay` and `ryan` in the team file are guesses until the real plan shows its time zone and people.

### The dry run on the planning skill's real plan (the one that counts)

Plan: the planning skill's run folder `iteration-plan/runs/iteration-5-20261219-0041` (Iteration 5, id `955c1297`, built on live GitHub, stopped at its approval brief). Followed `SKILL.md` step by step with the real team file and the Iteration 4 handoff folder as the previous iteration. Live reads only. No ClickUp write and no GitHub write. The planning run folder was not changed: a checksum of all its files was the same before and after.

- **First run failed, and that was a real mismatch.** `intake` stopped with `E-CLK-PLAN`: the plan has a feature `other` (2 stories: the planning skill's own bucket for work that fits no feature) that its `config.lock.json` does not list, and my reader refused a feature with no name. Fixed in `plan.py` (that feature is named "Other", the name the planning skill itself uses) with a test (`test_the_planning_skills_other_feature_is_a_feature_named_other`). Nothing else in the planning files mismatched: `facts.json`, `config.lock.json`, `plan/map.json` and `keys.tsv` read as expected.
- **Rerun, clean:** `intake` 18 features, 27 tasks, 147 issues; `read` 367 ClickUp tasks, 196 GitHub issues, 0 failures; `derive` 45 items to create, 0 already there, 22 old items, 47 hand-made tasks, 0 unresolved stories; the text step passed (I filled the 45 blocks with generic placeholder sentences, so the text is not real content); `preview` waited with the exact approval lines (45 creates, 22 settle actions, 94 hand-made offers, 0 findings); `apply --dry-run` listed 84 calls (45 creates, 22 comments, 17 closes) and sent no write. The due date came out as 4 January 2027 at 10:00 America/Chicago (the plan's time zone), 16:00 UTC; the people `clay` and `ryan` match the team file.
- **To settle before the first real create:** the preview says the items go in the list named "Sprint 4 (7/13 - 7/31)". The coordinator read ClickUp: that is the list the team really used for Iteration 4 (folder "Internal Tool Dev", which holds Sprint 1 to 4), so the value in the team file is right for Iteration 4, and there is no Iteration 5 list yet. Nothing was changed. Before the first real create, put the Iteration 5 list id in `~/.config/superclaude/iteration-clickup.json` (`list_id`), or knowingly keep the same list.
- Cleaned up: my dry-run run folder deleted (the state folder is empty), scratch files deleted.

## Cleanup

- Dry-run run folders under `state_root` deleted (the folder is empty). The scratch plan, copied team file and rehearsal run in `/tmp/rehearsal`, and the other scratch files in `/tmp` (prompt generators, templates, size and baseline logs, smoke test) deleted.
- Kept on purpose: the real team file, and the work package `.dev/tasks/` (staged).
- Historical records that still name deleted paths were left as history: old task records under `.dev/tasks/done` and `.dev/tasks/archive`, and the planning design brainstorm `.dev/brainstorms/20261209-iteration-planning-skill/`.

## Test and lint output

Run once at the end (full log in the package: `.dev/tasks/to-do/TASK-WF-source-20261218-233610/artifacts/t9-gates.log`; the skill test count was 69 then, 70 after the final fix below, with lint and format clean again):

- `make sync-dev` exit 0; `make verify-sync`: All components in sync.
- `make lint-architecture`: PASS (0 errors, 5 warnings that were there before).
- `make lint` (pinned ruff): All checks passed. `ruff format --check` on the skill and test paths: 36 files already formatted.
- Skill, command and protocol tests: 69 passed.
- `tests/skills/test_worker_contract.py` and `tests/skills/test_turn_end_marker.py`: 1565 passed.
- `tests/core` and `tests/recommend` (routing): 528 passed.
- No `.claude/` path staged; the two HOW-WE-WORK copies are identical.
- Before cutting, the same test groups passed (2094 passed, 2 skipped).
- `tests/skills/test_iteration_plan_return_contract.py` (the only other test file that names the skill): 35 passed.
- Full suite after the change: not finished. I started it and stopped it after 30 minutes on a busy shared machine, so there is no result and no pass is claimed. The groups above cover every test file that names the skill or its files.

## Sizes before and after

| Item | Before | After |
|---|---|---|
| Script lines (Python) | 10,614 | 2,940 |
| Whole skill folder, all files | 11,636 | 3,139 |
| Test lines (Python) | 26,359 | 1,877 |
| Test lines, fixtures included | 28,906 | 3,027 |
| Command file | 98 | 82 |
| Design page | 1,356 | 38 |
| Brainstorm folder | 102 files, 24,599 lines | removed |

The golden file `fixtures/preview/iteration4-items-golden.json` was regenerated on purpose: the item templates lost their sync reference line and the filler text differs, so the golden bytes changed. The replay still gives 17 items equal to the scrubbed hand-made preview in the field families (including the list id), and every request it sends is a GET.

## Pull request

Pull request 1481 on `IronbellyOrg/IronClaude`, base `integration`, opened by `/sc:pr-submit --monitor 3` (the run log is under `.dev/pr-monitor/pr-1481-*/`, which is not tracked). The body says plainly that the work package is not archived.

What the bots found and what I did (two reviewers: Codex and Augment; the run made five fix cycles, over Clay's rule of 3, and the coordinator capped it at the fifth):

- Round 1 (4 Codex findings), fixed in `f1c4ac8`: a refreshed run renumbered the `s-NN` settle ids so a different old task could be skipped as done (records are now keyed by task and kind); a settle-only line after a create-only line lost the links to the new tasks (restored from the record); a settle that did not read back was recorded done (now `done` only after a good read-back); story titles (untrusted GitHub text) reached a session with broad Edit and Bash (Bash is pinned to the driver by absolute path, titles are labelled untrusted).
- Round 2 (Codex and Augment), fixed in `916e765` and `fddbdb0`: a standalone old task with no subtasks could never be settled (now a task); Edit is limited to `texts.md` by `Edit(//**/texts.md)`; the dry run is now described as listing every write; two overlapping `apply` calls could both create a task (now an exclusive file lock, `E-CLK-BUSY`). Augment's claim that the trailing `*` in the Bash rule matches shell syntax was answered "not established" from the Claude Code permissions page (compound commands are split), not tested in a session. Augment also repeated the two settle findings of round 1 against the old head; answered "already fixed".
- Round 3, fixed in `a887750`: the lock is taken before `approval.json` is written (a dry run writes `approval-dry-run.json`); a task that is also a parent waits for its open subtasks.
- Round 4, fixed in `fe79d74`: settle re-reads the list before closing a parent and skips it when a subtask is open; a fresh create adopts an item of the same name under the same parent that another run made; a test exercises nested settle order.
- Round 5 (after `fe79d74`) and the close-out: six threads were open and the coordinator ordered them closed out in one commit (the one titled "close out the six open review threads"; not a new review round, no bot re-review asked). Each was checked against the code: (1) Codex, `texts --prepare` after a good `texts --check` left `texts` marked complete: real, fixed (a new stub clears the `texts` and `preview` steps) with a test; (2) Augment, adopting a task by name and parent without comparing text: real, fixed (it is adopted only when its description matches; otherwise a finding and no create) with a test; (3) Augment, one list read reused for the whole settle loop: real, fixed (the list is read again right before each close) with a test where a subtask appears during the settle; (4) Codex, completed settle records not rechecked after a refresh: real, fixed (before skipping, the comment and the closed status are read again) with a test; (5) Codex, a feature item with an unresolved story of its own closed over its children: real, fixed in `rollover.py` with a test; (6) Codex security, the title-reading session could run `apply`: real, fixed by leaving `apply` out of the pre-approved Bash rules of SKILL.md, so the tool asks the person before the only verb that writes to ClickUp (a prompt control: it does not help in a mode that skips prompts) with a test on the rules. All six threads got a reply with the fix commit and were resolved.

## Not verified

- **The work package is not archived.** The managed final review (a fresh reviewer, the archive gate) returned `issues`, recorded as a `FINAL:` line in `.dev/tasks/to-do/TASK-WF-source-20261218-233610/progress.md`. It found no unmet acceptance criterion in the product files. Its one blocking finding is about my saved review prompts: I wrote them with a generator, they differ between rounds in the diff paragraph, and I added two trailing lines (repository and package paths) after the template. The protocol's fix is a template-exact re-review per saved prompt (about 21 reviews across the nine tasks) and then moving the old prompts to `superseded-prompts/`. I did not run it: it is a long loop for no change to the product, and Clay's order was to work fast. The package stays in `.dev/tasks/to-do/` and is staged. Decision for the coordinator: run the recovery (about 21 short reviews), or accept the package as it is.
- The final reviewer also raised one risk, which I fixed with a test: the lookup of the newest earlier run sorted run folders by name, which starts with the iteration id, so `iteration-9` would have beaten `iteration-10`. It now sorts by the time stamp at the end of the run id.

- A real create (not a dry run) against ClickUp. By order, no write was made; creates, read-back and the lost-reply rerun are tested only on the stateful fake.
- Whether the planning skill's close calls `--plan-run` exactly as written here: I found no call text in the planning skill, so the form is checked only against this skill's own parser. The text of the 45 items in the real-plan dry run was generic filler, so the quality of the written item text is not tested against live GitHub titles.
- `/sc:reflect` on the plan was skipped for speed by Clay's order (recorded in `return-contract.yaml`). The per-task reviews ran after the build against one start snapshot for all nine tasks (not one snapshot per task), three rounds at most. Minor, non-blocking notes were not written to per-task notes files: T6 (a few unused leftovers in `loader.py`, `fake_clickup.py` and `planrun.py` helpers) and T5 (`E-CLK-RESEND` has no row in the SKILL.md error table; "with none, the run stops" can be misread as `--previous none`).
- The plan listed a `templates/texts.md`; it was not built because the text-file layout lives in `refs/texts.md` and `SKILL.md` lists exactly the files that exist.
- `docs/designs/sc-iteration-plan.md` is left untouched (the planning builder removes or replaces it, by the coordinator's order), so it still names the deleted brainstorm folder at two lines until that change lands. `docs/testing/release/G07-issue-pipeline.md` is edited by both builders; the second pull request to merge takes in the first (the coordinator's order).
- After the 6.5.0 cut I rebased onto `origin/integration`: the changelog entry is under Unreleased (the 6.5.0 section keeps its original text), and the user guide says the command is new in 6.5.0.
- The 5 lint-architecture warnings, and the full suite outside the groups named above (not finished, see the test section).

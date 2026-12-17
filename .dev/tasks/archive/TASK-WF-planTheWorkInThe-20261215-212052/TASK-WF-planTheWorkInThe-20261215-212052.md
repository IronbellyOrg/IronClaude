---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planTheWorkInThe-20261215-212052
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Rebuild and republish the Iteration 4 handoff after William's work moved

Source: ./source.md
Goal: The Iteration 4 handoff names William nowhere except one deliberate history sentence, every story keeps an owner (Clay or Ryan), the planning scripts no longer model William, an independent reviewer has passed the rebuilt files, and one pull request on IronbellyOrg/IronClaude carries the rebuilt `.dev/iterations/iteration-4/` folder, unmerged.

## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `william-removal/...` are relative to the IronFlow planning folder (forensic path, in prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives.
- No write to GitHub (issue, assignee, label, board field, comment) and nothing in ClickUp. The only outward actions are the push of the topic branch and the pull request opened through `/sc:pr-submit`. Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`) are left as they are.
- Counts in the result file are the real counts the rebuild produces. The counts the PLAN expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- Do not rely on the published copy being the only baseline: the published copy and the planning copy of the handoff are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild.

## Phase 1: Protect the starting state

## Task 1: Create the result file stub, record the baseline and complete the snapshot

Create `william-removal/result-handoff-rebuild.md` as a stub with these headings and an explicit placeholder under each: What changed per file; The five Iteration 5 stories (decision and reason); Counts before and after; Check output; Review rounds; Pull request; What I could not verify. Then record the baseline into the first section from files only: the owner counts of `plan/SPLIT-ALL.tsv` (all rows and the Iteration 4 rows), the story counts per epic in `plan/work-map/work-map.json`, the number of files in `plan/work-map/iteration-4/stories/`, and the number of files in that folder that name William or swill-ib (case-insensitive). Compare `snapshots/before-william-removal-15dec/` with the list of files this plan will change (`plan/person-overrides.tsv`, `plan/theme-owner.tsv`, `plan/assignee-exceptions.tsv`, `plan/work-map/epics.tsv`, `plan/SPLIT-ALL.tsv`, `open-issues-raw.json`, `plan/work-map/` including `iteration-4/`, the xlink reports named in Task 5, the five scripts, `templates/ITERATION-README-TEMPLATE-4.md`, `templates/QA-CHECKS-WORKMAP.txt`, `ITERATION-4-BY-OWNER.md`, `OVERVIEW-BY-PERSON.md`, `ITERATION-4.html`). Copy every file the snapshot lacks into a new folder `snapshots/before-handoff-rebuild-15dec/` with the same relative paths, so any step can be rolled back.

Acceptance criteria:
- `william-removal/result-handoff-rebuild.md` exists with the seven headings, and the baseline section holds the real counts read from the files (no value copied from the PLAN).
- Every file the later tasks change exists either in `snapshots/before-william-removal-15dec/` or in `snapshots/before-handoff-rebuild-15dec/`, checked by a loop that names each missing path (the loop prints nothing missing).
- `diff -rq plan/work-map/iteration-4 <IronClaude worktree>/.dev/iterations/iteration-4` prints nothing, and the result is recorded as the baseline fact.
- Nothing outside the result file and the new snapshot folder changed (the changed-file list of the planning folder is compared with the one taken before the task).

## Phase 2: Change the plan data

## Task 2: Move William's stories and themes to their new owners in the plan inputs

Depends on: Task 1

Append rows to `plan/person-overrides.tsv` (format: issue, tab, person, tab, reason) with the reason text "owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)". A later row of the file wins over an earlier row (the awk of `scripts/split4.sh` assigns in file order), so earlier rows are not edited. One row per William story of Iteration 4, 24 in all, closed ones included: Clay for 313, 465, 603, 618, 825, 869, 920, 939, 955, 971, 973, 993, 994, 995, 1082, 1141, 1157, 1215 (18 rows) and Ryan for 956, 958, 961, 1153, 1162, 1163 (6 rows); the list is checked against `william-removal/reassign-rows.tsv` and the live state, not copied blind. Add two rows for the Coder stories key 10569 and key 10505 (Clay to Ryan, same reason; key 10505 already has an earlier Clay row). Change rows 6 and 9 of `plan/theme-owner.tsv` from William to Clay (the bucket column stays).

Acceptance criteria:
- `plan/person-overrides.tsv` ends with 26 new rows whose issue keys are exactly the 24 William stories plus 10569 and 10505, each person is Clay or Ryan as listed above, and no earlier row was changed (the first lines match `snapshots/before-william-removal-15dec/` or the new snapshot byte for byte).
- Every one of the 24 keys is a story of `plan/SPLIT-ALL.tsv` with person William before this change (baseline from Task 1), checked by a loop that prints any key not found.
- `plan/theme-owner.tsv` rows 6 and 9 read Clay and no other row changed; no William remains in the file.
- The Ryan keys and Clay keys agree with the last column of `william-removal/reassign-rows.tsv` for the 22 open issues it lists (the two closed stories 825 and 1163 follow the PLAN: Clay and Ryan), and the one difference with the file (#313, already Clay's on GitHub and absent from the rows file) is stated in the result file.

## Task 3: Refresh the assignee data the planning scripts read from live GitHub

Depends on: Task 2

`open-issues-raw.json` is the 6 Dec snapshot, so it still shows swill-ib as assignee on seven issues and clayphi on the two Coder stories. Read the live assignees (read-only: `gh issue view <number> --repo <repo> --json assignees,state`) of every issue in the file whose assignees include swill-ib, of every key in Task 2 and of the two Coder stories, and write the live assignee list into that file's entries for those issues only (jq on a temporary copy, then replace; every other field and entry stays byte for byte). Record in the result file which issues changed and the live value read.

Acceptance criteria:
- `open-issues-raw.json` contains no swill-ib in any assignee list (`grep -c swill-ib open-issues-raw.json` prints 0), and the JSON still parses (`jq empty`).
- For every issue touched, the stored assignee equals the live read taken in the same task; a diff of the file against the snapshot copy shows changes only inside the assignees arrays of those issues.
- No `gh` call in the task used a write method (the command log in `./artifacts/t3-live-read.log` lists only `gh issue view` and `gh issue list`).

## Task 4: Add the Iteration 5 decision file for the five moved stories

Depends on: Task 2

The scripts model Iteration 4 membership in `scripts/split4.sh` (the set is `plan/min50/EXPANDED-S.tsv` rows whose wave is not out, plus `plan/in-set-additions.tsv`), and `scripts/mapinputs.sh` writes the note "In Iteration 4" or "Later, not in Iteration 4" from it. No script reads the board's Iteration field, and `plan/excluded.tsv` would delete a story from the plan altogether (its precedent is the 28 Nov move to Iteration 3). Decision: #869, #971, #993, #994 and #995 leave the Iteration 4 handoff and stay in the plan as Later stories owned by Clay, because Clay moved them to Iteration 5 on the board on 15 Dec 2026 and a handoff that still tells his session to start them would contradict the board. Before writing the file, confirm from `plan/DEPENDENCIES.md` that no story staying in Iteration 4 needs any of the five (the only needs-lines are 993, 994 and 995 needing #991, 995 needing 993 and 994, 994 partly needing 993, and 869 needing #20013 conditionally). Create `plan/moved-later.tsv` (issue, tab, reason) with five rows, reason "on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request". If the dependency check finds a staying story that needs one of the five, stop and write the finding in the result file instead of continuing.

Acceptance criteria:
- `plan/moved-later.tsv` holds exactly the five rows named, each with the reason text, and the result file section "The five Iteration 5 stories" states the decision, the mechanism (a new input read by `scripts/split4.sh`, not `plan/excluded.tsv`, not a board write) and the reason, and says #1261 is not a plan story and was not added.
- The grep of `plan/DEPENDENCIES.md` for the five numbers is saved to `./artifacts/t4-needs.log` and shows no needs-line from a story that stays in Iteration 4.

## Task 5: Rewrite the hand-written inputs that still name William

Depends on: Task 2

Edit only hand-written inputs; generated files are rebuilt in Phase 4. In `plan/work-map/epics.tsv` delete the William E4 row, and reword the E1 and E2 goals so that "stay with William" and "six small stories moved from Clay to William" no longer name him (write what is true now: the stories are Clay's or Ryan's). In `xlink/XLINK-04.md`, `XLINK-05.md`, `XLINK-08.md`, `XLINK-15.md`, `XLINK-16.md`, `XLINK-19.md`, `XLINK-20.md`, `XLINK-21.md`, `XLINK-22.md` and `XLINK-23.md` change each sentence that names William as an owner or actor to the story's new owner from Task 2 (for example the sentences about "William builds it now as written" in XLINK-15 and "or William merges it first if it stays with William" in XLINK-22), keeping each file's structure and every issue reference so check 7 of `scripts/check-workmap.py` still holds. A mention that is only history (for example a dated owner ruling quoted as a fact about the past) may stay when the handoff does not show it; the result file lists each such kept mention with the file and the reason.

Acceptance criteria:
- `plan/work-map/epics.tsv` has rows for Ryan E1 and Clay E2 only and its goals contain no William.
- A case-insensitive search for william and swill-ib in the ten xlink files lists only the mentions recorded as kept history in the result file; every other former hit now names Clay or Ryan consistently with `plan/SPLIT-ALL.tsv` after Task 6.
- Each edit is one sentence-level change (no whole-file rewrite): `diff` against the snapshot copy of each file is saved to `./artifacts/t5-xlink.diff` and shows only changed sentences.

## Phase 3: Change the scripts

## Task 6: Remove William from the split in scripts/split4.sh

Depends on: Task 3, Task 4

Edit `scripts/split4.sh`: delete the William light-work rule W (the `SHARE` variable from `WILLIAM_SHARE`, the `want`, `quota`, `e[]` selection and the two fill loops in the awk END block, and the `plan/william-not.tsv` file read, which is left on disk as history); delete the swill-ib entry of the `nm` table; add swill-ib to the jq filter that already ignores IB-Lea (`select(. != "IB-Lea")`) so a stale swill-ib assignee is ignored the way Leandro's is; read `plan/moved-later.tsv` and remove its issues from `/tmp/s4-inset.tsv` after the in-set additions are appended; update the header comment (the rule list, the people named, the Leandro line) to describe the three people left and the new ignored assignee. Keep every other rule (0, O, 1, T) as it is. Run the script once and read its two summary lines.

Acceptance criteria:
- `grep -n -i -E 'william|swill|WILLIAM_SHARE' scripts/split4.sh` prints only the header sentence that records, in one place, that William left on 15 Dec 2026 and his assignee is ignored.
- `plan/SPLIT-ALL.tsv` has no row with person William, no row whose person is "Other (swill-ib)", and exactly the five keys of `plan/moved-later.tsv` have in-iteration N among the former William Y stories; the summary lines show Ryan and Clay counts and are saved to `./artifacts/t6-split.log`.
- The 14 former Later William stories (322, 487, 489, 531, 560, 561, 562, 672, 678, 924, 1152, 1158, 1159, 1169) are Clay's by their theme (672 included, after the swill-ib assignee is ignored).
- Start state: none, launch path unchanged: scripts/split4.sh:19 (same command, no flag added; the script runs from the planning folder as before).

## Task 7: Make the Later note say why the five stories are later

Depends on: Task 6

Edit `scripts/mapinputs.sh` so that, for an issue listed in `plan/moved-later.tsv`, the note starts "Later, not in Iteration 4" and continues with the reason text of that file instead of the card's fit and fit reason (which describe the earlier plan and would be false for these five). The prefix must stay unchanged because `scripts/check-workmap.py` and `scripts/epic-files4.py` decide Iteration 4 membership by the prefix "In Iteration 4". Leave the rest of the script as it is.

Acceptance criteria:
- After the script runs, `plan/work-map/story-overrides.tsv` has, for each of the five keys, a note beginning "Later, not in Iteration 4" followed by the file's reason, and the notes of all other stories are byte for byte equal to the run before the edit (a diff of the file before and after the edit, on the same inputs, shows only the five rows).
- `grep -c 'In Iteration 4' plan/work-map/story-overrides.tsv` equals the number of Iteration 4 rows of `plan/SPLIT-ALL.tsv`.
- Start state: none, launch path unchanged: scripts/mapinputs.sh:7 (same command, no flag added).

## Task 8: Update the William checks in scripts/check-workmap.py and its reviewer checklist

Depends on: Task 6

Edit `scripts/check-workmap.py` at its William mentions: the header sentence (line 5), the `names` list of check 6 (drop William, keep Leandro as it is), check 10 (replace the William rules by "no story is Leandro's or William's": fail for any story whose epic owner is Leandro or William; the access rule for William goes away with him), the `nm` table of check 11 (remove the swill-ib to William mapping; a story still assigned to swill-ib on GitHub in `open-issues-raw.json` is reported as a failure, not ignored), and the William alternatives in the regexes of check 15 (lines 240 to 253). Add one new check that reads the rebuilt handoff folder `plan/work-map/iteration-4/` and fails when william or swill-ib appears (case-insensitive) in any file other than the README sentence of Task 9, and fails when that README holds the sentence zero times or more than once. Edit the lines of `templates/QA-CHECKS-WORKMAP.txt` that describe the William rules the same way. Do not run the script yet (it needs the rebuild).

Acceptance criteria:
- `grep -n -i william scripts/check-workmap.py` prints only the new check (its name, the pattern it searches and its message) and one comment saying William left on 15 Dec 2026; the check numbers 1 to 20 keep their numbers and the script still parses (`uv run --no-project python -c "import ast;ast.parse(open('scripts/check-workmap.py').read())"` exits 0).
- `templates/QA-CHECKS-WORKMAP.txt` no longer describes a William access rule or a William light-work rule.
- Start state: none, launch path unchanged: scripts/check-workmap.py:6 (same usage line and the `--no-live` flag unchanged).

## Task 9: Remove William from the epic, table and README generators

Depends on: Task 6

Edit `scripts/epic-files4.py` (the `LOGIN` table at line 21: drop the William entry and confirm from the file that no story can need it), `scripts/by-owner-table.py` (drop E4 from the `epics` dict; change the heading date to 15 Dec 2026; add the 15 Dec snapshot as the first comparison for the Origin column so a story whose owner differs from `snapshots/before-william-removal-15dec/iteration-4-files/stories.json` reads "moved to <owner> 15 Dec", then the existing 6 Dec comparison; if the 15 Dec snapshot has no `iteration-4-files/stories.json`, read the one in `snapshots/before-handoff-rebuild-15dec/`, created in Task 1 from `plan/work-map/iteration-4/stories.json`), `scripts/work-map.sh` (the comment at line 158 that names William: reword without a name) and `templates/ITERATION-README-TEMPLATE-4.md` (the last sentence of line 3: keep the Leandro move and add the 15 Dec move in the same single sentence, for example "on 4 Dec Leandro left the project and his stories went to William, Ryan and Clay, and on 15 Dec William left the iteration and all his stories went to Clay and Ryan"). That one sentence is the only deliberate mention of William left in the handoff.

Acceptance criteria:
- `grep -n -i -E 'william|swill' scripts/epic-files4.py scripts/by-owner-table.py scripts/work-map.sh` prints nothing; the README template holds the one sentence and no other mention of William.
- `uv run --no-project python -c "import ast;ast.parse(open('scripts/epic-files4.py').read());ast.parse(open('scripts/by-owner-table.py').read())"` exits 0.
- Start state: none, launch path unchanged: scripts/epic-files4.py:11 (same usage line, no flag added).

## Phase 4: Rebuild and check

## Task 10: Re-run the build chain in the 6 Dec order

Depends on: Task 5, Task 7, Task 8, Task 9

From the planning folder run, in this order, saving each command's output to `./artifacts/t10-<name>.log` in this package: `scripts/split4.sh`, `scripts/mapinputs.sh`, `scripts/apply-xlink.sh`, `scripts/work-map.sh`, `scripts/overview.sh`, `uv run --no-project python scripts/epic-files4.py`, `uv run --no-project python scripts/by-owner-table.py`. Read each log before the next command; a failing command is fixed at its cause (in the edit that broke it), not skipped. Also rebuild `ITERATION-4.html` if the 6 Dec precedent did (find the producer by searching `scripts/` for that file name; if none writes it, say so in the result file).

Acceptance criteria:
- Every command exits 0 and its log is present; `plan/work-map/iteration-4/epics/` holds `E1-ironbelly.md` and `E2-clayphi.md` and no E4 file, and `plan/work-map/iteration-4/features/` holds no `E4*.md`.
- `plan/work-map/iteration-4/stories.json` lists only owners Ryan and Clay and the number of stories equals the number of Iteration 4 rows of `plan/SPLIT-ALL.tsv`; the five moved stories have no story file in `plan/work-map/iteration-4/stories/`.
- The rebuilt `plan/work-map/WORK-MAP.md` still lists the five moved stories as Later with owner Clay and the note from Task 7.
- Clay's epic file `plan/work-map/iteration-4/epics/E2-clayphi.md` contains the stories taken over from William (a loop over the 17 Clay keys of Task 2 that stay in Iteration 4, minus the five moved ones, prints each key found), and Ryan's `E1-ironbelly.md` contains the five open Ryan stories plus the two Coder stories.

## Task 11: Delete the six exception rows, run the checks to ALL PASS and compare with the published copy

Depends on: Task 10

First prove each row of `plan/assignee-exceptions.tsv` for keys 927, 939, 971, 993, 994 and 995 is obsolete: the refreshed `open-issues-raw.json` shows the planned owner for it. Then delete exactly those six rows (the Ironeye row for 40007 stays). Run `uv run --no-project python scripts/check-workmap.py` and repeat until it prints ALL PASS; check 12 is known to fail on the first run and pass on the second, and any other failure is fixed at its source and the chain of Task 10 is re-run from the step it affects. Run `uv run --no-project python scripts/check-handoff-regressions.py plan/work-map/iteration-4`. Compare the rebuilt folder with the published copy (`diff -rq plan/work-map/iteration-4 <IronClaude worktree>/.dev/iterations/iteration-4`) and classify every differing file in the result file as one of: owner change, E4 removal, moved to Iteration 5, README sentence, lane or count change; any differing file that fits none of these is investigated before moving on. Read the lane row E2-L13 in the old and the new Clay epic file and record both.

Acceptance criteria:
- `plan/assignee-exceptions.tsv` holds only the 40007 row, and the final `check-workmap.py` output (saved to `./artifacts/t11-check-workmap.log`, with the first failing run kept as `t11-check-workmap-run1.log`) ends with ALL PASS, including the new William search check and check 11 without the six exceptions.
- `scripts/check-handoff-regressions.py` exits 0 on the rebuilt folder, so the partial-gate, planned-route and lane-predecessor repairs of commits 9b647e653, 44335ccd9 and c7b3d235b still hold.
- A case-insensitive search for william and swill-ib over `plan/work-map/iteration-4/` finds exactly one sentence, in `README.md`; the search output is saved to `./artifacts/t11-william-search.log`.
- Every differing file against the published copy is classified in the result file; the old and new text of lane row E2-L13 are both quoted there with the reason for the difference (the three moved stories leave the lane, so the row no longer names #993, #994 or #995).
- Owner counts before and after (all rows, Iteration 4 rows, Later rows, per person) are written under "Counts before and after" with the reason for each difference from the PLAN's Clay 78 and Ryan 51 (five stories moved to Iteration 5, two Coder stories moved to Ryan).

## Phase 5: Independent review

## Task 12: Review the rebuilt files with a fresh reviewer and repair the findings

Depends on: Task 11

Start a fresh `general-purpose` reviewer with the Agent tool that has not seen this plan's notes, the result file or any earlier report. Give it only the paths to read (the rebuilt folder `plan/work-map/iteration-4/`, `plan/SPLIT-ALL.tsv`, `plan/work-map/work-map.json`, the snapshot folder `snapshots/before-william-removal-15dec/` and `william-removal/reassign-rows.tsv`) and this checklist: recompute the owner counts per person from `stories.json`; check the lane row E2-L13 and every other lane for a missing or misordered story; check that no story of the snapshot lost its owner or was dropped without being one of the five moved ones; search the folder for william and swill-ib (case-insensitive) and confirm only the one README history sentence remains; check that the repairs named in the Constraints are intact. The reviewer writes `qa/QA-HANDOFF-REBUILD-15dec.md` as a stub first (the template of the earlier `qa/QA-REFRESH-6dec.md` shows the shape), grades findings blocking or minor by the rule of the output style (decision, missing, safety), and returns PASS or FAIL. For each blocking finding, fix its cause in the inputs or scripts, re-run the chain of Task 10 and the checks of Task 11, and start a second fresh reviewer for round two (`qa/QA-HANDOFF-REBUILD-15dec-round2.md`). Minor findings are recorded in the result file and not repaired. If a third round would be needed, stop and report the open blocking findings to the coordinator.

Acceptance criteria:
- `qa/QA-HANDOFF-REBUILD-15dec.md` exists with a binary verdict and, when round one failed, `qa/QA-HANDOFF-REBUILD-15dec-round2.md` exists and the last round reports PASS with zero open blocking findings.
- The reviewer's recomputed counts equal the counts in the result file (any difference is a finding that was fixed), and the report states what it checked for the lane row E2-L13, for owners, and for the William search.
- The result file section "Review rounds" lists each round, its verdict, each blocking finding and how it was fixed; `check-workmap.py` prints ALL PASS again after the last fix (output saved as `./artifacts/t12-check-final.log`).

## Phase 6: Record and publish

## Task 13: Append the dated log entries and complete the result file

Depends on: Task 12

Append one dated entry (Tue 15 Dec 2026, Central time of the run) to `PROCESS.md` and one to `apply-log.md`, each only appended below the existing text (the earlier entries are not edited; check by comparing the first lines with the snapshot copy). Each entry says in plain English: what the rebuild changed, the real counts, the decision about the five Iteration 5 stories, the check result, the review rounds, and that nothing was written to GitHub or ClickUp by this step. Fill every section of `william-removal/result-handoff-rebuild.md` that is still a placeholder except "Pull request" (written in Task 14) and "What I could not verify" (finished in Task 14): per-file changes, counts, the check output summary, the review rounds.

Acceptance criteria:
- `PROCESS.md` and `apply-log.md` end with the new entries and `diff` against the snapshot copies shows only appended lines at the end of each file.
- The result file has no placeholder left except the two named, and no em dash or en dash (`grep -c` of both characters prints 0 on it and on both log entries).

## Task 14: Copy the handoff into the IronClaude worktree, open the pull request and finish the result file

Depends on: Task 13

In the IronClaude worktree (branch `clayphi/william-handoff-rebuild`, created from origin/integration; run `git fetch origin` and `git log HEAD..origin/integration` first and rebase onto `origin/integration` when it moved): replace `.dev/iterations/iteration-4/` with the rebuilt `plan/work-map/iteration-4/` (a copy that also deletes files that no longer exist, as the 6 and 7 Dec publish did, then `git status` shows deleted E4 and moved-story files). Read the `Makefile` and `.pre-commit-config.yaml` for any check that applies to `.dev` content and run the ones that do, plus `git diff --check` and a relative-link check over the README and feature files (every `](...)` target without a scheme resolves to a file). `git add .dev/tasks` (this package and its `artifacts/`) and stage the handoff folder; never stage `.claude/` paths. Make one commit for the handoff (`docs(iteration-4): reassign William's stories and republish the handoff`) and, only if the repository convention accepts task packages in pull requests (check `git ls-files .dev/tasks` and the precedent of PR 1221), a second commit for the package; otherwise keep the package staged and uncommitted and say so in the pull request body. Both commits end with the attribution line from the session. Push the branch to origin. Write the pull request body to `./artifacts/t14-pr-body.md` in the repository's pull request template shape (see `handoff-pr-body.md` and `handoff-fix-pr-body.md` in the planning folder for the shape), with the real counts, the five-story decision, the review verdicts and the line "no application code changed". Then run `/sc:pr-submit --monitor 3 --head clayphi/william-handoff-rebuild --base integration --title "..." --body-file ./artifacts/t14-pr-body.md` (or `--body` with the text if the command takes no body file) so the pull request is opened with `--repo IronbellyOrg/IronClaude`. Check the returned URL points at https://github.com/IronbellyOrg/IronClaude/pull/N. Do not merge. Fill the result file sections "Pull request" (the link, the head commit, the state of the monitor when this task ended) and "What I could not verify" (for example: the live board and GitHub were read only by Task 3 and the checks of Task 11; the state of the pull request's CI and reviews after this task; ClickUp not read).

Acceptance criteria:
- `git diff --stat origin/integration...HEAD -- .dev/iterations/iteration-4` lists changes only under that folder, `git diff --check` is clean, and the changed files match the classes of Task 11 (a deleted `epics/E4-swill-ib.md`, deleted `features/E4*.md`, five deleted story files, changed owner text, the README sentence).
- `git remote get-url origin` and `gh repo view IronbellyOrg/IronClaude --json nameWithOwner -q .nameWithOwner` print the fork before the pull request is opened, and the returned pull request URL begins https://github.com/IronbellyOrg/IronClaude/pull/.
- The pull request is open, not merged, the base is `integration`, and its link is in the result file together with the monitor's last state.
- Nothing was merged, and no issue, assignee, label, board field or ClickUp item was written by this task (the `gh` write calls of the task are only the push and the pull request creation, listed in `./artifacts/t14-commands.log`).

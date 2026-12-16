---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planTheWorkInThe-20261216-003154
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Rebuild and republish the Iteration 4 handoff after William's work moved

Source: ./source.md
Goal: The Iteration 4 handoff names William nowhere except one deliberate history sentence, every story keeps an owner (Clay or Ryan), the planning scripts no longer model William, the planning checks print ALL CHECKS PASS, an independent reviewer has passed the rebuilt files, and one pull request on IronbellyOrg/IronClaude carries the rebuilt `.dev/iterations/iteration-4/` folder, unmerged.

## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.

## Phase 1: Protect the starting state

## Task 1: Take the full snapshot, record the baseline and create the result file stub

Create `snapshots/before-handoff-rebuild-15dec/` as one copy that keeps the relative paths of everything this plan reads or rewrites: the folders `plan/`, `xlink/`, `overlap/`, `scripts/` and `templates/`, and the root files `*.md`, `*.tsv`, `*.json`, `*.txt` and `ITERATION-4.html` (this includes `PROCESS.md`, `apply-log.md`, `open-issues-raw.json`, `key-map.tsv`, `plan/DEPENDENCIES.md`, `overlap/OVERLAP-REPORT.md`, `overlap/pairs.tsv`, `plan/xlink-same-owner.tsv`, `plan/xlink-adjustments.tsv`, `plan/min50/` and the whole of `plan/work-map/` with its `iteration-4/` handoff). The folder `snapshots/before-william-removal-15dec/` is flat (PLAN.md, four tsv files, `evidence-1210/`, `issues-live/`) and is not the baseline for any file here. Then create `william-removal/result-handoff-rebuild.md` as a stub with these headings and an explicit placeholder under each: What changed per file; The five Iteration 5 stories (decision and reason); Counts before and after; Check output; Review rounds; Pull request; What I could not verify. Fill the baseline into the counts section from files only: the owner counts of `plan/SPLIT-ALL.tsv` (all rows and the Iteration 4 rows), the story count per epic in `plan/work-map/work-map.json`, the number of files in `plan/work-map/iteration-4/stories/`, and the number of files in `plan/work-map/iteration-4/` that name William or swill-ib (case-insensitive). Run `uv run --no-project python scripts/check-workmap.py` once on the untouched files and save its output to `./artifacts/t1-check-baseline.log` (it runs `apply-xlink.sh` twice, which is repeat-safe and is covered by the snapshot); the expected failures (check 2 on the closed stories) are recorded as the baseline.

Acceptance criteria:
- `snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4/stories.json`, `.../PROCESS.md`, `.../apply-log.md`, `.../open-issues-raw.json`, `.../plan/DEPENDENCIES.md` and `.../overlap/pairs.tsv` exist, and `diff -rq` of each copied folder against its source prints nothing at the time of the copy.
- `william-removal/result-handoff-rebuild.md` exists with the seven headings, and the counts section holds the baseline numbers read from the files (no value copied from the William plan).
- `diff -rq plan/work-map/iteration-4 <IronClaude worktree>/.dev/iterations/iteration-4` prints nothing and the result is recorded as the baseline fact.
- `./artifacts/t1-check-baseline.log` exists and the result file lists which checks failed at baseline and why.

## Phase 2: Change the plan data

## Task 2: Move William's stories and themes to their new owners in the plan inputs

Depends on: Task 1

Append rows to `plan/person-overrides.tsv` (format: issue, tab, person, tab, reason) with the reason "owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)". A later row of the file wins over an earlier row (the awk of `scripts/split4.sh` assigns in file order), so earlier rows are not edited. One row per William story of Iteration 4, 24 in all, closed ones included: Clay for 313, 465, 603, 618, 825, 869, 920, 939, 955, 971, 973, 993, 994, 995, 1082, 1141, 1157, 1215 (18 rows) and Ryan for 956, 958, 961, 1153, 1162, 1163 (6 rows). Add two rows for the Coder stories key 10569 and key 10505 (Clay to Ryan, with the reason "owner ruling 15 Dec 2026: Clay's two open Coder stories moved to Ryan (Clay approved the William plan on 15 Dec 2026)"; key 10505 already has an earlier Clay row). Change rows 6 and 9 of `plan/theme-owner.tsv` from William to Clay (the bucket column stays).

Acceptance criteria:
- `plan/person-overrides.tsv` ends with 26 new rows whose issue keys are exactly the 24 William stories plus 10569 and 10505, with Clay on 18 keys and Ryan on 8 (the 6 above and the two Coder keys); the earlier lines are byte for byte equal to the snapshot copy.
- Every one of the 24 keys is a story of `plan/SPLIT-ALL.tsv` with person William in the baseline of Task 1, shown by a loop that prints any key not found.
- The agreement with `william-removal/reassign-rows.tsv` is stated exactly: that file has 23 rows (18 clayphi, 5 ironbelly); 21 of them are among the 24 stories and match the new owner; rows 376 and 1261 are not William plan stories (#376 is already Clay's in the plan, #1261 is not a plan story); #313, #825 and #1163 are among the 24 but not in the file (Clay, Clay, Ryan by the William plan). A loop over the 21 rows prints no mismatch.
- `plan/theme-owner.tsv` rows 6 and 9 read Clay, no other row changed and no William remains in the file.

## Task 3: Refresh the assignee data of open issues from live GitHub

Depends on: Task 2

`open-issues-raw.json` is the 6 Dec snapshot. It names swill-ib as assignee on five issues (927, 672, 956, 961, 973; a whole-file count of seven also counts two author fields, lines 10955 and 10989, which must stay as they are). For every entry whose issue is in Task 2's keys, in the five above, or is Coder #569 or #505, read the live state and assignees with `gh issue view <number> --repo <repo> --json state,assignees` (read only). When the issue is OPEN, write the live assignee list into that entry's `assignees` array (jq on a temporary copy, then replace). When the issue is CLOSED (a closed story keeps its closing assignee, for example #672, #825, #1163), leave the entry untouched and list it in the result file. Entries that are not in the file (closed stories that were never in it) are skipped.

Acceptance criteria:
- A `jq` test over the entries whose live state is OPEN finds no swill-ib in `.assignees[].login` (the test and its output are saved in `./artifacts/t3-assignee-test.log`); the author fields at lines 10955 and 10989 are unchanged.
- A diff of the file against the snapshot copy shows changes only inside `assignees` arrays of the refreshed open entries; the result file lists each refreshed entry with the old and the live value and each closed entry left untouched.
- The command log in `./artifacts/t3-live-read.log` lists only `gh issue view` calls (no write method).

## Task 4: Add the Iteration 5 decision file and drop the leftover start-wait rows

Depends on: Task 2

The scripts model Iteration 4 membership in `scripts/split4.sh` (the set is the rows of `plan/min50/EXPANDED-S.tsv` whose wave is not out, plus `plan/in-set-additions.tsv`), and `scripts/mapinputs.sh` writes the note "In Iteration 4" or "Later, not in Iteration 4" from it. No script reads the board's Iteration field, and `plan/excluded.tsv` would delete a story from the plan altogether (its precedent is the 28 Nov move to Iteration 3). Decision: #869, #971, #993, #994 and #995 leave the Iteration 4 handoff and stay in the plan as Later stories owned by Clay, because Clay moved them to Iteration 5 on the board on 15 Dec 2026 and a handoff that still tells his session to start them would contradict the board. Before writing the file, read `plan/DEPENDENCIES.md` and confirm that no story staying in Iteration 4 needs any of the five (the needs lines that name them are 993, 994 and 995 needing #991, 995 needing 993 and 994, 994 partly needing 993, and 869 needing #20013 conditionally). Create `plan/moved-later.tsv` (issue, tab, reason) with five rows and the reason "on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request". Delete from `plan/work-map/start-waits.tsv` every row whose key is one of the five (the file has a row for #869 that makes check 5 fail once #869 is Later); list the deleted rows in the result file. If a staying story needs one of the five, stop and write the finding in the result file instead of continuing. Also read the board once for the five (read only): `gh project item-list 2 --owner IronbellyOrg --limit 600 --format json`, with its output in `./artifacts/t4-board.json` (never the root `board-items-raw.json`) and its log in `./artifacts/t4-board-read.log`. If any of the five is not at Iteration 5, stop and write the finding in the result file; if the login cannot read the board, write "not readable" there; cite lines 720 to 724 of `apply-log.md` there as the record of the five board moves.

Acceptance criteria:
- `plan/moved-later.tsv` holds exactly the five rows named with the reason text, and the result file section "The five Iteration 5 stories" states the decision, the mechanism (a new input read by `scripts/split4.sh`, not `plan/excluded.tsv`, no board write), the reason, and that #1261 is not a plan story and was not added.
- The search of `plan/DEPENDENCIES.md` for the five numbers is saved to `./artifacts/t4-needs.log` and shows no needs line from a story that stays in Iteration 4.
- `plan/work-map/start-waits.tsv` has no row with a key among the five; every other row is byte for byte equal to the snapshot copy.

## Phase 3: Change the scripts

## Task 5: Remove William from the split in scripts/split4.sh

Depends on: Task 3, Task 4

Edit `scripts/split4.sh`: delete the William light-work rule W (the `SHARE` variable from `WILLIAM_SHARE`, the `want`, `quota`, `e[]` selection and the two fill loops in the awk END block, the read of `plan/william-not.tsv` and its `wnot` array; the file itself stays on disk as history); delete the swill-ib entry of the `nm` table; add swill-ib to the jq filter that already ignores IB-Lea (`select(. != "IB-Lea")`) so a stale swill-ib assignee is ignored the way Leandro's is; read `plan/moved-later.tsv` and remove its issues from `/tmp/s4-inset.tsv` after the in-set additions are appended; reword the comments that name William (the header rule list and people, the line about verify-and-close chores, the line about issues that wait on another issue) so that exactly one header sentence records that William left on 15 Dec 2026 and his assignee is ignored. Keep every other rule (0, O, 1, T). Run the script once and read its two summary lines.

Acceptance criteria:
- `grep -n -i -E 'william|swill|WILLIAM_SHARE' scripts/split4.sh` prints exactly two kinds of line: the one header sentence about 15 Dec 2026 and the jq filter line that ignores IB-Lea and swill-ib; it prints no `WILLIAM_SHARE`, no `nm` entry and no rule W text. The output is saved to `./artifacts/t5-grep.log`.
- `plan/SPLIT-ALL.tsv` has no row with person William and no row with person "Other (swill-ib)"; exactly the five keys of `plan/moved-later.tsv` changed from in-iteration Y to N against the baseline of Task 1; the summary lines of the run are saved to `./artifacts/t5-split.log`.
- The 14 former Later William stories (322, 487, 489, 531, 560, 561, 562, 672, 678, 924, 1152, 1158, 1159, 1169) are Clay's by their theme (672 included, after the swill-ib assignee is ignored), shown by a loop over the file.
- Start state: none, launch path unchanged: scripts/split4.sh:19

## Task 6: Make the Later note say why the five stories are later

Depends on: Task 5

Edit `scripts/mapinputs.sh` so that, for an issue listed in `plan/moved-later.tsv`, the note starts "Later, not in Iteration 4" and continues with the reason of that file instead of the card's fit and fit reason (which describe the earlier plan and would be false for these five). The prefix stays unchanged because `scripts/check-workmap.py` and `scripts/epic-files4.py` decide Iteration 4 membership by the prefix "In Iteration 4". Leave the rest of the script as it is, including the `cross-notes.tsv` heredoc (its lines that mention #869 are left as written; the story is Later, not removed).

Acceptance criteria:
- After the script runs, `plan/work-map/story-overrides.tsv` has, for each of the five keys, a note that begins "Later, not in Iteration 4" followed by the reason of `plan/moved-later.tsv`, and the notes of all other stories equal the notes produced by the unedited script on the same inputs (the comparison and its result are in `./artifacts/t6-notes.diff`, showing only the five rows).
- `grep -c 'In Iteration 4' plan/work-map/story-overrides.tsv` equals the number of Iteration 4 rows of `plan/SPLIT-ALL.tsv`.
- Start state: none, launch path unchanged: scripts/mapinputs.sh:7

## Task 7: Update the checks in scripts/check-workmap.py and its reviewer checklist

Depends on: Task 5

Edit `scripts/check-workmap.py`. Check 2 (lines 60 to 83): a story whose live state is CLOSED passes (its milestone is not examined); a story whose state is OPEN keeps today's rules (not in a milestone unless carried over); a story missing from the live answer (the login cannot read it, as for the GFxAI keys 95079 and 95080) is listed in the check's info line as not verifiable and is not a failure; the check's info line also says how many stories are closed. Check 6 (`names` list) and the regexes of check 15: drop William from the alternatives (Leandro stays). Check 10: replace the William rules by "no story is Leandro's or William's" (fail for a story whose epic owner is Leandro or William; this check names William by design). Check 11: remove the swill-ib to William mapping; an OPEN story still assigned to swill-ib in `open-issues-raw.json` is a failure; a CLOSED story with swill-ib (the closing assignee) is listed as information only (when the script runs with `--no-live` the closed state is unknown, so the sub-check is skipped with a note). Header sentence (line 5): say William left on 15 Dec 2026. Add one new check 21 that reads every file of `plan/work-map/iteration-4/` and fails when william or swill-ib (case-insensitive) appears anywhere except line 3 of `README.md`, and fails when that line does not hold, exactly once and word for word, the text quoted in Task 9; the check counts lines, not mentions. Edit the lines of `templates/QA-CHECKS-WORKMAP.txt` that describe the William access rule and the light-work rule in the same sense. Do not run the script yet (it needs the rebuild).

Acceptance criteria:
- `grep -n -i william scripts/check-workmap.py` prints only these hits: the header sentence, the check 10 lines, the check 11 line that still names swill-ib and William in its failure message, the new check 21 (name, pattern and message); the output is saved to `./artifacts/t7-grep.log`. The check numbers 1 to 20 keep their numbers.
- `uv run --no-project python -c "import ast;ast.parse(open('scripts/check-workmap.py').read())"` exits 0, and the diff of check 2 against the snapshot copy (`./artifacts/t7-check2.diff`) shows only the CLOSED branch, the not-verifiable branch and the info line added, with the OPEN-with-milestone failure kept.
- `templates/QA-CHECKS-WORKMAP.txt` no longer describes a William access rule or a William light-work rule.
- Start state: none, launch path unchanged: scripts/check-workmap.py:6

## Task 8: Teach scripts/check-handoff-regressions.py the number of owners

Depends on: Task 1

Edit `scripts/check-handoff-regressions.py`: the assertion at line 38 (`assert len(epics) == 3`) becomes an assertion that the number of epic files equals the number of distinct epics in `stories.json` (`story["epic"]`), the message "expected one epic per active owner" stays, and the final printed line (line 50) says "owner epic" without the word "three". Keep every other required-phrase check of the epic loop and every story check.

Acceptance criteria:
- Run on the published folder (`<IronClaude worktree>/.dev/iterations/iteration-4`, three epic files) the script exits 0 and prints its PASS line; the output is saved to `./artifacts/t8-regress-published.log`.
- `grep -n -i 'three' scripts/check-handoff-regressions.py` prints nothing; the diff against the snapshot copy shows only the assertion and the message.
- Start state: none, launch path unchanged: scripts/check-handoff-regressions.py:1

## Task 9: Remove William from the epic, table and README generators

Depends on: Task 1

Edit `scripts/epic-files4.py` (the `LOGIN` table at line 21: drop the William entry; confirm from the file that no story can need it), `scripts/by-owner-table.py` (drop E4 from the `epics` dict; change the heading date to 15 Dec 2026; for the Origin column read first `snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4/stories.json` and show "moved to <owner> 15 Dec" for a story whose owner differs from it, then run the existing 6 Dec comparison only for a story the 15 Dec test did not label, so the 15 Dec label wins, and add "moved to <owner> 15 Dec" to the legend and the docstring; no sentence in this script names William), `scripts/work-map.sh` (the comment at line 158 that names William: reword it without a name) and `templates/ITERATION-README-TEMPLATE-4.md` (line 3, last sentence: keep the Leandro move and add the 15 Dec move in the same single sentence; line 3 holds, once and word for word, the text "on 4 Dec Leandro left the project and his stories went to William, Ryan and Clay, and on 15 Dec William left the iteration and all his stories went to Clay and Ryan", and check 21 of Task 7 matches exactly that text). That one line is the only deliberate mention of William left in the handoff.

Acceptance criteria:
- `grep -n -i -E 'william|swill' scripts/epic-files4.py scripts/by-owner-table.py scripts/work-map.sh` prints nothing; the README template has the one sentence on line 3 and no other mention of William.
- `uv run --no-project python -c "import ast;ast.parse(open('scripts/epic-files4.py').read());ast.parse(open('scripts/by-owner-table.py').read())"` exits 0.
- Start state: none, launch path unchanged: scripts/epic-files4.py:11

## Phase 4: Rewrite the hand-written texts

## Task 10: Remove the E4 row and the William sentences from the hand-written inputs

Depends on: Task 5

Edit only hand-written inputs; generated files are rebuilt in Phase 5. In `plan/work-map/epics.tsv` delete the William E4 row (line 3) and reword any William mention in the E1 and E2 rows (the search decides). In `xlink/XLINK-04.md`, `XLINK-05.md`, `XLINK-08.md`, `XLINK-15.md`, `XLINK-16.md`, `XLINK-19.md`, `XLINK-20.md`, `XLINK-21.md`, `XLINK-22.md` and `XLINK-23.md` change each sentence that names William as an owner or actor to the new owner of that story in `plan/SPLIT-ALL.tsv` (for example the "William builds it now as written" sentences of XLINK-15 and "or William merges it first if it stays with William" of XLINK-22). Where a mechanical rename gives no single correct owner (the sentences at `xlink/XLINK-21.md` about line 524 and `xlink/XLINK-22.md` about lines 52 and 60), write neutral wording that names both new owners. Where both stories of an owner-difference sentence now have one owner, write "Same owner (X)" instead (for example `xlink/XLINK-21.md` about line 629, "Different owners (Clay holds #975, William holds #1082)"). Keep each file's structure and every issue reference so check 7 of `scripts/check-workmap.py` still holds. A mention that is only history may stay when it does not reach the handoff; the result file lists each kept mention with file and reason.

Acceptance criteria:
- `plan/work-map/epics.tsv` has rows for Ryan E1 and Clay E2 only and no William in its goals.
- A case-insensitive search for william and swill-ib in the ten xlink files lists only mentions recorded as kept history in the result file; each former hit now names Clay or Ryan consistently with `plan/SPLIT-ALL.tsv`.
- Each edit is a sentence-level change (no whole-file rewrite): the diffs against the snapshot copies are saved to `./artifacts/t10-xlink.diff` and show only changed sentences.

## Phase 5: Rebuild and check

## Task 11: Re-run the build chain in the 6 Dec order

Depends on: Task 6, Task 7, Task 8, Task 9, Task 10

From the planning folder run, in this order, saving each command's output to `./artifacts/t11-<name>.log`: `scripts/split4.sh`, `scripts/mapinputs.sh`, `scripts/apply-xlink.sh`, `scripts/work-map.sh`, `scripts/overview.sh`, `uv run --no-project python scripts/epic-files4.py`, `uv run --no-project python scripts/by-owner-table.py`. Read each log before the next command; a failing command is fixed at its cause (in the edit that broke it), not skipped. `ITERATION-4.html` is read by check 13 and no script was found that writes it; record that in the result file.

Acceptance criteria:
- Every command exits 0 and its log is present; `plan/work-map/iteration-4/epics/` holds `E1-ironbelly.md` and `E2-clayphi.md` and no E4 file, and `plan/work-map/iteration-4/features/` holds no `E4*.md`.
- `plan/work-map/iteration-4/stories.json` lists only owners Ryan and Clay, and its story count equals the number of Iteration 4 rows of `plan/SPLIT-ALL.tsv` (the baseline of Task 1 minus the five moved stories); the five moved stories have no story file in `plan/work-map/iteration-4/stories/`.
- The rebuilt `plan/work-map/WORK-MAP.md` lists the five moved stories as Later with owner Clay and the note of Task 6.
- In the rebuilt `ITERATION-4-BY-OWNER.md`, #313 (William in the 6 Dec snapshot) and #825 (Clay in it) both read "moved to Clay 15 Dec".
- Clay's epic file `plan/work-map/iteration-4/epics/E2-clayphi.md` contains a link to each of the 13 Clay keys of Task 2 that stay in Iteration 4 (the 18 Clay keys minus the five moved; #825 is closed and among them), shown by a loop that prints each key found; Ryan's `E1-ironbelly.md` contains the five open Ryan stories of Task 2 plus Coder #569 and #505 (the closed #1163 is listed in the stories by its link as well).

## Task 12: Delete the six exception rows, run the checks to ALL CHECKS PASS and compare with the published copy

Depends on: Task 11

First prove each row of `plan/assignee-exceptions.tsv` for keys 927, 939, 971, 993, 994 and 995 is obsolete: the refreshed `open-issues-raw.json` shows the planned owner or the story is Later with the planned owner for it. Then delete exactly those six rows (the Ironeye row for 40007 stays). Run `uv run --no-project python scripts/check-workmap.py` and repeat until it prints ALL CHECKS PASS; check 12 is known to fail on the first run and pass on the second; any other failure is fixed at its source and the chain of Task 11 is re-run from the step it affects. Run `uv run --no-project python scripts/check-handoff-regressions.py plan/work-map/iteration-4`. Compare the rebuilt folder with the published copy (`diff -rq plan/work-map/iteration-4 <IronClaude worktree>/.dev/iterations/iteration-4`) and classify every differing file in the result file as one of: owner change, E4 removal, moved to Iteration 5, README sentence, lane or count change, build stamp only, id renumbered with the same owner, feature file added, epic goal sentence reworded (D-M1); a differing file that fits none of these is investigated before moving on. Compare the keys of the snapshot and the rebuilt `stories.json` with `jq`, save the result to `./artifacts/t12-stories-keys.log`, expect 5 removed, 21 new owners and 124 in total, and stop on any other result (D-M1). Locate the lane that holds #991 in the old Clay epic file (the row E2-L13) and in the new one, and record both rows.

Acceptance criteria:
- `plan/assignee-exceptions.tsv` holds only the 40007 row; the final run of `check-workmap.py` (saved to `./artifacts/t12-check-workmap.log`, with the first failing run kept as `t12-check-workmap-run1.log`) ends with ALL CHECKS PASS, including check 2 with its closed and not-verifiable info line, check 11 without the six exceptions, and the new check 21.
- `scripts/check-handoff-regressions.py` exits 0 on the rebuilt folder (two epic files), so the partial-gate, planned-route and lane-predecessor repairs of the three commits named in the Constraints still hold; the output is saved to `./artifacts/t12-regress-rebuilt.log`.
- A case-insensitive search for william and swill-ib over `plan/work-map/iteration-4/` finds exactly one line, line 3 of `README.md`; the output is saved to `./artifacts/t12-william-search.log`.
- A search of `plan/work-map/iteration-4/` for "Different owners" and "Owners differ" finds no sentence whose two stories share an owner in `plan/SPLIT-ALL.tsv`, and a search for "Same owner" finds no sentence whose two stories have different owners; the output is saved to `./artifacts/t12-owner-sentences.log`.
- Every differing file against the published copy is classified in the result file; the old row E2-L13 and the new row of the lane that holds #991 are both quoted there with the reason for the difference (the three moved stories leave the lane).
- Owner counts before and after (all rows, Iteration 4 rows, Later rows, per person) are in the result file with the reason for each difference from the William plan's Clay 78 and Ryan 51 (five stories moved to Iteration 5, two Coder stories moved to Ryan); the Iteration 4 total is the baseline minus five and has no owner other than Clay and Ryan.

## Phase 6: Independent review

## Task 13: Review the rebuilt files with a fresh reviewer and repair the findings

Depends on: Task 12

Start a fresh `general-purpose` reviewer with the Agent tool that has not seen this plan's notes, the result file or any earlier report. Give it only the paths to read: the rebuilt folder `plan/work-map/iteration-4/`, `plan/SPLIT-ALL.tsv`, `plan/work-map/work-map.json`, the new snapshot `snapshots/before-handoff-rebuild-15dec/` (its `plan/work-map/iteration-4/stories.json` is the owner baseline), `william-removal/reassign-rows.tsv` and the published copy in the IronClaude worktree, and this checklist: recompute the owner counts per person from `stories.json`; find the lane that holds #991 in the old and the new Clay epic file and check it for a missing or misordered story (the old row is E2-L13); check that no story of the snapshot lost its owner or was dropped without being one of the five moved ones; search the folder for william and swill-ib (case-insensitive) and confirm only the one README history sentence remains; check that the repairs named in the Constraints are intact. The reviewer writes `qa/QA-HANDOFF-REBUILD-15dec.md` as a stub first (the shape of `qa/QA-REFRESH-6dec.md`), grades each finding blocking or minor by consequence, and returns PASS or FAIL. For each blocking finding, fix its cause in the inputs or scripts, re-run the chain of Task 11 and the checks of Task 12, and start a second fresh reviewer for round two (`qa/QA-HANDOFF-REBUILD-15dec-round2.md`). Minor findings are recorded in the result file and not repaired. If a third round would be needed, stop and report the open blocking findings to the coordinator.

Acceptance criteria:
- `qa/QA-HANDOFF-REBUILD-15dec.md` exists with a binary verdict and, when round one failed, `qa/QA-HANDOFF-REBUILD-15dec-round2.md` exists, and the last round reports PASS with no open blocking finding.
- The reviewer's recomputed counts equal the counts in the result file (a difference is a finding that was fixed), and the report states what it checked for the lane row, for owners and for the William search.
- The result file section "Review rounds" lists each round, its verdict, each blocking finding and how it was fixed; `check-workmap.py` prints ALL CHECKS PASS again after the last fix (output saved as `./artifacts/t13-check-final.log`).

## Phase 7: Record and publish

## Task 14: Append the dated log entries and complete the result file

Depends on: Task 13

Append one dated entry (Tue 15 Dec 2026, Central time of the run) to `PROCESS.md` and one to `apply-log.md`, each only appended below the existing text. Each entry says in plain English: what the rebuild changed, the real counts, the decision about the five Iteration 5 stories, the check result, the review rounds, and that this step wrote nothing to GitHub or ClickUp. Fill every section of `william-removal/result-handoff-rebuild.md` that is still a placeholder except "Pull request" and "What I could not verify" (finished in Task 15): per-file changes, counts, the check output summary and the review rounds.

Acceptance criteria:
- `PROCESS.md` and `apply-log.md` end with the new entries and a `diff` against the copies in `snapshots/before-handoff-rebuild-15dec/` shows only lines appended at the end of each file.
- The result file has no placeholder left except the two named, and no em dash or en dash (`grep -c` of both characters prints 0 on it and on both log entries).

## Task 15: Copy the handoff into the IronClaude worktree, open the pull request and finish the result file

Depends on: Task 14

In the IronClaude worktree (branch `clayphi/william-handoff-rebuild`, created from origin/integration; run `git fetch origin` and `git log HEAD..origin/integration` first and rebase onto `origin/integration` when it moved): after the rebase and before the copy, list every path under `.dev/iterations/iteration-4/` other than `README.md`, `WORK-MAP.md`, `work-map.json`, `stories.json`, `RYAN-BOARD-ACTIONS.md` and the folders `epics/`, `features/` and `stories/`, run `diff -rq` of `snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4` against `.dev/iterations/iteration-4/`, and stop and report if either prints anything; then replace `.dev/iterations/iteration-4/` with the rebuilt `plan/work-map/iteration-4/` (a copy that also deletes files that no longer exist, as the 6 and 7 Dec publish did, then `git status` shows the deleted E4 and moved-story files). Read the `Makefile` and `.pre-commit-config.yaml` for any check that applies to `.dev` content and run the ones that do, plus `git diff --check` and a relative-link check over the README and feature files (every `](...)` target without a scheme resolves to a file). Stage the handoff folder and `git add .dev/tasks` (this package, the archived earlier package and their `artifacts/`); never stage `.claude/` paths. Make one commit for the handoff (`docs(iteration-4): reassign William's stories and republish the handoff`) and one commit for `.dev/tasks` (`chore(tasks): record the handoff rebuild plan and its review`); both end with the attribution line of the session. Push the branch to origin. Write the pull request body to `./artifacts/t15-pr-body.md` in the repository's pull request template shape (see `handoff-pr-body.md` and `handoff-fix-pr-body.md` in the planning folder), with the real counts, the five-story decision, the review verdicts, the line "no application code changed" and a note that the second commit is the task ledger. Then run `/sc:pr-submit --monitor 3 --head clayphi/william-handoff-rebuild --base integration --title "..." --body "<the text of that file>"` (the command takes `--body` and has no body-file flag) so the pull request is opened on IronbellyOrg/IronClaude. Check that the returned URL points at https://github.com/IronbellyOrg/IronClaude/pull/N. Do not merge. Fill the result file sections "Pull request" (link, head commit, the state of the monitor when this task ended) and "What I could not verify" (for example: the pull request's CI and reviews after this task, ClickUp not read, the board was read once, in Task 4; issue states and assignees in Task 3).

Acceptance criteria:
- `git diff --stat origin/integration...HEAD` lists changes only under `.dev/iterations/iteration-4` and `.dev/tasks`, `git diff --check` is clean, and the changed handoff files fit the classes of Task 12.
- `git remote get-url origin` and `gh repo view IronbellyOrg/IronClaude --json nameWithOwner -q .nameWithOwner` print the fork before the pull request is opened, and the returned URL begins https://github.com/IronbellyOrg/IronClaude/pull/.
- The pull request is open, not merged, its base is `integration`, and its link is in the result file together with the monitor's last state.
- Nothing was merged, and no issue, assignee, label, board field or ClickUp item was written by this task; the outward commands (push, pull request creation and the monitor's actions on that pull request) are listed in `./artifacts/t15-commands.log`.

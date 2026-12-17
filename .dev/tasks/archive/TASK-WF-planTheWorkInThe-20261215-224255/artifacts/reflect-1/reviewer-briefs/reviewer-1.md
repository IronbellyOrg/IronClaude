# Reviewer brief 1: persona analyzer

Plan under review: /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md
Source (spec): /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/source.md

Rules for this review (read-only):
- You review a PLAN before it runs (UC-1, pre-execution). Judge the plan file against its source (the brief plus the Revision 1 findings in source.md) and against the real files it names. Nothing has been executed; the planning-folder files are in their before state.
- Paths in the plan without a prefix are in the IronFlow planning folder /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/ (the plan's Constraints say which paths are relative to what). Read, Grep and Glob them freely.
- Do not read anything under .dev/tasks/archive/ (an earlier plan and its review are there; this review must not be anchored by them). Do not read artifacts/reflect-1/ except your own brief.
- You run no command and change no file. Return your card as text; the orchestrator saves it.
- Every finding cites file:line (the plan, the spec, or the planning-folder file that proves it). A claim you cannot cite gets the prefix [INFERRED].
- Grade each finding by consequence: Blocking (executing the plan as written would fail its goal, break a rule of the source, or leave an acceptance check that cannot pass), Medium (a real defect with a workaround or a likely misstep), Note (wording, clarity, low risk). Give a deviation class where it fits: Regression (plan contradicts the source or a real file), Drift (plan does something the source does not ask and gives no reason), Necessary (a justified addition), Authorized (asked for), or "missing" (a source requirement the plan does not cover).
- The T1 card excerpt below is one earlier reviewer's view: verify it independently, do not adopt it. Look for what it missed.

Card format to return (markdown text):
1. A line `verdict: PASS | FAIL` (FAIL when you have at least one Blocking finding).
2. `## Deviations` table: | ID | Grade (Blocking/Medium/Note) | Label (HIGH/MEDIUM/LOW) | Class | Plan location | One-line claim |
3. `## Findings`: one short block per ID: claim, evidence (file:line, quoted where short), consequence, fix.
4. `## Checked and holds`: what you verified that is correct (file:line), briefly.
5. The findings block as instructed at the end of the T1 card excerpt, then the reviewer_model_self_report line.

Persona instruction (analyzer): find root causes and logic errors: steps that would not work on the real scripts and data, wrong facts, wrong order, missing dependencies, data that would be lost or overwritten, and any wrong statement the source (Revision 1) says must not be repeated. There is no refactorer seat in this run, so the structural section of the T1 card is in your excerpt too.

## T1 card excerpt

### 2. Root cause and deviation findings (analyzer section)

No blocking finding. The Revision 1 findings are all repaired in the tasks and acceptance checks (section 1).

- **T1-F1. Medium: the comparison classes and the publish acceptance omit feature and story renumbering and new feature files, which the rebuild will produce.** Task 12 classifies every differing file as one of six classes (plan line 165) and Task 15's acceptance lists the allowed changed handoff files as "a deleted `epics/E4-swill-ib.md`, deleted `features/E4*.md`, five deleted story files, changed owner text, the README sentence, build stamps" (plan line 206). But `scripts/work-map.sh` numbers features per epic by best story key (lines 62-66) and writes story ids `E?-F<n>-S<m>` from that order (line 83), and `scripts/epic-files4.py` writes one feature file per feature that has an Iteration 4 story (lines 245-261). Today Clay's epic E2 has no subject-9 (eval) feature and its subject-12 feature E2-F14 has no Iteration 4 story (`plan/work-map/work-map.json`); the 13 gained Clay stories that stay in Iteration 4 bring subjects 4, 6, 7, 8, 9, 10 and 12 (920 and 1157 are subject 9; 313 and 618 are subject 12; `plan/SPLIT-ALL.tsv` column 5), so at least two new Clay feature files appear (subjects 9 and 12) and Clay's feature and story ids shift. The William plan expects this ("probably an eval-framework feature, which he lacks today", `william-removal/PLAN.md` line 144). Consequence: Task 12 will meet many files that fit no class and Task 15's acceptance cannot hold as written. Fix: add a class "feature or story id renumbering, new feature file" to Task 12 and the added feature files to Task 15's list.
- **T1-F2. Note: Task 5's grep acceptance conflicts with the Leandro history sentence on `scripts/split4.sh` line 3.** Line 3 reads "his themes and stories went to William, Ryan and Clay." Task 5 (plan line 81) says to reword "the header rule list and people" so that one header sentence records William's leaving, and its acceptance (plan line 84) allows exactly two kinds of grep hit: that one sentence and the jq filter line. Line 3 is history the plan does not name; the comment on line 24 that explains the jq filter would also gain swill-ib if updated. The executor must either merge line 3 into the one 15 Dec sentence or fail the check. Fix: name line 3 (merge it into the one sentence) and say whether the line 24 comment may name swill-ib.
- **T1-F3. Note: Task 9's Origin rule is ambiguous for #313.** `scripts/by-owner-table.py` lines 46-47 overwrite the origin when the 6 Dec snapshot owner differs. #313 is William's in `snapshots/before-refresh-6dec/iteration-4-files/stories.json` and in the new 15 Dec snapshot, and Clay's after the rebuild, so both comparisons fire. Task 9 says "read first" the 15 Dec snapshot "then keep the existing 6 Dec comparison" (plan line 127); if the 6 Dec test runs after, #313 is labelled "moved to Clay 6 Dec". Fix: say the 15 Dec label wins. `ITERATION-4-BY-OWNER.md` is not in the published handoff, so the effect is limited to the shareable table.
- **T1-F4. Note: the Coder override rows reuse a reason that is false for them.** Task 2 gives key 10569 and key 10505 "same reason" (plan line 45), "William's work was reassigned", but they were Clay's stories moved to Ryan to make the workspace-platform theme whole (`william-removal/PLAN.md` line 129). The reason lands in the rule column of `plan/SPLIT-ALL.tsv` (not in the handoff). Fix: give the two rows their own reason.
- **T1-F5. Note: Task 14 fixes the log date as "Tue 15 Dec 2026" (plan line 193).** If the work runs on another day the dated entry is wrong. Fix: "the date and Central time of the run".

### 3. Structural and data-flow findings (refactorer section)

- **T1-F6. Note: the publish copy deletes every file the rebuild does not produce, with no exclusion for epic leads' progress files.** Task 15 replaces `.dev/iterations/iteration-4/` "with a copy that also deletes files that no longer exist" (plan line 203). The epic template tells each lead session "Keep your progress in .dev/iterations/iteration-4/progress/{{EPIC_ID}}.md" (`templates/EPIC-FILE-TEMPLATE-4.md` line 10). No such file is on origin/integration today, so nothing is lost now; if one is merged before the publish, the copy deletes it. Task 15's acceptance (changed files must fit the Task 12 classes) would catch it only if checked against the rebased tree. Fix: exclude `progress/` from the delete, or stop when the target holds a file the generator never writes.
- **T1-F7. Note: the snapshot leaves out `cards/`, which `scripts/apply-xlink.sh` can rewrite.** For a new hard dependency, apply-xlink.sh calls `scripts/card-set.sh` on the cards (lines 46-50). Task 1's snapshot list (plan line 31) has no `cards/`. Task 10 edits xlink sentences only, so no new dependency should be applied; the gap matters only if an "Adjustment proposed" line changes.
- **T1-F8. Note: in `open-issues-raw.json` the `number` field is the plan key (for example 10569) and `origNumber` is the repository number.** Task 3's command is `gh issue view <number> --repo <repo>` (plan line 57); for the two Coder entries `<number>` must be `origNumber` (569, 505), which the plan states as "Coder #569 or #505" but does not tie to the field.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-15T22:48:11Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/IronFlow (fresh for the planning folder's python scripts; shell scripts, tsv and markdown are not indexed: use Read/Grep/Glob)

### /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md:1-209

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planTheWorkInThe-20261215-224255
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

Append rows to `plan/person-overrides.tsv` (format: issue, tab, person, tab, reason) with the reason "owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)". A later row of the file wins over an earlier row (the awk of `scripts/split4.sh` assigns in file order), so earlier rows are not edited. One row per William story of Iteration 4, 24 in all, closed ones included: Clay for 313, 465, 603, 618, 825, 869, 920, 939, 955, 971, 973, 993, 994, 995, 1082, 1141, 1157, 1215 (18 rows) and Ryan for 956, 958, 961, 1153, 1162, 1163 (6 rows). Add two rows for the Coder stories key 10569 and key 10505 (Clay to Ryan, same reason; key 10505 already has an earlier Clay row). Change rows 6 and 9 of `plan/theme-owner.tsv` from William to Clay (the bucket column stays).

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

The scripts model Iteration 4 membership in `scripts/split4.sh` (the set is the rows of `plan/min50/EXPANDED-S.tsv` whose wave is not out, plus `plan/in-set-additions.tsv`), and `scripts/mapinputs.sh` writes the note "In Iteration 4" or "Later, not in Iteration 4" from it. No script reads the board's Iteration field, and `plan/excluded.tsv` would delete a story from the plan altogether (its precedent is the 28 Nov move to Iteration 3). Decision: #869, #971, #993, #994 and #995 leave the Iteration 4 handoff and stay in the plan as Later stories owned by Clay, because Clay moved them to Iteration 5 on the board on 15 Dec 2026 and a handoff that still tells his session to start them would contradict the board. Before writing the file, read `plan/DEPENDENCIES.md` and confirm that no story staying in Iteration 4 needs any of the five (the needs lines that name them are 993, 994 and 995 needing #991, 995 needing 993 and 994, 994 partly needing 993, and 869 needing #20013 conditionally). Create `plan/moved-later.tsv` (issue, tab, reason) with five rows and the reason "on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request". Delete from `plan/work-map/start-waits.tsv` every row whose key is one of the five (the file has a row for #869 that makes check 5 fail once #869 is Later); list the deleted rows in the result file. If a staying story needs one of the five, stop and write the finding in the result file instead of continuing.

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

Edit `scripts/check-workmap.py`. Check 2 (lines 60 to 83): a story whose live state is CLOSED passes (its milestone is not examined); a story whose state is OPEN keeps today's rules (not in a milestone unless carried over); a story missing from the live answer (the login cannot read it, as for the GFxAI keys 95079 and 95080) is listed in the check's info line as not verifiable and is not a failure; the check's info line also says how many stories are closed. Check 6 (`names` list) and the regexes of check 15: drop William from the alternatives (Leandro stays). Check 10: replace the William rules by "no story is Leandro's or William's" (fail for a story whose epic owner is Leandro or William; this check names William by design). Check 11: remove the swill-ib to William mapping; an OPEN story still assigned to swill-ib in `open-issues-raw.json` is a failure; a CLOSED story with swill-ib (the closing assignee) is listed as information only (when the script runs with `--no-live` the closed state is unknown, so the sub-check is skipped with a note). Header sentence (line 5): say William left on 15 Dec 2026. Add one new check 21 that reads every file of `plan/work-map/iteration-4/` and fails when william or swill-ib (case-insensitive) appears anywhere except line 3 of `README.md`, and fails when that line does not hold the history sentence of Task 9 exactly once; the check counts lines, not mentions. Edit the lines of `templates/QA-CHECKS-WORKMAP.txt` that describe the William access rule and the light-work rule in the same sense. Do not run the script yet (it needs the rebuild).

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

Edit `scripts/epic-files4.py` (the `LOGIN` table at line 21: drop the William entry; confirm from the file that no story can need it), `scripts/by-owner-table.py` (drop E4 from the `epics` dict; change the heading date to 15 Dec 2026; for the Origin column read first `snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4/stories.json` and show "moved to <owner> 15 Dec" for a story whose owner differs from it, then keep the existing 6 Dec comparison; no sentence in this script names William), `scripts/work-map.sh` (the comment at line 158 that names William: reword it without a name) and `templates/ITERATION-README-TEMPLATE-4.md` (line 3, last sentence: keep the Leandro move and add the 15 Dec move in the same single sentence, for example "on 4 Dec Leandro left the project and his stories went to William, Ryan and Clay, and on 15 Dec William left the iteration and all his stories went to Clay and Ryan"). That one line is the only deliberate mention of William left in the handoff.

Acceptance criteria:
- `grep -n -i -E 'william|swill' scripts/epic-files4.py scripts/by-owner-table.py scripts/work-map.sh` prints nothing; the README template has the one sentence on line 3 and no other mention of William.
- `uv run --no-project python -c "import ast;ast.parse(open('scripts/epic-files4.py').read());ast.parse(open('scripts/by-owner-table.py').read())"` exits 0.
- Start state: none, launch path unchanged: scripts/epic-files4.py:11

## Phase 4: Rewrite the hand-written texts

## Task 10: Remove the E4 row and the William sentences from the hand-written inputs

Depends on: Task 5

Edit only hand-written inputs; generated files are rebuilt in Phase 5. In `plan/work-map/epics.tsv` delete the William E4 row (line 3) and reword any William mention in the E1 and E2 rows (the search decides). In `xlink/XLINK-04.md`, `XLINK-05.md`, `XLINK-08.md`, `XLINK-15.md`, `XLINK-16.md`, `XLINK-19.md`, `XLINK-20.md`, `XLINK-21.md`, `XLINK-22.md` and `XLINK-23.md` change each sentence that names William as an owner or actor to the new owner of that story in `plan/SPLIT-ALL.tsv` (for example the "William builds it now as written" sentences of XLINK-15 and "or William merges it first if it stays with William" of XLINK-22). Where a mechanical rename gives no single correct owner (the sentences at `xlink/XLINK-21.md` about line 524 and `xlink/XLINK-22.md` about lines 52 and 60), write neutral wording that names both new owners. Keep each file's structure and every issue reference so check 7 of `scripts/check-workmap.py` still holds. A mention that is only history may stay when it does not reach the handoff; the result file lists each kept mention with file and reason.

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
- Clay's epic file `plan/work-map/iteration-4/epics/E2-clayphi.md` contains a link to each of the 13 Clay keys of Task 2 that stay in Iteration 4 (the 18 Clay keys minus the five moved; #825 is closed and among them), shown by a loop that prints each key found; Ryan's `E1-ironbelly.md` contains the five open Ryan stories of Task 2 plus Coder #569 and #505 (the closed #1163 is listed in the stories by its link as well).

## Task 12: Delete the six exception rows, run the checks to ALL CHECKS PASS and compare with the published copy

Depends on: Task 11

First prove each row of `plan/assignee-exceptions.tsv` for keys 927, 939, 971, 993, 994 and 995 is obsolete: the refreshed `open-issues-raw.json` shows the planned owner or the story is Later with the planned owner for it. Then delete exactly those six rows (the Ironeye row for 40007 stays). Run `uv run --no-project python scripts/check-workmap.py` and repeat until it prints ALL CHECKS PASS; check 12 is known to fail on the first run and pass on the second; any other failure is fixed at its source and the chain of Task 11 is re-run from the step it affects. Run `uv run --no-project python scripts/check-handoff-regressions.py plan/work-map/iteration-4`. Compare the rebuilt folder with the published copy (`diff -rq plan/work-map/iteration-4 <IronClaude worktree>/.dev/iterations/iteration-4`) and classify every differing file in the result file as one of: owner change, E4 removal, moved to Iteration 5, README sentence, lane or count change, build stamp only; a differing file that fits none of these is investigated before moving on. Locate the lane that holds #991 in the old Clay epic file (the row E2-L13) and in the new one, and record both rows.

Acceptance criteria:
- `plan/assignee-exceptions.tsv` holds only the 40007 row; the final run of `check-workmap.py` (saved to `./artifacts/t12-check-workmap.log`, with the first failing run kept as `t12-check-workmap-run1.log`) ends with ALL CHECKS PASS, including check 2 with its closed and not-verifiable info line, check 11 without the six exceptions, and the new check 21.
- `scripts/check-handoff-regressions.py` exits 0 on the rebuilt folder (two epic files), so the partial-gate, planned-route and lane-predecessor repairs of the three commits named in the Constraints still hold; the output is saved to `./artifacts/t12-regress-rebuilt.log`.
- A case-insensitive search for william and swill-ib over `plan/work-map/iteration-4/` finds exactly one line, line 3 of `README.md`; the output is saved to `./artifacts/t12-william-search.log`.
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

In the IronClaude worktree (branch `clayphi/william-handoff-rebuild`, created from origin/integration; run `git fetch origin` and `git log HEAD..origin/integration` first and rebase onto `origin/integration` when it moved): replace `.dev/iterations/iteration-4/` with the rebuilt `plan/work-map/iteration-4/` (a copy that also deletes files that no longer exist, as the 6 and 7 Dec publish did, then `git status` shows the deleted E4 and moved-story files). Read the `Makefile` and `.pre-commit-config.yaml` for any check that applies to `.dev` content and run the ones that do, plus `git diff --check` and a relative-link check over the README and feature files (every `](...)` target without a scheme resolves to a file). Stage the handoff folder and `git add .dev/tasks` (this package, the archived earlier package and their `artifacts/`); never stage `.claude/` paths. Make one commit for the handoff (`docs(iteration-4): reassign William's stories and republish the handoff`) and one commit for `.dev/tasks` (`chore(tasks): record the handoff rebuild plan and its review`); both end with the attribution line of the session. Push the branch to origin. Write the pull request body to `./artifacts/t15-pr-body.md` in the repository's pull request template shape (see `handoff-pr-body.md` and `handoff-fix-pr-body.md` in the planning folder), with the real counts, the five-story decision, the review verdicts, the line "no application code changed" and a note that the second commit is the task ledger. Then run `/sc:pr-submit --monitor 3 --head clayphi/william-handoff-rebuild --base integration --title "..." --body "<the text of that file>"` (the command takes `--body` and has no body-file flag) so the pull request is opened on IronbellyOrg/IronClaude. Check that the returned URL points at https://github.com/IronbellyOrg/IronClaude/pull/N. Do not merge. Fill the result file sections "Pull request" (link, head commit, the state of the monitor when this task ended) and "What I could not verify" (for example: the pull request's CI and reviews after this task, ClickUp not read, the live board read only through the checks).

Acceptance criteria:
- `git diff --stat origin/integration...HEAD` lists changes only under `.dev/iterations/iteration-4` and `.dev/tasks`, `git diff --check` is clean, and the changed handoff files fit the classes of Task 12 (a deleted `epics/E4-swill-ib.md`, deleted `features/E4*.md`, five deleted story files, changed owner text, the README sentence, build stamps).
- `git remote get-url origin` and `gh repo view IronbellyOrg/IronClaude --json nameWithOwner -q .nameWithOwner` print the fork before the pull request is opened, and the returned URL begins https://github.com/IronbellyOrg/IronClaude/pull/.
- The pull request is open, not merged, its base is `integration`, and its link is in the result file together with the monitor's last state.
- Nothing was merged, and no issue, assignee, label, board field or ClickUp item was written by this task; the outward commands (push, pull request creation and the monitor's actions on that pull request) are listed in `./artifacts/t15-commands.log`.
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/split4.sh:1-37

```bash
#!/usr/bin/env bash
# Splits ALL issues of the set among Ryan, Clay and William (and "Other" for issues held by someone else).
# Leandro (IB-Lea) left the project on 4 Dec 2026 (owner): an IB-Lea assignee is ignored, and his themes and stories went to William, Ryan and Clay.
# Inputs: plan/TIERS.tsv (issue, fit, tier, size, priority, kind, architecture, unmet dependencies, title),
#   plan/BUCKETS.md (bucket per issue), plan/theme-owner.tsv (bucket<TAB>person), plan/min50/EXPANDED-S.tsv (the Iteration 4 set: wave not "out"),
#   open-issues-raw.json (assignees, author, repo), plan/person-overrides.tsv (issue<TAB>person<TAB>reason, optional).
# Rules, in order (the rule is written in the output):
#   0  ccsession work goes to Clay (owner, 25 Nov);  an issue held on GitHub by someone outside the four stays with them ("Other")
#      Ironeye issues (keys 40000 to 49999) were worked only by Clay or Ryan (owner, 30 Nov); since 2 Dec they are Ryan's only (owner: the owner's account has read-only access to Ironeye)
#      IronOps and InfraDocs issues (keys 30000 to 39999 and 60000 to 69999) are Ryan's only (owner, 1 Dec: only the ironbelly account can push there)
#   O  an override from plan/person-overrides.tsv
#   1  an issue already assigned to Ryan (ironbelly), Clay (clayphi) or William (swill-ib) stays with that person
#   T  otherwise the owner of its theme (bucket) from plan/theme-owner.tsv
#   W  William, the fourth developer, gets the lightest and least complicated work: from the Iteration 4 set, only issues that are
#      tier 1 or 2, size XS or S, no architecture change, kind other than decision, no unmet dependency, not ccsession, not assigned to anyone,
#      not touching security, secrets, permissions or rulesets (title words), taken smallest first, spread over the three owners in proportion
#      to their counts, up to WILLIAM_SHARE (default 0.10) of the Iteration 4 set.
# Output: plan/SPLIT-ALL.tsv: issue, in-iteration (Y/N), person, rule, bucket, size, tier, title. Proposal only; nothing is written to GitHub.
set -euo pipefail
R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127
cd "$R"
SHARE=${WILLIAM_SHARE:-0.10}
awk 'BEGIN{FS="|"} /^## Bucket [0-9]+/{b=$0; sub(/^## Bucket /,"",b); sub(/:.*/,"",b)} /^\| *[0-9]+ *\| *#[0-9]+ *\|/{x=$3; gsub(/[ #]/,"",x); print x "\t" b}' plan/BUCKETS.md > /tmp/s4-bucket.tsv
# an IB-Lea assignee is ignored: Leandro left the project on 4 Dec 2026 (owner), so his issues follow overrides and themes
jq -r '.[]|[.assignees[].login|select(. != "IB-Lea")] as $a|[.number,(if ($a|length)==0 then "-" else ($a|join("+")) end),.author.login]|@tsv' open-issues-raw.json > /tmp/s4-people.tsv
awk -F'\t' '$2!="out"{print $1}' plan/min50/EXPANDED-S.tsv > /tmp/s4-inset.tsv
# issues the owner added to the Iteration 4 set by hand (plan/in-set-additions.tsv: issue<TAB>reason), for example verify-and-close chores for William
[ -f plan/in-set-additions.tsv ] && cut -f1 plan/in-set-additions.tsv >> /tmp/s4-inset.tsv || true
[ -f plan/person-overrides.tsv ] || : > plan/person-overrides.tsv
[ -f plan/excluded.tsv ] || : > plan/excluded.tsv   # issues taken out of the set (for example already in Iteration 3)
# issues that wait on another issue (dependency lines "- #A needs #B": A) and issues in a shared-scope pair: not for William (review of 27 Nov, M7)
awk '/^#+ .*Notes/{exit} /^- #[0-9]+ needs #[0-9]+/{x=$2; sub(/#/,"",x); print x}' plan/DEPENDENCIES.md | sort -u > /tmp/s4-needs.tsv
awk '/^## Pair #/{a=$3; b=$5; gsub(/#/,"",a); gsub(/#/,"",b)} /^- \*\*Proposed action:\*\*/{x=$0; sub(/^- \*\*Proposed action:\*\* */,"",x); sub(/[ ,.:;].*$/,"",x); if (x=="merge-scope" || x=="close-as-duplicate") { print a; print b }}' overlap/OVERLAP-REPORT.md | sort -u > /tmp/s4-scope.tsv
# issues whose card theme names ccsession (the title alone missed #926, which edits the ccsession model files; review of 28 Nov, B1)
awk '/^## Issue [0-9]+:/{k=$3; sub(":","",k)} /^- \*\*Theme:\*\*/ && tolower($0) ~ /ccsession/{print k}' cards/batch-*-cards.md | sort -u > /tmp/s4-cctheme.tsv
awk -F'\t' -v share="$SHARE" '
  BEGIN { nm["ironbelly"]="Ryan"; nm["clayphi"]="Clay"; nm["swill-ib"]="William"; sz["XS"]=1; sz["S"]=2; sz["M"]=3; sz["L"]=4; sz["XL"]=5 }
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/split4.sh:60-86

```bash
  END {
    N=0; for (i=1;i<=n;i++) if (inn[i]=="Y") { N++; c[person[i]]++ }
    want=int(share*N+0.5); T=c["Ryan"]+c["Clay"]
    # eligible for William, smallest first
    for (i=1;i<=n;i++) {
      if (inn[i]!="Y" || person[i] !~ /^(Ryan|Clay)$/ || rule[i] ~ /^(0|1|O)/) continue
      if (num[i]>=40000 && num[i]<50000) continue   # Ironeye (key offset 40000) is worked only by Clay or Ryan (owner rule, 30 Nov)
      # William pushes only to IronClaude (keys below 10000), IronOrca (20000 to 29999) and IronFlow (80000 to 89999) (owner, 4 Dec); the first run of 6 Dec gave him two Coder issues
      # The light-work rule also skips IronOrca: on 6 Dec the owner did not approve moving IronOrca stories to William, so it takes only IronClaude and IronFlow issues
      if (!(num[i]<10000 || (num[i]>=80000 && num[i]<90000))) continue
      if (tier[i]!=1 || (num[i] in wnot) || (num[i] in hasneeds) || (num[i] in inscope) || arch[i]!="none" || kind[i]=="decision" || (size[i]!="XS" && size[i]!="S")) continue
      if (unmet[i]!="-" && unmet[i]!="") continue
      if (tolower(title[i]) ~ /security|secret|token|credential|permission|ruleset|protection|unattended|worker contract/) continue
      e[++ne]=i; key[i]=sprintf("%d%06d", sz[size[i]], num[i])
    }
    for (x=1;x<=ne;x++) for (y=x+1;y<=ne;y++) if (key[e[y]] < key[e[x]]) { t=e[x]; e[x]=e[y]; e[y]=t }
    split("Ryan Clay", P, " ")
    for (k=1;k<=2;k++) quota[P[k]]=int(want*c[P[k]]/T+0.5)
    got=0
    for (x=1;x<=ne && got<want;x++) { i=e[x]; p=person[i]; if (taken[p]<quota[p]) { taken[p]++; got++; person[i]="William"; rule[i]="W lightest work (was " p ", theme " bk[i] ")" } }
    # fill up any shortfall from the remaining eligible
    for (x=1;x<=ne && got<want;x++) { i=e[x]; if (person[i]!="William") { p=person[i]; person[i]="William"; rule[i]="W lightest work (was " p ", theme " bk[i] ")"; got++ } }
    for (i=1;i<=n;i++) printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n", num[i], inn[i], person[i], rule[i], bk[i], size[i], tier[i], title[i]
  }
' /tmp/s4-bucket.tsv /tmp/s4-people.tsv /tmp/s4-inset.tsv /tmp/s4-needs.tsv /tmp/s4-scope.tsv /tmp/s4-cctheme.tsv plan/excluded.tsv plan/william-not.tsv plan/theme-owner.tsv plan/person-overrides.tsv plan/TIERS.tsv | sort -t$'\t' -k3,3 -k2,2r -k1,1n > plan/SPLIT-ALL.tsv
echo "all issues by person: $(awk -F'\t' '{c[$3]++} END{for(k in c) printf "%s=%d ",k,c[k]}' plan/SPLIT-ALL.tsv)"
echo "Iteration 4 set by person: $(awk -F'\t' '$2=="Y"{c[$3]++} END{for(k in c) printf "%s=%d ",k,c[k]}' plan/SPLIT-ALL.tsv)"
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/check-workmap.py:53-83

```python
# 1 sets
want = set(keymap) - excluded
split = {int(l.split("\t")[0]): l.split("\t") for l in rd("plan/SPLIT-ALL.tsv").splitlines()}
check("1 story set = key-map minus excluded = split file",
      [f"json-only {sorted(set(by) - want)} want-only {sorted(want - set(by))} split-diff {sorted(set(split) ^ set(by))}"] if (set(by) != want or set(split) != set(by)) else [],
      f"{len(by)} stories, {len(i4)} in Iteration 4")

# 2 live state
# issues carried over from Iteration 3 on 4 Dec keep their release milestone (rel-7.0.0): the owner moved every open Iteration 3 issue into Iteration 4
carried = {int(l.split("\t")[0]) for l in rd("plan/in-set-additions.tsv").splitlines() if "carried over from Iteration 3" in l}
if LIVE:
    state, opened_since = {}, []
    pull = rd("PULL-TIME.txt").strip()
    planned = {(keymap[k][0], keymap[k][1]) for k in by}   # a story opened after the pull (carried over on 4 Dec) is planned (review of 4 Dec, F8)
    for repo in sorted({v[0] for v in keymap.values()}):
        out = gh(["issue", "list", "--repo", repo, "--state", "all", "--limit", "1000", "--json", "number,state,createdAt,milestone"])
        for it in json.loads(out or "[]"):
            state[(repo, it["number"])] = it
            if it["createdAt"] > pull and (repo, it["number"]) not in planned:
                opened_since.append(f"{repo}#{it['number']}")
    bad = []
    for k in by:
        repo, num, _ = keymap[k]
        it = state.get((repo, num))
        if not it:
            bad.append(f"{repo}#{num} not found")
        elif it["state"] != "OPEN":
            bad.append(f"{repo}#{num} is {it['state']}")
        elif it.get("milestone") and k not in carried:
            bad.append(f"{repo}#{num} has milestone {it['milestone']['title']}")
    check("2 every story is open now and not in a milestone", bad, f"{len(opened_since)} issues opened since the pull, not planned: {', '.join(opened_since[:30])}")
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/check-workmap.py:143-154

```python

# 6 a person's name in a text where that person is not the story owner and is made the actor
names = ["Ryan", "Clay", "Leandro", "William"]
verb = r"(?:fixes|builds|writes|decides|posts|does|owns|takes|runs|adds|settles|records|starts|prepares|proposes|keeps|reads|lands)"
bad = []
for s in stories:
    texts = [("recommended", s.get("recommended_answer")), ("question", s.get("open_question")), ("gate", s.get("owner_gate")), ("note", s.get("note"))] + [("connected", c) for c in s.get("connected_decisions", [])]
    for tag, t in texts:
        for m in re.finditer(r"\b(" + "|".join(names) + r")\b(?!'s)\s+" + verb + r"\b", t or ""):
            if m.group(1) != s["_owner"]:
                bad.append(f"#{s['issue']} ({s['_owner']}) {tag}: ...{(t or '')[max(0, m.start()-20):m.end()+30]}")
check("6 no text makes someone other than the owner the actor", bad)
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/check-workmap.py:202-257

```python
# 10 William and Leandro (owner ruling of 4 Dec: Leandro left the project and William takes most of his work, so William is no longer held to
# light work; the rules left are access: William pushes only to IronClaude, IronOrca and IronFlow (keys below 10000, 20000 to 29999, 80000 to 89999;
# read live on 4 Dec: write there, read or none elsewhere), and nothing on the not-for-William list)
wnot = {int(l.split("\t")[0]) for l in rd("plan/william-not.tsv").splitlines() if l.strip()}
bad = [f"#{s['issue']} is still planned for Leandro, who left the project" for s in stories if s["_owner"] == "Leandro"]
for s in stories:
    if s["_owner"] != "William": continue
    k = s["issue"]
    if k in wnot: bad.append(f"#{k} is on the not-for-William list")
    if not (k < 10000 or 20000 <= k < 30000 or 80000 <= k < 90000): bad.append(f"#{k} is in a repository William cannot push to")
check("10 no story is Leandro's; William holds only work in repositories he can push to", bad, f"{sum(1 for s in stories if s['_owner'] == 'William')} William stories")

# 11 GitHub assignees
nm = {"ironbelly": "Ryan", "clayphi": "Clay", "IB-Lea": "Leandro", "swill-ib": "William"}
raw = json.loads(rd("open-issues-raw.json"))
bad, lea = [], []
rawn = {}
for it in raw: rawn[it["number"]] = it
# known, documented differences that the owner's account cannot change (plan/assignee-exceptions.tsv: key, reason)
exc_file = R / "plan/assignee-exceptions.tsv"
exc = {int(l.split("\t")[0]) for l in exc_file.read_text().splitlines() if l.strip()} if exc_file.exists() else set()
for k, s in by.items():
    repo, num, _ = keymap[k]
    # open-issues-raw.json holds every repo: match by url
    for it in raw:
        if it.get("url", "").endswith(f"{repo}/issues/{num}"):
            # Leandro left on 4 Dec: an IB-Lea assignee is listed for the board update, never a failure
            if any(a["login"] == "IB-Lea" for a in it["assignees"]): lea.append(f"#{k}")
            who = [nm[a["login"]] for a in it["assignees"] if a["login"] in nm and a["login"] != "IB-Lea"]
            if who and s["_owner"] not in who and k not in exc: bad.append(f"#{k} is assigned on GitHub to {who} but planned for {s['_owner']}")
            if it["assignees"] and not who and not any(a["login"] == "IB-Lea" for a in it["assignees"]): bad.append(f"#{k} is assigned to someone outside the four: {[a['login'] for a in it['assignees']]}")
check("11 GitHub assignees keep their issues", bad, f"still assigned to IB-Lea on GitHub, to swap at the board update: {' '.join(sorted(set(lea)))}")

# 15 a statement about who owns what ("same owner (Clay)", "both are Clay's", "owners are both Clay's") must be true for the two stories
# (review of 28 Nov, F8: the person changes of that day left such sentences untouched)
bad = []
for s in stories:
    for c in s.get("connected_decisions", []):
        mp = re.match(r"\S+ \((Ryan|Clay|Leandro|William|Other[^,]*),", c)
        for m in re.finditer(r"(?i)(?:owners are both|both are|both belong to|same owner \(?)\s*(Ryan|Clay|Leandro|William)", c):
            if not mp or mp.group(1) != m.group(1) or s["_owner"] != m.group(1):
                bad.append(f"#{s['issue']} ({s['_owner']}) says '{m.group(0)}' about a partner owned by {mp.group(1) if mp else '?'}")
        for m in re.finditer(r"(?i)(?:different owners|owners differ)\s*\((?:#\d+ )?(Ryan|Clay|Leandro|William)(?:,| and)\s*(?:#\d+ )?(Ryan|Clay|Leandro|William)\)", c):
            if not mp or {m.group(1), m.group(2)} != {mp.group(1), s["_owner"]}:
                bad.append(f"#{s['issue']} ({s['_owner']}) says '{m.group(0)}' about a partner owned by {mp.group(1) if mp else '?'}")
    # "The owner (Name)" always means the owner of the story it is written in (review of 28 Nov, B1: #10391 and #20013 after their move to Ryan)
    for tag, t in [("recommended", s.get("recommended_answer")), ("question", s.get("open_question")), ("gate", s.get("owner_gate")), ("note", s.get("note"))] + [("connected", c) for c in s.get("connected_decisions", [])]:
        for m in re.finditer(r"(?i)\b(?:the )?owner \((Ryan|Clay|Leandro|William)\)", t or ""):
            if m.group(1) != s["_owner"]:
                bad.append(f"#{s['issue']} ({s['_owner']}) {tag} says '{m.group(0)}'")
        # "#N (owner Name)", "#N (coordinator skill, owner Name)", "#N is owned by Name", "#N is Name's": the name must be the owner of #N (review of 28 Nov round 3, M1)
        for m in re.finditer(r"#(\d+) \((?:[^()]*?[ ,])?owner (Ryan|Clay|Leandro|William)\)|#(\d+) (?:is owned by|is) (Ryan|Clay|Leandro|William)(?:'s)?\b", t or ""):
            k, nmx = (int(m.group(1)), m.group(2)) if m.group(1) else (int(m.group(3)), m.group(4))
            if k in by and by[k]["_owner"] != nmx:
                bad.append(f"#{s['issue']} ({s['_owner']}) {tag} says '{m.group(0)}' but #{k} is {by[k]['_owner']}'s")
check("15 owner statements in the texts are true", bad)
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/check-handoff-regressions.py:32-50

```python
assert len(records) == len(list((out / "stories").glob("*.md")))
for p in (out / "features").glob("*.md"):
    for target in re.findall(r"\]\(([^)]+)\)", p.read_text()):
        if not target.startswith("https://"):
            assert (p.parent / target).is_file(), (p, target)
epics = list((out / "epics").glob("*.md"))
assert len(epics) == 3, "expected one epic per active owner"
for epic in epics:
    page = epic.read_text()
    for required in (
        "Before creating a worktree or starting a worker",
        "dependencies/blocked_by",
        "do not launch, bypass the claim or automatically remove/change links",
        "An unreadable blocker query is a visible pending preflight",
        "Nobody needs to pull `integration`",
        "after Clay merges the release",
    ):
        assert required in page, (epic, "missing preflight or delivery instruction", required)
print(f"PASS: {len(records)} generated story contracts, partial-scope gates, mandatory route/plan, feature links and three-epic blocker preflight/production delivery")
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/by-owner-table.py:13-50

```python
stories = json.loads((RUN / "plan/work-map/iteration-4/stories.json").read_text())
before = {s["key"]: s["owner"] for s in json.loads((RUN / "snapshots/before-refresh-6dec/iteration-4-files/stories.json").read_text())}
new_cards = set()
for n in range(23, 31):
    f = RUN / f"cards/batch-{n}-cards.md"
    if f.exists():
        new_cards |= {int(m) for m in re.findall(r"^## Issue (\d+):", f.read_text(), re.M)}

epics = {"E1": "Ryan", "E2": "Clay", "E4": "William"}
out = [
    "# Iteration 4 plan by owner (updated 6 Dec 2026)",
    "",
    "Iteration 4 runs 7 to 20 Dec. It includes every issue still open at the end of Iteration 3 and the new issues found on 6 Dec; Leandro's work is reassigned (he left the project) and all reflect work is Clay's. "
    "Each owner has one **epic**: a goal, split into **features** (categories) and **stories** (one issue each).",
    "",
    "Origin: **Iteration 3** = carried over, still open; **new 6 Dec** = an issue first planned on 6 Dec; **moved to X 6 Dec** = moved by the owner on 6 Dec; **planned** = in the earlier Iteration 4 plan.",
    "",
]
for epic, person in epics.items():
    rows = sorted((s for s in stories if s["epic"] == epic), key=lambda s: s["order"])
    out += [f"## {person}: epic {epic} ({len(rows)} stories)", "",
            "| Epic | Feature (category) | Story | Issue | What it is | Size | Origin |", "|---|---|---|---|---|---|---|"]
    for s in rows:
        label = f"#{s['num']}" if s["short"] == "IronClaude" else f"{s['short']}#{s['num'] if s['key'] < 10000 else s['key'] % 10000}"
        if s["short"] != "IronClaude":
            off = {"Coder": 10000, "IronOrca": 20000, "IronOps": 30000, "Ironeye": 40000, "orchestrator-sandbox": 50000, "InfraDocs": 60000,
                   "Ironbrain": 70000, "IronFlow": 80000, "llm-workflows": 90000, "GFxAI": 95000}[s["short"]]
            label = f"{s['short']}#{s['key'] - off}"
        origin = "planned"
        if "carried over from Iteration 3" in s["note"]:
            origin = "Iteration 3"
        elif s["key"] in new_cards:
            origin = "new 6 Dec"
        if s["key"] in before and before[s["key"]] != s["owner"]:
            origin = f"moved to {s['owner']} 6 Dec"
        what = (s.get("short_title") or s["title"]).replace("|", "/").strip()
        out.append(f"| {epic} {person} | {s['feature_id'].split('-')[1]} {s['feature']} | {s['story_id']} | [{label}]({s['url']}) | {what} | {s['size']} | {origin} |")
    out.append("")
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/mapinputs.sh:13-28

```bash
# fit and fit reason per issue from the cards
awk '/^## Issue [0-9]+:/{cur=$3; sub(/:$/,"",cur)} /^- \*\*Iteration fit:\*\*/{f=$0; sub(/^- \*\*Iteration fit:\*\* */,"",f); sub(/[ ,.:;].*$/,"",f); fit[cur]=f} /^- \*\*Fit reason:\*\*/{r=$0; sub(/^- \*\*Fit reason:\*\* */,"",r); rs[cur]=r} END{for (k in fit) print k "\t" fit[k] "\t" rs[k]}' cards/batch-*-cards.md > /tmp/mi-fit.tsv
awk -F'\t' 'FILENAME=="plan/SPLIT-ALL.tsv"{inn[$1]=$2; next} FILENAME=="plan/min50/EXPANDED-S.tsv"{why[$1]=$8; wave[$1]=$2; next}
  { k=$1; if (inn[k]=="Y") { note="In Iteration 4"; if (wave[k]=="Q") note=note " (an open question is answered inside the work)"; else if (wave[k]=="F") note=note " (after the issue it needs)" }
    else { r=$3; if (length(r)>170) r=substr(r,1,170) "..."; note="Later, not in Iteration 4 (" $2 "): " ((k in why && why[k]!="")?why[k] ". ":"") r }
    gsub(/\t/," ",note); print k "\t-\t-\t" note }' plan/SPLIT-ALL.tsv plan/min50/EXPANDED-S.tsv /tmp/mi-fit.tsv > /tmp/mi-over.tsv
# plan/work-map/start-waits.tsv (issue<TAB>text, written by hand): a start condition that is a state of the world, not an issue (for example "the watcher has run live for seven days"); the text replaces "start now" in the story's Starts line
[ -f $W/start-waits.tsv ] || : > $W/start-waits.tsv
# the awk above reads fit rows as the third file, so notes need a join: build them explicitly
awk -F'\t' 'function cut(r,  p) { if (length(r)<=170) return r; p=index(substr(r,120), ". "); if (p>0 && p<=480) return substr(r,1,119+p); return (length(r)<=600) ? r : substr(r,1,600) "..." }   # end at a sentence, so a limit in the card is not cut off (review of 28 Nov, M5)
  FILENAME==ARGV[1]{inn[$1]=$2; next} FILENAME==ARGV[2]{why[$1]=$8; wave[$1]=$2; next} FILENAME==ARGV[3]{fit[$1]=$2; fr[$1]=$3; next} FILENAME==ARGV[4]{wt[$1]=$2; next}
  END { for (k in inn) { if (inn[k]=="Y") { note="In Iteration 4"; if (wave[k]=="Q") note=note " (an open question is answered inside the work)"; else if (wave[k]=="F") note=note " (after the issue it needs)" }
          else { r=cut(fr[k]); w=(k in why && why[k]!="")?why[k] ". ":""; note="Later, not in Iteration 4 (fit " fit[k] "): " w r }
          gsub(/\t/," ",note); print k "\t" ((k in wt && inn[k]=="Y") ? wt[k] : "-") "\t-\t" note } }' plan/SPLIT-ALL.tsv plan/min50/EXPANDED-S.tsv /tmp/mi-fit.tsv plan/work-map/start-waits.tsv | sort -n > $W/story-overrides.tsv
# no time or capacity estimate anywhere (rule 12): cut the history clauses that name a duration
sed -i -E 's/ \(a multi-week port \(the previous catch-up, Coder issue 356, took about nine days\)/ (a long port/; s/, about nine days last time//; s/ about nine days//g' $W/story-overrides.tsv
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/mapinputs.sh:73-79

```bash
# issues the owner added to the Iteration 4 set by hand (plan/in-set-additions.tsv: issue, reason): the story note says so and why
# each reason starts with its own date ("on 30 Nov 2026, ...", "on 4 Dec 2026, ...")
[ -s plan/in-set-additions.tsv ] && awk -F'\t' 'BEGIN{OFS="\t"} FILENAME=="plan/in-set-additions.tsv"{r[$1]=$2; next} ($1 in r) && $4 ~ /^In Iteration 4/ {$4=$4 " Moved into Iteration 4 at the request of Clay " r[$1] "."} {print}' plan/in-set-additions.tsv $W/story-overrides.tsv > /tmp/mi-over2.tsv && mv /tmp/mi-over2.tsv $W/story-overrides.tsv || true
# work already under way on a story (plan/work-map/progress-notes.tsv: issue, note, written by hand from the ongoing-work check): appended to its note
[ -s $W/progress-notes.tsv ] && awk -F'\t' 'BEGIN{OFS="\t"} FILENAME==ARGV[1]{r[$1]=$2; next} ($1 in r) {$4=$4 " " r[$1]} {print}' $W/progress-notes.tsv $W/story-overrides.tsv > /tmp/mi-over3.tsv && mv /tmp/mi-over3.tsv $W/story-overrides.tsv || true
echo "story-overrides: $(wc -l < $W/story-overrides.tsv) rows; in Iteration 4: $(grep -c 'In Iteration 4' $W/story-overrides.tsv)"
[ -s $W/epics.tsv ] || echo "epics.tsv is missing: write person, epic id, goal (tab separated) for each person, in the order the work map should list them"
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/work-map.sh:56-105

```bash
# order: story key, then features by best story key, then a same-feature prerequisite first
awk -F'\t' '
  # owner rule (25 Nov): order only by priority, dependencies, conflicts and complexity; an open question never moves a story
  BEGIN { P["Urgent"]=0; P["High"]=1; P["Medium"]=2; P["Low"]=3; C["Simple"]=1; C["Medium"]=2; C["Complex"]=3; S["XS"]=1; S["S"]=2; S["M"]=3; S["L"]=4; S["XL"]=5 }
  { p=($6 in P)?P[$6]:2; cx=($8 in C)?C[$8]:2; ii=($20 ~ /^In Iteration 4/)?0:1; k=sprintf("%d%d%03d%d%d%05d", ii, p, 999-$16, cx, S[$9]+0, $1); print $2 "\t" $3 "\t" k "\t" $0 }   # Iteration 4 stories first in a feature
' $T/stories.tsv | sort -t$'\t' -k1,1 -k3,3 > $T/keyed.tsv
# feature order: plan/work-map/feature-order.tsv (person, subject, why) when it lists the feature (features that serve the
# epic goal first; a judgment, written down with its reason); any feature it does not list follows, by its best story key
awk -F'\t' '{ if (!(($1 SUBSEP $2) in best)) best[$1 SUBSEP $2]=$3 } END { for (x in best) { split(x, y, SUBSEP); print y[1] "\t" y[2] "\t" best[x] } }' $T/keyed.tsv | sort -t$'\t' -k1,1 -k3,3 > $T/featbest.tsv
awk -F'\t' 'FILENAME==ARGV[1] { if (!(($1 SUBSEP $2) in rk)) rk[$1 SUBSEP $2]=++c[$1]; next }
  { r=(($1 SUBSEP $2) in rk) ? sprintf("%03d", rk[$1 SUBSEP $2]) : "999" ; print $1 "\t" $2 "\t" r $3 }' $W/feature-order.tsv $T/featbest.tsv | sort -t$'\t' -k1,1 -k3,3 > $T/featorder.tsv
# emit in order with prerequisites (same person and feature) first; assign ids E?-F?-S?
awk -F'\t' '
  FILENAME==ARGV[1] { epic[$1]=$2; goal[$1]=$3; plist[++npl]=$1; next }
  FILENAME==ARGV[2] { fo[$1, ++nf[$1]]=$2; next }
  FILENAME==ARGV[3] { key[$4]=$3; row[$4]=$0; per[$4]=$1; buc[$4]=$2; mem[$1, $2, ++nm[$1, $2]]=$4; next }
  FILENAME==ARGV[4] { if ($3!="conditional") pre[$1]=pre[$1] " " $2; next }
  function emit(n, p, b,    m, i, d) { if (done[n]) return; done[n]=1; m=split(pre[n], d, " "); for (i=1;i<=m;i++) if (d[i]!="" && per[d[i]]==p && buc[d[i]]==b) emit(d[i], p, b); out[p, b, ++no[p, b]]=n }
  END {
    np=npl; for (q=1;q<=npl;q++) people[q]=plist[q]   # the people in the order of epics.tsv
    for (pi=1; pi<=np; pi++) { p=people[pi]
      for (f=1; f<=nf[p]; f++) { b=fo[p, f]
        # sort this feature members by key (insertion sort), then emit with prerequisites
        cnt=nm[p, b]; for (i=1;i<=cnt;i++) arr[i]=mem[p, b, i]
        for (i=2;i<=cnt;i++) { v=arr[i]; j=i-1; while (j>=1 && key[arr[j]]>key[v]) { arr[j+1]=arr[j]; j-- } arr[j+1]=v }
        for (i=1;i<=cnt;i++) emit(arr[i], p, b)
        for (i=1;i<=no[p, b];i++) { n=out[p, b, i]; r=row[n]; sub(/^[^\t]*\t[^\t]*\t[^\t]*\t/, "", r)
          printf "%s\t%s-F%d-S%d\t%s\t%s\t%s\n", epic[p], epic[p], f, i, goal[p], f, r } } } }
' $W/epics.tsv $T/featorder.tsv $T/keyed.tsv $T/deps.tsv > $W/stories-ordered.tsv
# columns: 1 epic 2 story id 3 goal 4 feature number 5.. the 20 story columns
[ "$(wc -l < $W/stories-ordered.tsv)" = "$(wc -l < $T/set.tsv)" ] || { echo "work-map: story count mismatch" >&2; exit 1; }

# lanes (what runs in sequence and what runs in parallel): two stories share a lane when one needs the other (hard or partial
# dependency, or a planned order) or when they must settle one scope (merge-scope pair inside the iteration). A lane runs in
# sequence in work order; different lanes can run at the same time. Lane ids per epic, in order of first appearance.
awk -F'\t' '
  function find(x) { while (par[x]!=x) { par[x]=par[par[x]]; x=par[x] } return x }
  function join(a, b) { a=find(a); b=find(b); if (a!=b) par[b]=a }
  # only Iteration 4 stories are in lanes (review finding of 27 Nov: a story must never wait behind a Later story); a Later story gets lane "Later"
  FILENAME==ARGV[1] { n=$5; if ($24 !~ /^In Iteration 4/) { lat[++nlat]=n; next } par[n]=n; ord[++k]=n; ep[n]=$1; if ($22!="-") { m=split($22, c, " "); for (i=1;i<=m;i++) { x=c[i]; sub(/#/,"",x); pair[n]=pair[n] " " x } } next }
  FILENAME==ARGV[2] { if (($1 in par) && ($2 in par) && $3!="conditional") { join($1, $2); pre[$1]=pre[$1] " " $2 } next }
  # a prerequisite always runs before the story that needs it, even when it sits in a later epic or feature (review of 27 Nov, B2 and B3)
  function emit(n, r,    m, d, i) { if (done[n]) return; done[n]=1; m=split(pre[n], d, " "); for (i=1;i<=m;i++) if (d[i]!="" && find(d[i])==r) emit(d[i], r); seq[r]=seq[r] (seq[r]==""?"":" then ") "#" n }
  END {
    for (n in pair) { m=split(pair[n], c, " "); for (i=1;i<=m;i++) if (c[i] in par) join(n, c[i]) }
    for (i=1;i<=k;i++) { n=ord[i]; r=find(n); if (!(r in lid)) lid[r]=ep[n] "-L" (++nl[ep[n]]); cnt[r]++ }
    for (i=1;i<=k;i++) { n=ord[i]; emit(n, find(n)) }
    for (i=1;i<=k;i++) { n=ord[i]; r=find(n); print n "\t" lid[r] "\t" cnt[r] "\t" seq[r] }
    for (i=1;i<=nlat;i++) print lat[i] "\tLater\t0\t-"
  }' $W/stories-ordered.tsv $T/deps.tsv > $W/lanes.tsv
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/epic-files4.py:200-268

```python
ET = (T / "EPIC-FILE-TEMPLATE-4.md").read_text()
ST = (T / "STORY-FILE-TEMPLATE-4.md").read_text()
RT = (T / "ITERATION-README-TEMPLATE-4.md").read_text()
# the agent's steps: steps 3 to 10 of the story workflow in the epic template (one source for both files)
steps = re.search(r"^3\. \*\*Claim.*?^10\. \*\*Pull request.*?$", ET, re.S | re.M).group(0)
assert len(re.findall(r"^\d+\. \*\*", steps, re.M)) == 8, "story steps not found in the epic template"

shutil.rmtree(OUT, ignore_errors=True); (OUT / "epics").mkdir(parents=True); (OUT / "stories").mkdir(); (OUT / "features").mkdir()
(OUT / "stories.json").write_text(json.dumps(stories, indent=1))

for s in stories:
    st = steps.replace("<issue>", str(s["num"])).replace("<repo>", s["short"]).replace("<base>", s["base"]).replace("<file>", s["file"][:-3])
    (OUT / "stories" / s["file"]).write_text(fill(ST, dict(ISSUE=str(s["num"]), ISSUE_LABEL=(f"#{s['num']}" if s["short"] == "IronClaude" else label(s["key"])), TITLE=s["title"], URL=s["url"],
        REPO=s["short"], BASE=s["base"], EPIC_ID=s["epic"], OWNER_HUMAN=s["owner"], GOAL=s["goal"], FEATURE=f"{s['feature_id']} {s['feature']}",
        STORY_ID=s["story_id"], ORDER=str(s["order"])), dict(FACTS=facts(s), DECIDED=decided(s), ROUTE=route(s), STEPS=st)))

owners = []
for e in wm["epics"]:
    mine = [s for s in stories if s["epic"] == e["id"]]
    login = LOGIN.get(e["owner"], e["owner"])
    fname = f"{e['id']}-{login}.md"
    owners.append((e, mine, fname))
    lanes = sorted({s["lane"] for s in mine}, key=lambda l: int(re.search(r"L(\d+)$", l).group(1)) if re.search(r"L(\d+)$", l) else 0)
    LT = ["| Lane | Stories, in order (owner) | First story starts | Runs with |", "|---|---|---|---|"]
    for ln in lanes:
        seq = next(s["lane_seq"] for s in mine if s["lane"] == ln)
        first = by.get(seq[0])
        ow = {by[k]["owner"] for k in seq if k in by}
        LT.append(f"| {ln} | " + " then ".join(f"{label(k)} ({by[k]['owner'] if k in by else '?'})" for k in seq) + " | "
                  + ("now" if first and first["starts"].startswith("start now") else relabel(first["starts"] if first else "?")[:160]) + " | "
                  + ("crosses owners: the second owner starts when the first story is closed" if len(ow) > 1 else "every other lane at the same time")
                  + ("; shared-file stories: " + ", ".join(label(k) for k in seq if k in shared) + " (one at a time)" if any(k in shared for k in seq) else "") + " |")
    mykeys = {s["key"] for s in mine}
    cr = [f"- {relabel(c)}." for c in cross if any(k in mykeys for k in (int(x) for x in re.findall(r"#(\d+)", c)))]
    SB = []
    for s in mine:
        SB += [f"### {s['order']}. {s['story_id']} {link(s['key'])}: {s['title']}\n", facts(s),
               "- **Decided for this work:**\n" + "\n".join("  " + l for l in decided(s).split("\n")),
               "- **Expected route:** " + route(s), f"- **Story file:** `.dev/iterations/iteration-4/stories/{s['file']}`\n"]
    repos = ", ".join(sorted({f"{s['short']} `{s['base']}`" for s in mine})) or "none"
    (OUT / "epics" / fname).write_text(fill(ET, dict(OWNER=login, OWNER_HUMAN=e["owner"], EPIC_ID=e["id"], FILE=fname, BUILT=BUILT, GOAL=e["goal"], REPOS=repos),
        dict(LANES="\n".join(LT) if mine else "No story in Iteration 4.", CROSS="\n".join(cr) or "- Nothing: no story of this epic shares a file or a scope with another person's story.",
             STORIES="\n".join(SB) or "No story in Iteration 4.")))

FT = (T / "FEATURE-INDEX-TEMPLATE-4.md").read_text()
for e, mine, fname in owners:
    groups = {}
    for s in mine:
        groups.setdefault(s["feature_id"], []).append(s)
    ft = ["| Feature (category) | Stories |", "|---|---|"]
    for fid, rows in groups.items():
        name = rows[0]["feature"]
        ft.append(f"| [{fid}: {name}]({fid}.md) | {len(rows)} |")
        block = [f"## {fid}: {name}", "", "| Story | Issue | Size | Starts |", "|---|---|---|---|"]
        for s in rows:
            title = s["title"].replace("|", "/")
            starts = relabel(s["starts"]).replace("|", "/")
            block.append(f"| [{s['story_id']}: {title}](../stories/{s['file']}) | {link(s['key'])} | {s['size']} | {starts} |")
        (OUT / "features" / f"{fid}.md").write_text(fill(FT, dict(TITLE=f"Feature {fid}: {name}", BUILT=BUILT, EPIC_FILE=fname),
            dict(FEATURES_TABLE="", FEATURE_BLOCKS="\n".join(block))))
    (OUT / "features" / f"{e['id']}.md").write_text(fill(FT, dict(TITLE=f"Iteration 4 features: {e['owner']}", BUILT=BUILT, EPIC_FILE=fname),
        dict(FEATURES_TABLE="\n".join(ft), FEATURE_BLOCKS="")))

ot = ["| Owner | Epic | File | Stories | Lanes that start now |", "|---|---|---|---|---|"]
for e, mine, fname in owners:
    ot.append(f"| {e['owner']} | {e['id']} | `epics/{fname}` | {len(mine)} | {len({s['lane'] for s in mine if s['lane_pos'] == 1 and s['starts'].startswith('start now')})} |")
(OUT / "README.md").write_text(fill(RT, dict(BUILT=BUILT), dict(OWNERS_TABLE="\n".join(ot))))
(OUT / "WORK-MAP.md").write_text((W / "WORK-MAP.md").read_text().rstrip() + "\n")
shutil.copy(W / "work-map.json", OUT)
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/apply-xlink.sh:72-97

```bash
# 2. decision context
: > /tmp/ax-q.tsv; : > /tmp/ax-conn.tsv
for f in xlink/XLINK-[0-9]*.md; do
  awk '/^### Issue [0-9]+:/{k=$3; sub(/:$/,"",k); inI=1; next} /^### Pair/{inI=0}
       inI && /^- \*\*Decisions and open questions in this issue:\*\*/{d=$0; sub(/^- \*\*[^:]*:\*\* */,"",d); dec[k]=d}
       inI && /^- \*\*Must take into account \(other issues\):\*\*/{t=$0; sub(/^- \*\*[^:]*:\*\* */,"",t); tak[k]=t}
       inI && /^- \*\*Recommended handling:\*\*/{h=$0; sub(/^- \*\*[^:]*:\*\* */,"",h); hand[k]=h}
       END{for (k in dec) print k "\t" dec[k] "\t" tak[k] "\t" hand[k]}' "$f"
done > /tmp/ax-issue.tsv
awk -F'\t' 'FNR==NR { keys[$1]=1; next } ($1 in keys) && $2 !~ /^none/ { print $1 "\t" $2 "\t" $4 }' plan/SPLIT-ALL.tsv /tmp/ax-issue.tsv | sort -n > $W/questions.tsv.new
# connected decisions: entries "#KEY: text" separated by ";" in "must take into account", and the pair blocks' decision context
# one row per entry that starts with "#KEY" or "Iteration 3 #KEY"; a piece that does not start a new entry continues the entry before it
awk -f scripts/connected-rows.awk /tmp/ax-issue.tsv > /tmp/ax-conn.tsv
for f in xlink/XLINK-[0-9]*.md; do
  awk '/^### Pair #/{a=$3; b=$5; gsub(/#/,"",a); gsub(/#/,"",b); inP=1; next} /^### Issue/{inP=0}
       inP && /^- \*\*Decision context to carry:\*\*/{c=$0; sub(/^- \*\*[^:]*:\*\* */,"",c); if (c !~ /^none/) { print a "\t" b "\t" c; print b "\t" a "\t" c }}' "$f"
done >> /tmp/ax-conn.tsv
# compose the text with the partner's label, owner and Iteration 4 or Later (a number below 10000 is an IronClaude issue, also one opened after the pull such as #1138)
awk -F'\t' 'BEGIN{repo[10000]="Coder"; repo[20000]="IronOrca"; repo[30000]="IronOps"; repo[40000]="Ironeye"; repo[50000]="orchestrator-sandbox"; repo[60000]="InfraDocs"; repo[70000]="Ironbrain"; repo[80000]="IronFlow"; repo[90000]="llm-workflows"; repo[95000]="GFxAI"}
  FILENAME=="key-map.tsv"{r=$2; sub(/.*\//,"",r); lab[$1]=(r=="IronClaude"?"IronClaude#":r "#") $3; next}
  FILENAME=="plan/SPLIT-ALL.tsv"{own[$1]=$3; inn[$1]=($2=="Y")?"Iteration 4":"Later"; next}
  { if (($1 in lab) && ($1 in own)) { partner=lab[$2]; if ($2 in own) status=own[$2] ", " inn[$2]; else status="not a story of this plan (closed, held back or already in Iteration 3); read its current status"; if (partner=="" && $2 ~ /^[0-9]+$/ && $2<10000) { partner="IronClaude#" $2; status="outside this planning set; read its current status" } if (partner=="" && $2 ~ /^[0-9]+$/ && $2>=10000) { o=int($2/10000)*10000; if (o in repo) { partner=repo[o] "#" ($2-o); status="closed or outside this plan; read its current status" } } if (partner!="") { k=$1 SUBSEP $2; if (!(k in seen)) { seen[k]=++ns; head[k]=$1 "\t" partner " (" status "): "; body[k]=$3 } else if (index(body[k], $3)==0) body[k]=body[k] " | " $3 } } }
  END { for (k in seen) print seen[k] "\t" head[k] body[k] }' key-map.tsv plan/SPLIT-ALL.tsv /tmp/ax-conn.tsv | sort -n -k1,1 | cut -f2- | sort -s -n -k1,1 > $W/connected.tsv.new
nq=$(wc -l < "$W/questions.tsv.new"); nc=$(wc -l < "$W/connected.tsv.new")
if [ $DRY = 0 ]; then
  mv $W/questions.tsv.new $W/questions.tsv; mv $W/connected.tsv.new $W/connected.tsv; mv plan/xlink-same-owner.tsv.new plan/xlink-same-owner.tsv; mv "$LOG.new" "$LOG"
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/william-removal/PLAN.md:94-107

```markdown
### 2.2 The three William stories that are not among the 23

| Issue | Story | State | What to do | Why |
|---|---|---|---|---|
| IronClaude #313: tests must not read old logs under `.dev/` | E4-F2-S2, M | open, assigned to `clayphi` since Fri 11 Dec 11:18 AM Central, Status "In progress" | **Nothing on GitHub.** Plan files and ClickUp only. | Already moved by Ryan's account. Its follow-up IronClaude #1362 (open, unassigned) goes with it. |
| IronClaude #825: launch guard must protect `integration` | E4-F1-S4, XS | closed 9 Dec | **Nothing.** Leave William as the closing assignee. | Done work keeps its credit. |
| IronClaude #1163: fix the checksum documentation | E4-F4-S4, XS | closed 8 Dec by his pull request 1251 | **Nothing.** | Same. |

### 2.3 Plan-only owners: 14 issues the plan names as William's, none assigned to anyone on GitHub

The Iteration 4 plan gives William a "Later" owner for 14 issues outside Iteration 4, because he owned themes 6 and 9. They appear as "(William, Later)" in the handoff notes. No GitHub write is needed (all 13 open ones have no assignee; one is closed), but the plan's owner changes when themes 6 and 9 move.

- **Theme 6, worker safety (to Clay, with its other stories):** IronClaude #322 (fixed worktree write boundary design review), #672 (closed: unexplained report-writing ban), #678 (launch guard: bare `claude <prompt>` runs a turn outside the guard), #1169 (launch guard: check committed paths for ignored files).
- **Theme 9, eval framework and skill pipeline (to Clay):** IronClaude #487 (reusable spec-task eval framework), #489 (eval panel tiers and live aliases), #531 (shadow run module), #560, #561 and #562 (three eval-run bugs and a question), #924 (automatic eval when new models drop), #1152 (skill pipeline umbrella), #1158 (Phase 2), #1159 (Phase 3).
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/william-removal/PLAN.md:133-153

```markdown
## 4. Every other place that names William

### 4.1 The Iteration 4 handoff files (IronClaude, `.dev/iterations/iteration-4/`)

- **What names him:** his epic file (`epics/E4-swill-ib.md`, 24 stories), the 10 feature files `features/E4*.md`, the `README.md` table row, `WORK-MAP.md`, `work-map.json`, `stories.json`; 95 of the 129 story files (his own 24 plus 71 that name him in "take into account" notes); Ryan's epic file (21 lines, for example "#939 (William)"); and Clay's epic file (54 lines, including the lane row E2-L13: "#991 (Clay) then #993 (William) then #994 (William) then #995 (William)").
- **Why it must change:** Clay's lead session reads only Clay's epic file, so it will not see these 18 stories at all, and the lane row would tell it to wait for a person who has left. The files say "Do not edit by hand: change the map's inputs and rebuild", so a hand edit is not the supported route.
- **What changes (recommended):** rebuild the handoff from its inputs and publish it by pull request, as on 6 and 7 Dec.
  1. Add the story rows to `plan/person-overrides.tsv` as "owner ruling 15 Dec 2026" (one row per story, 24 rows: 18 to Clay, 6 to Ryan, with the closed ones included so counts stay whole).
  2. Change `plan/theme-owner.tsv` rows 6 and 9 from William to Clay.
  3. Make `scripts/split4.sh` stop giving William a share (its `WILLIAM_SHARE` light-work rule and the William name table), and update the William checks in `scripts/check-workmap.py` (15 mentions; for example the check that every William story starts now), plus the single William mentions in `scripts/epic-files4.py`, `scripts/by-owner-table.py` and `scripts/work-map.sh`.
  4. Re-run, in the order used on 6 Dec: `split4.sh`, `mapinputs.sh`, `apply-xlink.sh`, `work-map.sh`, `overview.sh`, `epic-files4.py`, `by-owner-table.py`, then `check-workmap.py` until it prints ALL PASS, then an independent review (two rounds were needed for Leandro).
  5. Expected result: no epic E4 and no `E4*` feature files; Clay 78 stories, Ryan 51, William 0 (129 in all); the README table loses the William row; Clay's epic gains the stories (and probably an eval-framework feature, which he lacks today). What the rebuild does with closed stories is whatever it did on 6 Dec; check the counts after it runs.
  6. Publish through `/sc:pr-submit --monitor 3` (IronClaude topic branch from `integration`, `--repo IronbellyOrg/IronClaude`); a person merges; Clay's release promotion carries it to `master`, which is where the handoff tells owners to read from.
- **Cheaper stop-gap, not recommended:** one short note in each of Clay's and Ryan's lead sessions saying "the E4 stories are now yours, read `epics/E4-swill-ib.md` and ignore the owner names". It leaves wrong names in 95 story files and the stale lane row. Question 2 in section 7.

### 4.2 The planning folder (IronFlow, `.dev/research/release-planning-20261127/`)

- Rebuilt by the scripts above: `ITERATION-4-BY-OWNER.md`, `OVERVIEW-BY-PERSON.md`, `plan/work-map/` (including the `iteration-4/` copy of the handoff).
- `plan/assignee-exceptions.tsv`: its six rows about William (IronClaude #927 reflect default model, #939 sweep output, #971 issue template, #993, #994 and #995 the evaluator arms) describe GitHub and plan disagreeing. After the swap and rebuild they agree, so each row is deleted (the file's own note says "delete this row once GitHub shows the planned owner"). #927 already agrees today.
- Kept as history, not edited: `plan/william-not.tsv` (the rule file stops being read once `split4.sh` drops William), `apply-log.md` and `PROCESS.md` (append a dated entry; never rewrite), `snapshots/`, the Iteration 3 handoff files (`.dev/iterations/iteration-3/epics/E4-swill-ib.md` and `E4B-swill-ib.md` in IronClaude), `.dev/coordinator/live/tracker.md`.
- A new snapshot `snapshots/before-william-removal-15dec/` of the plan folder and the live before-state is taken first (the Leandro precedent).
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/templates/EPIC-FILE-TEMPLATE-4.md:10-10

```markdown
You lead epic {{EPIC_ID}} for {{OWNER_HUMAN}} in IronbellyOrg/IronClaude, iteration 4. Read .dev/iterations/iteration-4/epics/{{FILE}} from top to bottom, then run it exactly as its section 4 says. Keep your progress in .dev/iterations/iteration-4/progress/{{EPIC_ID}}.md, one line per story. Never merge a pull request. Ask {{OWNER_HUMAN}} only where this file says the owner decides.
```

## Coverage slice

Rows INF-068 to INF-119 (the Revision 1 repair requirements) are yours:

| Requirement | Citation | Summary | Matched task | Method | Best ratio |
|---|---|---|---|---|---|
| INF-068 | source.md:29 | The new plan must fix the findings of the first plan review. | Task 13 | containment | 0.75 |
| INF-069 | source.md:31 | Repair every blocking finding in the plan's tasks and acceptance checks. | Task 13 | containment | 0.875 |
| INF-070 | source.md:31 | Do not repeat the wrong statements quoted in Revision 1. | none (best: Task 12) | none | 0.5 |
| INF-071 | source.md:31 | Read unprefixed file paths as relative to the IronFlow planning folder. | Task 15 | containment | 0.7143 |
| INF-072 | source.md:33 | Keep closed stories in the plan. | Task 7 | containment | 1.0 |
| INF-073 | source.md:33 | A closed story keeps the assignee it had when it closed. | Task 7 | containment | 1.0 |
| INF-074 | source.md:33 | Make check 2 of check-workmap.py accept closed stories. | Task 1 | containment | 0.875 |
| INF-075 | source.md:33 | Make check 11 accept swill-ib as the closing assignee of a closed issue. | Task 7 | containment | 0.7778 |
| INF-076 | source.md:33 | Report stories the login cannot read, such as GFxAI 95079 and 95080, as not verifiable with a naming note, without failing the check. | Task 7 | containment | 0.7647 |
| INF-077 | source.md:35 | Fix each listed blocking finding. | Task 13 | containment | 1.0 |
| INF-078 | source.md:37 | F1: check 2 currently fails every story that is not OPEN on GitHub (34 of 208), which the plan must address. | Task 7 | containment | 0.8125 |
| INF-079 | source.md:37 | A plan task must change check 2 to follow the owner decision on closed and unreadable stories. | Task 2 | containment | 0.6667 |
| INF-080 | source.md:37 | Expect the pass message ALL CHECKS PASS, not ALL PASS. | Task 7 | containment | 0.75 |
| INF-081 | source.md:37 | Handle checks 5, 11 and 12 with care, including check 12 failing once before passing. | none (best: Task 12) | none | 0.5294 |
| INF-082 | source.md:38 | F2: change the three-epic assertion in check-handoff-regressions.py to the number of distinct owners in stories.json, with a matching message. | Task 8 | containment | 0.8 |
| INF-083 | source.md:38 | Keep every other required-phrase check in check-handoff-regressions.py. | Task 8 | containment | 0.8 |
| INF-084 | source.md:39 | Leave the two swill-ib author fields in open-issues-raw.json unchanged. | Task 3 | containment | 0.9333 |
| INF-085 | source.md:39 | Do not use a whole-file swill-ib grep count of zero as an acceptance check. | Task 7 | containment | 0.6667 |
| INF-086 | source.md:39 | Leave closed issues 672, 825 and 1163 assigned to swill-ib. | Task 3 | containment | 0.8889 |
| INF-087 | source.md:39 | Refresh assignees only for issues that are open on GitHub today. | Task 3 | containment | 0.7143 |
| INF-088 | source.md:39 | Check for zero swill-ib assignees with a jq test over assignee logins of open entries only. | Task 3 | containment | 0.8 |
| INF-089 | source.md:39 | Leave closed-issue entries untouched and list them in the result file. | Task 3 | containment | 0.875 |
| INF-090 | source.md:40 | F6: treat reassign-rows.tsv as having 23 rows (18 Clay, 5 Ryan), not 22. | Task 2 | containment | 0.9091 |
| INF-091 | source.md:40 | Recognise that rows 376 and 1261 are not among the 24 William plan stories. | Task 2 | containment | 1.0 |
| INF-092 | source.md:40 | Recognise that stories 313, 825 and 1163 are among the 24 but missing from reassign-rows.tsv. | Task 2 | containment | 1.0 |
| INF-093 | source.md:40 | The agreement check between reassign-rows.tsv and the 24 stories must state exactly these differences. | Task 7 | containment | 0.75 |
| INF-094 | source.md:41 | F7: use the 18 listed Clay keys of the 24 William stories. | Task 2 | containment | 1.0 |
| INF-095 | source.md:41 | After the five Iteration 5 moves, 13 Clay keys stay in Iteration 4, including closed 825. | Task 2 | containment | 0.7059 |
| INF-096 | source.md:41 | Any loop over the Clay keys uses 18 and 13, never 17. | none (best: Task 11) | none | 0.5714 |
| INF-097 | source.md:42 | F8: expect split4.sh to still name swill-ib in its ignored-assignee filter and William in two comments after the edit. | Task 5 | containment | 0.7 |
| INF-098 | source.md:42 | The split4.sh acceptance check must list the exact allowed William and swill-ib hits. | Task 7 | containment | 0.6667 |
| INF-099 | source.md:43 | F9: keep check 10 of check-workmap.py rejecting William by name. | Task 7 | containment | 0.8889 |
| INF-100 | source.md:43 | The check-workmap.py acceptance check must list its allowed William hits: check 10's line, the new handoff-text check and its message, and one comment. | Task 7 | containment | 0.7143 |
| INF-101 | source.md:44 | F10: the before snapshot must hold every file later steps read or rewrite, including the listed ones. | Task 1 | containment | 0.7667 |
| INF-102 | source.md:44 | Take the snapshot as one copy of the plan, xlink, overlap, scripts and templates folders plus root md, tsv, json files and ITERATION-4.html. | Task 1 | containment | 0.8 |
| INF-103 | source.md:44 | Do not rely on the existing 15 Dec snapshot, which lacks the plan folder, open-issues-raw.json and the handoff folder. | Task 1 | containment | 0.9333 |
| INF-104 | source.md:46 | The new plan must not repeat any of the Medium findings. | none (best: Task 2) | none | 0.5 |
| INF-105 | source.md:46 | F11: read the owner table from one named path, the stories.json copy inside the new snapshot, not a nonexistent 15 Dec path. | Task 1 | containment | 0.7727 |
| INF-106 | source.md:46 | F12: order the xlink rewrite task after the split task. | Task 10 | containment | 0.7143 |
| INF-107 | source.md:46 | F13: find the lane by the lane holding story 991, since E2-L13 can renumber, and record its old and new row. | Task 12 | containment | 0.7059 |
| INF-108 | source.md:46 | F14: give the independent reviewer the new snapshot, not the 15 Dec one. | Task 7 | containment | 0.625 |
| INF-109 | source.md:46 | F16: cover keeping published repairs, removing E4 files, copying and running repo checks, never merging, the writing rules and the result-file contents. | none (best: Task 12) | none | 0.4194 |
| INF-110 | source.md:48 | Handle each invariant-probe finding inside the task it belongs to. | none (best: Task 2) | none | 0.125 |
| INF-111 | source.md:48 | INV-005: delete the 869 row of plan/work-map/start-waits.tsv in the Iteration 5 task so check 5 passes. | Task 4 | containment | 0.85 |
| INF-112 | source.md:48 | INV-007: the Constraints and last task's acceptance must name the monitor's replies, resolutions and fix pushes as the only writes besides the branch push and pull request creation. | Task 15 | containment | 0.6071 |
| INF-113 | source.md:48 | INV-007: state that nothing is written to any issue, board field or ClickUp. | Task 15 | containment | 1.0 |
| INF-114 | source.md:48 | INV-012: add a sixth comparison class, build stamp only, when comparing rebuilt pages with the published copy. | none (best: Task 12) | none | 0.48 |
| INF-115 | source.md:48 | INV-002: state once in the Constraints that ./artifacts/ always means this package's artifacts folder in the IronClaude worktree. | none (best: Task 15) | none | 0.5294 |
| INF-116 | source.md:50 | Do not repair the noted items, but do not repeat their wrong statements. | none (best: Task 13) | none | 0.5 |
| INF-117 | source.md:50 | F5: state the raw-file count of issues with a swill-ib assignee as five. | Task 3 | containment | 0.9286 |
| INF-118 | source.md:50 | F15: pass the pull request body with --body, since /sc:pr-submit has no --body-file. | Task 15 | containment | 0.8571 |
| INF-119 | source.md:50 | F15: state that check-workmap.py has 16 lines matching william. | Task 10 | containment | 0.8571 |

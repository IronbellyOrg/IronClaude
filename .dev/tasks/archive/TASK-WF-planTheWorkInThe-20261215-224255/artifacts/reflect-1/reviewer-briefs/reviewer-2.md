# Reviewer brief 2: persona qa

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

Persona instruction (qa): Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Also check every acceptance criterion of the plan: can it actually pass on the real files, and does it test what the source asks?

## T1 card excerpt

### 1. Coverage summary (qa section)

- Pass 1 (regex `R-|REQ-|SPEC-|T-` ids): 0 parsed ids in source.md and in the plan.
- Pass 2 (requirements-analyst, quote-pinned): 119 inferred rows INF-001 to INF-119 (`artifacts/pass2-inferred-rows.jsonl`); all 119 quotes are verbatim substrings of their cited source.md line (checked at emission).
- Deterministic containment match (content-word containment >= 0.6 against one of the 15 Task sections; Constraints and Goal are not task items): 95 matched, 24 unmapped. `coverage_pct` = null (no parsed ids), `coverage_pct_union` = 0.7983, `S_dev_density` = 0.2017, `coverage_degraded` = parsed-sparse (119 inferred > 0 parsed). Matrix: `artifacts/coverage-matrix.jsonl`.
- Reading the 24 unmapped rows against the whole plan (judgement, not the matcher): 19 are carried by the Constraints block or by a task in other words: no size number and no dashes (INF-017, 018, 058, 059: plan line 24); edits in the planning folder, paths and run location (INF-003, 004, 027: plan line 19); live facts and no GitHub write (INF-021: plan lines 21, 57); report the five-story decision (INF-025: plan line 71); real counts against Clay 78 and Ryan 51 (INF-041: plan line 172); never merge (INF-053: plan lines 21, 208, 209); result file stub and "what I could not verify" (INF-061, 067: plan lines 31, 35, 203); checks 5, 11, 12 (INF-081: plan lines 68, 104, 165); loops over 18 and 13 keys (INF-096: plan lines 45, 159); F16 items (INF-109: plan lines 21, 25, 156, 203); invariant-probe items in their tasks (INF-110, 114, 115: plan lines 19, 25, 68, 165). Five are about the package itself and are met by its existence (INF-001, 054) or are "do not repeat" rules that the findings below test (INF-070, 104, 116).
- Revision 1 repairs, each traced to the plan: F1 (plan lines 20, 104, 168), F2 (lines 116, 119-120), F3/F4 (lines 57, 60-61), F6 (line 50), F7 (lines 45, 159), F8 (line 84), F9 (line 107), F10 (lines 31, 34), F11 (line 127), F12 (line 138: Task 10 depends on Task 5), F13 (line 165), F14 (line 180), F16 (see above), INV-005 (line 68), INV-007 (lines 21, 209), INV-012 (lines 25, 165), INV-002 (line 19), F5 (line 57: five issues), F15 (line 203: `--body`, no body-file flag; the plan does not claim 15 mentions).
- Facts the plan states that I re-read and found true: the planning copy and the published copy are identical today (`diff -rq` printed nothing); `plan/SPLIT-ALL.tsv` has 24 Iteration 4 William rows and 14 Later William rows (Later themes 6 and 9, #672 by its GitHub assignee); `william-removal/reassign-rows.tsv` has 23 rows (18 clayphi, 5 ironbelly) including 376 and 1261; `plan/theme-owner.tsv` rows 6 and 9 read William; `plan/assignee-exceptions.tsv` holds 927, 939, 971, 993, 994, 995 and 40007; `plan/work-map/start-waits.tsv` has a row for 869; `plan/DEPENDENCIES.md` lines 27 to 31, 61 and 76 are the only needs lines naming the five, and none comes from a staying story; no row of route-overrides-4.tsv, scope-4.tsv, gates.tsv, progress-notes.tsv or in-set-additions.tsv names the five; the hand-written William mentions are only in the ten xlink files the plan lists, `plan/work-map/epics.tsv` (2 rows) and the README template (owner labels in connected.tsv are rebuilt from SPLIT-ALL by `scripts/apply-xlink.sh` lines 90-94); `ITERATION-4.html` fetches only `key-map.tsv` and `plan/work-map/work-map.json`; the repair phrases checked by `scripts/check-handoff-regressions.py` live in `templates/EPIC-FILE-TEMPLATE-4.md`, the README template and `scripts/epic-files4.py` line 153, so a rebuild regenerates them; `/sc:pr-submit` accepts `--base`; HEAD of the IronClaude branch equals origin/integration (f718c22af).

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-15T22:48:11Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/IronFlow (fresh for the planning folder's python scripts; shell scripts, tsv and markdown are not indexed: use Read/Grep/Glob)

### /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/source.md:1-50

```markdown
Plan the work in the brief /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/william-handoff-rebuild.md (read it in full; it names every input, step and rule). Summary: rebuild the Iteration 4 handoff after William's stories moved to Clay and Ryan, then publish it by pull request. All edits to scripts and plan files are in the IronFlow planning folder /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/ (absolute paths; run its scripts from that folder, never rewrite history files, append dated entries to PROCESS.md and apply-log.md). The publish step runs in the IronClaude worktree /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild on a branch from origin/integration, copying the rebuilt .dev/iterations/iteration-4/ the way PR 1221 and its repair PR did (see handoff-pr-body.md and handoff-fix-pr-body.md in the planning folder). Notes from my first read: (a) the published handoff in IronClaude has later commits than the first publish (9b647e653 partial gates and planned routes, 44335ccd9 read from production master, c7b3d235b check actual blockers), so the plan must compare the rebuilt output with the currently published files and keep those repairs, using scripts/check-handoff-regressions.py; (b) five stories (#869, #971, #993, #994, #995) moved to Iteration 5 on the board and the plan must decide from how split4.sh and mapinputs.sh model iteration membership whether they leave the Iteration 4 handoff, and record exactly what was done and why; (c) the independent review of the rebuilt files needs a fresh reviewer that has not seen the builder's notes, up to two rounds; (d) the final result file william-removal/result-handoff-rebuild.md is created as a stub first; (e) no GitHub issue, assignee, label, board or ClickUp write; never merge. Write no size number as a limit anywhere and use no em dashes.

(Flags given with the call: --depth standard --handoff none.)

--- Snapshot of the brief at plan time (/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/william-handoff-rebuild.md) ---

# Brief: rebuild and republish the Iteration 4 handoff files after William's work moved (workflow, then implement)

From Clay, 15 Dec 2026: he approved the William plan with my recommendations ("the re-assignments make sense and look good; everything else looks good"). The GitHub moves and the four ClickUp edits are DONE and logged in `apply-log.md`. What is left is step 5 of the plan: rebuild the handoff files so they no longer name William, then publish them by pull request. You are a supervised builder for the general IronFlow coordinator session.

## Facts already true (read them from the live state, do not redo the writes)
- All William's open issues now belong to Clay (18) or Ryan (5). Clay's 2 open Coder stories #569 and #505 also moved to Ryan (Coder #583 is closed; left alone). IronClaude #313 is Clay's. IronClaude #825 and #1163 are closed and stay in history.
- Five stories moved to Iteration 5 on the board: #869, #971, #993, #994, #995. Decide from how the scripts model iteration membership whether they leave the Iteration 4 handoff; report exactly what you did and why.
- Plan and evidence: `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/william-removal/PLAN.md` (read section 4.1, 4.2 and step 5 of section 5), `william-removal/reassign-rows.tsv`, and the log `apply-log.md` in the planning folder. The before-state snapshot is `snapshots/before-william-removal-15dec/`.

## What to do (planning folder `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/`)
1. Add one row per William story (the 24 of epic E4, closed ones included so counts stay whole) to `plan/person-overrides.tsv` as "owner ruling 15 Dec 2026" with the new owner from `reassign-rows.tsv`; add the two Coder stories (Clay to Ryan). Change `plan/theme-owner.tsv` rows 6 and 9 from William to Clay.
2. Make `scripts/split4.sh` stop giving William a share (its `WILLIAM_SHARE` light-work rule and the William name table) and update the William checks in `scripts/check-workmap.py` (15 mentions), plus the single William mentions in `scripts/epic-files4.py`, `scripts/by-owner-table.py` and `scripts/work-map.sh`. Edit, do not just run.
3. Re-run in the 6 Dec order: `split4.sh`, `mapinputs.sh`, `apply-xlink.sh`, `work-map.sh`, `overview.sh`, `epic-files4.py`, `by-owner-table.py`, then `check-workmap.py` until it prints ALL PASS (its check 12 is known to fail on the first run and pass on the second). Delete the six William rows of `plan/assignee-exceptions.tsv` (each says to delete once GitHub shows the planned owner). Append a dated entry to `PROCESS.md` and `apply-log.md`; never rewrite history files. Expected: no epic E4 and no `E4*` feature files; William 0. State the real counts you get (the plan expected Clay 78, Ryan 51 before the Iteration 5 and Coder moves) and why any differ.
4. An independent review of the rebuilt files: a fresh reviewer who has not seen your notes checks the counts, the lane row E2-L13, that no story lost its owner, and that a search of the new handoff finds William only in one deliberate history sentence. Two rounds were needed for Leandro; allow it.
5. Publish: in the IronClaude worktree you were launched in (branch from `origin/integration`), copy the rebuilt `.dev/iterations/iteration-4/` handoff in the way the 6 and 7 Dec publish did (pull request 1221 and its repair are the precedent), run `make` checks the repo needs for `.dev` content if any, commit, push, and open the pull request with `/sc:pr-submit --monitor 3 --head <branch> --base integration` (repo `IronbellyOrg/IronClaude` only). Never merge; a person merges.

## Rules
- Task file for the work: `/sc:workflow ... --depth standard --handoff none`, read its review, then `/sc:implement`. Stub-first result file, plain English, no em dashes, no size number as a limit anywhere.
- You write no GitHub issue, assignee, label or board field, and nothing in ClickUp. Those are done.
- Result file (stub first): `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/william-removal/result-handoff-rebuild.md`: what changed per file, the counts before and after, the check output, the review rounds, the pull request link, what you could not verify.


## Revision 1: findings of the first plan review that the new plan must fix

The first plan (package TASK-WF-planTheWorkInThe-20261215-212052, archived when this package was placed) was reviewed by two independent reviewers, merged through an adversarial debate (convergence 1.0) and checked by an evidence validator (all 41 citations held). The report is `artifacts/reflect-1/REPORT.md` and the merged card `artifacts/reflect-1/adversarial/merged-review-card.md` inside the archived package. The new plan must repair every blocking finding in its tasks and acceptance checks and must not repeat the wrong statements quoted here. File paths without a prefix are in the IronFlow planning folder.

Owner decision taken from the brief for the closed stories (this settles the shared precondition of the review): closed stories are KEPT in the plan ("closed ones included so counts stay whole"; a closed story keeps its closing assignee, as the William plan says). So check 2 of `scripts/check-workmap.py` must accept a story that is CLOSED, and check 11 must accept the swill-ib closing assignee of a CLOSED issue. A story the login cannot read at all (the two GFxAI keys 95079 and 95080 answer "Could not resolve") is reported as not verifiable and does not fail the check, with a note naming it.

Blocking findings to fix:

- F1 (CRITICAL). Check 2 (`scripts/check-workmap.py` lines 60 to 83) fails every story whose GitHub state is not OPEN: 34 of 208 today (28 closed Iteration 4 stories including #825 and #1163, 4 closed Later stories, 2 not found). A task must change check 2 as decided above. The script prints "ALL CHECKS PASS" (not "ALL PASS"). Other checks that need care: check 5 (see INV-005 below), check 11, check 12 (fails on the first run, passes on the second).
- F2. `scripts/check-handoff-regressions.py` asserts `len(epics) == 3` at line 38 and prints "three-epic" at line 50. After the rebuild there are two epic files (E1 and E2). A task changes the assertion to the number of distinct owners in `stories.json` and the message to match, keeping every other required-phrase check.
- F3 and F4 (repair together with one rule). `open-issues-raw.json` holds swill-ib in two author fields (lines 10955 and 10989) that must stay unchanged, so a whole-file `grep -c swill-ib` can never print 0. Closed #672, #825 and #1163 are still swill-ib on GitHub and stay so. The rule: the assignee refresh touches only issues that are OPEN on GitHub today; the zero check is a `jq` test over `.assignees[].login` of entries whose live state is OPEN; entries of closed issues are left untouched and listed in the result file.
- F6. `william-removal/reassign-rows.tsv` has 23 rows (18 clayphi, 5 ironbelly), not 22. Rows 376 and 1261 are not among the 24 William plan stories (#376 is already Clay's in `plan/SPLIT-ALL.tsv`; #1261 is not a plan story). #313, #825 and #1163 are among the 24 but not in the file. The agreement check says exactly this.
- F7. The Clay keys of the 24 are 18 (313, 465, 603, 618, 825, 869, 920, 939, 955, 971, 973, 993, 994, 995, 1082, 1141, 1157, 1215). After the five Iteration 5 moves (869, 971, 993, 994, 995) 13 stay in Iteration 4, one of them closed (#825). Any loop over them uses 18 and 13, never 17.
- F8. After the planned edit `scripts/split4.sh` still names swill-ib in the ignored-assignee filter (line 25) and William in comments (lines 27 and 31). The acceptance check names the exact allowed hits instead of "only the header sentence".
- F9. `scripts/check-workmap.py` check 10 must still reject William by name. The acceptance check names its allowed hits (check 10's line, the new handoff-text check and its message, one comment).
- F10. The snapshot must hold every file the later steps read or rewrite, among them `PROCESS.md`, `apply-log.md`, `plan/DEPENDENCIES.md`, `overlap/OVERLAP-REPORT.md`, `overlap/pairs.tsv`, `plan/xlink-same-owner.tsv`, `plan/xlink-adjustments.tsv`, `plan/min50/` generated files and `open-issues-raw.json`. The simplest complete form is one copy of the folders `plan/`, `xlink/`, `overlap/`, `scripts/` and `templates/` plus the root `*.md`, `*.tsv` and `*.json` files and `ITERATION-4.html`. The existing `snapshots/before-william-removal-15dec/` is flat and holds no `plan/` folder, no `open-issues-raw.json` and no handoff folder.

Medium findings (the new plan must not repeat them): F11 the owner table reads `snapshots/before-william-removal-15dec/iteration-4-files/stories.json`, which does not exist (name one path, the copy inside the new snapshot); F12 the xlink rewrite task needs the split task first; F13 the lane id E2-L13 is numbered by order of first appearance and can change (locate the lane that holds #991 and record the old and new row); F14 the independent reviewer must be given the new snapshot, not the 15 Dec snapshot; F16 the first review's coverage matrix missed source lines 1, 19, 21, 24 and 26 (keep the published repairs, remove the E4 files, copy and run the repository checks, never merge, the writing rules, the result-file contents).

Findings found only by the invariant probe, to be handled in the tasks they belong to: INV-005 `plan/work-map/start-waits.tsv` still holds #869 and check 5 fails once #869 is Later (delete that row in the Iteration 5 task); INV-007 `/sc:pr-submit --monitor 3` replies to and resolves review comments and may push fixes, so the Constraints and the last task's acceptance must say that the monitor's replies, resolutions and fix pushes on the pull request are the only writes besides the branch push and the pull request creation, and that nothing is written to any issue, board field or ClickUp; INV-012 rebuilt pages carry a build stamp (`scripts/epic-files4.py` line 19, the templates' line 3, `scripts/work-map.sh` line 140) so the comparison with the published copy needs a sixth class, "build stamp only"; INV-002 `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder, so the plan names that rule once in the Constraints.

Notes (do not repair, avoid repeating): F5 the number of issues with a swill-ib assignee in the raw file is five (927, 672, 956, 961, 973); F15 `/sc:pr-submit` takes `--body` and has no `--body-file`, and `check-workmap.py` has 16 lines matching william.
```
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
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/plan/SPLIT-ALL.tsv:171-208

```text
313	Y	William	O owner ruling 4 Dec 2026: Leandro left the project; his Iteration 4 and carried-over Iteration 3 work goes mostly to William, some to Ryan or Clay, in bundles of similar work and only to someone who can push to the repository; test hygiene (tests must not read committed .dev files); William takes over the open pull request 953	12	M	1	Tests must not depend on old logs and planning documents under .dev/
465	Y	William	O owner ruling 4 Dec 2026: Leandro left the project; his Iteration 4 and carried-over Iteration 3 work goes mostly to William, some to Ryan or Clay, in bundles of similar work and only to someone who can push to the repository; review quality bundle (a review agent that does not deliver its report, rf-qa-qualitative, gets a bounded recovery)	8	M	3	[BUG] Verifier report delivery failure leaves implementation blocked without bounded recovery
603	Y	William	O owner ruling 4 Dec 2026: Leandro left the project; his Iteration 4 and carried-over Iteration 3 work goes mostly to William, some to Ryan or Clay, in bundles of similar work and only to someone who can push to the repository; review quality bundle (spec-panel review at the end of sc:design)	7	M	1	[FEATURE] Incorporate spec-panel to Add a review, QA and enrichment phase at the end of sc:design
618	Y	William	O owner ruling 4 Dec 2026: Leandro left the project; his Iteration 4 and carried-over Iteration 3 work goes mostly to William, some to Ryan or Clay, in bundles of similar work and only to someone who can push to the repository; test and tooling hygiene (ruff pin follows the Coder image; the change is in IronClaude, William can read Coder)	12	M	1	Make IronClaude's ruff version follow the Coder image pin instead of its own
825	Y	William	O owner ruling 6 Dec 2026 (about 9:50 to 11:20 AM Central): moved from Clay to William; small work that does not shape the design (993 to 995 start only after 991 has built and measured the baseline)	6	XS	4	[BUG] L1 launch-level guard does not protect integration (the new default branch)
869	Y	William	O owner ruling 4 Dec 2026: Leandro left the project; his Iteration 4 and carried-over Iteration 3 work goes mostly to William, some to Ryan or Clay, in bundles of similar work and only to someone who can push to the repository; docs: ingest the eight analysis documents into the routing docs; the WORKER-CONTRACT.md part still waits for the decisions of 20013 (Clay)	12	M	1	[FEATURE] Ingest the eight analysis documents from #571 into the routing guide, skills and worker contract
920	Y	William	T theme 9	9	L	3	[Feature]: Eval model combations
939	Y	William	O owner ruling 6 Dec 2026 (about 9:50 to 11:20 AM Central): moved from Clay to William; small work that does not shape the design (993 to 995 start only after 991 has built and measured the baseline)	4	M	1	[FEATURE] Make superclaude sweep run print a short result and stop the sweep report repeating the same text
955	Y	William	T theme 6	6	L	3	[FEATURE] Keep agent actions within the user's requested outcome
956	Y	William	O owner decision 2 Dec: small, ready now, no dependency; William starts it before the end of Iteration 3 (assigned to him on GitHub 2 Dec)	11	S	1	[BUG] Automated PR descriptions bypass the repository template and omit its checklist
958	Y	William	O owner ruling 4 Dec 2026: Leandro left the project; his work goes mostly to William, in bundles of similar work and only to someone who can push to the repository; 958 is a read-only investigation of whether an agent can open a pull request outside the mandatory /sc:pr-submit workflow, from the same pull request incident (951 to 953) as 955 and 956, which William holds (review of 4 Dec, F1)	11	S	1	[FEATURE] Investigate mandatory PR-workflow enforcement versus direct CLI fallback
961	Y	William	1 assigned on GitHub	11	M	1	Research and validate a reviewer-first PR template
971	Y	William	O owner ruling 6 Dec 2026 (about 9:50 to 11:20 AM Central): moved from Clay to William; small work that does not shape the design (993 to 995 start only after 991 has built and measured the baseline)	3	M	3	[Feature]: Issue Template FrontMatter to improve likelihood of detecting overlaps
973	Y	William	1 assigned on GitHub	10	S	1	[FEATURE] Carry an issue's acceptance criteria into troubleshoot's remediation source for medium and complex bugs
993	Y	William	O owner ruling 6 Dec 2026 (about 9:50 to 11:20 AM Central): moved from Clay to William; small work that does not shape the design (993 to 995 start only after 991 has built and measured the baseline)	3	M	3	[FEATURE] Complexity evaluator: test a small model as evidence gatherer (arm 1)
994	Y	William	O owner ruling 6 Dec 2026 (about 9:50 to 11:20 AM Central): moved from Clay to William; small work that does not shape the design (993 to 995 start only after 991 has built and measured the baseline)	3	M	3	[FEATURE] Complexity evaluator: test Jev on the typed factor questions (arm 2) against the precision gate
995	Y	William	O owner ruling 6 Dec 2026 (about 9:50 to 11:20 AM Central): moved from Clay to William; small work that does not shape the design (993 to 995 start only after 991 has built and measured the baseline)	3	M	3	[FEATURE] Complexity evaluator: test the combinations (arms 3a and 3b)
1082	Y	William	T theme 6	6	L	1	[FEATURE] The coordinator starts the separate Claude process or headless session a guarded worker needs, and the worker monitors it
1141	Y	William	W lightest work (was Clay, theme 4)	4	S	1	[BUG] Coordinator guide loader: kill a hung Orca after the timeout, and test relative .claude paths (follow-up of PR 1123)
1153	Y	William	W lightest work (was Ryan, theme 11)	11	S	1	[BUG] /sc:pr-submit must check the pull request is still open before every remediation push
1157	Y	William	T theme 9	9	S	1	[FEATURE] Skill pipeline Phase 1: review how the coordinator skeleton was made and confirm the pipeline brief (#1152)
1162	Y	William	W lightest work (was Ryan, theme 11)	11	S	1	[BUG] Populate swarm result-contract links to manifest, state and event logs
1163	Y	William	W lightest work (was Ryan, theme 11)	11	XS	1	[BUG] Correct normalized-review checksum documentation to match emitted digests
1215	Y	William	T theme 6	6	S	1	[BUG] Plan gate: bind the publish-ok record to the push destination, not the fetch URL (PR 1214 leftover)
322	N	William	T theme 6	6	L	3	Design review: enforce a fixed worktree write boundary across tools and agents
487	N	William	T theme 9	9	XL	4	Re-useable Spec-Task Eval Framework
489	N	William	T theme 9	9	M	4	Follow-up to #488: update the eval-framework panel tiers and live alias map for Tier 2b
531	N	William	T theme 9	9	XL	3	[FEATURE] Shadow Run Module
560	N	William	T theme 9	9	S	4	[BUG] eval run coverage failures are labelled eval doctor
561	N	William	T theme 9	9	S	4	[BUG] eval run leaves run and homes directories after rejecting invalid selections
562	N	William	T theme 9	9	XS	4	[QUESTION] Should installed hook coverage reject unrelated packaged eval suites?
672	N	William	1 assigned on GitHub	6	M	4	[BUG] Unexplained report-writing prohibition interrupts delegated work
678	N	William	T theme 6	6	S	4	Launch-level guard: a bare 'claude <prompt>' command runs a turn outside the limits (442 OB-H1 item 8)
924	N	William	T theme 9	9	XL	4	[FEATURE] Automated Eval pipeline when new models drop
1152	N	William	T theme 9	9	XL	3	[FEATURE] Modular Skill Creation and Testing Pipeline
1158	N	William	T theme 9	9	XL	4	[FEATURE] Skill pipeline Phase 2: V.0 placeholders, scoring framework, baseline evals and reuse of existing primitives (#1152)
1159	N	William	T theme 9	9	XL	4	[FEATURE] Skill pipeline Phase 3: v.1 designs per component, measured one at a time against the V.0 baseline (#1152)
1169	N	William	T theme 6	6	L	4	[BUG] Launch guard: check committed paths for ignored files instead of patching git add shapes (issue 1143 follow-up)
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/william-removal/reassign-rows.tsv:1-23

```text
IronbellyOrg/IronClaude	1215	swill-ib	clayphi
IronbellyOrg/IronClaude	955	swill-ib	clayphi
IronbellyOrg/IronClaude	1082	swill-ib	clayphi
IronbellyOrg/IronClaude	618	swill-ib	clayphi
IronbellyOrg/IronClaude	869	swill-ib	clayphi
IronbellyOrg/IronClaude	1157	swill-ib	clayphi
IronbellyOrg/IronClaude	920	swill-ib	clayphi
IronbellyOrg/IronClaude	973	swill-ib	clayphi
IronbellyOrg/IronClaude	603	swill-ib	clayphi
IronbellyOrg/IronClaude	939	swill-ib	clayphi
IronbellyOrg/IronClaude	1141	swill-ib	clayphi
IronbellyOrg/IronClaude	465	swill-ib	clayphi
IronbellyOrg/IronClaude	993	swill-ib	clayphi
IronbellyOrg/IronClaude	994	swill-ib	clayphi
IronbellyOrg/IronClaude	995	swill-ib	clayphi
IronbellyOrg/IronClaude	971	swill-ib	clayphi
IronbellyOrg/IronClaude	376	swill-ib	clayphi
IronbellyOrg/IronClaude	1261	swill-ib	clayphi
IronbellyOrg/IronClaude	956	swill-ib	ironbelly
IronbellyOrg/IronClaude	1162	swill-ib	ironbelly
IronbellyOrg/IronClaude	1153	swill-ib	ironbelly
IronbellyOrg/IronClaude	958	swill-ib	ironbelly
IronbellyOrg/IronClaude	961	swill-ib	ironbelly
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/plan/assignee-exceptions.tsv:1-7

```text
40007	GitHub assigns clayphi, the plan says Ryan (owner, 2 Dec 2026: the owner's account has read-only access to Ironeye). clayphi cannot change assignees there; the ironbelly account must swap the assignee. Delete this row once GitHub shows ironbelly.
927	GitHub assigns swill-ib, the plan says Clay (all reflect work went to Clay). owner ruling 6 Dec 2026: the story moved; the board write of 6 Dec replaces the GitHub assignee. Delete this row once GitHub shows the planned owner
939	GitHub assigns clayphi, the plan says William (moved from Clay). owner ruling 6 Dec 2026: the story moved; the board write of 6 Dec replaces the GitHub assignee. Delete this row once GitHub shows the planned owner
971	GitHub assigns clayphi, the plan says William (moved from Clay). owner ruling 6 Dec 2026: the story moved; the board write of 6 Dec replaces the GitHub assignee. Delete this row once GitHub shows the planned owner
993	GitHub assigns clayphi, the plan says William (moved from Clay). owner ruling 6 Dec 2026: the story moved; the board write of 6 Dec replaces the GitHub assignee. Delete this row once GitHub shows the planned owner
994	GitHub assigns clayphi, the plan says William (moved from Clay). owner ruling 6 Dec 2026: the story moved; the board write of 6 Dec replaces the GitHub assignee. Delete this row once GitHub shows the planned owner
995	GitHub assigns clayphi, the plan says William (moved from Clay). owner ruling 6 Dec 2026: the story moved; the board write of 6 Dec replaces the GitHub assignee. Delete this row once GitHub shows the planned owner
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/plan/theme-owner.tsv:1-20

```text
1	Ryan
2	Ryan
3	Clay
4	Clay
5	Ryan
6	William
7	Clay
8	Clay
9	William
10	Clay
11	Ryan
12	Clay
13	Clay
14	Clay
15	Clay
16	Ryan
17	Clay
18	Clay
19	Clay
20	Clay
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/plan/work-map/start-waits.tsv:1-9

```text
820	after the watcher has run live for seven days (it has not run live yet; the issue's own condition, owner ruling 30 Nov)
869	after the owner records #20013's decisions (item 10, the prompt-approval ban) for the proposals that edit WORKER-CONTRACT.md only; the dispositions and the HOW-WE-WORK and skill edits can start now
10546	after nothing on #10533 any more (closed as completed 2 Dec): the claim of 1 Dec continues; the owner cuts it into stories, and reads #20013 before Job A step A3; step A5 and the automatic stages of Job B also wait for Coder #560 (the bump token, an organization-owner step), unless the pin is moved by hand with `orca-build/repin.sh`
10391	after #10546 for closing only: the review and the four answers wait for nothing and can start now; the lane lists it behind #10546 because it closes when the Cleanup step of #10546 turns the port steps into a skill
10373	after #10546 Job A lands: it has no work of its own, and the monitor closes it on the first run that finds the recipe on the target tag
20006	after #10546 has delivered its monitor stages: no separate design, report, plan or monitor build starts here; then settle the monitor's repository once with the Orca catch-up work
1142	after the existing reviewed plan TASK-WF-designSpec-20261204-231345 and its progress ledger are recovered and made available in the execution checkout; the original worktree was not found during the 7 Dec recovery check, and the plan is on no pushed branch. Do not create a replacement plan or launch a new implementation until that input is available
20004	after #10546 and the decision on the home of the monitor (#20006) for moving #10373 only: the rest can start earlier
553	after #10419 for the closing observation only (acceptance item 3): the plugin install and its pin check can start earlier
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/plan/DEPENDENCIES.md:27-31

```markdown
- #993 needs #991: from the card of ##993 needs #991 (added at refresh)
- #994 needs #991: from the card of ##994 needs #991 (added at refresh)
- #995 needs #991: from the card of ##995 needs #991 (added at refresh)
- #995 needs #993: from the card of ##995 needs #993 (added at refresh)
- #995 needs #994: from the card of ##995 needs #994 (added at refresh)
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/plan/DEPENDENCIES.md:61-61

```markdown
- #869 needs #20013: conditional: only the proposals that edit WORKER-CONTRACT.md (the `--types` list, S-table, WC-6, WC-3, the prompt-approval ban) wait for #20013's decisions; the dispositions and the HOW-WE-WORK and skill edits do not wait. Conditional rather than partial since 2 Dec (owner's go on the plan fix): a partial link put #869 last in the Orca catch-up lane, behind #10546, although it needs only #20013's recorded decisions; the wait is carried in #869's Starts line (cross-issue analysis)
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/plan/DEPENDENCIES.md:76-76

```markdown
- #994 needs #993: partial: only the frozen evidence-source choice waits for arm 1's keep, drop or not-run record ("Use the frozen arm 0 facts and arm 1 evidence if arm 1 is kept", 994 body; "#993 if its evidence is used", 994 Blocked by); the questions, harness and gates can be built first (cross-issue analysis)
```
### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/templates/ITERATION-README-TEMPLATE-4.md:1-3

```markdown
# Iteration 4: the work files

Generated {{BUILT}} Central from the iteration plan. The planning run lives in the IronFlow repository at `.dev/research/release-planning-20261127/`; paths such as `plan/...` and `scripts/...` named in these files' header lines are in that folder, not in IronClaude. Iteration 4 runs Monday 7 to Sunday 20 December. Its stories are in several repositories; the files all live here in IronClaude, and each story file names its repository and base branch. Open issues of Iteration 3 were carried into Iteration 4 on 4 Dec; on 4 Dec Leandro left the project and his stories went to William, Ryan and Clay.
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

## Coverage slice

Rows INF-001 to INF-067 (the brief's requirements) are yours, plus every unmatched row of the whole matrix (marked none):

| Requirement | Citation | Summary | Matched task | Method | Best ratio |
|---|---|---|---|---|---|
| INF-001 | source.md:1 | Plan the work in the William handoff rebuild brief and read that brief in full. | none (best: Task 15) | none | 0.3913 |
| INF-002 | source.md:1 | Rebuild the Iteration 4 handoff after William's stories moved to Clay and Ryan, then publish it by pull request. | Task 15 | containment | 0.8571 |
| INF-003 | source.md:1 | Make every script and plan-file edit inside the IronFlow planning folder. | none (best: Task 12) | none | 0.4286 |
| INF-004 | source.md:1 | Refer to planning-folder files by absolute paths. | none (best: Task 1) | none | 0.5 |
| INF-005 | source.md:1 | Run the planning folder's scripts from inside that folder. | Task 1 | containment | 1.0 |
| INF-006 | source.md:1 | Never rewrite history files. | Task 10 | containment | 0.75 |
| INF-007 | source.md:1 | Append dated entries to PROCESS.md and apply-log.md. | Task 14 | containment | 1.0 |
| INF-008 | source.md:1 | Do the publish step in the named IronClaude worktree on a branch made from origin/integration. | Task 15 | containment | 0.6 |
| INF-009 | source.md:1 | Copy the rebuilt iteration-4 handoff folder the same way pull request 1221 and its repair did. | Task 15 | containment | 0.7647 |
| INF-010 | source.md:1 | Compare the rebuilt output with the currently published handoff and keep the three later repair commits, using check-handoff-regressions.py. | Task 12 | containment | 0.8 |
| INF-011 | source.md:1 | Decide, from how split4.sh and mapinputs.sh model iteration membership, whether the five Iteration 5 stories leave the Iteration 4 handoff. | Task 4 | containment | 0.7692 |
| INF-012 | source.md:1 | Record exactly what was done about the five moved stories and why. | Task 12 | containment | 1.0 |
| INF-013 | source.md:1 | Have a fresh reviewer who has not seen the builder's notes review the rebuilt files, for up to two rounds. | Task 13 | containment | 0.7692 |
| INF-014 | source.md:1 | Create the result file william-removal/result-handoff-rebuild.md as a stub before filling it. | Task 13 | containment | 0.9091 |
| INF-015 | source.md:1 | Make no write to GitHub issues, assignees, labels, the board or ClickUp. | Task 15 | containment | 1.0 |
| INF-016 | source.md:1 | Never merge the pull request. | Task 15 | containment | 1.0 |
| INF-017 | source.md:1 | Do not write any size number as a limit anywhere. | none (best: Task 3) | none | 0.4 |
| INF-018 | source.md:1 | Use no em dashes. | none (best: Task 14) | none | 0.3333 |
| INF-019 | source.md:7 | Rebuild and republish the Iteration 4 handoff files, first planning with workflow, then running implement. | Task 15 | containment | 0.8462 |
| INF-020 | source.md:9 | Rebuild the handoff files so they no longer name William, then publish them by pull request. | Task 15 | containment | 0.7273 |
| INF-021 | source.md:11 | Read the already-true facts from live state and do not redo the GitHub or ClickUp writes. | none (best: Task 3) | none | 0.5 |
| INF-022 | source.md:12 | Leave the closed Coder story 583 alone. | Task 3 | containment | 0.6 |
| INF-023 | source.md:12 | Keep the closed IronClaude issues 825 and 1163 in history unchanged. | Task 3 | containment | 0.6667 |
| INF-024 | source.md:13 | Decide from the scripts' iteration-membership model whether stories 869, 971, 993, 994 and 995 leave the Iteration 4 handoff. | Task 4 | containment | 0.7 |
| INF-025 | source.md:13 | Report exactly what was done with the five Iteration 5 stories and why. | none (best: Task 13) | none | 0.3333 |
| INF-026 | source.md:14 | Read sections 4.1, 4.2 and step 5 of section 5 of william-removal/PLAN.md. | Task 1 | containment | 0.8571 |
| INF-027 | source.md:16 | Do steps 1 to 4 in the IronFlow planning folder. | none (best: Task 11) | none | 0.3 |
| INF-028 | source.md:17 | Add one person-overrides row for each of the 24 William stories of epic E4, closed ones included, marked owner ruling 15 Dec 2026, with the new owner from reassign-rows.tsv. | Task 2 | containment | 0.8077 |
| INF-029 | source.md:17 | Add override rows moving the two Coder stories from Clay to Ryan. | Task 2 | containment | 1.0 |
| INF-030 | source.md:17 | Change rows 6 and 9 of plan/theme-owner.tsv from William to Clay. | Task 2 | containment | 1.0 |
| INF-031 | source.md:18 | Edit split4.sh so William gets no share: remove the WILLIAM_SHARE rule and the William name table. | Task 5 | containment | 0.7692 |
| INF-032 | source.md:18 | Update the William checks in check-workmap.py. | Task 7 | containment | 1.0 |
| INF-033 | source.md:18 | Update the single William mention in each of epic-files4.py, by-owner-table.py and work-map.sh. | Task 9 | containment | 0.9167 |
| INF-034 | source.md:18 | Actually edit those scripts rather than only re-running them. | Task 5 | containment | 0.6667 |
| INF-035 | source.md:19 | Re-run the scripts in the 6 Dec order, ending with check-workmap.py. | Task 11 | containment | 0.95 |
| INF-036 | source.md:19 | Repeat check-workmap.py until every check passes, expecting check 12 to fail once and pass on the second run. | Task 12 | containment | 1.0 |
| INF-037 | source.md:19 | Delete the six William rows of plan/assignee-exceptions.tsv. | Task 12 | containment | 0.7857 |
| INF-038 | source.md:19 | Append a dated entry to PROCESS.md and apply-log.md. | Task 14 | containment | 1.0 |
| INF-039 | source.md:19 | Never rewrite history files when logging the rebuild. | Task 10 | containment | 0.75 |
| INF-040 | source.md:19 | The rebuild must leave no epic E4, no E4 feature files and zero William stories. | Task 12 | containment | 0.7143 |
| INF-041 | source.md:19 | Report the real per-owner counts and explain any difference from the expected Clay 78 and Ryan 51. | none (best: Task 12) | none | 0.5882 |
| INF-042 | source.md:20 | Have the rebuilt files reviewed by a fresh reviewer who has not seen the builder's notes. | Task 13 | containment | 0.7778 |
| INF-043 | source.md:20 | The reviewer checks the owner counts. | Task 1 | containment | 1.0 |
| INF-044 | source.md:20 | The reviewer checks the lane row E2-L13. | Task 12 | containment | 1.0 |
| INF-045 | source.md:20 | The reviewer confirms no story lost its owner. | Task 13 | containment | 1.0 |
| INF-046 | source.md:20 | The reviewer confirms a search of the new handoff finds William only in one deliberate history sentence. | Task 12 | containment | 0.7778 |
| INF-047 | source.md:20 | Allow a second review round. | Task 13 | containment | 0.6 |
| INF-048 | source.md:21 | Publish from the IronClaude worktree the builder was launched in, on a branch from origin/integration. | Task 15 | containment | 0.75 |
| INF-049 | source.md:21 | Copy the rebuilt iteration-4 handoff the way the 6 and 7 Dec publish did, following pull request 1221 and its repair. | Task 15 | containment | 0.7647 |
| INF-050 | source.md:21 | Run any make checks the repository needs for .dev content. | Task 15 | containment | 0.8571 |
| INF-051 | source.md:21 | Commit, push, and open the pull request with /sc:pr-submit --monitor 3 against the integration base. | Task 15 | containment | 1.0 |
| INF-052 | source.md:21 | Open the pull request only on the IronbellyOrg/IronClaude repository. | Task 15 | containment | 1.0 |
| INF-053 | source.md:21 | Never merge the pull request; a person merges it. | none (best: Task 15) | none | 0.5 |
| INF-054 | source.md:24 | Make the task file with /sc:workflow at depth standard and handoff none. | none (best: Task 9) | none | 0.5556 |
| INF-055 | source.md:24 | Read the plan's review, then run /sc:implement. | Task 15 | containment | 0.75 |
| INF-056 | source.md:24 | Create the result file as a stub first. | Task 13 | containment | 1.0 |
| INF-057 | source.md:24 | Write in plain English. | Task 14 | containment | 1.0 |
| INF-058 | source.md:24 | Use no em dashes. | none (best: Task 14) | none | 0.5 |
| INF-059 | source.md:24 | Write no size number as a limit anywhere. | none (best: Task 1) | none | 0.25 |
| INF-060 | source.md:25 | Write nothing to GitHub issues, assignees, labels, board fields or ClickUp. | Task 15 | containment | 0.9 |
| INF-061 | source.md:26 | Create the result file at the named william-removal path, stub first. | none (best: Task 1) | none | 0.5 |
| INF-062 | source.md:26 | The result file states what changed in each file. | Task 1 | containment | 1.0 |
| INF-063 | source.md:26 | The result file states the counts before and after. | Task 1 | containment | 1.0 |
| INF-064 | source.md:26 | The result file includes the check output. | Task 1 | containment | 1.0 |
| INF-065 | source.md:26 | The result file records the review rounds. | Task 1 | containment | 1.0 |
| INF-066 | source.md:26 | The result file gives the pull request link. | Task 15 | containment | 1.0 |
| INF-067 | source.md:26 | The result file states what could not be verified. | none (best: Task 1) | none | 0.5 |
| INF-070 | source.md:31 | Do not repeat the wrong statements quoted in Revision 1. | none (best: Task 12) | none | 0.5 |
| INF-081 | source.md:37 | Handle checks 5, 11 and 12 with care, including check 12 failing once before passing. | none (best: Task 12) | none | 0.5294 |
| INF-096 | source.md:41 | Any loop over the Clay keys uses 18 and 13, never 17. | none (best: Task 11) | none | 0.5714 |
| INF-104 | source.md:46 | The new plan must not repeat any of the Medium findings. | none (best: Task 2) | none | 0.5 |
| INF-109 | source.md:46 | F16: cover keeping published repairs, removing E4 files, copying and running repo checks, never merging, the writing rules and the result-file contents. | none (best: Task 12) | none | 0.4194 |
| INF-110 | source.md:48 | Handle each invariant-probe finding inside the task it belongs to. | none (best: Task 2) | none | 0.125 |
| INF-114 | source.md:48 | INV-012: add a sixth comparison class, build stamp only, when comparing rebuilt pages with the published copy. | none (best: Task 12) | none | 0.48 |
| INF-115 | source.md:48 | INV-002: state once in the Constraints that ./artifacts/ always means this package's artifacts folder in the IronClaude worktree. | none (best: Task 15) | none | 0.5294 |
| INF-116 | source.md:50 | Do not repair the noted items, but do not repeat their wrong statements. | none (best: Task 13) | none | 0.5 |

Matcher: case-folded content-word containment >= 0.6 against one of the 15 Task sections (Constraints and Goal are not task items). coverage_pct_union 0.7983 (95 of 119).

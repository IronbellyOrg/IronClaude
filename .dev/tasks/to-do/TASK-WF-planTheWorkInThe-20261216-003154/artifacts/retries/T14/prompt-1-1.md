255051e0c9a3ff2ee6bfacfb4806507a144ad91d
Review one task for spec compliance.

Task brief: ## Task 14: Append the dated log entries and complete the result file

Depends on: Task 13

Append one dated entry (Tue 15 Dec 2026, Central time of the run) to `PROCESS.md` and one to `apply-log.md`, each only appended below the existing text. Each entry says in plain English: what the rebuild changed, the real counts, the decision about the five Iteration 5 stories, the check result, the review rounds, and that this step wrote nothing to GitHub or ClickUp. Fill every section of `william-removal/result-handoff-rebuild.md` that is still a placeholder except "Pull request" and "What I could not verify" (finished in Task 15): per-file changes, counts, the check output summary and the review rounds.

Acceptance criteria:
T14.AC1: `PROCESS.md` and `apply-log.md` end with the new entries and a `diff` against the copies in `snapshots/before-handoff-rebuild-15dec/` shows only lines appended at the end of each file.
T14.AC2: The result file has no placeholder left except the two named, and no em dash or en dash (`grep -c` of both characters prints 0 on it and on both log entries).
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: 255051e0c9a3ff2ee6bfacfb4806507a144ad91d
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T02:21:19Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor.

NOTE: the product files of this task live outside the git repository of the worktree, so 'git diff' of the worktree is empty for them. Below, 'diff -u' of each touched file against the pre-edit copy in R/snapshots/before-handoff-rebuild-15dec (taken by Task 1 before any edit), then the tool trace of checks run. Read the live files yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (the retries folder is off limits).

== tool trace and check output ==
--- T14 trace (run from R) ---
$ diff snapshots/before-handoff-rebuild-15dec/PROCESS.md PROCESS.md | grep -c '^<' (removed lines) and '^>' (added lines)
removed: 0; added: 9
first 73577 bytes equal to the snapshot copy:
yes
the diff hunk header:
85a86,94
$ diff snapshots/before-handoff-rebuild-15dec/apply-log.md apply-log.md | grep -c '^<' (removed lines) and '^>' (added lines)
removed: 0; added: 7
first 49158 bytes equal to the snapshot copy:
yes
the diff hunk header:
739a740,746
$ grep -c -E "—|–" PROCESS.md apply-log.md william-removal/result-handoff-rebuild.md (em and en dash)
PROCESS.md:0
apply-log.md:0
william-removal/result-handoff-rebuild.md:0
$ grep -n PENDING william-removal/result-handoff-rebuild.md
146:PENDING (filled by Task 15).
150:PENDING (filled by Task 15).
$ grep -n -i -E "TODO|TBD|placeholder|XXX" william-removal/result-handoff-rebuild.md
$ headings of the result file
5:## What changed per file
29:## The five Iteration 5 stories (decision and reason)
43:## Counts before and after
45:### Before (baseline, read from the files before any edit, Task 1)
59:### After
81:### Every difference against the published copy (Task 12)
100:## Check output
102:### Baseline (Task 1, untouched files, `scripts/check-workmap.py`, saved as `artifacts/t1-check-baseline.log` of the task package)
110:### After
121:## Review rounds
144:## Pull request
148:## What I could not verify
$ the two new entries (full text)

### R3. Handoff rebuild after William left Iteration 4 (Tue 15 Dec 2026, evening, Central)
- What this was: the owner (Clay) approved the William removal plan on 15 Dec and the GitHub moves and the ClickUp edits were done before this step. This step rebuilt the Iteration 4 handoff files so that they no longer name William, as step 5 of that plan (brief `briefs/william-handoff-rebuild.md`, result file `william-removal/result-handoff-rebuild.md`, copy of the files before the change `snapshots/before-handoff-rebuild-15dec/`). It wrote nothing to GitHub, the board or ClickUp (the board was read once, to confirm the five stories below).
- Inputs changed: `plan/person-overrides.tsv` (26 rows appended: 18 stories to Clay, 6 to Ryan, and Coder stories 569 and 505 from Clay to Ryan), `plan/theme-owner.tsv` (themes 6 and 9 from William to Clay), `open-issues-raw.json` (live assignees written into 20 open entries), `plan/moved-later.tsv` (new, five rows), `plan/work-map/start-waits.tsv` (the row of #869 removed), `plan/assignee-exceptions.tsv` (six obsolete rows removed, the Ironeye row stays), `plan/work-map/epics.tsv` (the E4 row removed), `plan/work-map/gates.tsv` (the owner named in the gate of Coder#505), and ten xlink reports (51 mentions of William or swill-ib rewritten sentence by sentence; one comment author on #354 kept as history).
- Scripts changed: `split4.sh`, `mapinputs.sh`, `check-workmap.py` (new check 21 over the handoff folder; checks 2, 6, 10, 11 and 15 changed), `check-handoff-regressions.py` (the number of epic files is read from the data), `epic-files4.py`, `by-owner-table.py`, `work-map.sh`, `templates/QA-CHECKS-WORKMAP.txt` and `templates/ITERATION-README-TEMPLATE-4.md` (line 3 holds the one deliberate sentence that names William, as history).
- Decision on #869, #971, #993, #994 and #995: the owner moved them to Iteration 5 on the board on 15 Dec. No script reads the board's Iteration field to decide membership; membership comes from `plan/min50/EXPANDED-S.tsv` and `plan/in-set-additions.tsv`. So a new input `plan/moved-later.tsv` takes the five out of the Iteration 4 set and gives their note "Later, not in Iteration 4: on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request". They stay in the plan as Later stories owned by Clay (208 stories before and after); `plan/excluded.tsv` was not used because it removes a story from the plan.
- Rebuild: `split4.sh`, `mapinputs.sh`, `apply-xlink.sh`, `work-map.sh`, `overview.sh`, `epic-files4.py`, `by-owner-table.py` in the order of 6 Dec. Iteration 4 is now 124 stories: Ryan 53, Clay 71 (before: 129, Ryan 45, Clay 60, William 24). The William plan counted Clay 78 and Ryan 51; the difference is the five stories that moved to Iteration 5 and Clay's two Coder stories that moved to Ryan. 21 stories changed owner, 5 left the handoff, 2 epic files remain (E4 is gone), 124 story files.
- Checks: `scripts/check-workmap.py` prints ALL CHECKS PASS (21 checks), `scripts/check-handoff-regressions.py` passes on the rebuilt folder, and the search for william and swill-ib finds one line in the folder, line 3 of the README (the history sentence). Every differing file against the published copy is classified in the result file.
- Independent review: round 1 (`qa/QA-HANDOFF-REBUILD-15dec.md`) FAIL with one blocking finding (the gate of Coder#505 still said "Owner is Clay"), fixed in `plan/work-map/gates.tsv` and rebuilt; round 2 (`qa/QA-HANDOFF-REBUILD-15dec-round2.md`) PASS. Minor findings are listed in the result file and were not repaired.
----

# Handoff rebuild after William left Iteration 4, Tue 15 Dec 2026, evening Central (planning folder only)
- This step wrote nothing to GitHub, the project board or ClickUp. It changed files of this planning folder only (inputs, scripts, the rebuilt `plan/work-map/iteration-4/`, `ITERATION-4-BY-OWNER.md`, the two QA reports) and read GitHub read-only (issue states and assignees, the board once).
- Rebuild: overrides for 24 William stories and 2 Coder stories, theme rows 6 and 9 to Clay, E4 epic removed, William removed from the scripts and the ten xlink reports. Real counts for Iteration 4: 124 stories, Ryan 53, Clay 71 (before: 129, Ryan 45, Clay 60, William 24); all rows of the plan 208, Ryan 83, Clay 125.
- #869, #971, #993, #994 and #995 (moved to Iteration 5 on the board by the owner on 15 Dec) leave the Iteration 4 handoff through the new input `plan/moved-later.tsv`; they stay in the plan as Later stories owned by Clay. Reason: the board already says Iteration 5, and a handoff that told Clay's session to start them would contradict it.
- Checks: `check-workmap.py` ALL CHECKS PASS, `check-handoff-regressions.py` passes, one line of the handoff folder names William (README line 3, history).
- Review: round 1 FAIL (one blocking finding, the owner named in the gate of Coder#505, fixed), round 2 PASS.

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.

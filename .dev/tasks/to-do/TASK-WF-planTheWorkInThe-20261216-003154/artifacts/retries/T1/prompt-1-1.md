48b1e40f74dda718db93eecfa0ed18b0d698a66a
Review one task for spec compliance.

Task brief: ## Task 1: Take the full snapshot, record the baseline and create the result file stub

Create `snapshots/before-handoff-rebuild-15dec/` as one copy that keeps the relative paths of everything this plan reads or rewrites: the folders `plan/`, `xlink/`, `overlap/`, `scripts/` and `templates/`, and the root files `*.md`, `*.tsv`, `*.json`, `*.txt` and `ITERATION-4.html` (this includes `PROCESS.md`, `apply-log.md`, `open-issues-raw.json`, `key-map.tsv`, `plan/DEPENDENCIES.md`, `overlap/OVERLAP-REPORT.md`, `overlap/pairs.tsv`, `plan/xlink-same-owner.tsv`, `plan/xlink-adjustments.tsv`, `plan/min50/` and the whole of `plan/work-map/` with its `iteration-4/` handoff). The folder `snapshots/before-william-removal-15dec/` is flat (PLAN.md, four tsv files, `evidence-1210/`, `issues-live/`) and is not the baseline for any file here. Then create `william-removal/result-handoff-rebuild.md` as a stub with these headings and an explicit placeholder under each: What changed per file; The five Iteration 5 stories (decision and reason); Counts before and after; Check output; Review rounds; Pull request; What I could not verify. Fill the baseline into the counts section from files only: the owner counts of `plan/SPLIT-ALL.tsv` (all rows and the Iteration 4 rows), the story count per epic in `plan/work-map/work-map.json`, the number of files in `plan/work-map/iteration-4/stories/`, and the number of files in `plan/work-map/iteration-4/` that name William or swill-ib (case-insensitive). Run `uv run --no-project python scripts/check-workmap.py` once on the untouched files and save its output to `./artifacts/t1-check-baseline.log` (it runs `apply-xlink.sh` twice, which is repeat-safe and is covered by the snapshot); the expected failures (check 2 on the closed stories) are recorded as the baseline.

Acceptance criteria:
T1.AC1: `snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4/stories.json`, `.../PROCESS.md`, `.../apply-log.md`, `.../open-issues-raw.json`, `.../plan/DEPENDENCIES.md` and `.../overlap/pairs.tsv` exist, and `diff -rq` of each copied folder against its source prints nothing at the time of the copy.
T1.AC2: `william-removal/result-handoff-rebuild.md` exists with the seven headings, and the counts section holds the baseline numbers read from the files (no value copied from the William plan).
T1.AC3: `diff -rq plan/work-map/iteration-4 <IronClaude worktree>/.dev/iterations/iteration-4` prints nothing and the result is recorded as the baseline fact.
T1.AC4: `./artifacts/t1-check-baseline.log` exists and the result file lists which checks failed at baseline and why.
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: 48b1e40f74dda718db93eecfa0ed18b0d698a66a
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T00:41:53Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor: no dependent outside the touched set is named by the task.

NOTE: this task's product files live outside the git repository of the worktree (the IronFlow planning folder /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/, called R below), so 'git diff' of the worktree is empty for them. This is the tool trace of what the task wrote; read the live files for yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (not the retries folder).

Paths written by Task 1 (all new): R/snapshots/before-handoff-rebuild-15dec/ (a copy), R/william-removal/result-handoff-rebuild.md, /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/t1-check-baseline.log, /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/codegraph.md. Paths changed by running check-workmap.py: only files that apply-xlink.sh rewrites (it is repeat-safe; the snapshot was taken before the run).

== existence of the named snapshot files ==
-rw-r--r-- 1 coder coder 916898 Dec  7 18:34 snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4/stories.json
-rw-r--r-- 1 coder coder 73577 Dec  7 19:06 snapshots/before-handoff-rebuild-15dec/PROCESS.md
-rw-r--r-- 1 coder coder 49158 Dec 15 21:19 snapshots/before-handoff-rebuild-15dec/apply-log.md
-rw-r--r-- 1 coder coder 3250374 Dec  6 17:27 snapshots/before-handoff-rebuild-15dec/open-issues-raw.json
-rw-r--r-- 1 coder coder 23330 Dec  6 17:00 snapshots/before-handoff-rebuild-15dec/plan/DEPENDENCIES.md
-rw-r--r-- 1 coder coder 5057 Dec  6 17:00 snapshots/before-handoff-rebuild-15dec/overlap/pairs.tsv

== diff -rq of copied folders against sources, run right after the copy (printed nothing for each) ==
diff -rq plan snapshots/before-handoff-rebuild-15dec/plan -> exit 0
diff -rq xlink snapshots/before-handoff-rebuild-15dec/xlink -> exit 0
diff -rq overlap snapshots/before-handoff-rebuild-15dec/overlap -> exit 0
diff -rq scripts snapshots/before-handoff-rebuild-15dec/scripts -> exit 0
diff -rq templates snapshots/before-handoff-rebuild-15dec/templates -> exit 0
diff -rq cards snapshots/before-handoff-rebuild-15dec/cards -> exit 0

== diff -rq plan/work-map/iteration-4 against the published copy ==
exit 0

== head of the baseline log ==
PASS 1 story set = key-map minus excluded = split file (208 stories, 129 in Iteration 4)
FAIL 2 every story is open now and not in a milestone
      IronbellyOrg/IronClaude#1078 is CLOSED
18
FAIL 2 every story is open now and not in a milestone
FAIL 6 no text makes someone other than the owner the actor

== full text of the new result file ==
# Result: rebuild and republish the Iteration 4 handoff after William's work moved

Written by the supervised builder for the general IronFlow coordinator session. Task package: `TASK-WF-planTheWorkInThe-20261216-003154` in the IronClaude worktree `/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild` (branch `clayphi/william-handoff-rebuild`). Started 15 Dec 2026 (UTC 16 Dec 00:40). This file is filled section by section as the tasks finish; a section that still says PENDING is not done yet.

## What changed per file

PENDING (filled by Task 14).

## The five Iteration 5 stories (decision and reason)

PENDING (filled by Task 4).

## Counts before and after

### Before (baseline, read from the files before any edit, Task 1)

| What | Value |
|---|---|
| Rows of `plan/SPLIT-ALL.tsv` (all stories of the plan) | 208 |
| All stories by person | Clay 95, Ryan 75, William 38 |
| Iteration 4 stories by person (`Y` rows) | Clay 60, Ryan 45, William 24 (129 in all) |
| Later stories by person (`N` rows) | Clay 35, Ryan 30, William 14 (79 in all) |
| Epics in `plan/work-map/work-map.json`: stories (in Iteration 4) | E1 Ryan 75 (45), E2 Clay 95 (60), E4 William 38 (24) |
| Story files in `plan/work-map/iteration-4/stories/` | 129 |
| Files of `plan/work-map/iteration-4/` that name William or swill-ib (case-insensitive) | 112 of 173 |
| `stories.json` owners | Clay 60, Ryan 45, William 24 |
| Planning copy against the published copy (`.dev/iterations/iteration-4` in the IronClaude worktree) | identical (`diff -rq` printed nothing) |

### After

PENDING (filled by Task 12 and Task 14).

## Check output

### Baseline (Task 1, untouched files, `scripts/check-workmap.py`, saved as `artifacts/t1-check-baseline.log` of the task package)

18 of 20 checks pass and 2 fail before any edit:

- Check 2 (every story is open and not in a milestone) fails for 34 stories (the first 25 are listed in the log and are CLOSED, 9 more are counted; the two GFxAI stories that the login cannot read are expected among those 34). A closed story is kept in the plan by the brief, so Task 7 changes the check.
- Check 6 (no text makes someone other than the owner the actor) fails on one sentence of story #1053 (owner Ryan): "stays with William, William starts it after #1088 merges". That sentence names William as actor in a Ryan story. It goes away when the William wording of the inputs is rewritten (Task 10) and William leaves the name list of the check (Task 7).
- Check 12 (apply-xlink.sh changes nothing when run again) passed on the first run this time; the brief expected it to fail once.

### After

PENDING (filled by Task 12).

## Review rounds

PENDING (filled by Task 13 and Task 14).

## Pull request

PENDING (filled by Task 15).

## What I could not verify

PENDING (filled by Task 15).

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

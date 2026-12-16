cfeac8c78ba22286d365071fdeccaabd5253ffcc
Review one task for spec compliance.

Task brief: ## Task 8: Teach scripts/check-handoff-regressions.py the number of owners

Depends on: Task 1

Edit `scripts/check-handoff-regressions.py`: the assertion at line 38 (`assert len(epics) == 3`) becomes an assertion that the number of epic files equals the number of distinct epics in `stories.json` (`story["epic"]`), the message "expected one epic per active owner" stays, and the final printed line (line 50) says "owner epic" without the word "three". Keep every other required-phrase check of the epic loop and every story check.

Acceptance criteria:
T8.AC1: Run on the published folder (`<IronClaude worktree>/.dev/iterations/iteration-4`, three epic files) the script exits 0 and prints its PASS line; the output is saved to `./artifacts/t8-regress-published.log`.
T8.AC2: `grep -n -i 'three' scripts/check-handoff-regressions.py` prints nothing; the diff against the snapshot copy shows only the assertion and the message.
T8.AC3: Start state: none, launch path unchanged: scripts/check-handoff-regressions.py:1
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: cfeac8c78ba22286d365071fdeccaabd5253ffcc
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T01:04:24Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor.

NOTE: the product files of this task live outside the git repository of the worktree, so 'git diff' of the worktree is empty for them. Below, 'diff -u' of each touched file against the pre-edit copy in R/snapshots/before-handoff-rebuild-15dec (taken by Task 1 before any edit), then the tool trace of checks run. Read the live files yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (the retries folder is off limits).

== diff -u snapshot/scripts/check-handoff-regressions.py live/scripts/check-handoff-regressions.py ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/scripts/check-handoff-regressions.py	2026-12-07 18:42:58.422935025 +0000
+++ scripts/check-handoff-regressions.py	2026-12-16 01:04:09.281236542 +0000
@@ -35,7 +35,7 @@
         if not target.startswith("https://"):
             assert (p.parent / target).is_file(), (p, target)
 epics = list((out / "epics").glob("*.md"))
-assert len(epics) == 3, "expected one epic per active owner"
+assert len(epics) == len({story["epic"] for story in records}), "expected one epic per active owner"
 for epic in epics:
     page = epic.read_text()
     for required in (
@@ -47,4 +47,4 @@
         "after Clay merges the release",
     ):
         assert required in page, (epic, "missing preflight or delivery instruction", required)
-print(f"PASS: {len(records)} generated story contracts, partial-scope gates, mandatory route/plan, feature links and three-epic blocker preflight/production delivery")
+print(f"PASS: {len(records)} generated story contracts, partial-scope gates, mandatory route/plan, feature links and {len(epics)} owner epic blocker preflight/production delivery")

== tool trace and check output ==
--- T8 trace (run from R) ---
$ run on the published folder (saved as ./artifacts/t8-regress-published.log)
$ uv run --no-project python scripts/check-handoff-regressions.py <worktree>/.dev/iterations/iteration-4
PASS: 129 generated story contracts, partial-scope gates, mandatory route/plan, feature links and 3 owner epic blocker preflight/production delivery
exit 0
$ grep -n -i 'three' scripts/check-handoff-regressions.py -> prints nothing, exit 1
$ diff snapshot live (saved as ./artifacts/t8-diff.txt)
38c38
< assert len(epics) == 3, "expected one epic per active owner"
---
> assert len(epics) == len({story["epic"] for story in records}), "expected one epic per active owner"
50c50
< print(f"PASS: {len(records)} generated story contracts, partial-scope gates, mandatory route/plan, feature links and three-epic blocker preflight/production delivery")
---
> print(f"PASS: {len(records)} generated story contracts, partial-scope gates, mandatory route/plan, feature links and {len(epics)} owner epic blocker preflight/production delivery")
$ own negative test (saved as ./artifacts/t8-negative.log)
$ own negative test: a copy of the published folder with one extra epic file added (4 epic files, 3 distinct epics in stories.json)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: expected one epic per active owner
$ ls the published epics folder
E1-ironbelly.md
E2-clayphi.md
E4-swill-ib.md
$ jq distinct epics of the published stories.json
["E1","E2","E4"]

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

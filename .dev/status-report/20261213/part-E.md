# Part E: worktrees issue-1324, issue-1330, issue-725, issue-757, issue-777 (report date 2026-12-13)

### issue-1324 (/home/coder/workspaces/worktrees/IronClaude/issue-1324)
- **What this work is for:** Issue 1324 (seven small fixes to the new Sweep Engine, the program that gathers the coordinator's status checks, plus two rules left over from issue 1210 that needed confirming).
- **State:** DONE-WAITING-TO-CLEAN-UP. The fixes are merged into the fork's `integration` branch and the issue is closed. Nothing is left to build in this worktree.
- **Evidence (verified):**
  - Last session activity: 2026-12-13 05:31 UTC (the session that ran the pull request monitor). The older build session is idle and told itself to stay idle.
  - Last commit: 2026-12-13, "fix(sweep-engine): close the seven follow-ups of issue 1210 and record D1 and D2 (issue 1324)" (0f7f96ccd).
  - Uncommitted changes: 2 untracked folders (the issue's own notes folder `.dev/issues/1324/`, 18 files, and a review-record folder under `.dev/reflect/`, about 296 KB). No edits to tracked files.
  - Commits ahead of its remote branch: 0.
  - Pull request: 1341, MERGED 2026-12-13 05:30 UTC. Issue 1324 is CLOSED.
  - Live worker or terminal: none (`orca worktree ps` shows live:0, no worker in the worker list for this path).
- **Not verified:** Whether the two confirmed rules (called D1 and D2 in the commit title; they are the two "rules to confirm" in the issue title) were actually answered by you; I did not open the pull request text. The file `.dev/issues/1324/result.md` still says "pull_request: none", which is out of date (the pull request was opened and merged after it was written).
- **What the owner must decide (if anything):** None. The sweep's 6 waiting questions contain nothing from this worktree.
- **Safe to delete the worktree?** Yes, after the normal archive step. All code is merged and pushed. The only copies of the issue notes folder and the review-record folder are untracked here (the notes folder is not on `integration`), so retire it through the archive-then-retire path, not a plain delete.

### issue-1330 (/home/coder/workspaces/worktrees/IronClaude/issue-1330)
- **What this work is for:** Issue 1330 (make the Sweep Engine's background worker start in a fixed safe folder and receive the checkout location as an explicit argument, instead of scrubbing inherited environment variables one at a time; a follow-up to pull request 1325).
- **State:** DONE-WAITING-TO-CLEAN-UP. The change is merged into `integration` and the issue is closed. The only loose ends are a few untracked files, one of which is not saved anywhere else.
- **Evidence (verified):**
  - Last session activity: 2026-12-13 02:29 UTC (the session reported the pull request submitted, both automatic reviewers found nothing, all 6 checks passed).
  - Last commit: 2026-12-13, "feat(engine): start the sweep worker in / and give modules the checkout only as an explicit root" (962af67f2).
  - Uncommitted changes: 6 untracked items, no edits to tracked files: a brainstorm folder, the issue notes folder, two review-record folders and a tools folder under `.dev/`, and one file `/home/coder/workspaces/worktrees/IronClaude/issue-1330/docs/memory/reflect/deviation-patterns-issue-1330.md` (2.5 KB, a note of recurring review mistakes, not on `integration`).
  - Commits ahead of its remote: not applicable (the remote branch is gone, no upstream is configured); the commit is already contained in `integration`.
  - Pull request: 1335, MERGED 2026-12-13 02:28 UTC. Issue 1330 is CLOSED.
  - Live worker or terminal: none.
- **Not verified:** I did not read the merged code. The regression-gate logs in `.dev/issues/1330/` show earlier failing runs (a 52 KB failures log); I did not check how those were resolved, though the pull request's checks all passed.
- **What the owner must decide (if anything):** None.
- **Safe to delete the worktree?** Yes, after the archive step. All code is merged. Archive first so the untracked notes file `deviation-patterns-issue-1330.md` and the brainstorm and review folders are kept, because they exist only here.

### issue-725 (/home/coder/workspaces/worktrees/IronClaude/issue-725)
- **What this work is for:** Issue 725 (a rule that a coordinator must first ask the other project's coordinator, read-only, before it asks a human; the rule is called WC-18 in the worker contract). This is the third round (branch `ironbelly/issue-725-r3`), which records a real check of what a coordinator actually reads, filed under issue 1091 (the follow-up that records the research points and that check).
- **State:** DONE-WAITING-TO-CLEAN-UP. Pull request 1338 (adds the third reading of that check) is merged and both issues are closed. One open point remains that the evidence file leaves to you (see the decision).
- **Evidence (verified):**
  - Last session activity: 2026-12-13 03:31 UTC (the build session was told another session was running the pull request and stayed idle).
  - Last commit: 2026-12-12, "docs(evidence): add Read 3 of the WC-18 real-prompt check, partly passed (#725, #1091)" (28a1b1f74).
  - Uncommitted changes: 10 untracked files under `.dev/issues/725/` (claim and summary notes, result file); the other 6 files of that folder are already on `integration`. No edits to tracked files.
  - Commits ahead of its remote: 0.
  - Pull request: 1338, MERGED 2026-12-13 03:31 UTC (an earlier round, pull request 1065, is named in `result.md`; I did not check its state). Issue 725 is CLOSED (updated 2026-12-11); issue 1091 is CLOSED.
  - Live worker or terminal: none.
- **Not verified:** No real coordinator was launched, so what a running coordinator does with the rule is unchecked (the evidence file says the same). I did not verify the installed contract file myself; I read the evidence file's account of it.
- **What the owner must decide (if anything):**
  1. Is the older wording of the rule in the installed copy acceptable? Background: the evidence file's third reading found the contract file the coordinator actually reads (`~/.claude/WORKER-CONTRACT.md`, dated 2026-12-08) now contains the rule, but its rule 1 and rule 5 use older wording than the source on `integration` (a later fix, issue 1302, changed them so the text no longer promises a way to find the other coordinator). The file also differs from the source in 33 lines. The evidence file says it does not decide this and a "Read 4" is waiting.
     - Yes (acceptable): the real-prompt check counts as met and nothing more is done.
     - No: the installed contract is refreshed from `integration`, then someone adds the fourth reading to the evidence file.
     Recommendation: No, refresh it, because the older wording tells coordinators to use a lookup route that a later issue deliberately removed as unreliable. (UNVERIFIED: how the installed copy gets refreshed, and when.)
- **Safe to delete the worktree?** Yes, after the archive step. Code and evidence are merged. Archive first because the `.dev/issues/725/` notes are untracked. If you choose "No" above, the pending fourth reading would be a new small change on a new branch, not in this worktree.

### issue-757 (/home/coder/workspaces/worktrees/IronClaude/issue-757)
- **What this work is for:** Issue 757 (run the coordinator's periodic status checks outside the chat session, with no AI model involved, and wake the coordinator only when something changed). The worktree produced the design and one early piece of the build.
- **State:** IDLE-OR-ABANDONED. The issue is still OPEN and this worktree has had no activity since 2026-12-11. Only part of the issue was built (pull request 1211, merged 2026-12-05); the wake-on-change part has no pull request yet. No worker is running.
- **Evidence (verified):**
  - Last session activity: 2026-12-11 01:52 UTC (the build session was told by the coordinator to stay idle after pull request 1211's fix).
  - Last commit: 2026-12-08, "Merge pull request #1257 from IronbellyOrg/ironbelly/issue-1118" (8ba750f63), a merge of other work into this branch. The worktree's own last change was 2026-12-04, "create latest.json by hard link so two first runs never detach an open tab (issue 757)" (27931c3a1).
  - Uncommitted changes: 5 entries. 4 are deleted tracked files (old sweep reports in `.dev/sweeps/`, 3,870 lines in all, recoverable from git) and 1 is the untracked `.dev/issues/757/` folder (266 files, none on `integration`, including `worker-brainstorm/`).
  - Commits ahead of its remote branch: git says 107 ahead, but the branch's current commit is already contained in `integration`, so those are merged-in commits, not new work.
  - Pull request: 1211, MERGED 2026-12-05 (writes `latest.json` in place and adds ask coverage to the sweep output). Issue 757 is OPEN; a closeout comment of 2026-12-05 lists 4 items still unbuilt: no per-tick report output and no model tokens on a quiet tick, waking the coordinator on a real change, a scheduled task that only does read-only checks, and the worker contract rules (WC-16 and "Liveness supervision") describing the new split.
  - Live worker or terminal: none.
- **Not verified:** Whether the Sweep Engine work (issue 1210, closed 2026-12-12, and its follow-ups 1324 and 1330) already covers any of the 4 unbuilt items. The design from this issue's brainstorm is on `integration` (36 files in `.dev/brainstorms/20261204-issue-757-sweep-outside-session/`). The chain map from issue 777 lists issue 757 as the open work for the "wake the coordinator" gap and says that gap has no design.
- **What the owner must decide (if anything):**
  1. Should issue 757 stay open as the place to build the wake-on-change step? Background: the issue is the only filed proposal for the coordinator wake; the issue 777 chain map (merged) ranks it second of five remaining gaps and says 11 other steps wait on that wake.
     - Yes (keep open): the coordinator plans the remaining 4 items next, checking first what the Sweep Engine already does.
     - No (close it): the wake-on-change step stays unbuilt and unfiled unless a new issue is opened.
     Recommendation: Yes, keep it open, because the 4 unbuilt items are still listed in its own closeout comment and the chain map treats it as a live blocker.
- **Safe to delete the worktree?** Not yet, and not before archiving. The code is merged, but `.dev/issues/757/` (266 untracked files, including the older brainstorm) exists only here. Deleting the worktree is safe once it is archived and you have answered the question above, since any further build would start from a fresh worktree off `integration`.

### issue-777 (/home/coder/workspaces/worktrees/IronClaude/issue-777)
- **What this work is for:** Issue 777 (too many manual steps to track per issue: map the whole chain from the issue watcher to the coordinator, from filing to merge, and decide what to automate). The deliverable is a 441-line map, `/home/coder/workspaces/worktrees/IronClaude/issue-777/docs/designs/issue-watcher-chain-map.md`, with 54 steps labelled automatic, manual by design or manual by gap.
- **State:** DONE-WAITING-TO-CLEAN-UP. The map is merged (pull request 1340) and the issue is closed. The map itself ends with three questions addressed to you that were not posted on the issue (see decisions).
- **Evidence (verified):**
  - Last session activity: 2026-12-13 05:18 UTC (the session reported pull request 1340 open, two Medium review findings fixed, both reviewers clean, all 6 checks passed). The log file was touched again at 14:30 but holds no later entries.
  - Last commit: 2026-12-13, "docs(designs): fix two map statements flagged in the PR review (issue 777)" (7297bea9f).
  - Uncommitted changes: 3 untracked folders and no edits to tracked files: the brainstorm folder `.dev/brainstorms/20261211-173532-watcher-coordinator-chain-map/` (not on `integration`), the issue notes folder (17 files, not on `integration`), and a review-record folder under `.dev/reflect/`.
  - Commits ahead of its remote: 0.
  - Pull request: 1340, MERGED 2026-12-13 12:38 UTC. Issue 777 is CLOSED.
  - Live worker or terminal: none.
- **Not verified:** The map's own claims; I only read its section headings, the "Proposed order" table and the "Open decisions" section. Whether you already answered the three questions elsewhere (the map says they are recorded in the pull request, not on the issue).
- **What the owner must decide (if anything):**
  1. Which of the five remaining manual gaps should be built first? Background: the map lists five steps still done by hand and proposes an order. Rank 1 is a stuck claim that waits for a person (issue 999 and two related issues); rank 2 is starting the coordinator's wake by hand (issue 757, above); then two steps that start the implement and plan-review stages unattended (issues 733 and 734, 733 needs your ruling because it replaces a person's plan approval with a review verdict); last, tracing a stuck claim across three records (no issue filed).
     - Yes (take the proposed order): 999 first, then 757.
     - No (say another order): the coordinator re-ranks.
     Recommendation: start with issue 757 instead of 999 if you want the whole chain to run end to end, because the map says 11 other steps wait on that wake; otherwise take the proposed order.
  2. Does the map stay at `docs/designs/issue-watcher-chain-map.md`, or move into the existing `docs/designs/issue-watcher.md`?
     - Stay: nothing changes.
     - Move: its content goes into a new section of the older file, without touching wording that a test pins.
     Recommendation: Stay, because the older file's wording is locked by a test, and a move buys nothing visible.
  3. When should the map be reviewed again? The map proposes after issues 773, 776, 770, 775 and 772 are built; it says that list is stale because 773 and 772 are already built and 770 is closed but only partly built.
     - After the five are built: the map is rechecked then.
     - Once, now: a refresh is done immediately.
     Recommendation: after the remaining ones (776, 775 and the wake in 757) are built, since a refresh now would find nothing new.
- **Safe to delete the worktree?** Yes, after the archive step. The map and its fixes are merged. Archive first because the brainstorm folder and `.dev/issues/777/` are untracked and exist only here.

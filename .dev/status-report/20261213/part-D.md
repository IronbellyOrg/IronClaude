# Part D: worktree status (issue-1271, issue-1272, issue-1285, issue-1302, issue-1319)

Date: 2026-12-13. Read-only investigation.

### issue-1271 (/home/coder/workspaces/worktrees/IronClaude/issue-1271)
- **What this work is for:** issue 1271 (a request for a free test that runs each shipped recurring job's real command in a fresh process, so a job that only works inside the author's own shell is caught before release).
- **State:** DONE-WAITING-TO-CLEAN-UP. The pull request that delivers it is merged and the issue is closed. The agent's last open question (whether it may stage `.dev/tasks`) is now moot because the change was committed and merged anyway.
- **Evidence (verified):**
  - Last session activity: 2026-12-12 02:44 UTC (last agent message about the work: 2026-12-11 20:15 UTC).
  - Last commit: 2026-12-11, "fix(lifecycle): describe the shipped matrix and count a zombie grandchild as dead (issue 1271)".
  - Uncommitted changes: 4 paths, all untracked (never added to git): `.dev/brainstorms/20261211-lifecycle-matrix-ask-relay/`, `.dev/issues/1271/`, and two `.dev/reflect/pre-designSpec-...` folders. Nothing is modified or staged.
  - Ahead of its remote branch: 0 (pushed, 0 behind).
  - Pull request 1310 (test(lifecycle): run each shipped recurring job's real command in a fresh process): MERGED 2026-12-11 22:05 UTC. Issue 1271 is CLOSED.
  - Live worker: none (`orca worktree ps` shows live:0, no terminal; no Claude process has this folder as its working directory).
  - Sweep ask that belongs here: id `ask1:be178677-b643-4676-8934-d9e3b8049cb0:rec:55cb86d3-0fd6-43ce-a86e-152c97cfb7a1#0`, 2 days 2 hours old. It asks: "Should I run `git add .dev/tasks` now (staging only)? A: yes. B: no, you stage and commit yourself." It is stale because the pull request already merged.
- **Not verified:** whether the sweep will drop that old ask on its own once the worktree is retired. The files in `.dev/issues/1271/` were not read in full.
- **What the owner must decide (if anything):** None. The sweep question about staging `.dev/tasks` needs no answer: the work was committed and merged afterwards. Recommendation: ignore it and let cleanup remove it.
- **Safe to delete the worktree?** Yes, but only after the standard archive step. The code is merged and pushed. The 4 untracked folders (issue notes, evaluation results, brainstorm, review records) exist only in this folder, because the repository keeps `.dev/issues/` out of git. Run `/sc:worktrees archive` first, then `retire --apply`, as the owner's earlier rule says.

### issue-1272 (/home/coder/workspaces/worktrees/IronClaude/issue-1272)
- **What this work is for:** issue 1272 (a proposal to require a "launch-context table" in specs, designs, plans and pull requests, so that a runtime id with no stated source is caught early instead of failing in a real launch). The run tested the proposal with two full evaluations and found most of it should not ship.
- **State:** BLOCKED-ON-OWNER (a small part is shipped, the rest needs a close-or-continue ruling). Only two checklist lines for the pull request template plus one test were merged. The issue is still open because the other acceptance items were judged not worth building. No agent is running.
- **Evidence (verified):**
  - Last session activity: 2026-12-13 04:30 UTC (file time). Last agent message I could read: 2026-12-12 14:18 UTC, saying Task 11 stopped because the owner's "scope go" (written permission, called O-1) was not recorded, so it waits for the owner.
  - Last commit: 2026-12-13, "docs(tasks): note how Tasks 8 and 9 read the owner go in the NO ADOPTION branch (issue 1272)".
  - Uncommitted changes: 4 paths, all untracked: `.dev/brainstorms/1272-launch-context-matrix/`, `.dev/issues/1272/` (holds the evaluation report), two `.dev/reflect/...` folders. Nothing modified or staged.
  - Ahead of its remote branch: 0.
  - Pull request 1337 (docs(pr-template): add the launch-contexts and real-host checklist lines): MERGED 2026-12-13 04:29 UTC. Its body says "Refs #1272" and "does not close the issue". Issue 1272 is OPEN; a closeout comment on 2026-12-13 04:30 UTC lists 4 acceptance items with no pull request yet.
  - Live worker: none (live:0, no terminal, no Claude process).
  - Sweep ask: id `ask1:7904f119-e0cf-4f88-b7a3-7c15aa7e3327:rec:0bf4328d-a5f6-4b05-810b-36b2f396de9e#0`, 1 day 8 hours old. It asks for the owner scope go for Task 11 (a new test module) and whether `make sync-dev` (the command that copies source files into the local `.claude/` folder) may run, otherwise the regression check stays red. Option (a): record the go and build a new plan for Tasks 11 and 12. Option (b): decline, and the issue stays "Refs" with the evaluation kit and report but no test module. The merged pull request body says Task 11 "was not built" and "nothing in the adopted change needs it", so option (b) was in effect taken.
- **Not verified:** who gave the final go to ship the small part (the pull request was merged by the owner's login; the pull request text says the owner chose it, but I did not find the owner's message). The follow-up issue the pull request mentions for the plan-gate wording problem: I did not find its number. Whether the agent's note on Tasks 8 and 9 (read as "no go needed in the no-adoption branch") was accepted by the owner.
- **What the owner must decide (if anything):**
  1. Close issue 1272, or keep it open? Background: the evaluation found the full proposal (launch-context text in brainstorm, design and plan gate) failed its own pre-set thresholds, so only the pull request checklist lines shipped (pull request 1337). Four acceptance items remain unbuilt on the issue.
     - Yes (close, comment that the rest is not adopted and why): the sweep ask goes away and the worktree can be retired.
     - No (keep open): the 4 items stay as a to-do and need a new plan; the old plan cannot be edited mid-run.
     - Recommendation: Yes, close it with a short comment, because the evaluation (not just opinion) says the rest should not ship, and the pull request already says so.
  2. Answer the sweep question about the scope go (O-1) and `make sync-dev`.
     - Yes (record the go): a new plan is built for the test module the evaluation did not want.
     - No (decline): nothing more is built; the question is closed.
     - Recommendation: No, to match what was actually merged; this also clears the sweep ask.
- **Safe to delete the worktree?** No, not yet. The evaluation report, scorer scripts and run results sit only in untracked `.dev/issues/1272/` and the brainstorm folder, and the pull request text says they are "saved with the worktree archive". Run `/sc:worktrees archive` after the owner rules on the issue, then retire. Branch commits are pushed.

### issue-1285 (/home/coder/workspaces/worktrees/IronClaude/issue-1285)
- **What this work is for:** issue 1285 (the plan for the "ask net" check, which finds questions agents left unanswered for the owner, needed four medium review findings folded in). The agent revised that plan and fixed the code so that old, unmatched transcripts no longer count as open questions, so the check can report "all clear".
- **State:** DONE-WAITING-TO-CLEAN-UP. Pull request merged, issue closed, working folder clean.
- **Evidence (verified):**
  - Last session activity: 2026-12-11 16:01 UTC.
  - Last commit: 2026-12-11, "fix(asks): leave stale unjoined transcripts out of ask coverage so the ask net can report all clear".
  - Uncommitted changes: 0.
  - Ahead of its remote branch: 0 (pushed, 0 behind).
  - Pull request 1300 (fix(asks): leave stale unjoined transcripts out of ask coverage so the ask net can report all clear): MERGED 2026-12-11 15:59 UTC. Issue 1285 is CLOSED (last updated 2026-12-11 16:30 UTC), no labels, no assignee.
  - Live worker: none (live:0, no terminal, no Claude process).
  - Sweep asks: none match this worktree (session id 80d2c94d-61fe-441a-8ffe-c56a0ac5f57a does not appear in the ask table).
  - There is no `.dev/issues/1285/` folder here, so there is no issue-summary or next-steps file to read.
- **Not verified:** nothing material. I read the issue, pull request, git state and the end of the session log.
- **What the owner must decide (if anything):** None.
- **Safe to delete the worktree?** Yes. No uncommitted files, nothing unpushed, branch contents merged. Use the archive-then-retire route for consistency.

### issue-1302 (/home/coder/workspaces/worktrees/IronClaude/issue-1302)
- **What this work is for:** issue 1302 (a bug follow-up to issue 1091: the written rule WC-18 told a coordinator agent to find the other project's coordinator through a route nobody had verified, and to wait for a reply). WC-18 is the rule in the worker contract about asking a human when no peer can be found.
- **State:** DONE-WAITING-TO-CLEAN-UP. The rule wording is fixed, a test pins the key phrase, the pull request is merged and the issue is closed.
- **Evidence (verified):**
  - Last session activity: 2026-12-13 04:35 UTC (two session files); the last readable messages are from 2026-12-12 around 03:26 to 03:45 UTC, after the review fix.
  - Last commit: 2026-12-12, "test(contract): pin 'or none can be identified' in the WC-18 human-fallback clause (issue 1302)".
  - Uncommitted changes: 4 paths, all untracked: `.dev/issues/1302/`, `.dev/reflect/pre-issueSummary-20261212013137/`, `.dev/troubleshoot/tests-pin-or-none-can-be-identified-20261212033253/`, and `docs/memory/reflect/deviation-patterns-issue-1302.md`. Nothing modified or staged.
  - Ahead of its remote branch: 0.
  - Pull request 1317 (docs(contract): WC-18 states no unverified peer discovery route or reply wait): MERGED 2026-12-12 03:45 UTC. Issue 1302 is CLOSED. Augment's one medium finding (no test for the new words) was fixed in the second commit; Codex found nothing.
  - Live worker: none (live:0, no terminal, no Claude process).
  - Sweep asks: none match this worktree.
- **Not verified:** whether `/sc:worktrees archive` copies the one untracked file outside `.dev/` (`docs/memory/reflect/deviation-patterns-issue-1302.md`, a note of how the work deviated from its plan). It is not in `origin/integration` (UNVERIFIED that anyone wants it kept).
- **What the owner must decide (if anything):** None.
- **Safe to delete the worktree?** Yes, after the archive step, because 4 untracked paths exist only here. The code is merged and pushed. If you do not care about the deviation note, you may skip checking it.

### issue-1319 (/home/coder/workspaces/worktrees/IronClaude/issue-1319)
- **What this work is for:** issue 1319 (a feature: when a generated task list fails its second review after a regeneration, fix it with a small surgical repair instead of regenerating the whole list again). It changes the routing code in `remediate.py`, the protocol text, the reviser agent and about 25 wording copies.
- **State:** IDLE-OR-ABANDONED (interrupted mid-build). The build run had finished only Task 1 of 20 when the session stopped, and nothing has happened for about 8 hours. There is no pull request and the branch was never pushed.
- **Evidence (verified):**
  - Last session activity: 2026-12-13 15:13 UTC (about 8 hours before this check at 23:27 UTC). The last log entries are a routine request being sent to the model, with no reply, no error and no question to the owner.
  - Last commit: 2026-12-12, "Merge pull request #1318 from IronbellyOrg/ironbelly/issue-1078" (the branch has no commit of its own yet; it is 34 commits behind `origin/integration`).
  - Uncommitted changes: 28 paths. 1 modified file (`tests/skills/test_workflow_remediation.py`, 443 lines added, 81 removed: the new failing tests of Task 1), about 15 staged files (archived and current task packages under `.dev/tasks/`), and untracked folders: `.dev/brainstorms/20261213-regen-surgical-fix/`, `.dev/issues/1319/`, three `.dev/reflect/` review folders, and `docs/memory/reflect/deviation-patterns-issue-1319.md`.
  - Ahead of its remote branch: not applicable, the branch has no remote copy ("no upstream configured").
  - Pull request: none. Issue 1319 is OPEN, assigned to the owner's login, label `issue-watch:trigger`.
  - Task plan: `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-082215` (20 tasks). The ledger `progress.md` shows only Task 1 complete (compliant; its tests are meant to fail first). Tasks 2 to 20 have not started.
  - Live worker: none (live:0, no terminal, no Claude process).
  - Sweep asks: none match this worktree.
- **Not verified:** why the session stopped (no error text found; possible causes are an app restart or a lost connection). Whether the plan still fits after 34 new commits on `integration`. I did not run the tests.
- **What the owner must decide (if anything):**
  1. Resume the build of issue 1319 or park it? Background: the plan was already reviewed and regenerated twice (this issue is itself about avoiding that), and one of 20 tasks is done; the unsaved work lives only in this folder.
     - Yes (resume): the coordinator starts a new agent in this worktree to continue from Task 2 using the existing ledger, after first merging the latest `integration` in.
     - No (park): the work stays on disk, unpushed, until someone picks it up.
     - Recommendation: Yes, resume, because the plan passed review and only 1 of 20 tasks is done, so little is lost and the interruption looks accidental. Also have the agent commit and push the work on a branch so it is no longer only on this machine.
- **Safe to delete the worktree?** No. It has uncommitted test changes, staged task packages, untracked planning and review folders, an unpushed branch with no remote copy, and 19 unfinished tasks.

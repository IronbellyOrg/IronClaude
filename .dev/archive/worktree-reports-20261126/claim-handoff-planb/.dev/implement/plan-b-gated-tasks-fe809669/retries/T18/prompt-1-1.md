b02eda1c70617df86e6a89fd79af7e0d83daa460
Review one task for spec compliance.

Task brief: ## Task 18: Update the setup runbook for the coordinator precondition

Depends on: Task 8, Task 20

Edit `docs/designs/issue-watcher-setup.md`: section 6 (setup order for each issue) gains the step that a coordinator must be running before the cron entry of section 8.7 is installed, because nothing starts while it is down; section 8.5 (the live-test record) gains the preconditions of Task 8 and the guard-loss acceptance; the owner-acceptance paragraph near line 629 on origin/master is extended to say that the first session is the claim and the second is a worker with no guard. The existing line that says the claim now starts a second agent is revised.

Start condition: can be drafted after the gate on the rebased base; the pull request is merged with Task 11 (a merge order, not an item dependency).

The exact new phrase is `a coordinator must be running before the cron entry`.

Acceptance criteria:
- T18.AC1: Sections 6, 8.5 and the acceptance paragraph carry the new text, each pointing at docs/designs/issue-pipeline-fu1.md.
- T18.AC2: `grep -cF "a coordinator must be running before the cron entry" docs/designs/issue-watcher-setup.md` prints 0 before the edit and 1 or more after (checked 2026-11-15: 0 today).
- T18.AC3: `grep -F "second agent" docs/designs/issue-watcher-setup.md | grep -vc "superseded"` prints 1 before the edit (checked 2026-11-15) and 0 after, so every remaining `second agent` line is marked superseded or reworded.
Global constraints: 
- Plan only. This is Plan B of two; Plan A (package `TASK-WF-planDecision6BFo-20261114-174909`) holds Tasks 16, 1, 2, 8, 3 to 7 and 19. The owner decisions are answered in Plan A Task 19; what stays open are facts the first live test must measure (Plan A Task 8). Task numbers are stable across both plans, so they are not contiguous here.
- File order is the gate. `/sc:implement` runs items in file order and ignores `Depends on` and `Start condition` text, so Task 20 (the owner-run gate: the first live test run and recorded in docs/designs/issue-pipeline-fu1.md) comes first and no later item runs before the owner has recorded it. This file has no managed-plan front matter on purpose, so `/sc:implement` cannot run it as a managed plan; run it only on the owner's separate go (it is already in its own package, so Plan A's archive does not touch it). A `Depends on` line names only a task earlier in this file or a task of Plan A. No push, PR, GitHub write or Orca write verb is authorized by this plan.
- Rebase first. This plan was written on base 0406ef5b0. origin/master is now d4d1662a8 and already holds PR #539 (sweep) and PR #548 (the D2 "claim-only" superseded note in docs/designs/issue-watcher.md). Every task below starts from a worktree based on current origin/master.
- Evidence for every factual claim is in ./artifacts/validation.md (read-only measurements, file and line citations, and what is UNVERIFIED). Real code locations are in ./artifacts/codegraph-grounding.md.
- Chosen claim-side change: B1b, the watcher claims with `--pipeline none` and the coordinator runs the existing `orca_worktree.py worktree` step, then `worker-start --worktree path:<that worktree>`. The owner confirmed it on 2026-11-14 and again on 2026-11-15 (Q35 = B1b; the first reply wrote "Q53 b1b" next to "2. Approved", read as Q35). B2, a new claim level, is not built.
- Owner answers: see Plan A Task 19.
- Owner decision Q34 (2026-11-14): the plan-writing worker runs without the launch-level guard (G1) for ONE test issue only. The written acceptance must cover the loss of the guard itself (no block on commit, push, merge, GitHub writes or /sc:implement), the owner writes that issue's text, and it is not stretched from the Decision 1 acceptance of permission checks off. Before any other issue runs through this flow, the guard is changed (G2, Tasks 13 to 15 of this file).
- Accepted earlier and carried here: only the coordinator tells the worker to proceed; one person-opened coordinator owns all watcher-claimed issues on this host with a lock per issue; nothing starts while the coordinator is down; one grant row per pipeline issue; one GitHub login on this host means an agent could apply the approval label or post the approval comment (Decision 4, accepted).
- New code goes in a new package `src/superclaude/cli/issue_pipeline/` and tests in `tests/issue_pipeline/`. The tests in tests/issue_watch/test_module_boundaries.py pin what each issue_watch module may import, and tests/issue_watch/test_no_text.py forbids a gh call that asks for comment text, so issue_pipeline imports from issue_watch and never the reverse.
- Never edit `.claude/` mirrors; edit `src/superclaude/` and run `make sync-dev`. Always stage `.dev/tasks` and the `src/` changes, never `.claude/`; commit only when the owner asks.
- The merged requirements file in the brainstorm folder is not edited by any task; Plan A Task 19 writes the change list for it inside this package.
- Every command is run with `uv run`.
Start sha: b02eda1c70617df86e6a89fd79af7e0d83daa460
Diff against the start snapshot (git diff b02eda1c70617df86e6a89fd79af7e0d83daa460 516864ace531d17c41e49ed2da42fdf3ea83e1fa, .dev/implement excluded; new files are shown whole). Codegraph context: index_state: fresh, checked_at: 2026-11-17T05:53:42Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb; call codegraph only when index_state: fresh, never to widen scope. Q2b: documentation only; the before and after grep counts are in .dev/tasks/to-do/TASK-WF-planDecision6BFo-20261114-174909-planB/artifacts/t18-grep-before.txt.
diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index 1e1a0bf49..1db5fbea3 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -167,6 +167,8 @@ Do not edit the issue after you re-approve it (section 6).
 
 ## 6. Setup order for each issue
 
+**First, a coordinator.** The watcher's claim runs `--pipeline none`: it assigns the issue, posts its comments and stops, and a person-opened coordinator starts the plan-writing worker. Nothing starts for a claimed issue while the coordinator is down, so a coordinator must be running before the cron entry of section 8.7 is installed and before you approve any issue. The coordinator's rules are in `src/superclaude/core/WORKER-CONTRACT.md` (section 4, "Issue pipeline duties"); the first live test and its record are in `docs/designs/issue-pipeline-fu1.md`.
+
 For each open issue you want the watcher to pick up, do these three steps in this order. The order matters because the approval has to be later than the trigger.
 
 1. Assign the issue to the owner, which means the GitHub login the watcher runs as, and nobody else. The watcher accepts an issue only when the assignee set is exactly that one login. An issue with no assignee is skipped as `unassigned`; one with any other assignee, alone or in addition, is skipped as `assigned_other`.
@@ -269,6 +271,8 @@ Wire up the alert of section 12. No real cycle has completed yet, so `status` ex
 
 The live test (follow-up FU-1, section 14) must have passed, and its record `docs/designs/issue-watcher-live-test.md` must be committed. You write that file; the implementation does not.
 
+The coordinator handoff has its own first live test, run by you and recorded in `docs/designs/issue-pipeline-fu1.md` (one `RECORDED:` line for each of the preconditions a to k, and the line `RUN BY OWNER:`). It needs: a separate live-test grant for the one test issue, a reachable Orca, a named owner of the watcher worktree, and your written acceptance for that one issue, which must cover the loss of the launch-level guard itself (the worker runs with no block on commit, push, merge, GitHub writes or `/sc:implement`; you write that issue's text). Before any other issue runs through the flow, the guard is changed for a bound worker (`docs/designs/issue-pipeline-guard-g2.md`).
+
 ### 8.6 Set enabled
 
 Only now change `"enabled": false` to `"enabled": true` in the configuration file:
@@ -568,7 +572,7 @@ These rules hold from the moment `enabled` is `true`:
 - **Run one enabled workspace per GitHub login** (OD-8 of the design). The local record cannot see another workspace, so two enabled workspaces on one login could launch the same issue twice. Every audit line carries `host`, so a double enablement shows up as lines from two hosts for one `login`. Every workspace also multiplies the GitHub calls. By the design's proposed figures, one workspace makes 2 calls in an idle cycle (24 an hour, 0.48% of the 5,000-an-hour limit) and at most 37 in a busy one.
 - **Leave an approved issue alone.** Any edit to the title or body, or a comment by someone other than the watcher's login, made at or after the approval time makes the issue `edited_after_approval`, and anyone who can comment can cause that (risk R17). The issue waits until you apply the approval label again: remove it, wait a few seconds, and add it back as one of the approvers (section 5).
 - **Change the approvers file deliberately.** It is the only list of who can approve. After each edit, run `check-config` and compare the modification time and the count with your notes (section 3; risk R10).
-- **Expect sessions to stay open.** A launched session runs until it ends (risk R7 of the design). The watcher starts at most one session per cycle and at most 6 in 24 hours, so look at the open sessions now and then. Since 2026-11-14 each of those claim sessions also starts a second agent in worktree `issue-<N>` (the claim's default `worktree` level). Risk to monitor: the watcher's caps count only its own launches, not these second agents, so the number of open sessions can be higher than the caps suggest.
+- **Expect sessions to stay open.** A launched session runs until it ends (risk R7 of the design). The watcher starts at most one session per cycle and at most 6 in 24 hours, so look at the open sessions now and then. Since 2026-11-17 each of those claim sessions ends after its comments (`--pipeline none`) and the coordinator, not the watcher, starts the worker in worktree `issue-<N>` (before that date the claim started a governed agent of its own at the default `worktree` level, superseded). Risk to monitor: the watcher's caps count only its own launches, not the workers a coordinator starts, so the number of open sessions can be higher than the caps suggest (see `docs/designs/issue-pipeline-fu1.md`).
 - **Check `status` regularly.** It lists `stale` entries (section 11) and shows the day cap used.
 
 To remove the trigger label from a claimed issue (42 here):
@@ -626,7 +630,7 @@ The launch command carries no permission flag; a test pins it to its 12 elements
 
 - **Default: no override.** Do not add a permission flag or a default argument to the launch.
 - **A bypass mode needs your written acceptance.** Any mode that skips permission prompts is allowed only after you have accepted the risk in writing. This runbook suggests recording that acceptance in the live-test record.
-- **Owner acceptance recorded 2026-11-14.** The owner's written words: "Yes, first test session runs with permission checks off". It names the first test session only. The claim now starts a second agent (design decision D2, superseded 2026-11-14); whether this acceptance also covers that second agent is not confirmed, so it is not assumed to.
+- **Owner acceptance recorded 2026-11-14.** The owner's written words: "Yes, first test session runs with permission checks off". It names the first test session only. Since 2026-11-17 the first session is the claim, which ends after its comments (design decision D2, superseded 2026-11-14 and again 2026-11-17), and the second session is a worker the coordinator starts, with no launch-level guard for the one test issue (owner decision Q34, guard G1). This acceptance is not assumed to cover that worker or the loss of the guard: record your written acceptance for both in `docs/designs/issue-pipeline-fu1.md` before the live test, and see section 8.5.
 - **Record the mode you saw.** Owner check: the design asks to trace whether Orca applies its own default arguments to a launched agent (follow-up FU-6). Read the mode off the session in the live test and do not assume it.
 - **Do not add a second approver before FU-6.** Per-actor permission checks inside the launched session are not built.
 
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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

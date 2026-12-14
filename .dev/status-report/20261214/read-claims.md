# Read-only report: the 7 claims the coordinator cannot read a level for

Date: 2026-12-14. Written by a read-only reader. Nothing was changed except this file.
Repo: IronbellyOrg/IronClaude. Claim checkout: /home/coder/workspaces/worktrees/IronClaude/Coordinator.

Issues covered: 718, 773, 818, 890, 954, 1102, 1108.

## Why the coordinator's list says "level-unknown" (applies to all seven)

"Level" is how far the launched agent was allowed to go (none, worktree, or full). "Stage" is which kind of work it started with (spec, plan, debug and so on). The coordinator's read-only list (`superclaude issue-pipeline pending-list`) works the pair out in three steps, in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/discover.py` lines 121 to 147:

1. The watcher's own record of the claim (`dispatch.json`) holds a launch prompt. For all seven the field `launch_prompt` is null.
2. The watcher's file of kept claim lines (`launch-prompts.json`) holds a line for the issue. It holds 30 other issues, and none of these seven.
3. It reads `next-steps.md` from the claim's own folder, found through the record's `launch_cwd` (the folder the claim was launched from). For all seven `launch_cwd` is null, so the reader treats the file as missing and reports "level-unknown" (lines 141 to 143).

So the answer is on disk for every one of them; the list just cannot find it because the watcher record has no launch folder and no prompt. All seven watcher records are in state `claimed`, with `launches: 0`, and none has a launch folder. Watcher state folder: /home/coder/.local/state/superclaude/issue-watch/IronClaude/.

Common facts, checked for all seven:

- `claim-status` for each: state closed, live Project status Done, approval accepted, assignee own.
- No worktree folder exists for any of them under /home/coder/workspaces/worktrees/IronClaude/ (checked by folder name), and `orca worktree ps` shows none of them.
- No pull request is open for any of them.

## Per-issue sections

### Issue 718 (the dashboard and report-views issue: four report features, labelled D1 to D4, left over from design issue 655)

- GitHub: CLOSED on 2026-12-02 as not planned, by the owner's decision (closing comment by ironbelly). Live Project status: Done. Labels: enhancement, issue-watch:trigger.
- Stage and level: stage `spec`, level `full` (full means the agent runs every step to the last one, and makes no commit or push unless `--submit` is passed; here it was not passed).
  - Found in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/718/next-steps.md lines 7 and 8 ("Stage: spec", "Level: full").
  - Confirmed in .dev/issues/718/worktree.json (launch level full, submit false, launched 2026-12-01T08:25:57Z) and in launch-prompt.md lines 11 and 13.
  - Why the list cannot read it: the watcher record has `launch_prompt` null and `launch_cwd` null, and no kept line exists in launch-prompts.json (see the common section).
- Work: a worker ran. .dev/issues/718/result.md says `outcome: succeeded`, `pull_request: none`, with brainstorm files under .dev/brainstorms/20261201-082600-issue-718-report-views/. The worktree (/home/coder/workspaces/worktrees/IronClaude/issue-718) is gone. No pull request names this issue (the one search hit, #729, is unrelated).
- Note: claim-status says `edited_since_approval: yes` (the issue text changed after the owner's approval); harmless now that it is closed.
- Recommendation: nothing to do. The issue is closed as not planned and the Project says Done.

### Issue 773 (let `/sc:issue` set an issue up for the watcher: assign it, label it, set Project Status and Pipeline, but leave the Approved field to the approver)

- GitHub: CLOSED on 2026-12-08. Live Project status: Done. The closing comment says pull request 1236 merged and checks the five acceptance items.
- Stage and level: stage `spec`, level `full --submit` (full, plus permission to commit, push and open a pull request).
  - Found in .dev/issues/773/next-steps.md lines 6 and 7; worktree.json (full, submit true, 2026-12-04T05:42:18Z); launch-prompt.md line 20.
  - Unreadable by the list for the common reason: null `launch_prompt`, null `launch_cwd`, no kept line.
- Work: merged pull requests 1203 (adds `/sc:issue --prepare`, merged 2026-12-04) and 1236 (a follow-up fix, merged 2026-12-08). No result.md in the claim folder. Worktree gone.
- Recommendation: nothing to do. Finished.

### Issue 818 (issue watcher step W10: record the permission mode of sessions the watcher launches, and the second-approver question)

- GitHub: CLOSED on 2026-12-03 on the owner's acceptance of the live-test record, with the live-evidence requirement waived for three rows nobody observed (stated in the last comment). Live Project status: Done.
- Stage and level: stage `spec`, level `full --submit`.
  - Found in .dev/issues/818/next-steps.md lines 6 and 7; worktree.json (full, submit true, 2026-12-01T08:19:28Z); launch-prompt.md line 20.
  - Unreadable by the list for the common reason.
- Work: .dev/issues/818/result.md says `outcome: succeeded`, `pull_request: 1016`. Pull requests 1016, 1027 and 1061 are all merged. owner-grant.md records the owner's later "yes" steps (second-approver rule dropped, a follow-up session on branch ironbelly/issue-818-w10b). Worktree gone.
- Note: claim-status says `edited_since_approval: yes` (the owner amended the issue body on 2026-12-02).
- Recommendation: nothing to do. Finished and closed.

### Issue 890 (bug: the severity test reports blocking recall too high, and the joint report cannot be rebuilt; evidence from pull request 886)

- GitHub: CLOSED on 2026-12-03 by the owner's decision given in chat. The last comment says pull request 1052 fixed everything except restating the archived figures, which the owner declined on 2026-12-02, so that one criterion is recorded as declined, not met. Live Project status: Done.
- Stage and level: stage `debug` (`/sc:troubleshoot --fix`), level `full --submit`.
  - Found in .dev/issues/890/next-steps.md lines 8 and 9; worktree.json (full, submit true, 2026-12-01T08:27:36Z); launch-prompt.md line 20.
  - Unreadable by the list for the common reason.
- Work: merged pull requests 1014 (plan), 1033 (mark reference files local-only) and 1052 (the code fix). No result.md in the claim folder. Worktree gone (including the follow-up branch ironbelly/issue-890-impl named in owner-grant.md).
- Recommendation: nothing to do. Closed on purpose with one declined item; do not reopen without the owner.

### Issue 954 (feature: `superclaude contract keep`, which saves each worker's return contract before its worktree is removed)

- GitHub: CLOSED on 2026-12-08. Live Project status: Done. The last comment says pull requests 1207 (the feature) and 1244 (the live-run record) are merged and the live run happened.
- Stage and level: stage `plan` (stops at the tasklist package, never implements), level `full --submit`.
  - Found in .dev/issues/954/next-steps.md lines 6 and 7; worktree.json (full, submit true, 2026-12-04T05:36:09Z); launch-prompt.md ("Stage: plan").
  - Unreadable by the list for the common reason.
- Work: merged pull requests 1200 (reviewed plan), 1207 (feature) and 1244 (live-run evidence). No result.md. Worktree gone.
- Recommendation: nothing to do. Finished.

### Issue 1102 (feature: `/sc:pr-submit` automatic review repair rounds, default raised from 2 to 4 and hard cap from 5 to 6)

- GitHub: CLOSED on 2026-12-08. Live Project status: Done. The closing comment says pull request 1249 added the recorded live run and all four acceptance criteria are delivered.
- Stage and level: stage `plan`, level `full --submit`.
  - Found in .dev/issues/1102/next-steps.md lines 6 and 7; worktree.json (full, submit true, 2026-12-04T05:38:00Z); launch-prompt.md ("Stage: plan").
  - Unreadable by the list for the common reason.
- Work: merged pull requests 1197 (plan), 1202 (the feature) and 1249 (live run record). Two disposable test pull requests (1239 and 1243, titled "DO NOT MERGE") are closed, not merged, as intended. No result.md. Worktree gone.
- Recommendation: nothing to do. Finished.

### Issue 1108 (bug: seven Medium review findings left open when pull request 1107, the "route floor" check for `/sc:issue --claim`, merged)

- GitHub: CLOSED on 2026-12-04. Live Project status: Done. The closing comment says pull request 1199 merged and every one of the seven findings is fixed or closed with a stated reason.
- Stage and level: stage `spec` (`/sc:design`), level `full --submit`.
  - Found in .dev/issues/1108/next-steps.md lines 6 and 7; worktree.json (full, submit true, 2026-12-04T05:37:12Z); launch-prompt.md ("Stage: spec").
  - Unreadable by the list for the common reason.
- Work: merged pull request 1199. No result.md. Worktree gone.
- Recommendation: nothing to do. Finished.

## Summary table

| Issue | What it is | GitHub / Project | Stage | Level | Work found | Recommendation |
|---|---|---|---|---|---|---|
| 718 | dashboard and report views (D1 to D4) | closed as not planned 2026-12-02 / Done | spec | full | result.md succeeded, no PR, worktree gone | Nothing to do |
| 773 | `/sc:issue --prepare` for the watcher | closed 2026-12-08 / Done | spec | full --submit | PRs 1203 and 1236 merged, worktree gone | Nothing to do |
| 818 | watcher W10 permission modes | closed 2026-12-03 / Done | spec | full --submit | PRs 1016, 1027, 1061 merged, result.md succeeded | Nothing to do |
| 890 | severity-test blocking recall | closed 2026-12-03 / Done | debug | full --submit | PRs 1014, 1033, 1052 merged, one item declined by owner | Nothing to do |
| 954 | `contract keep` | closed 2026-12-08 / Done | plan | full --submit | PRs 1200, 1207, 1244 merged | Nothing to do |
| 1102 | pr-submit repair rounds 2 to 4 | closed 2026-12-08 / Done | plan | full --submit | PRs 1197, 1202, 1249 merged | Nothing to do |
| 1108 | route floor follow-ups | closed 2026-12-04 / Done | spec | full --submit | PR 1199 merged | Nothing to do |

Overall: all seven are finished and closed, so no owner choice of level or stage is needed and nothing should be started. The "level-unknown" word is a stale-record effect: each watcher record is still in state `claimed` with no launch prompt and no launch folder, so the list reads them as unreadable even though their issues are closed. Whether to clear or retire those seven watcher records, or to make the list skip closed issues, is a change I did not make and did not look for a verb for; it is the coordinator's or owner's call.

# Issue 789: the report-skill restore decision (FR-45, FR-46, FR-48)

Written 2026-12-03. Read-only research, nothing written to GitHub. Repo IronbellyOrg/IronClaude.

## 1. The short answer

The review says issue 789 is blocked by "the report-skill restore decision". That decision has, in effect, already been made. The owner closed issue 720 (restore the work report skill) as not planned on 2026-12-02, and closed issue 795 (the report entry writer) as not planned the same day. What is left undone is the clean-up in 789 itself. Its body still carries the entry line (S05-F18) and a "needs the restore decision first" warning, while the parent issue 716 already says that line "was removed". So the blocker is a text edit to 789, not a question that still needs an answer.

My recommendation: drop the entry line, keep the hash test and the re-read test, and edit the 789 body to say so. Reasons are in section 6.

## 2. What the work report skill is, and what happened to it

- The skill is called `agent-work-report`. It was a tool that built a daily report page of what each person and agent was doing. It also had a second half, the "living report": one small entry file per held (claimed) issue, holding the assignee, links to the sessions, a last-update time and a few model-written fields (`recommend`, `how`, `suggested`).
- Clay's pull request 684 moved the skill into IronClaude and merged on 2026-11-20 about 2.5 hours after opening, with no owner review on GitHub.
- Clay's own pull request 700 then rolled it off master the same day (also self-merged, no owner review). The code survives on the branch `clayphi/archive-orchestrator-655-20261120` (commit `d7d645ddd`) and on the tag `archive/pr-684-agent-work-report`.
- On 2026-11-21 the owner asked for a structured debate on restoring it, and decided in chat: do not restore now, tag the archive, and file issue 720 with instructions for a trimmed and fixed restore later. The page server in the skill also has an unfixed security finding (issue 719).
- On 2026-11-22 the owner parked the work (comment on issue 716): items C8 (the report-entry line) and C14 (the entry content) wait until the owner asks for a daily report page, or until the entry writer stage (S15c) starts.
- On 2026-12-02 issue 720 was closed NOT_PLANNED (04:59 UTC) and issue 795 (C14) was closed NOT_PLANNED, citing owner ruling R38 (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` line 64: the "living work report" is not adopted). Issue 718 (dashboard and report views) was closed the same day. Issue 1088 records the owner's chat decision of 2026-12-02 to drop the entry step from `/sc:closeout` too.
- Result: the skill is not on master, will not be restored, and the command `superclaude orchestrator report-entry` will not be built.

## 3. What FR-45, FR-46 and FR-48 require

They are rows in the coordinator plan, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (lines 256 to 259 of the origin/integration copy). All three are changes to the report skill:

- FR-45: make the report read session transcripts for the sweep's session ids, plus every not-done session of the previous report even if its worktree is gone; keep its own session map until a live side by side run shows parity; write `read: false` when Orca is down.
- FR-46: remove person-specific settings from the report (`"person": "clayphi"`), make the state path per user, and store only `session_id` in entry files (not links).
- FR-48: make `report-entry` the only writer of an entry file.

SPEC Appendix B (line 778) says these three are "blocked until the skill is restored (they stay requirements)". SPEC line 786 (action B.3.1) states the two branches: restore the skill, or "FR-45, FR-46 and FR-48 are dropped or rewritten against a new report skill". Issue 720 closing as not planned is the "No" branch. So the three rows are dropped, or would need a brand new report skill, which nobody has proposed.

## 4. What issue 789 needs from this decision

Issue 789 (C8) has three parts. Only one touches the report:

1. At handoff, store the sha256 of the issue body in the per-issue state file (`body_sha`), with a test that a changed body gives a different value. Not affected.
2. Each status pass, re-read the issue and mark closed, reassigned or edited cases, taking the escalation path. Not affected. (`claim_status.py` already reads most of this, per the classify file.)
3. S05-F18: when a login other than the owner edits a claimed issue, add exactly one line to that issue's work report entry, with no escalation and no state change. This is the only part that needs a report entry, and there is no entry file to write into.

The current 789 body also contradicts itself. The S05-F18 test says an edit by another login gives one entry line, no escalation and no state change. The last "also" line says an edited issue is marked in the per-issue file and takes the escalation path. Both cannot hold. Dropping S05-F18 removes the conflict.

Facts on the live issue text, read 2026-12-03: 789 was last updated 2026-12-02T20:51:26Z. Its body still has the S05-F18 line and the "needs the report-skill restore decision first" warning. The body of issue 716 (edited 2026-12-02) says "the report-entry line of item C8 (S05-F18) was removed", and its C8 heading lists only rows S02-F16 and S08-F8. So 716 and 789 disagree. The classify file `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/open-issue-review-20261203/classify/789.md` still lists the S05-F18 criterion and the blocker. No relevance file exists for 789.

## 5. The options

### Option A: restore the skill
- What it does: bring `agent-work-report` back from the archive tag, trimmed and fixed (no Clay config, per-user state path, side effects off, the 719 server fixes), then build `report-entry` and write the entry line.
- Cost: issue 720's own estimate is 12 to 20 hours of builder and review time plus 2 to 3 hours of owner time for the full restore, or 10 to 18 hours for a trimmed daily core (an estimate from line counts, not a trial). Plus the `report-entry` command and its group, which 795 would have built.
- Risk: it reverses two closures made on 2026-12-02 and ruling R38. It pins an entry format the plan means to change (FR-46, FR-80). All for one line in one entry file.
- Verdict: not worth it for 789 alone, and against the owner's recent rulings.

### Option B: replace the entry with another record
- B1, the adoption row: the per-issue file `issues/<repo-key>__<N>.json` (SPEC FR-29, the one adoption record) already exists in the plan. The coordinator could set a field there, for example "edited by another login, seen at <time>". This costs almost nothing, because part 2 of 789 already says to mark edited cases "in the per-issue file". It is in effect already inside 789 and needs no new work.
- B2, an issue comment: the coordinator posts one line on the issue. It breaks the plan's rule that the poll cycle writes nothing to GitHub (SPEC FR-82, NG-2, quoted in the 789 body), and it adds a second place that records the same fact. Not recommended.
- Risk of B in general: it turns S05-F18 ("one line in the report entry") into a different feature, and needs an owner ruling that such a record is wanted at all.

### Option C: drop the entry line, keep only the hash test and the re-read
- What it does: delete S05-F18, its test and its "Watch out" line from 789. Keep the `body_sha` test and the three-case re-read test, where the edited case is recorded in the per-issue file and takes the escalation path.
- Cost: an edit to the 789 body, about 15 minutes. No code.
- Risk: a person is not told in a report that someone else edited a claimed issue. But there is no report to tell them in, and the escalation path from part 2 still surfaces the edit.
- This matches what 716 already says, the 795, 720 and 718 closings, and the owner's decision for closeout in 1088.

## 6. Recommendation

Option C. The owner has already answered the question in substance: do not restore (720), do not build the entry writer (795), do not adopt the living report (R38), drop the entry step in closeout (1088). Keeping an entry line in 789 would mean restoring the whole skill for one line. The edit signal is not lost, because the re-read part already records the edited case in the per-issue file and escalates.

Concrete steps if the owner agrees (the owner gives the go in chat, then an agent edits 789):
1. Remove the S05-F18 sentence, its "also" test line, and its research and Watch out lines from the 789 body. Mark it dropped with the date and the reason.
2. In the 789 item heading, change the row list to match 716: rows S02-F16 and S08-F8.
3. Remove "the report-skill restore decision" from the blocker line and the S05-F18 criterion in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/open-issue-review-20261203/classify/789.md`. 789 is then blocked only by 782 and 791 (C1 and C10), and by 788 for the state file, as the classify file says.
4. Record FR-45, FR-46 and FR-48 as dropped in the plan, since 720 is closed (SPEC line 786 says "dropped or rewritten"). That plan edit is outside 789 and can wait.

## 7. Related issues

- 795 (C14, report entry writer): closed not planned 2026-12-02. Its own analysis noted that 789's entry-line test and 795's "exactly one write per milestone" test could not both pass.
- 720 (restore the skill): closed not planned 2026-12-02. Issue 719 (page server safety) gated it.
- 716 (parent): its body already says S05-F18 was removed; 789's body was not updated to match.
- 718 (report views): closed not planned; D1 to D4 dropped.
- 1088 (closeout entry step): open; owner decided 2026-12-02 to drop the step; no code yet.
- 782 (C1, skill layout) and 791 (C10, hourly status pass): real blockers for the status-pass part of 789. 791 says the hourly pass is 789's trigger, so the two should be built together or one of them should own the pass. Both open.
- 799 (C18, hand-back rounds): its body says "one escalation line in the issue's entry" for failed hand-back stops, the same dead entry, so it needs the same answer. A separate stub exists at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/open-issue-review-20261203/decisions/799-entry-line-wording.md`.
- 800 (C19, settle the worker's terminal): does not use a report entry; not affected.
- 793 (C12) is named by the 795 analysis as also writing entry lines; I did not re-read it.
- 716 itself holds the build order; 782, 787, 788, 791 are the neighbours that decide when 789 can start.

## 8. UNVERIFIED

- Whether the owner personally ruled on S05-F18, or whether the 716 edit that removed it was made by an agent after the 795 closing. The 716 edit was made with the `ironbelly` account, which both the owner and agents use. The owner's chat rulings are not visible to me.
- Whether any other open issue (788, 801, 808, 793) means the report entry when it says "entry". The 795 analysis marked this UNVERIFIED and I did not re-check it.
- The 720 cost estimates come from that issue's judge, not from a trial.
- SPEC line numbers are from the origin/integration copy after `git fetch`.
- I did not run the code. The "No such command orchestrator" result comes from the 795 analysis, not from my own run.

## 9. Files read

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/open-issue-review-20261203/classify/789.md`
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/analysis/795-relevancy/REPORT.md`
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (origin/integration copy)
- GitHub issues 789, 795, 782, 791, 716, 720, 718, 799, 800, 1088 (bodies and comments)

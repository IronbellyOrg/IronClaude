model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Not missed. The last review marks it met (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/review-3.md:10`). | None. Keep the read records as they are. |
| T2.AC2 | Not missed (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/review-3.md:11`). | None. The ledger rows for lines 50 and 57 of the command file stay P-14, and lines 14 and 58 stay P-13. No new dispositions file is needed. |
| T2.AC3 | Not missed (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/review-3.md:12`). | Restore the table unchanged. The iteration-plan row stays "P-13, P-14" (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/attempt-3.diff:42`). |
| T2.AC4 | Marked met (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/review-3.md:13`), but the blocker starts here. P-14 took its step from the command's general rule about "each wait" (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/attempt-3.diff:206`; `/home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/iteration-plan.md:57`). That rule covers every wait, so the entry took in P-13's approval stop as well (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/attempt-3.diff:208`). | Make P-14 cite the line that states its one stop: `/home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md:11`. |
| T2.AC5 | Marked met (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/review-3.md:14`). The fields were present, but P-14's described two stops, which is the blocking finding (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/review-3.md:16`). | Rewrite all of P-14's fields for the single stop. Keep ids P-1 to P-33. |
| T2.AC6 | Marked met, but the reviewer could not run the check (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/review-3.md:15`). | Change nothing in those folders. Run the command and give its output to the reviewer. |

differs-by: P-14 is defined by one concrete stop, a plan review that still has a blocking finding, and cites the line that states it. Every earlier attempt defined P-14 by the command file's general rule about all waits.

steps:
1. After the revert, restore the added lines of `/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/attempt-3.diff:12-401` word for word, without the leading `+`. `git apply` on that file from the repository root should do it; if it fails, copy the lines. Then change only what steps 2 and 3 name.

2. Replace the whole P-14 entry (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/attempt-3.diff:203-211`) with this text:

   ```
   ### P-14: a plan review that still has a blocking finding

   - Command: `/sc:iteration-plan`.
   - File and step: `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md`, "Wave 9: The plan review", line 11. The command file holds only the general rule that a wait ends with one line that starts `DECISION NEEDED:` (`src/superclaude/commands/iteration-plan.md`, "Boundaries", line 57, also line 50). The approval of a finished plan is a separate stop, entry P-13, and is not counted here.
   - What is asked: a fresh reviewer checks the plan before the approval brief is built. When a finding that blocks the plan is still open after the one repeat check, the run waits for the approver to choose: change the plan, which starts a new review, or leave it unapproved (`src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json`, line 105).
   - Kind of answer: something only the owner (here the approver) may settle. Line 11 says "only the approver decides".
   - Gain: each finding already carries a quote from the plan, a claim and evidence (`src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md`, line 6), so Decide could weigh it and recommend whether to change the plan.
   - Cost: one model run at a stop that comes only after a failed repeat check, for an answer that stays the approver's.
   - Decide setting: the basic setting, as advice only.
   ```

3. Remove the same kind of overlap between P-24 and P-25. Both now include a target the person never gave (`/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/attempt-3.diff:307` and `/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T2/attempt-3.diff:317`). The source separates a target that is absent from one that must exist and be long enough (`/home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/commands/swarm-wizard.md:29`). Leave P-24 alone and replace only P-25's "What is asked" line with:

   ```
   - What is asked: the wizard must stop "and ask (do not guess)" when the goal fits two kinds of review, the named target does not exist or is too small, or a real run was asked for without its connection settings. A goal or target that was never given is asked for in P-24 and is not counted here.
   ```

4. Leave P-13, the coverage table and the ledger unchanged. Do not fill in ledger rows under `src/superclaude/skills/`; Task 4 owns them. For Task 4's information only: line 11 of `refs/review.md` is the P-14 stop. Line 8 of `refs/approve.md` and line 1707 of `scripts/iterplan.py` are the P-13 stop.

5. Check before review:
   - For each command with two or more entries (agent, brainstorm, cli-eval, iteration-plan, spec-panel, spec-panel-stoprule, swarm-wizard, troubleshoot), read "What is asked" side by side and confirm no stop appears in two entries.
   - Read every line cited in the new P-14 and P-25 text and confirm it shows what the entry says.
   - Confirm 46 table rows, 33 entries with ids P-1 to P-33 each used once as a heading, and all fields present in each.
   - Confirm the ledger ids for each command file still match its coverage row.
   - Confirm the file has no em dash and no en dash.
   - Run `git status --short -- src/superclaude plugins .claude`, confirm it prints nothing, and pass that result to the reviewer.

The finding is supported, so I do not dispute it. The skill has exactly two waits: the built approval brief (`/home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1698-1707`) and the open blocking finding (`/home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json:102-106`). P-13 and P-14 therefore cover both, once each.

Not checked: I ran no commands and did not re-read the cited lines of the entries I left unchanged. Step 3 goes beyond the flagged finding; the smaller option is to skip it, but a reviewer applying the same rule could then block on P-24 and P-25. One remaining risk is P-31, which describes two alternative pauses of one research run in a single entry. I left it alone because the last review accepted it.

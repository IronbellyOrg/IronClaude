da30077ab324eabf7f08f446b45cc1ab35d5621c
Review one task for spec compliance.

Task brief:
## Task 14: Record the accepted R19 risk in the setup runbook

Edit `docs/designs/issue-watcher-setup.md` only at lines 759 and 772 (replace the words "awaits your acceptance" with the owner's acceptance of R19 for now) and add one link to issue 717 item W15 where the contradiction between section 14.1 and section 17 is described (near lines 675 and 827-832). Do not rewrite any runbook step.

Acceptance criteria:
T14.AC1: `git diff docs/designs/issue-watcher-setup.md` shows changes only at the two acceptance notes and the one link.
T14.AC2: The text near line 801 still says the live test is still open.

Global constraints:

- Documentation and docstring edits, plus the test-file edits that Tasks 15 and 16 name (test-only edits are allowed there). No change to `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, cron schedules, fixtures or any other executable behavior.
- Edit `src/superclaude/`, the repo docs and the named test files only. Run `make sync-dev` afterwards and never stage anything under `.claude/`.
- Line numbers in this plan come from the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6. Before the first edit, run `git fetch origin`, then `git diff --stat HEAD origin/integration -- <each file this plan edits>`; if any of them differ, rebase the branch onto origin/integration first and re-read the changed text. Then re-read each line before editing it; if the text moved, find it by its words.
- Owner answers are settled and are applied, not re-asked: a dead worker may be restarted on positive Orca proof; there is no hourly cap; the limit is five restarts per worker, counted across the worker's lineage (the original Task plus every replacement, WORKER-CONTRACT.md line 188); a sleeping worker is not dead; a stalled live worker waits for a person.
- Preserve: the narrow Full Submit exception (WORKER-CONTRACT.md lines 23-24 and 300-301), the default brief line at WORKER-CONTRACT.md line 463 (byte-identical, because a test and `brief.py` pin it), the ack screen check of PR 1131, WC-21 of PR 1134, the separate Status and relaunch rule at WORKER-CONTRACT.md lines 406 and 416 of PR 1130, the hand-back rounds and stops of PR 1133, the shared Full tests at `tests/skills/test_issue_protocol.py:2499-2536`, and the conditional None rules.
- Never give the coordinator a new permission. It still needs the person's go for its own push and merge and cannot borrow the Full Submit go of a launched agent.
- Do not rewrite the runbook sections of `docs/designs/issue-watcher-setup.md` (that is issue 717, item W15) and do not request an Orca restart.

Start sha: da30077ab324eabf7f08f446b45cc1ab35d5621c
Diff against the start snapshot:
Codegraph context: index_state: fresh; checked_at: 2026-12-03T14:18:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (documentation task); the dependents it found are the files of the other tasks of this plan.
diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index efb0a082b..df08a6770 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -672,7 +672,7 @@ gh issue edit 42 --repo IronbellyOrg/IronClaude --remove-label issue-watch:trigg
 
 ### 14.1 The live test (follow-up FU-1)
 
-No cron entry is enabled and `enabled` stays `false` until one live test has been run on a test issue (you give the go in chat) and its record has been written and committed. The test must:
+No cron entry is enabled and `enabled` stays `false` until one live test has been run on a test issue (you give the go in chat) and its record has been written and committed. (Section 17 describes the automatic path, which turns `enabled` on after its first-run check; how the two fit together is tracked as item W15 of [issue 717](https://github.com/IronbellyOrg/IronClaude/issues/717).) The test must:
 
 - show that a prompt that begins with `/sc:issue` runs as a slash command in the launched session; if it does not, nothing works (risk R1);
 - record the permission mode of each session kind the test starts (section 14.1.2);
@@ -756,7 +756,7 @@ Before `enabled` changes to `true` (section 8.6), each session kind needs a row
 
 ### 15.1 Residual risks R10 to R19
 
-The design accepts R10 to R18. R19 (this runbook) is proposed and awaits your acceptance. Their likelihood and impact ratings are proposals in the design and are not repeated here.
+The design accepts R10 to R18. R19 (this runbook) is accepted by the owner for now (2026-12-03). Their likelihood and impact ratings are proposals in the design and are not repeated here.
 
 | Id | Risk | Mitigation or acceptance |
 |---|---|---|
@@ -769,7 +769,7 @@ The design accepts R10 to R18. R19 (this runbook) is proposed and awaits your ac
 | R16 | Clock jumps distort the lease, the backoff, the day cap and the ordering, but never the launch count | Accepted; the 300-second tolerance for claim markers and the `clock_skew` warning make a skew visible |
 | R17 | Any commenter can stall an approved issue until it is approved again | Set the `Approved` field again (section 13) |
 | R18 | The integer-only prompt keeps issue text out of the prompt but not out of the session, because the claim reads title, body and comments | The deployment gate, the permission mode recorded per session kind in the live-test record (section 14.1.2; a verdict of `default` still runs allow-listed tools without a prompt), and the rule "unchanged since approval"; accepted |
-| R19 (this runbook) | An approval is trusted by login only: while the owner and the AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753) | The `Approved` field is set by hand (section 13), the `approver_is_launch_account` warning of `check-config`, and the verdict of section 14.1.2; proposed, awaits your acceptance |
+| R19 (this runbook) | An approval is trusted by login only: while the owner and the AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753) | The `Approved` field is set by hand (section 13), the `approver_is_launch_account` warning of `check-config`, and the verdict of section 14.1.2; accepted by the owner for now (2026-12-03) |
 
 ### 15.2 When to revisit the design
 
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

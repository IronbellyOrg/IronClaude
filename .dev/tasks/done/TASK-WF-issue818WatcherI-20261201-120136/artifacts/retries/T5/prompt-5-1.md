1559667371cb7c787c5d447346ebac8cbc6a48e1
Review one task for spec compliance.

Task brief: ## Task 5: Update residual risks in section 15.1

Depends on: Task 1

Owner gate: cleared, the owner said yes to DROP on 2026-12-01 at 13:37; the heading change, the `The design accepts these.` change and the new R19 row are part of DROP. The R13 and R18 mitigation rewrites were never gated and may be made at any time after Task 1.

Edit `docs/designs/issue-watcher-setup.md` section 15.1 with edit E9 of the design (spec R-14, R-15): change the heading `Residual risks R10 to R18` to `Residual risks R10 to R19`; change `The design accepts these.` to say the design accepts R10 to R18 and that R19 (this runbook) is proposed and awaits the owner; rewrite the mitigation cells of R13 and R18 to cite the permission mode recorded per session kind in the live-test record (section 14.1.2) and, for R18, to say that a `default` verdict still runs allow-listed tools without a prompt; append the R19 (this runbook) row about an approval trusted by login only while the owner and AI helpers share one login (#722), whatever the number of approvers (#753), marked proposed.

Acceptance criteria:
T5.AC1: `grep -n "Residual risks R10 to R18" docs/designs/issue-watcher-setup.md` prints nothing (spec AC-13).
T5.AC2: The R19 row cites `#722` and `#753` and says proposed; the section no longer says the design accepts a row that is only proposed.
T5.AC3: The R13 and R18 rows contain `live-test record` and neither contains `interactive` (spec AC-14).
T5.AC4: The id `R19` is used with the suffix `(this runbook)` because `docs/designs/issue-watcher-status-pipelines.md` lines 68 and 70 already use R19.

Global constraints: - Documentation only. Nothing under `src/` or `tests/` changes. `launch_argv` stays 12 elements and `retry_argv` 14 (`src/superclaude/cli/issue_watch/launch.py`), and every T10 assertion in `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py` stays byte-identical (spec R-16).
- The edit text comes from `.dev/brainstorms/20261201-081956-issue-818-permission-mode/design.md` (edits E1 to E15, each applied by text, not by line number) and the requirements R-1 to R-16 in `.dev/brainstorms/20261201-081956-issue-818-permission-mode/merged-requirements.md`.
- Open owner decision on item 2: the issue asks that a second approver be refused or flagged, but the merged brainstorm recommends DROP (no block, no flag; the rule is deleted, the real risk is written down as a proposed residual risk, and FU-6 is re-keyed to #722). The owner said yes to DROP in chat on 2026-12-01 at 13:37, so the second-approver rule is dropped as this plan is written and the owner gates on Tasks 4, 5, 6 and 8 are cleared. The DROP edits are Task 4, the heading, sentence and R19 row of Task 5, Task 6 and Task 8.
- Open owner decisions D-1 to D-4 of the merged requirements (delivery route, whether a settings-only bypass entry proves bypass, the automatic path that enables without the record, acceptance for later session kinds) follow the spec defaults in every task. None is decided here.
- Item 1 is met by the rule and table the runbook defines; the live-test record file `docs/designs/issue-watcher-live-test.md` is not created by this work (the agent that runs the live test creates it), and no observation or acceptance is written on the owner's behalf.
- No GitHub write is made. `.dev/issues/` is not staged by this work.
Start sha: 1559667371cb7c787c5d447346ebac8cbc6a48e1
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index 1a85d1321..fa5fbaded 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -661,21 +661,22 @@ Before `enabled` changes to `true` (section 8.6), each session kind needs a row
 
 ## 15. Residual risks and follow-ups
 
-### 15.1 Residual risks R10 to R18
+### 15.1 Residual risks R10 to R19
 
-The design accepts these. Their likelihood and impact ratings are proposals in the design and are not repeated here.
+The design accepts R10 to R18. R19 (this runbook) is proposed and awaits your acceptance. Their likelihood and impact ratings are proposals in the design and are not repeated here.
 
 | Id | Risk | Mitigation or acceptance |
 |---|---|---|
 | R10 | An approver who is demoted, removed or compromised stays valid until you edit the approvers file | `check-config` prints the file's modification time and count; follow-up FU-9; accepted |
 | R11 | A restored older store allows launches that already happened | Restoring a backup of the store is unsupported |
 | R12 | Two stores on one login (two workspaces) can launch an issue twice | One enabled workspace per login; the `host` key on every audit line; the API cost multiplies by the number of workspaces |
-| R13 | Edits or comments made after the re-read reach the session | The deployment gate and the permission mode (section 14) |
+| R13 | Edits or comments made after the re-read reach the session | The deployment gate and the permission mode recorded per session kind in the live-test record (section 14.1.2) |
 | R14 | A hand claim at the same time as a launch duplicates work | Section 13: never claim a trigger-labelled issue by hand |
 | R15 | An approval removed, or `DISABLED` created, after the spawn has started cannot stop the session | Accepted; the check before the launch stops anything not yet started |
 | R16 | Clock jumps distort the lease, the backoff, the day cap and the ordering, but never the launch count | Accepted; the 300-second tolerance for claim markers and the `clock_skew` warning make a skew visible |
 | R17 | Any commenter can stall an approved issue until it is approved again | Set the `Approved` field again (section 13) |
-| R18 | The integer-only prompt keeps issue text out of the prompt but not out of the session, because the claim reads title, body and comments | The deployment gate, the permission mode and the rule "unchanged since approval"; accepted |
+| R18 | The integer-only prompt keeps issue text out of the prompt but not out of the session, because the claim reads title, body and comments | The deployment gate, the permission mode recorded per session kind in the live-test record (section 14.1.2; a verdict of `default` still runs allow-listed tools without a prompt), and the rule "unchanged since approval"; accepted |
+| R19 (this runbook) | An approval is trusted by login only: while the owner and the AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753) | The `Approved` field is set by hand (section 13), the `approver_is_launch_account` warning of `check-config`, and the verdict of section 14.1.2; proposed, awaits your acceptance |
 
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

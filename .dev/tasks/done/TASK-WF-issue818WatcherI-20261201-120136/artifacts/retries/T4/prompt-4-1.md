65a38343d7e6c49e08de945c1313352551a0ef13
Review one task for spec compliance.

Task brief: ## Task 4: Delete the second-approver rule and add the enable-condition pointer paragraph

Depends on: Task 3

Owner gate: cleared, the owner said yes to DROP on 2026-12-01 at 13:37 (see Constraints).

Edit `docs/designs/issue-watcher-setup.md` section 14.2 with edit E8 of the design (spec R-9, R-12): delete the bullet `Do not add a second approver before FU-6.`; add after the bullet list the pointer paragraph that says that before `enabled` becomes `true` (section 8.6) each session kind needs a `hand` row with verdict `default`, or with `bypass (at launch)` or `other: <mode>` plus an owner acceptance covering that kind; that `conflict` and `unobserved` give no mode pass; that the `poll` row of the `claim` kind is not part of the condition; that the automatic path in section 17 (`src/superclaude/cli/issue_watch/first_run.py`) enables without reading the record so the condition binds only the hand path and sections 14.1 and 17 disagree; and that the owner decided on 2026-11-18 (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, lines 106 and 107) that switching on is automatic while the record stays an owner check, left as an open owner decision that this runbook neither accepts nor fixes.

Acceptance criteria:
T4.AC1: `grep -n "Do not add a second approver" docs/designs/issue-watcher-setup.md` prints nothing. The full-file `second approver` grep is checked in Task 6, because the FU-6 row (`Before a second approver`) is only re-keyed there.
T4.AC2: The new paragraph names section 8.6, `conflict`, `unobserved`, `first_run` and the 2026-11-18 decision (spec AC-11).
T4.AC3: No sentence in the runbook states that the automatic path reads the live-test record.

Global constraints: - Documentation only. Nothing under `src/` or `tests/` changes. `launch_argv` stays 12 elements and `retry_argv` 14 (`src/superclaude/cli/issue_watch/launch.py`), and every T10 assertion in `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py` stays byte-identical (spec R-16).
- The edit text comes from `.dev/brainstorms/20261201-081956-issue-818-permission-mode/design.md` (edits E1 to E15, each applied by text, not by line number) and the requirements R-1 to R-16 in `.dev/brainstorms/20261201-081956-issue-818-permission-mode/merged-requirements.md`.
- Open owner decision on item 2: the issue asks that a second approver be refused or flagged, but the merged brainstorm recommends DROP (no block, no flag; the rule is deleted, the real risk is written down as a proposed residual risk, and FU-6 is re-keyed to #722). The owner said yes to DROP in chat on 2026-12-01 at 13:37, so the second-approver rule is dropped as this plan is written and the owner gates on Tasks 4, 5, 6 and 8 are cleared. The DROP edits are Task 4, the heading, sentence and R19 row of Task 5, Task 6 and Task 8.
- Open owner decisions D-1 to D-4 of the merged requirements (delivery route, whether a settings-only bypass entry proves bypass, the automatic path that enables without the record, acceptance for later session kinds) follow the spec defaults in every task. None is decided here.
- Item 1 is met by the rule and table the runbook defines; the live-test record file `docs/designs/issue-watcher-live-test.md` is not created by this work (the agent that runs the live test creates it), and no observation or acceptance is written on the owner's behalf.
- No GitHub write is made. `.dev/issues/` is not staged by this work.
Start sha: 65a38343d7e6c49e08de945c1313352551a0ef13
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index a8738ab9f..1a85d1321 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -656,7 +656,8 @@ The launch command carries no permission flag; a test pins it to its 12 elements
 - **A bypass mode needs your acceptance.** Any mode that skips permission prompts is allowed only after you have accepted the risk, in chat. The agent records the acceptance in `docs/designs/issue-pipeline-fu1.md`, which is the one home for acceptances.
 - **Owner acceptance recorded 2026-11-14.** The owner's written words: "Yes, first test session runs with permission checks off". It names the first test session only. Since 2026-11-17 the first session is the claim, which ends after its comments (design decision D2, superseded 2026-11-14 and again 2026-11-17), and the second session is a worker the coordinator starts, with no launch-level guard for the one test issue (owner decision Q34, guard G1). This acceptance is not assumed to cover that worker or the loss of the guard: give your acceptance for both in chat, where the agent records it in `docs/designs/issue-pipeline-fu1.md`; see section 8.5.
 - **Record the mode you saw.** Read the mode off each session kind in the live test with the rule of section 14.1.2, and do not assume it. Tracing whether Orca applies its own default arguments to a launched agent is part of FU-1 (section 15.3).
-- **Do not add a second approver before FU-6.** Per-actor permission checks inside the launched session are not built.
+
+Before `enabled` changes to `true` (section 8.6), each session kind needs a row with launch method `hand` whose verdict is `default`, or whose verdict is `bypass (at launch)` or `other: <mode>` together with an acceptance of yours that covers that kind. `conflict` and `unobserved` in that row give no mode pass. The `poll` row of the `claim` kind cannot exist before `enabled` is `true` (section 14.1.2), so it is not part of this condition: it stays `unobserved` until the first real cycle. The claim's `hand` row is the only evidence available before enabling: it answers the hand launch only (section 14.1.2) and says nothing about the poll launch, so your go to enable is given knowing that the poll-launched mode is still unread. This is a manual condition. The automatic path (section 17) sets `enabled` to `true` after its first-run check (`src/superclaude/cli/issue_watch/first_run.py`) without reading the live-test record, so the condition binds only the hand path, and sections 14.1 and 17 disagree on when `enabled` becomes `true`. The owner decided on 2026-11-18 that switching on is automatic and that the live-test record stays an owner check before the first real cycle (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, lines 106 and 107). Whether to accept this gap or to ask for a check in `first_run` is an open decision of the owner; this runbook neither accepts nor fixes it.
 
 ## 15. Residual risks and follow-ups
 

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

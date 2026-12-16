fdcb25e10e003b8fecc81420ba773376294eb057
Review one task for spec compliance.

Task brief: ## Task 1: Change standing order O8 and the WC-17 sentence in the worker contract

Edit src/superclaude/core/WORKER-CONTRACT.md. In the O8 bullet (line 335, begins "2026-12-03 (O8)") replace "a regeneration consumes one of the 2 fix cycles" with "a regeneration consumes one of the 3 fix cycles" and "both outside the 2-cycle cap" with "both outside the 3-cycle cap"; keep every other clause of O8 as it is, and append "Changed 2026-12-16 (issue 1350): the cap is 3 fix cycles (4 reviews), as standing order O1 says." In the WC-17 line (line 67), replace the end of its last sentence "and a failed or missing review stays with the person" with "a failed review runs the fix cycle of standing order O1 and a missing review stays with the person". Then edit tests/skills/test_worker_contract.py: in the STANDING_ORDERS table add to the O8 limits tuple the phrase "outside the 3-cycle cap" and "consumes one of the 3 fix cycles"; add a new test next to test_the_older_rules_carry_the_standing_order_reconciliations that reads the contract and asserts that "2 fix cycles" and "2-cycle cap" occur in neither the O1 nor the O8 bullet and that the WC-17 line contains "a failed review runs the fix cycle of standing order O1".

Acceptance criteria:
- T1.AC1: WORKER-CONTRACT.md O8 reads "3 fix cycles" and "3-cycle cap", and no line of the O1 or O8 bullet contains "2 fix cycles" or "2-cycle".
- T1.AC2: The WC-17 line no longer says a failed review stays with the person and still carries "(standing order O1)", "needs no ask, no `check-approval` and no reply", "(1) runs `superclaude issue-pipeline plan-hash" and "(6) continues only on `applied`", which tests/skills/test_worker_contract.py pins.
- T1.AC3: `uv run pytest tests/skills/test_worker_contract.py -q` passes, including the new pin that fails when the old wording returns.
Global constraints: ## Constraints

- Edit src/superclaude only. The four tracked mirrors under plugins/superclaude (remediate.py, remediation.md, the workflow SKILL.md and commands/workflow.md) are copied from src byte for byte in the last task; no other path under plugins/ or .claude/ is touched, and nothing under .claude/ is staged.
- Standing order O1 (src/superclaude/core/WORKER-CONTRACT.md line 328) and the Pragmatic output style cap are already correct; do not edit them.
- New stop, in the owner's words (2026-12-14): "keep the stop in place if it runs into the same block or twice". Read here as: a blocker that is still open or regressed in the re-review of two fix cycles in a row stops the loop and goes to the owner, as an escalation, even when cycles are left.
- Out of scope and left unchanged, because they are different loops and not plan-review loops: the PR monitor loop guard (src/superclaude/pr_submit, exactly 2 fix cycles), /sc:release-testing (2 fix cycles, 3 passes), the 2 extra fix rounds of the coordinator merge authority (WORKER-CONTRACT.md line 332), the QA gate cycle tables in src/superclaude/templates/workflow, and spec-panel and stoprule (already 3 fix cycles, 4 reviews).
- No new dependency and no new script machinery for the same-blocker stop: blocker ids are numbered per review and are not stable, so the script cannot match them; the rule is written in the docs and the gap is reported in the pull request body.
Start sha: fdcb25e10e003b8fecc81420ba773376294eb057
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 18dde3e45..d59947ace 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -64,7 +64,7 @@ These bind the top-level session that received the dispatch preamble. This secti
     - **Recording:** the agent in the session that holds the confirmation records the Ruling line, grant row or pass record from it, naming the exact scope and the person's quoted words (chat); for a relay the person's quoted words as relayed, which name the task and what is accepted, the exact scope, the date and the relaying coordinator's name, all written into the `<what>` field of the Ruling line (a grant row or pass record keeps its existing format and carries the same relay evidence, and relay provenance applies only when an agent other than the coordinator records the row); or the answer row id (dashboard) and the date, and the person is never asked to write a file (decision D2 as amended 2026-11-17, extended to the dashboard channel by the owner on 2026-11-26). An `--unattended` run never writes a Ruling line itself. A governed work agent records the Ruling line itself, from a reply that meets the Governed route (the pieces listed above), before it runs `/sc:implement` again on the same plan; its `/sc:implement` run carries no `--unattended` flag. It first checks that the reply names every halted task id its ask named, re-checks conditions (5) and (6) of the freeze procedure, checks conditions (2) to (4) against the ledger plus its candidate lines (for the governed agent the halted tasks of condition (2) are the task ids named in its own ask, read from its `halt` records in the ledger, `~/.claude/skills/sc-implement-protocol/refs/ledger.md`), reuses an eligible Ruling already after the latest `halt` instead of duplicating it, skips a task already `complete`, and appends nothing when a record is conflicting, malformed or ambiguous. On a refusal it appends nothing, sends one status body whose first line is `ack <message_id> refused` (the WC-12 ack) and a second line that starts `relay record refused:` and names the failed check, and ends its message with the marker line of WC-20 so the person can answer in that session. When the person's own chat Ruling arrives while its `ask` is still open, the agent records from that chat message under clause (a), and a later coordinator reply to the same ask is acked with `ack <message_id> applied (duplicate)` (WC-12) and appends nothing (the reuse rule).
     - A Ruling line, grant row or pass record that the coordinator or a worker records without one of these three channels for that exact scope is "executor-invented approval".
   - On an `ask` timeout the worker resumes the same message ID and never creates a duplicate. No heartbeat is sent while blocked in `ask`. An answer that arrives after the worker has settled is carried by a new Task (WC-6). When `ask` returns, the worker sends one heartbeat at once. When the answer arrives, the worker sends the WC-12 ack for that message ID at the first legal opportunity, before re-invoking the command.
-- **WC-17. Plan approval is the reply to the worker's own ask.** A brief that carries the `Plan approval:` line makes this a different, intended wait from a WC-3 gate ask: it does not use up WC-3's one ask per Task. After writing the plan, the worker, in this order: (1) runs `superclaude issue-pipeline plan-hash <report-dir> <plan file names>`; (2) asks once with the plan path, the file list and the plan hash; (3) waits, resuming the same message ID on a timeout as WC-3 says; (4) runs `superclaude issue-pipeline check-approval <report-dir> <plan file names> --issue <N> --line <the reply text>` on the reply (`<N>` is the issue number in the brief's `Report directory` line; `--issue` makes an approval for another issue with the same plan hash refuse); (5) sends `ack <message_id> applied` or `ack <message_id> refused` (WC-12); (6) continues only on `applied`. The worker's `ask` and `send` commands carry no `--to`: Orca's default is the owning Run mailbox, the worker's own coordinator, and the launch-level guard blocks any `--to` from a bound worker. The worker never treats a bare `approved`, or any text that is not the reply to its own ask, as approval. The approval the coordinator carries in that reply is the GitHub evidence the issue-pipeline rules accept or, once the dashboard answer path is released, the person's dashboard response, or the coordinator's relay of the person's approval, each as WC-3 defines it; the coordinator's own word is never the approval. A mismatch is refused and reported, not retried silently: the worker sends the refused ack, does not continue, and states the refusal word in its `worker_done` body. WC-17 governs only a worker's own ask and its `check-approval` reply; the coordinator's own /sc:implement <plan> instruction after a plan passed review on disk (standing order O1) is a different step that needs no ask, no `check-approval` and no reply, and a failed or missing review stays with the person.
+- **WC-17. Plan approval is the reply to the worker's own ask.** A brief that carries the `Plan approval:` line makes this a different, intended wait from a WC-3 gate ask: it does not use up WC-3's one ask per Task. After writing the plan, the worker, in this order: (1) runs `superclaude issue-pipeline plan-hash <report-dir> <plan file names>`; (2) asks once with the plan path, the file list and the plan hash; (3) waits, resuming the same message ID on a timeout as WC-3 says; (4) runs `superclaude issue-pipeline check-approval <report-dir> <plan file names> --issue <N> --line <the reply text>` on the reply (`<N>` is the issue number in the brief's `Report directory` line; `--issue` makes an approval for another issue with the same plan hash refuse); (5) sends `ack <message_id> applied` or `ack <message_id> refused` (WC-12); (6) continues only on `applied`. The worker's `ask` and `send` commands carry no `--to`: Orca's default is the owning Run mailbox, the worker's own coordinator, and the launch-level guard blocks any `--to` from a bound worker. The worker never treats a bare `approved`, or any text that is not the reply to its own ask, as approval. The approval the coordinator carries in that reply is the GitHub evidence the issue-pipeline rules accept or, once the dashboard answer path is released, the person's dashboard response, or the coordinator's relay of the person's approval, each as WC-3 defines it; the coordinator's own word is never the approval. A mismatch is refused and reported, not retried silently: the worker sends the refused ack, does not continue, and states the refusal word in its `worker_done` body. WC-17 governs only a worker's own ask and its `check-approval` reply; the coordinator's own /sc:implement <plan> instruction after a plan passed review on disk (standing order O1) is a different step that needs no ask, no `check-approval` and no reply; a failed review runs the fix cycle of standing order O1 and a missing review stays with the person.
 - **WC-5. Outcome mapping.** The worker sends `worker_done` exactly once from its own top-level session. `--outcome failed` when the contract's `worker_status` is `failed` or `blocked`, or no contract exists; `--outcome succeeded` when it is `succeeded` or `partial`, including an audit whose verdict is FAIL (the audit itself succeeded). The worker never reads the command's own `status` field for this; any other `worker_status` value is treated as `failed`. The first sentence of the body states `worker_status` and the verdict. If an authorized commit (WC-9) is refused or fails, the worker sends `--outcome failed`, and the body's first sentence reads `worker_status: succeeded; commit not made` followed by the reason. The closing report is never sent as `status`, `handoff` or a reply; a coordinator may not read those as completion.
 - **WC-7. Run at the top level, never inside a subagent.** The worker runs the command directly in its own session; it never wraps the command in an Agent-tool subagent. Lifecycle messages (heartbeat, ask, check, `worker_done`) are sent only by that top-level session, never by a subagent. A command's own Agent-tool fan-out stays as it is. A worker runs each chained `Command:` by invoking its Skill. Reading the command file and following it from memory does not satisfy WC-7.
 - **WC-12. Coordinator follow-ups are pulled, not pushed.** The worker runs the preamble's `check` at natural checkpoints and once before `worker_done`; if `check` returns `consumer_fenced` it stops without sending `worker_done`. Commands need no change for this. When `check` returns a batch, the worker handles every message in it before acknowledging the batch. For each coordinator message that answers or directs it, the worker first sends `status` with a body starting `ack <message_id> applied|queued|refused`, then acts. A message ID already applied gets only `ack <message_id> applied (duplicate)`.
@@ -332,7 +332,7 @@ These are the owner's dated standing orders to the coordinator. Each applies onl
 - 2026-12-02 (O5): chain merge order by risk: the coordinator merges once ready when the risk and the value of waiting are low, otherwise in chain order after the findings are evaluated. On the owner's own pull requests only (author ironbelly), the coordinator may merge and close out once CI is green and every Medium-or-higher reviewer finding is fixed, with at most 2 extra fix rounds, then merge and file the leftovers; every other pull request stays the owner's to merge.
 - 2026-12-02 (O6): a claim with no tasklist plan uses --stage plan, unless the issue is very simple; in a chain, plan first only for coupled or large children.
 - 2026-12-02 (O7): a live model run that is part of an approved plan needs no separate cost go; a run outside the plan, or a flip of a model setting, still needs the owner.
-- 2026-12-03 (O8): no plan is pushed with any open blocker; a full regenerate is chosen only after the first review of a plan (four or more blockers, six or more HIGH labels, ten or more Medium findings, or more than six blockers), and every later review is repaired surgically, whatever the counts (changed 2026-12-12, issue 1319); a regeneration consumes one of the 2 fix cycles; once no blocker is open, a plan with Medium findings gets one Medium-only pass and one final review, both outside the 2-cycle cap.
+- 2026-12-03 (O8): no plan is pushed with any open blocker; a full regenerate is chosen only after the first review of a plan (four or more blockers, six or more HIGH labels, ten or more Medium findings, or more than six blockers), and every later review is repaired surgically, whatever the counts (changed 2026-12-12, issue 1319); a regeneration consumes one of the 3 fix cycles; once no blocker is open, a plan with Medium findings gets one Medium-only pass and one final review, both outside the 3-cycle cap. Changed 2026-12-16 (issue 1350): the cap is 3 fix cycles (4 reviews), as standing order O1 says.
 - 2026-12-04 (O9): after a closeout that settled the issue as done, with a merged pull request and no hand-back pending, `/sc:closeout` itself ends the finished worker's terminal by Orca's release operation (its settle.sh terminal step) and reports it in the `terminal` field of its result, and the coordinator tells the owner in one line per pull request, with no separate yes for each terminal; for `/sc:closeout`, any other closeout result leaves the terminal as it is, and the coordinator itself releases only a terminal that closeout kept, after any hand-back round has ended, or on the person's own order; it never uses the terminal close command, closeout does not either, and the order is the exception named in the opening sentence of the Post-merge finish duty. The restart close clause is the one other use of the terminal close command, for the still-running old agent of a worktree the coordinator restarts, or its reopened old tab, and never for a finished worker.
 
 No order changes WC-3 and WC-13 (workers ask only through the preamble and start no workers), the S14 rule that only the person's own answer settles a terminal ask, WC-20, or the grant-row rules of "Issue pipeline duties".
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 1775891e3..35dbc9f9f 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -5432,6 +5432,8 @@ STANDING_ORDERS = (
             "a full regenerate is chosen only after the first review of a plan",
             "every later review is repaired surgically, whatever the counts",
             "gets one Medium-only pass and one final review",
+            "consumes one of the 3 fix cycles",
+            "both outside the 3-cycle cap",
         ),
     ),
     (
@@ -5512,6 +5514,9 @@ def test_the_older_rules_carry_the_standing_order_reconciliations():
     wc17 = next(ln for ln in text.splitlines() if ln.startswith("- **WC-17."))
     assert "(standing order O1)" in wc17
     assert "needs no ask, no `check-approval` and no reply" in wc17
+    # issue 1350: a failed review runs the O1 fix cycle, it no longer stays with the person
+    assert "a failed review runs the fix cycle of standing order O1" in wc17
+    assert "a failed or missing review stays with the person" not in wc17
     # the six steps of the worker's own ask stay
     assert "(1) runs `superclaude issue-pipeline plan-hash" in wc17
     assert "(6) continues only on `applied`" in wc17
@@ -5533,6 +5538,15 @@ def test_the_older_rules_carry_the_standing_order_reconciliations():
     )
 
 
+def test_o1_and_o8_carry_the_three_fix_cycle_cap_and_not_the_old_one():
+    # issue 1350: the plan-review loop caps at 3 fix cycles (4 reviews) everywhere
+    lines = _contract().splitlines()
+    for oid in ("(O1)", "(O8)"):
+        bullet = next(ln for ln in lines if ln.startswith("- 20") and oid in ln)
+        assert "2 fix cycles" not in bullet and "2-cycle" not in bullet, oid
+        assert "3 fix cycles" in bullet or "3-cycle" in bullet, oid
+
+
 def test_the_routing_guide_names_the_standing_orders_and_its_mirror_is_identical():
     guide = _REPO / "src" / "superclaude" / "core" / "HOW-WE-WORK.md"
     mirror = (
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

22c8b99b50ad6fd194ae8b3c81ff9acb73fdb366
Review one task for spec compliance.

Task brief: ## Task 10: Add the worker's plan-approval rule

Depends on: Task 2, Task 7, Task 9

Edit `src/superclaude/core/WORKER-CONTRACT.md` section 3 (a new rule after WC-3) and `tests/skills/test_worker_contract.py`. WC-3 lets a worker ask at most once per Task and only at a gate whose answer fits an existing flag; a plan-approval ask is a different, intended wait. The new rule states: after writing the plan the worker runs `issue-pipeline plan-hash`, asks once with the plan path, file list and hash, waits (resuming the same message ID on timeout, as WC-3 already says), runs `check-approval` on the reply, sends `ack <message_id> applied` or `ack <message_id> refused`, continues only on `applied`, and never treats a bare `approved` or any text that is not the reply to its own ask as approval. The rule lives in the contract, written once (owner answer Q37, 2026-11-14); the brief only points at it.

Start condition: waits on Task 9.

Acceptance criteria:
- T10.AC1: The contract has the rule with the exact order of steps and the sentence that a mismatch is refused and reported, not retried silently.
- T10.AC2: The brief template of Task 7 carries a line that points at the rule, and a golden test in tests/issue_pipeline/test_brief.py is updated for it.
- T10.AC3: `uv run pytest tests/skills/test_worker_contract.py tests/issue_pipeline/test_brief.py -v` passes.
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
Start sha: 22c8b99b50ad6fd194ae8b3c81ff9acb73fdb366
Diff against the start snapshot (git diff 22c8b99b50ad6fd194ae8b3c81ff9acb73fdb366 2d41c1cd029f3ad5ae0c9cc78f25e79f6b430201, .dev/implement excluded; new files are shown whole). Codegraph context: index_state: fresh, checked_at: 2026-11-17T05:53:42Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb; call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents of the brief template are the golden test and the contract test, both in the diff.
diff --git a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
index 7b958df00..e731a6a6e 100644
--- a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
+++ b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
@@ -7,6 +7,7 @@
 Guard: before running anything, check every Command: line below under the brief guard in ~/.claude/WORKER-CONTRACT.md; on a refusal run nothing and send worker_done --outcome failed with a body starting "guard refused:".
 Chain: run every Command: line in one turn without stopping between them (WC-14); write a handoff file after each (WC-15); send ack lines for coordinator answers (WC-12).
 On a blocked gate: report blocked
+Plan approval: after writing the plan, follow rule WC-17 in ~/.claude/WORKER-CONTRACT.md before any further step.
 Local commit: not authorized
 Report directory: .dev/issues/{N}/worker-plan
 Worktree: path:<existing worktree>
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index c2031b413..4dbda882e 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -56,6 +56,7 @@ These bind the top-level session that received the dispatch preamble. This secti
   - The worker asks at most once per Task: if the re-invoked run blocks again, at the same gate or another, it does not ask again, keeps that second blocked contract and sends `worker_done --outcome failed`, and the coordinator continues with a new Task (WC-6).
   - A Ruling halt is never asked: an `/sc:implement` halt for a Ruling (`E-HALT-QA`, `E-NO-RULING`) is reported blocked whatever the policy line says, because a coordinator's reply is "another agent's message", which is not acceptance (`~/.claude/skills/sc-implement-protocol/refs/qa.md`, Halt table). The person gives the Ruling in chat, in their own session or in the coordinator's session, and the agent in that session records the Ruling line from that confirmation (decision D2, amended 2026-11-17 by the owner: the person is never required to write a Ruling line into a file; other owner records, such as a grant row or a pass record, are still written by the owner). A Ruling line the coordinator or a worker records without the person's own chat confirmation of that exact scope is "executor-invented approval".
   - On an `ask` timeout the worker resumes the same message ID and never creates a duplicate. No heartbeat is sent while blocked in `ask`. An answer that arrives after the worker has settled is carried by a new Task (WC-6). When `ask` returns, the worker sends one heartbeat at once. When the answer arrives, the worker sends the WC-12 ack for that message ID at the first legal opportunity, before re-invoking the command.
+- **WC-17. Plan approval is the reply to the worker's own ask.** A brief that carries the `Plan approval:` line makes this a different, intended wait from a WC-3 gate ask: it does not use up WC-3's one ask per Task. After writing the plan, the worker, in this order: (1) runs `superclaude issue-pipeline plan-hash <report-dir> <plan file names>`; (2) asks once with the plan path, the file list and the plan hash; (3) waits, resuming the same message ID on a timeout as WC-3 says; (4) runs `superclaude issue-pipeline check-approval <report-dir> <plan file names> --line <the reply text>` on the reply; (5) sends `ack <message_id> applied` or `ack <message_id> refused` (WC-12); (6) continues only on `applied`. The worker never treats a bare `approved`, or any text that is not the reply to its own ask, as approval. A mismatch is refused and reported, not retried silently: the worker sends the refused ack, does not continue, and states the refusal word in its `worker_done` body.
 - **WC-5. Outcome mapping.** The worker sends `worker_done` exactly once from its own top-level session. `--outcome failed` when the contract's `worker_status` is `failed` or `blocked`, or no contract exists; `--outcome succeeded` when it is `succeeded` or `partial`, including an audit whose verdict is FAIL (the audit itself succeeded). The worker never reads the command's own `status` field for this; any other `worker_status` value is treated as `failed`. The first sentence of the body states `worker_status` and the verdict. If an authorized commit (WC-9) is refused or fails, the worker sends `--outcome failed`, and the body's first sentence reads `worker_status: succeeded; commit not made` followed by the reason. The closing report is never sent as `status`, `handoff` or a reply; a coordinator may not read those as completion.
 - **WC-7. Run at the top level, never inside a subagent.** The worker runs the command directly in its own session; it never wraps the command in an Agent-tool subagent. Lifecycle messages (heartbeat, ask, check, `worker_done`) are sent only by that top-level session, never by a subagent. A command's own Agent-tool fan-out stays as it is. A worker runs each chained `Command:` by invoking its Skill. Reading the command file and following it from memory does not satisfy WC-7.
 - **WC-12. Coordinator follow-ups are pulled, not pushed.** The worker runs the preamble's `check` at natural checkpoints and once before `worker_done`; if `check` returns `consumer_fenced` it stops without sending `worker_done`. Commands need no change for this. When `check` returns a batch, the worker handles every message in it before acknowledging the batch. For each coordinator message that answers or directs it, the worker first sends `status` with a body starting `ack <message_id> applied|queued|refused`, then acts. A message ID already applied gets only `ack <message_id> applied (duplicate)`.
diff --git a/tests/issue_pipeline/test_brief.py b/tests/issue_pipeline/test_brief.py
index 002f3ab21..5abd4f064 100644
--- a/tests/issue_pipeline/test_brief.py
+++ b/tests/issue_pipeline/test_brief.py
@@ -17,6 +17,7 @@ TEMPLATE = ROOT / "src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
 HEAD = """Guard: before running anything, check every Command: line below under the brief guard in ~/.claude/WORKER-CONTRACT.md; on a refusal run nothing and send worker_done --outcome failed with a body starting "guard refused:".
 Chain: run every Command: line in one turn without stopping between them (WC-14); write a handoff file after each (WC-15); send ack lines for coordinator answers (WC-12).
 On a blocked gate: report blocked
+Plan approval: after writing the plan, follow rule WC-17 in ~/.claude/WORKER-CONTRACT.md before any further step.
 Local commit: not authorized
 Report directory: .dev/issues/452/worker-plan
 Worktree: path:<existing worktree>
@@ -176,3 +177,15 @@ def test_fixed_lines_equal_the_contract_template_word_for_word() -> None:
         "Worktree: <shared feature worktree"
     )
     assert "Worktree: path:<existing worktree>" in ours
+
+
+def test_brief_points_at_the_plan_approval_rule_of_the_contract() -> None:
+    contract = CONTRACT.read_text()
+    assert "**WC-17. Plan approval is the reply to the worker's own ask.**" in contract
+    for complexity in ("simple", "medium", "complex"):
+        lines = brief.build(452, "feature", complexity).splitlines()
+        pointer = [line for line in lines if line.startswith("Plan approval:")]
+        assert len(pointer) == 1 and "WC-17" in pointer[0]
+        assert lines.index(pointer[0]) < next(
+            i for i, line in enumerate(lines) if line.startswith("Command:")
+        )
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index e2ff3acec..a13ac4db1 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -433,6 +433,18 @@ RULE_PHRASES = {
             "post an issue write without that issue's grant row",
         ],
     ),
+    "wc17-plan-approval": (
+        None,
+        [
+            "**WC-17. Plan approval is the reply to the worker's own ask.**",
+            "(1) runs `superclaude issue-pipeline plan-hash",
+            "(4) runs `superclaude issue-pipeline check-approval",
+            "(5) sends `ack <message_id> applied` or `ack <message_id> refused`",
+            "(6) continues only on `applied`",
+            "never treats a bare `approved`, or any text that is not the reply to its own ask, as approval",
+            "A mismatch is refused and reported, not retried silently",
+        ],
+    ),
     "brief-worktree-path-slot": (
         None,
         ["| path:<existing worktree>>"],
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

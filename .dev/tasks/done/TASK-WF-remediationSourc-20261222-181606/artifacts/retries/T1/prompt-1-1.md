a3b4280296130b9e18f5e43942237b6944731a43
Review one task for spec compliance.

Task brief: ## Task 1: Add the exit check to WC-6 and rewrite the S8 row in WORKER-CONTRACT.md

This is the first part of the fix: an exited verdict, Orca's exit escalation and a worker-list row with state failed and liveness exited are Orca's claim, not proof. In src/superclaude/core/WORKER-CONTRACT.md add one new bullet to the WC-6 list directly after line 94 (the "A live attempt (its terminal still open)" bullet), titled "The exit check (issue 1620)". It says: before settling, L4 or creating a replacement Task, the coordinator makes an L1 only check with three live signs, a screen read that shows the agent's own interface, a read-only process listing that finds a running agent of the worker's own session (found through its ccsession tab record, described at line 111), and an assistant record of the worker's own session more than 60 seconds newer than the Dispatch close time, both compared in UTC (user, queue and system records do not count). One live sign in one read contradicts the exit. Confirming takes two reads at least 5 minutes apart that show none of the signs with no source disagreeing. Unreadable or disagreeing sources give unknown. Contradicted or unknown means a live attempt (line 94 applies): no replacement Task, no L4, one L5 report to the person with both read times. Confirmed goes on to WC-6 settlement. The coordinator records both reads in its run notes. Then reword the S8 row (line 180, "| S8 exited | Liveness `exited` | Settle under WC-6, then L4 or L5 |") so that its second cell reads "Liveness `exited`, or an Orca exit notice for the worker" and its third cell starts with the exit check of WC-6 and goes to settlement, L4 or L5 only when the check confirms. Do not touch lines 92 and 94 themselves. Dependents that must keep working: tests/skills/test_worker_contract.py (pins on lines 92, 94 and the S9 row prefix), tests/skills/api_error_coordinator_sim.py (matches the L2 row by regex), and the src/superclaude/core copy is the only copy of the contract in the repository.

Acceptance criteria:
- T1.AC1: src/superclaude/core/WORKER-CONTRACT.md holds a bullet named "The exit check (issue 1620)" directly after the WC-6 live attempt bullet, naming all three live signs, the 60 second margin, UTC, assistant records only, the rule that one live sign in one read contradicts, the two reads at least 5 minutes apart, the unknown outcome and the L5 report with no replacement Task.
- T1.AC2: The S8 row names an Orca exit notice and runs the exit check before settlement; the text of lines 92 and 94 is byte for byte unchanged.
- T1.AC3: Running uv run pytest tests/skills/test_worker_contract.py and tests/issue_pipeline/test_brief.py passes with no existing pin edited.
- T1.AC4: Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:92
Global constraints: ## Constraints
- Only the files named in the tasks change: src/superclaude/core/WORKER-CONTRACT.md, docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, src/superclaude/cli/sweep/classify.py, and the test files tests/skills/test_worker_contract.py, tests/sweep/test_classify.py, tests/coord_watch/test_observation.py, tests/sweep/test_inbox_source.py.
- No pinned wording changes: the contract edits are additive and leave these intact: the first sentence of WC-6 and the phrase "after Orca's positive proof that the worker exited" (line 92), line 94, the L4 row (line 213) and the phrases "A sleeping worker is not dead." and "waits for the person (L5); that alone is never proof of death" (line 216), WC-5 (line 69), WC-14 (line 73), the wait line (line 137), the `[ASK-RELAY]` and `[SWEEP-CHANGE]` clauses of the per-type bullet (line 145), the S9 row prefix, lines 49 and 494. The worker brief (src/superclaude/cli/issue_pipeline/worker-brief.txt) is not changed, because its Report line and line order are pinned in tests/issue_pipeline/test_brief.py.
- The sweep stays read-only and recommends nothing; the 12 Orca read templates are unchanged. The classify.py change is display only: no class, rule result, evidence string or fenced_evidence value changes.
- The exact wording of every contract edit is in the merged fix named in ./source.md; where this plan and that wording differ, the "Self-review adjustments" section of the merged fix wins.
- Never edit anything under .claude/ by hand: edit src/superclaude/ and run make sync-dev.
Start sha: a3b4280296130b9e18f5e43942237b6944731a43
Diff against the start snapshot: (git diff a3b4280296130b9e18f5e43942237b6944731a43 -- src/superclaude/core/WORKER-CONTRACT.md; the only changed file of this task; line numbers below are post-edit)
```
@@ -92,6 +92,7 @@ (WC-6 list)
 - A crashed or stalled attempt is settled by the coordinator: ... (unchanged, line 92)
 - A follow-up `send --to dispatch:<id>` ... (unchanged, line 93)
 - A live attempt (its terminal still open) settles only when ... never applied. (unchanged, line 94)
+- The exit check (issue 1620). An `exited` verdict, Orca's exit escalation and a worker-list row with state `failed` and liveness `exited` are Orca's claim, not proof: Orca has marked agents `exited` and closed their Dispatch while the agent kept writing. Before settling, before L4 and before creating a replacement Task, the coordinator makes an L1-only check with three live signs. (a) A screen read shows the agent's own interface. (b) A read-only process listing finds a running agent of the worker's own session, found through its ccsession tab record (WC-19 still holds; no new Orca verb). (c) An assistant record of the worker's own session is more than 60 seconds newer than the Dispatch close time, both compared in UTC; user, queue and system records do not count, and a transcript read that does not show record types or times makes sign (c) unknown. One live sign in one read contradicts the exit. Confirming the exit takes two reads at least 5 minutes apart that show none of the signs with no source disagreeing. Unreadable or disagreeing sources give unknown. A contradicted or unknown exit is treated as a live attempt (the bullet above applies): no replacement Task, no L4, and one L5 report to the person that names both read times. A confirmed exit goes on to the settlement above. The coordinator records both reads in its run notes.
 
 Continuing an interrupted API request within the same live, unchanged brief ... (unchanged)
@@ -177,7 +178,7 @@ (section 4 state table)
-| S8 exited | Liveness `exited` | Settle under WC-6, then L4 or L5 |
+| S8 exited | Liveness `exited`, or an Orca exit notice for the worker | Run the exit check of WC-6 first; only a confirmed exit is settled under WC-6, then L4 or L5; a contradicted or unknown exit is a live attempt (L5 report, no L4) |
```
Codegraph context: index_state: fresh; checked_at: 2026-12-22T18:21:18Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1620; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1620. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the change is Markdown text only (no symbol); dependents are the tests named in the task, which Q6 ran: uv run pytest tests/skills/test_worker_contract.py tests/issue_pipeline/test_brief.py gave 1838 passed.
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

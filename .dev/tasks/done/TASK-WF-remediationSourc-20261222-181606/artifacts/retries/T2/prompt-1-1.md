5b2523be720fd40633c014660d444537185124e1
Review one task for spec compliance.

Task brief: ## Task 2: Say that exited counts as proof only after the exit check, and add the process listing to the L1 reading

Depends on: Task 1

In src/superclaude/core/WORKER-CONTRACT.md append sentences to the paragraph that follows the ladder table (the paragraph that starts "When the ladder is exhausted, the coordinator reports to the person (L5)", line 216), without editing any existing sentence and without inserting any line between the ladder table rows (lines 207 to 214). The appended text says: in WC-6, S3, S6, L4 and this paragraph, Orca's positive proof that the worker exited means an exited verdict or exit notice that the exit check of WC-6 has confirmed; an exited word alone is a claim; the exit escalation's "Start it again" is a suggestion, not an instruction; the read-only process listing of the worker's own session, found through its ccsession tab record, is an L1 read of that session only, so the project filter of WC-19 still holds, and no new Orca verb is added. WC-10's "Orca's stall proofs" (line 49) is a different proof and stays unchanged. Dependents that must keep working: the L4 pin at tests/skills/test_worker_contract.py:567 and the phrase pins for line 216, the ladder table row matches in tests/skills/test_worker_contract.py (prefix checks near lines 452 and 1844) and tests/skills/api_error_coordinator_sim.py:68.

Acceptance criteria:
- T2.AC1: The paragraph at line 216 keeps every original sentence unchanged and ends with the appended sentences naming WC-6, S3, S6, L4, the process listing as an L1 read of the worker's own session only, WC-19 and the "Start it again" suggestion.
- T2.AC2: No line is inserted between the ladder table rows, so the table at lines 207 to 214 still renders as one table.
- T2.AC3: Running uv run pytest tests/skills/test_worker_contract.py passes.
- T2.AC4: Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:216
Global constraints: ## Constraints
- Only the files named in the tasks change: src/superclaude/core/WORKER-CONTRACT.md, docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, src/superclaude/cli/sweep/classify.py, and the test files tests/skills/test_worker_contract.py, tests/sweep/test_classify.py, tests/coord_watch/test_observation.py, tests/sweep/test_inbox_source.py.
- No pinned wording changes: the contract edits are additive and leave these intact: the first sentence of WC-6 and the phrase "after Orca's positive proof that the worker exited" (line 92), line 94, the L4 row (line 213) and the phrases "A sleeping worker is not dead." and "waits for the person (L5); that alone is never proof of death" (line 216), WC-5 (line 69), WC-14 (line 73), the wait line (line 137), the `[ASK-RELAY]` and `[SWEEP-CHANGE]` clauses of the per-type bullet (line 145), the S9 row prefix, lines 49 and 494. The worker brief (src/superclaude/cli/issue_pipeline/worker-brief.txt) is not changed, because its Report line and line order are pinned in tests/issue_pipeline/test_brief.py.
- The sweep stays read-only and recommends nothing; the 12 Orca read templates are unchanged. The classify.py change is display only: no class, rule result, evidence string or fenced_evidence value changes.
- The exact wording of every contract edit is in the merged fix named in ./source.md; where this plan and that wording differ, the "Self-review adjustments" section of the merged fix wins.
- Never edit anything under .claude/ by hand: edit src/superclaude/ and run make sync-dev.
Start sha: 5b2523be720fd40633c014660d444537185124e1
Diff against the start snapshot: (git diff 5b2523be720fd40633c014660d444537185124e1 -- src/superclaude/core/WORKER-CONTRACT.md; one changed line, now line 217, the paragraph after the ladder table; Task 1's bullet and S8 row were already in the start snapshot. The new text appended after the last original sentence "Nudges, asks, heartbeats, repeated identical reads and context exhaustion are never stall proofs." is:)
```
+ In WC-6, S3, S6, L4 and this paragraph, "Orca's positive proof that the worker exited" means an `exited` verdict or exit notice that the exit check of WC-6 has confirmed: an `exited` word alone is a claim, and the exit escalation's "Start it again" is a suggestion, not an instruction. The read-only process listing of the worker's own session, found through its ccsession tab record, is an L1 read of that session only, so the project filter of WC-19 still holds, and no new Orca verb is added.
```
Codegraph context: index_state: fresh; checked_at: 2026-12-22T18:21:18Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1620; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1620. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the change is Markdown text only (no symbol); dependents are the tests named in the task, which Q6 ran: uv run pytest tests/skills/test_worker_contract.py gave 1640 passed.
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

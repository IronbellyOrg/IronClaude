b7a5ec2a4e20cfb8523281f4fc7a4d0c475166cb
Review one task for spec compliance.

Task brief: ## Task 5: Test the contradicted-exit note in test_classify.py, including a replay through classify_all

Depends on: Task 4

In tests/sweep/test_classify.py add new tests after the exited-row tests (the group that ends near line 855), using the helpers make_ctx (line 137), orca (line 149) and row (line 162) and the existing imports; edit no existing test. The new tests are: the literal note text and that it does not start with any UNREAD_NOTES string; a later record gives the note and keeps NOTE_EXITED_UNREADABLE and the fallback class; margin bounds (exactly 60 seconds gives no note, 61 seconds gives the note); a genuine exit with last_activity before dispatch_ended gives no note; no contradiction when dispatch_ended, last_activity or a readable transcript is missing, or the verdict is not exited; rule 2 declines STALLED when later records exist; an ended turn with no later record stays unconfirmed; the note survives the forced could-not-determine path (_force_unknown, line 505); a path B old session is flagged; a replacement session does not contradict; the note changes nothing but the notes tuple; a last record of type queue-operation only still gives the note (documenting the known limit). At least one test goes through classify_all(inp, ctx) (line 1052) with a joined transcript, using the row with the contradiction, and checks that the resulting row has the display-only note and that rule 2 declines STALLED; this positive replay is the test that must fail when the Task 4 detector is reverted, and it is the runtime replay for the pipeline hardening check HC1 (F4). A control test shows that the same row without the contradiction (last_activity before the close) has no note; it also passes with an always-false detector, so it is a control only (F4).

Revert proof (F4): once the tests pass, revert the Task 4 change to _exit_contradicted so that it always returns false, run the positive replay test, save the failing output as ./artifacts/revert-proof.log inside the plan package, then restore the Task 4 change and run the test again to see it pass.

Acceptance criteria:
- T5.AC1: tests/sweep/test_classify.py holds the tests above under clear names and uv run pytest tests/sweep/test_classify.py passes, with the existing tests at lines 788 to 855 unchanged.
- T5.AC2: At least one new test calls classify_all; the positive replay (the row with the contradiction) is the test that fails if _exit_contradicted is reverted to always false, and the no-contradiction row is only a control (F4).
- T5.AC3: ./artifacts/revert-proof.log in the plan package is the evidence of the revert proof (F4); it records the deliberately reverted state, is not a statement that this task passed, and is not attached to any task's complete line.
- T5.AC4: uv run pytest tests/sweep passes in full.
Global constraints: ## Constraints
- Only the files named in the tasks change: src/superclaude/core/WORKER-CONTRACT.md, docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, src/superclaude/cli/sweep/classify.py, and the test files tests/skills/test_worker_contract.py, tests/sweep/test_classify.py, tests/coord_watch/test_observation.py, tests/sweep/test_inbox_source.py.
- No pinned wording changes: the contract edits are additive and leave these intact: the first sentence of WC-6 and the phrase "after Orca's positive proof that the worker exited" (line 92), line 94, the L4 row (line 213) and the phrases "A sleeping worker is not dead." and "waits for the person (L5); that alone is never proof of death" (line 216), WC-5 (line 69), WC-14 (line 73), the wait line (line 137), the `[ASK-RELAY]` and `[SWEEP-CHANGE]` clauses of the per-type bullet (line 145), the S9 row prefix, lines 49 and 494. The worker brief (src/superclaude/cli/issue_pipeline/worker-brief.txt) is not changed, because its Report line and line order are pinned in tests/issue_pipeline/test_brief.py.
- The sweep stays read-only and recommends nothing; the 12 Orca read templates are unchanged. The classify.py change is display only: no class, rule result, evidence string or fenced_evidence value changes.
- The exact wording of every contract edit is in the merged fix named in ./source.md; where this plan and that wording differ, the "Self-review adjustments" section of the merged fix wins.
- Never edit anything under .claude/ by hand: edit src/superclaude/ and run make sync-dev.
Start sha: b7a5ec2a4e20cfb8523281f4fc7a4d0c475166cb
Diff against the start snapshot: Read /tmp/t1620/t5.diff (git diff b7a5ec2a4e20cfb8523281f4fc7a4d0c475166cb -- tests/sweep/test_classify.py src/superclaude/cli/sweep/classify.py; 192 added lines in tests/sweep/test_classify.py only, classify.py is unchanged against the start snapshot because Task 4 is already in it). The revert proof log is /home/coder/workspaces/worktrees/IronClaude/issue-1620/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-181606/artifacts/revert-proof.log (9 lines: lines 1 to 6 are the failing replay run with the detector forced to False, line 7 names that state, lines 8 and 9 are the restored run, 1 passed); the plan assigns this one evidence file to the reviewer, so reading it does not make the verdict cannot-verify. The sweep run is in .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-181606/artifacts/t5-test.log (1582 passed) and the lint run in artifacts/t5-lint.log (ruff check All checks passed!, ruff format 1 file already formatted).
Codegraph context: index_state: fresh; checked_at: 2026-12-22T18:21:18Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1620; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1620. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the change adds tests only and no symbol of product code changed in this task.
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

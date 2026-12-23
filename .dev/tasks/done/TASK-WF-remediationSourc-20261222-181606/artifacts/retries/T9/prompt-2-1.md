0b72d79a4cb820305eafae2428847f8699cc49c8
Review one task for spec compliance.

Task brief: ## Task 9: Update the technical reference where exited is called durable proof

Depends on: Task 1, Task 2, Task 3

In docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md read each line before editing and update: the S8 table row (line 890) to say that exited is Orca's claim and the exit check of WC-6 comes first; the L4 row (line 905) to say that Orca's positive proof means an exit the exit check confirmed; item 9 and item 11 of the worker-side list (lines 948 and 950: "`exited` is durable proof of stop or release" and the text on Orca's failActiveDispatchOnExit, stage process_exited, the "Agent exited unexpectedly" message and the rejected late worker_done) to record the observed false exits (38 of 43 Dispatches kept writing, Orca 1.4.295) and the recovery notice route; the glossary row "Stall proof" (line 2249) to say that an exit counts only after the exit check. State UNVERIFIED where a line says Orca reopens the Task, because the observed Tasks stayed ready, completed or failed with no later Dispatch of the same Task. Do not edit the late worker_done row at line 1715 (it concerns a sibling Dispatch). After the docs change run make sync-dev and make verify-sync so the .claude copy of the contract agrees with src/superclaude.

Acceptance criteria:
- T9.AC1: The five places named above no longer call an exited word durable or final proof by itself, and each names the exit check of WC-6; line numbers are re-read before editing because they come from a draft map.
- T9.AC2: make verify-sync exits 0 after make sync-dev, and nothing under .claude/ other than .claude/settings.json is staged.
- T9.AC3: make lint reports no new errors, and uv run pytest tests/skills tests/sweep tests/coord_watch tests/issue_pipeline passes.
- T9.AC4: The final review of the plan performs the off path review required by the pipeline hardening check HC5, and records it (F1).
Global constraints: ## Constraints
- Only the files named in the tasks change: src/superclaude/core/WORKER-CONTRACT.md, docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, src/superclaude/cli/sweep/classify.py, and the test files tests/skills/test_worker_contract.py, tests/sweep/test_classify.py, tests/coord_watch/test_observation.py, tests/sweep/test_inbox_source.py.
- No pinned wording changes: the contract edits are additive and leave these intact: the first sentence of WC-6 and the phrase "after Orca's positive proof that the worker exited" (line 92), line 94, the L4 row (line 213) and the phrases "A sleeping worker is not dead." and "waits for the person (L5); that alone is never proof of death" (line 216), WC-5 (line 69), WC-14 (line 73), the wait line (line 137), the `[ASK-RELAY]` and `[SWEEP-CHANGE]` clauses of the per-type bullet (line 145), the S9 row prefix, lines 49 and 494. The worker brief (src/superclaude/cli/issue_pipeline/worker-brief.txt) is not changed, because its Report line and line order are pinned in tests/issue_pipeline/test_brief.py.
- The sweep stays read-only and recommends nothing; the 12 Orca read templates are unchanged. The classify.py change is display only: no class, rule result, evidence string or fenced_evidence value changes.
- The exact wording of every contract edit is in the merged fix named in ./source.md; where this plan and that wording differ, the "Self-review adjustments" section of the merged fix wins.
- Never edit anything under .claude/ by hand: edit src/superclaude/ and run make sync-dev.
Start sha: 0b72d79a4cb820305eafae2428847f8699cc49c8
Diff against the start snapshot: Read /tmp/t1620/t9.diff (git diff 0b72d79a4cb820305eafae2428847f8699cc49c8 -- docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md; the only tracked file this task changed: 6 lines changed, one each at lines 704, 890, 905, 948, 950 and 2249 of the document; line 1715 is untouched). The task's other evidence: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-181606/artifacts/t9-verify.log (make verify-sync exit 0 after make sync-dev, All components in sync), artifacts/t9-lint.log (make lint exit 0), and artifacts/t9-test.log, which is new since the first review: it holds the summary lines of the full suite run (make test: 2 failed, 46784 passed) and says that no failure is in tests/skills, tests/sweep, tests/coord_watch or tests/issue_pipeline; the two failed tests are tests/engine/test_worker.py kill tests, outside this change, and that file passes alone (102 passed). Nothing is staged by this run. Pipeline hardening check HC5 (context of T9.AC4): the record is /home/coder/workspaces/worktrees/IronClaude/issue-1620/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-181606/artifacts/hc5-off-path-review.md (decision required, no waiver; performed by the fresh per-task reviewers and by the fresh archive-gate FINAL review, whose result is added to that file after it ran).
Codegraph context: index_state: fresh; checked_at: 2026-12-22T18:21:18Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1620; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1620. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the change is Markdown text only (no symbol).
Delta diff from the previous reviewed tree (empty on the first review): git diff 9657a0f1cc632f8162604d8dd7d7aea89bd845a4 -- docs src tests is empty: no product, docs or test file changed since the first review. The only change is the new evidence file artifacts/t9-test.log (and the hc5 record text unchanged).
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T9.AC3 at=.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-181606/artifacts/ anchor="uv run pytest tests/skills tests/sweep tests/coord_watch tests/issue_pipeline passes" chk=y,n,n,n family=ac3-test-evidence-missing fix=add artifacts/t9-test.log with the summary line of the finished run (passed, 0 failed) first=start origin=new: The pass claim for the pytest run has no evidence row. The first run failed on the file-mode problem in tests/skills/test_release_testing_build_template.py, and the rerun had not finished at review time.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-181606/artifacts/t9-test.log:4 and .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-181606/artifacts/t9-test.log:7 (the lines of the evidence log that hold the passed counts)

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

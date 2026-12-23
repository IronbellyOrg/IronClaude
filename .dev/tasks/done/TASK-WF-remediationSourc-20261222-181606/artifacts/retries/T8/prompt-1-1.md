1193d30291735a73594fbfb3d3d71a501b25d5d9
Review one task for spec compliance.

Task brief: ## Task 8: Pin the new contract sentences with a new test group

Depends on: Task 1, Task 2, Task 3

In tests/skills/test_worker_contract.py add a new group of tests (a new section at the end of the file or after the WC-6 pins) that read CONTRACT_PATH (line 19) through _contract() (line 1419) and check phrases of the new text: the exit check bullet name and its three signs, the 60 second margin and assistant records only, the two reads at least 5 minutes apart, the S8 row's exit check, the appended paragraph sentences (WC-6, S3, S6, L4 named, "Start it again" a suggestion, the process listing as an L1 read of the worker's own session), the coordinator bullet for `[REPORT-REFUSED]` before S9, and the WC-22 bullet (no --to, marker in subject and first body line, named exception to WC-14). Add a test that the pinned phrases listed in the Constraints of this plan are still present, and a test that WC-22 does not repeat the one-occurrence marker sentence. Edit no existing pin or the RULE_PHRASES table (line 25).

Acceptance criteria:
- T8.AC1: The new tests exist as a separate group, pass, and fail when the matching sentence is removed from src/superclaude/core/WORKER-CONTRACT.md.
- T8.AC2: uv run pytest tests/skills/test_worker_contract.py passes with every existing test unchanged.
Global constraints: ## Constraints
- Only the files named in the tasks change: src/superclaude/core/WORKER-CONTRACT.md, docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, src/superclaude/cli/sweep/classify.py, and the test files tests/skills/test_worker_contract.py, tests/sweep/test_classify.py, tests/coord_watch/test_observation.py, tests/sweep/test_inbox_source.py.
- No pinned wording changes: the contract edits are additive and leave these intact: the first sentence of WC-6 and the phrase "after Orca's positive proof that the worker exited" (line 92), line 94, the L4 row (line 213) and the phrases "A sleeping worker is not dead." and "waits for the person (L5); that alone is never proof of death" (line 216), WC-5 (line 69), WC-14 (line 73), the wait line (line 137), the `[ASK-RELAY]` and `[SWEEP-CHANGE]` clauses of the per-type bullet (line 145), the S9 row prefix, lines 49 and 494. The worker brief (src/superclaude/cli/issue_pipeline/worker-brief.txt) is not changed, because its Report line and line order are pinned in tests/issue_pipeline/test_brief.py.
- The sweep stays read-only and recommends nothing; the 12 Orca read templates are unchanged. The classify.py change is display only: no class, rule result, evidence string or fenced_evidence value changes.
- The exact wording of every contract edit is in the merged fix named in ./source.md; where this plan and that wording differ, the "Self-review adjustments" section of the merged fix wins.
- Never edit anything under .claude/ by hand: edit src/superclaude/ and run make sync-dev.
Start sha: 1193d30291735a73594fbfb3d3d71a501b25d5d9
Diff against the start snapshot: Read /tmp/t1620/t8.diff (git diff 1193d30291735a73594fbfb3d3d71a501b25d5d9 -- tests/skills/test_worker_contract.py; the only file this task changed: 93 added lines at the end of the file, no existing line edited; the contract text the pins read is src/superclaude/core/WORKER-CONTRACT.md as left by Tasks 1 to 3).
Codegraph context: index_state: fresh; checked_at: 2026-12-22T18:21:18Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1620; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1620. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the change adds tests only and no symbol of product code changed in this task. Q6 ran: uv run pytest tests/skills/test_worker_contract.py tests/skills/test_launch_prompt_handoff.py gave 1795 passed (.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-181606/artifacts/t8-test.log); ruff check and ruff format --check passed (artifacts/t8-lint.log).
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

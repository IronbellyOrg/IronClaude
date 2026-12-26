807b0f9940c626755732263aca5dfc2aefa80b90
Review one task for spec compliance.

Task brief: Task 4 (ledger id T4) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-071622/TASK-WF-designSpecR2-20261225-071622.md: read its section '## Task 4' in full (body and 'Acceptance criteria'). The AC ids are T4.AC1 to T4.AC10, the 10 acceptance bullets in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1793. The test log of the implementer's run is /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-071622/artifacts/t4-test.log.
Global constraints: the '## Constraints' section of the same plan file; read it in full.
Start sha: 807b0f9940c626755732263aca5dfc2aefa80b90
Diff against the start snapshot: saved at /tmp/sc-impl-1793/T4-r2-1.diff (read it in full; it holds this task's changes to: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md, tests/commands/test_auggie_review_engine.py). You may read the current files in the repository to check line numbers.
Delta diff from the previous reviewed tree (empty on the first review): saved at /tmp/sc-impl-1793/T4-delta-2-1.diff (read it in full)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/commands/test_auggie_review_engine.py:711 anchor="Each task that edits one of the seven files adds the two scans for that file" chk=n,n,n,y family=two-scans-skill fix=In test_wave2_holds_none_of_the_nine_strings, call the existing helper assert_two_scans(WAVE2, "SKILL Wave 2") in place of the nine-string loop, so the Wave 2 section is also searched for the letters glm. covers="The two scans" of a file are ENGINE-TEST checks that the file holds none of the nine strings and no GLM model name first=A1 origin=new: Task 4 edits SKILL but its new test scans Wave 2 for the nine strings only. The helper at TEST:83-88 is still called only for PROMPTS (TEST:104), so no check searches any part of SKILL for a GLM model name. SKILL holds no such name today, so this is a missing guard, not a live fault. Tasks 2 and 3 left the same gap, and the Task 4 acceptance bullets ask only for the nine strings, so the orchestrator may read the constraint as a whole-file scan due later.
Saved-probe re-check hit locations (may be empty): tests/commands/test_auggie_review_engine.py:83:def assert_two_scans(text: str, name: str) -> None:
tests/commands/test_auggie_review_engine.py:85:    for s in NINE_STRINGS:
tests/commands/test_auggie_review_engine.py:104:    assert_two_scans(PROMPTS, "PROMPTS")
tests/commands/test_auggie_review_engine.py:175:    assert_two_scans(SKILL_HEAD, "SKILL up to Wave 1")
tests/commands/test_auggie_review_engine.py:711:    assert_two_scans(WAVE2, "SKILL Wave 2")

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

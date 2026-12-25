e0d6124cc31eb464b1be3bc7b1f7cae6a876337c
Review one task for spec compliance.

Task brief: Task 16 "Wire prepare to the roles file, the policy, the briefs and the reuse path" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 16:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T16.AC1 (with `T3Model01` unset and no `SUPERCLAUDE_REVIEW_ENV`, `prepare` exits 6 `env_not_gateway`; an unproven fixture roles file exits 6 `route_unproven`; a fixture holding the release minimum with `gpt-6.1-terra` unproven succeeds; one failed fallback seat succeeds on the remaining ladder; below the minimum exits 6; a missing agent file exits 6 `route_unproven`; a missing brief exits 2), T16.AC2 (every brief path in the prepare JSON and in the assemble output is inside the run folder and its hash equals the package brief's (F6)), T16.AC3 (a second `prepare` on an unchanged published run returns `reused: true` with no new run folder; an edited OUT gives exit 7 `out_edited`), T16.AC4 (no option, flag or environment variable names a test roles file, agents folder or briefs folder), T16.AC5 (the tests of Tasks 12, 13 and 14 pass, each with an explicit context-object fixture), T16.AC6 (start state: none, reads no runtime id at start: src/superclaude/cli/review/__init__.py:19). The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (sections 4.1, 5.2, 5.3, 6.1, 7.1, "Departures from the design text") and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md (2.5, 2.6, 3.3). Known and intended: the four brief files do not exist in the package yet (Task 28 writes them), so the package-bytes comparison test is skipped until then; the parent added one item to this task beyond the plan text, writing `chunks/<id>.txt` and `chunks/<id>.p<k>.txt` (design section 4.1) and naming them in the JSON under `chunk_files`; one existing test's ban on `select_env` was narrowed to import time because the task requires the call.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28 (read them in the plan file above).
Start sha: e0d6124cc31eb464b1be3bc7b1f7cae6a876337c
Diff against the start snapshot: /tmp/review-issue1402/T16-diff.patch (1057 lines); read it, and read the live files it names (src/superclaude/cli/review/handoff_cmd.py, tests/review/test_review_handoff_prepare.py and the three changed test files). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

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

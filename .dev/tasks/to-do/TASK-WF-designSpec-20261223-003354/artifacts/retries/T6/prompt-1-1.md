85c8eeb276331a6efab6f084f8a14432d0968f05
Review one task for spec compliance.

Task brief: Task 6 "Add the chunk plan, pages and waves" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md, plan lines 105 to 119 (body and "Acceptance criteria:"). Read those lines in full; they hold the exact chunking rules (greedy cut at line boundaries, hard budget chunk_chars, prefer to end before a human prompt in the last 20% of the budget, no record in two chunks, a tool_use and its tool_result at most 5 lines apart close the chunk before the tool_use when they do not fit, ranges tile [1, N], fidelity tiers F1 and F2 recomputed until at most n_max fit, a skeleton of prompts and file paths older than the oldest chunk, n_max()==0 gives the skeleton alone, pages, waves, content_key, chunks.json and waves.json with plan_sha256). Its four acceptance-criteria bullets are, in order, T6.AC1 (the pytest file passes a property test over 200 seeded logs: ranges tile [1, N] with no gap or overlap, no chunk exceeds Budget().chunk_chars, no record is in two chunks, a tool pair within 5 lines is never split, pages never exceed Budget().page_chars, waves newest first with at most 3 ids; limits read from Budget, never literals in the tests), T6.AC2 (boundary tests at n_max, n_max + 1 and 2 * n_max + 1 greedy chunks, with n_max = 24 and n_max = 30, show the F1 and F2 thresholds and a skeleton only older than the oldest planned chunk; a n_max of 0 gives the skeleton alone), T6.AC3 (the same frozen bytes give the same chunks.json sha256 on two runs), T6.AC4 (the content_key changes when only one chunk's lines change). The design text (section 5.4 C6, section 6.2, MR sections 2.3 stage 3, 4.1, 4.2, 4.3, and the section "Departures from the design text") is in /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md. Known: intake drops tool_use_id, so a tool pair is matched by position within 5 lines; this is a choice the plan text allows ("at most 5 lines apart").
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28 (read them in the plan file above).
Start sha: 85c8eeb276331a6efab6f084f8a14432d0968f05
Diff against the start snapshot: the product diff since the start snapshot (new files in full) is in /tmp/review-issue1402/T6-diff.patch; read it, and read the live files it names (src/superclaude/cli/review/handoff/chunking.py, tests/review/test_review_handoff_chunking.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-1402, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope; the module reuses roles.py, intake.py (private names _clip, _dump, _text_of) and runstate.py from earlier tasks (read-only); no other dependents.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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

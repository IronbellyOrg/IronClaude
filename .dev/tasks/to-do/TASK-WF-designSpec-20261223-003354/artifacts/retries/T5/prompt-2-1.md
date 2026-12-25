0e52c2c0ac627b332077edabcbf56beb40b41b8d
Review one task for spec compliance.

Task brief: Task 5 "Add the deterministic facts and critical facts" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md, plan lines 89 to 103 (body and "Acceptance criteria:"). Read those lines in full; they list the facts.json content. Its four acceptance-criteria bullets are, in order, T5.AC1 (the pytest file passes: one test per extractor; the last unanswered prompt is found; a standing instruction that sits in a tool result cut by reduction is still extracted from the full record; two runs on the same input give the same sha256), T5.AC2 (a canary token placed in a tool result, in a shell command and in a human prompt is absent from facts.json, three assertions, and the hit count is recorded by pattern name), T5.AC3 (the last 5 human prompts and the critical facts are produced without any model call; the test imports no client and runs offline), T5.AC4 (a fixture log with no human prompt yields an empty human_prompts list and a critical list that states so, not an exception). The design text (section 5.4 C5, section 6.2, MR sections 2.3 stage 2 and 5.4, and the section "Departures from the design text") is in /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md. Note: the hit count by pattern name is returned on the Facts object (`Facts.redactions`) and not as a key of facts.json; judge T5.AC2 against the plan words and the section 6.2 facts table.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28 (read them in the plan file above).
Start sha: 0e52c2c0ac627b332077edabcbf56beb40b41b8d
Diff against the start snapshot: the product diff since the start snapshot (new files in full) is in /tmp/review-issue1402/T5-diff-r2-1.patch; read it, and read the live files it names (src/superclaude/cli/review/handoff/facts.py, tests/review/test_review_handoff_facts.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-1402, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope; the module reuses safety.py, runstate.py and intake.py from earlier tasks (read-only); no other dependents.
Delta diff from the previous reviewed tree: /tmp/review-issue1402/T5-delta-r2-1.patch (a fix pass in facts.py and its test file: the latest_status text is redacted before it is cut, an unanswered tool call is tracked as a pending permission prompt, and four tests were added).
Earlier blocking findings of this start:
F5.1 ac=scope at=src/superclaude/cli/review/handoff/facts.py:341 anchor=/tmp/review-issue1402/T5-diff.patch:347 chk=n,n,y,n family=cut-before-redact fix=redact the whole status text first, then take the last CRITICAL_CAP characters, and add a canary test with a token that crosses the 500-character tail boundary: latest_status cut the raw assistant text to its last 500 characters and only then redacted it, so a token crossing the cut lost its prefix and escaped redaction
F5.2 ac=T5.AC1 at=src/superclaude/cli/review/handoff/facts.py:222 anchor="the last unanswered prompt is found" chk=y,n,n,n family=pending-permission-prompt fix=treat the last tool call with no paired result at the end of the log as a pending permission prompt and add a test covers="the last unanswered question or permission prompt": only a question ending in ? or an AskUserQuestion call counted; a permission prompt (an unanswered tool call) was never recognized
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

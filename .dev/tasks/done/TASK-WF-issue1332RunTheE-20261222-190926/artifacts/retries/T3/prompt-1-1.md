2cfe4361f54a9d7b9ddb6d9d7c160cd1b0018359
Review one task for spec compliance.

Task brief: Task 3: Add the delivery-not-model-behaviour sentence to the suite docstring. Plan: /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/TASK-WF-issue1332RunTheE-20261222-190926.md (Task 3 section, lines 65 to 78; read it). Covers REQ-1332001. Text: read the module docstring of tests/paid/test_terminal_asks_real.py (lines 1 to 19); add one sentence, as new text after line 8 (the end of the paragraph that starts "What a pass proves"; not inside an existing sentence), saying that a pass is evidence of delivery by the relay path and not of what the model wrote or would write on its own; the phrases "coordinator's mailbox" and "not that a person saw it" stay in the docstring because the free test test_the_module_docstring_states_what_a_pass_proves_and_the_tail_is_gone (tests/paid/test_harness.py lines 2067 to 2074) asserts them; change no other line; when the docstring already holds such a statement make no edit and say so in ./artifacts/t3-docstring.md, which also lists the changed lines.
Acceptance criteria (AC ids):
T3.AC1: `./artifacts/t3-docstring.md` quotes the added sentence (or states that none was needed) and lists the changed line numbers.
T3.AC2: `git diff -- tests/paid/test_terminal_asks_real.py` shows only added lines that are inside the module docstring, and `git diff --stat` for the whole checkout shows that file only (plus untracked package files).
T3.AC3: The sentence says that the suite proves delivery and not the model's own behaviour, and the pass rule (`delivered_within_limit` and its assertions) is unchanged.
(`./artifacts/` means the package folder /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/.)

Global constraints: Plan "## Constraints" (read the plan file above, lines 17 to 25). Items: no product code, harness, sweep or assertion is edited, the pass rule is left as it is, and the only edit the plan allows is one docstring sentence in tests/paid/test_terminal_asks_real.py (Task 3), made after the paid run so the run stays on unchanged code; the paid suite is started exactly once and by the coordinator; a default-cap run means none of seven inherited variables reaches it; raw run evidence goes to the git-ignored folder `.dev/eval-runs/issue-1332-paid-run/` and is never staged; skipped or errored cases are never a pass.
Start sha: 2cfe4361f54a9d7b9ddb6d9d7c160cd1b0018359
Diff against the start snapshot: `git diff 2cfe4361f54a9d7b9ddb6d9d7c160cd1b0018359 -- tests/paid/test_terminal_asks_real.py` (run it yourself, the file is tracked): two added lines, new lines 9 and 10 of the module docstring, after the sentence "This suite does not test that leg." Untracked file created by this task: /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/t3-docstring.md (read it in full). `git diff --stat` of the checkout shows only tests/paid/test_terminal_asks_real.py. The executor also ran `uv run ruff check` on that file (passes) and the free guard test named above (passes). The executor appended ledger lines to progress.md (ledger, not a task file).
Codegraph context: index_state: fresh; checked_at: 2026-12-22T19:12:54Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1332; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1332. call codegraph only when index_state: fresh, never to widen scope. Q2b: the change is inside a module docstring, no symbol was changed, so no dependents were listed except the one guard test the plan names (tests/paid/test_harness.py lines 2067 to 2074, Grep/Read floor).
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

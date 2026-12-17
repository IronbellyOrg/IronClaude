055716fe27e25991b14d9f9c0693718aed813571
Review one task for spec compliance.

Task brief: ## Task 1: Rewrite Will Do and Will Not Do in the skill and the command

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` (sections `## Will Do` and `## Will Not Do`) and `src/superclaude/commands/iteration-clickup.md` (`**Will:**` and `**Will Not:**` under `## Boundaries`), with the same text in both. Source section: Part A.

In Will Do keep the first bullet (read one approved planning run and write the preview) and the last bullet (the return contract and the result block) as they are, and replace the four bullets between them with these four, in this order:
- Answer a request for an approval or a write with the fixed sentence that says it is not built in this version, and write nothing to ClickUp or GitHub.
- Keep the iteration key, the imported receipts and the events of each run in the journal under the team's shared `state_root`.
- Report, as a finding of the preview, a task in ClickUp that looks like one of its items but that no mapping or imported receipt holds.
- Offer in the preview to close an old item with a comment that states each story's outcome, and close nothing in this version.

In Will Not Do replace the first bullet with "Delete anything in ClickUp or touch logged time." and the second bullet with "Write to ClickUp; this version has no approval or write step." Leave every other Will Not Do bullet unchanged.

Acceptance criteria:
- T1.AC1: The Will Do and Will Not Do lists of `SKILL.md` and the Will and Will Not lists of the command's `## Boundaries` are equal word for word, and `uv run pytest tests/commands/test_iteration_clickup_command.py -q` passes (the parity test at lines 234 to 241 compares them).
- T1.AC2: `grep -n "probe-delete" src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md src/superclaude/commands/iteration-clickup.md` prints nothing, and `grep -rn "probe-delete" tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py` prints nothing (no test asserts the old text; update one if it does).
- T1.AC3: `uv run pytest tests/skills/test_iteration_clickup_protocol.py -q` passes, so the headings and the tables of `SKILL.md` that it checks still hold.
Global constraints: - Edit only under `src/superclaude/` (never `.claude/`), plus `docs/user-guide/commands.md`, `docs/designs/sc-iteration-clickup.md` and the result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-strip-clickup.md`.
- The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), its data files and its templates are not changed.
- Plain English, no em dash and no en dash, and no size number written as a limit in any new text.
- Edit a file only after reading it; find each statement by its text and use the line numbers of the source only as a hint.
Start sha: 055716fe27e25991b14d9f9c0693718aed813571
Diff against the start snapshot: the output of `git diff 055716fe27e25991b14d9f9c0693718aed813571` for the touched files is in the file /tmp/clk-impl/T1-diff-1-1.patch (Read it; it holds 53 lines)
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

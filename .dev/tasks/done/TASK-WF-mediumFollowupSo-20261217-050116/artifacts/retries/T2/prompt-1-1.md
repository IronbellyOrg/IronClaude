2632ea7485501107ec73d938e5edef6375e37a1c
Review one task for spec compliance.

Task brief: ## Task 2: Say the planning skill does not call this command in this version

Depends on: Task 1

Edit `src/superclaude/commands/iteration-clickup.md`, `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` and the `/sc:iteration-clickup` section of `docs/user-guide/commands.md`. Source section: Part B. First run `grep -n "wave 13" ` on those files and on `src/superclaude/skills/sc-iteration-clickup-protocol/refs/` and use the lines found.

In the command: the Triggers sentence loses "or the planning skill's wave 13 calls it through the Skill tool" and keeps the rest; the sentence under the usage examples "The first line is the call the planning skill's wave 13 makes." becomes "The first line starts a run; the planning skill does not call it in this version."; the Related Commands row for `/sc:iteration-plan` becomes "Makes the plan this command reads; the planning skill does not call this command in this version; this command plans nothing".

In `SKILL.md`: the start form bullet "The planning skill's wave 13 uses this form only." becomes "A later version of the planning skill will call this form only; this version does not."; the paragraph "A call from the planning skill's wave 13 prints the block ..." starts instead "A call from another skill prints the block and returns with no `DECISION NEEDED:` line: the wait travels in the contract file." and keeps the rest of the paragraph.

In the user guide: the Related line "(makes the plan this command reads and calls it at its last wave)" becomes "(makes the plan this command reads; it does not call this command in this version)". Do not edit `docs/designs/sc-iteration-clickup.md` in this task: the design page states what the design plans.

Acceptance criteria:
- T2.AC1: `grep -n "wave 13\|calls it at its last wave\|calls it at wave 13" src/superclaude/commands/iteration-clickup.md src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` prints nothing, and the same search over `src/superclaude/skills/sc-iteration-clickup-protocol/refs/` and over the `/sc:iteration-clickup` section of `docs/user-guide/commands.md` prints no statement that the planning skill calls this command.
- T2.AC2: `uv run pytest tests/commands/test_iteration_clickup_command.py tests/skills/test_iteration_clickup_protocol.py -q` passes.
Global constraints: - Edit only under `src/superclaude/` (never `.claude/`), plus `docs/user-guide/commands.md`, `docs/designs/sc-iteration-clickup.md` and the result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-strip-clickup.md`.
- The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), its data files and its templates are not changed.
- Plain English, no em dash and no en dash, and no size number written as a limit in any new text.
- Edit a file only after reading it; find each statement by its text and use the line numbers of the source only as a hint.
Start sha: 2632ea7485501107ec73d938e5edef6375e37a1c
Diff against the start snapshot: the output of `git diff 2632ea7485501107ec73d938e5edef6375e37a1c` for the touched files is in the file /tmp/clk-impl/T2-diff-1-1.patch (Read it; it holds 64 lines)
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

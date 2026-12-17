110877fb4b3c5841098a43f0f8a3d1ce942ca0d7
Review one task for spec compliance.

Task brief: ## Task 1: Restore the two session instructions in SKILL.md

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` (M-1 of `./source.md`). In "The three waits", replace the sentence "When the clash comes from an iteration named in `receipt_imports`, no ruling is taken (`refs/intake.md`)." of the `E-CLK-ITERATION-KEY` bullet by a sentence that says: for a clash that comes from an iteration named in `receipt_imports`, the `DECISION NEEDED:` line offers no ruling line and carries no `next`, so do not offer the ruling line and do not relay the block's `next`; tell the person to correct that entry in the team file and start again (`refs/intake.md`). In the Error handling table, in the last cell of the row "Approvals and writes (not built in this version), and a task that no mapping holds", add that `E-CLK-UNMAPPED-MATCH` arrives as a finding in the block's `escalations`, so the session also prints its `told` sentence from `data/error-codes.json`. Change nothing else in the file.

Acceptance criteria:
- T1.AC1: The `E-CLK-ITERATION-KEY` bullet says to withhold the ruling line and the block's `next` for a receipt-import clash (the `DECISION NEEDED:` line then offers no ruling line and carries no `next`) and to tell the person to correct the entry, and the words "relay the `escalations` ruling line" for the other case are still there.
- T1.AC2: The approvals row says `E-CLK-UNMAPPED-MATCH` arrives as a finding in `escalations` and that its `told` sentence is printed; the row still names exactly the same six codes.
- T1.AC3: `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py tests/skills/test_turn_end_marker.py -q` passes (every code is still once in the Codes column, and the Will Do and Will Not Do sections are unchanged).
- T1.AC4: No wide dash and no path under `src/superclaude` is added to the file.
Global constraints: - The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), the data files and the templates are not changed. Delete, do not move. No new file and no size number used as a limit.
- Edit only `src/`, `tests/` and `docs/`. The `.claude/` mirrors are made by `make sync-dev` and are not edited by hand.
- No em dash and no en dash in any text written.
- `docs/user-guide/commands.md` line 492 and the file `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` are not edited.
Start sha: 110877fb4b3c5841098a43f0f8a3d1ce942ca0d7
Diff against the start snapshot: the output of `git diff 110877fb4b3c5841098a43f0f8a3d1ce942ca0d7` for the touched files is in the file /tmp/clk-impl/T1-diff-1-1.patch (Read it; it holds 22 lines)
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

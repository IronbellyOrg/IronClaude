e3d17a535b32f055af6ddd1b42f8ef9a6bd8e8e7
Review one task for spec compliance.

Task brief: ## Task 5: Remove the scanner and codes negative tests from the protocol test

Edit `tests/skills/test_iteration_clickup_protocol.py` (M-2 of `./source.md`). Delete the three negative tests of the codes check (`test_a_code_dropped_from_the_data_fails`, `test_a_code_added_to_the_data_only_fails`, `test_a_code_outside_the_table_in_a_ref_fails`) and every test from the text-rules block to the end of the file: the negative tests of the literals, `orca`, dash and write-verb, source-path, evidence-string, owner-file, imports, token-name, planning-names and git-ignore scanners, their paired passing tests on a copy, and the `repo_copy` fixture. Keep every `check_*` function, every positive test on the real skill folder (lines before the paired-negatives block), the `copy` fixture and the `_edit` and `_append` helpers, and every class A, class P and class B template negative test. Then remove the imports and module constants that nothing uses any more, so ruff is clean.

Acceptance criteria:
- T5.AC1: `uv run pytest tests/skills/test_iteration_clickup_protocol.py -q` passes and `uv run ruff check` and `uv run ruff format --check` pass on the file.
- T5.AC2: The file has no test that edits a copy of the skill to trip a scanner or the codes check, and still has the class A, P and B template negative tests and the 17 positive tests on the real skill.
- T5.AC3: No import or constant of the file is unused, and `tests/skills/test_iteration_plan_protocol.py` still imports and is unchanged.
Global constraints: - The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), the data files and the templates are not changed. Delete, do not move. No new file and no size number used as a limit.
- Edit only `src/`, `tests/` and `docs/`. The `.claude/` mirrors are made by `make sync-dev` and are not edited by hand.
- No em dash and no en dash in any text written.
- `docs/user-guide/commands.md` line 492 and the file `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` are not edited.
Start sha: e3d17a535b32f055af6ddd1b42f8ef9a6bd8e8e7
Diff against the start snapshot: the output of `git diff e3d17a535b32f055af6ddd1b42f8ef9a6bd8e8e7` for the touched files is in the file /tmp/clk-impl/T5-diff-1-1.patch (Read it; it holds 299 lines)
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

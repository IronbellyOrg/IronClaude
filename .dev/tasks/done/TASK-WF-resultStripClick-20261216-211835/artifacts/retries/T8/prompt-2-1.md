2ccb0e3cdde82c3fc85284b63a91a904542641a6
Review one task for spec compliance.

Task brief: ## Task 8: Reduce tests/skills/test_iteration_clickup_protocol.py

Depends on: Task 6

Edit `tests/skills/test_iteration_clickup_protocol.py` (R22). Remove: `check_headings` exact-order form (replace it by a check that `## Error handling`, `## Will Do` and `## Will Not Do` are present as the closeout test does) and the `HEADINGS` list; `check_steps_refs`; `check_lead_sentence` and `LEAD_OPENING`; `check_not_built` and `NOT_BUILT_REFS`, `NOT_BUILT_WORDS`; the refs/errors.md half of `check_error_codes` (keep the matrix against data both ways, no duplicate code, and no code outside the table in prose or templates); `check_codes_named_in_tests`; their positive tests; and every copy-and-break test that mutates SKILL.md or a ref: the tests for headings, name and tools, the file table, steps, the lead sentence, the not-built refs, the matrix and the error table (from `test_a_long_skill_md_and_long_refs_are_not_a_failure` through `test_a_code_no_test_file_names_fails`, except the negatives of the kept checkers listed next, which stay: R22 removes only the tests of a removed checker), and also `test_a_file_named_only_in_the_run_file_table_is_not_a_skill_file`, which edits `refs/files.md` that Task 2 deletes (F1) (R2:M1). Keep the checkers and tests for name and tools, the files table equals the folder, template rows, class A, class P, class B and their copy-and-break tests on templates, no literals, no orca command, no wide dash or write verb, source tree path, owner files never read, script imports, token name, planning names and git ignore, with their negatives, except that the negatives of the name and tools, files table and template rows checkers (they edit SKILL.md) are removed (F2). Retarget every kept test that edits `refs/read.md` or `refs/derive.md` (Task 2 deletes both), positive or negative, to `refs/intake.md` (B1, N1). Remove imports and helpers left unused (`_steps_of`, `_prose` only if unused, `check_templates_stub_first` import only if unused) so ruff is clean.

Acceptance criteria:
- T8.AC1: `uv run pytest tests/skills/test_iteration_clickup_protocol.py -q` passes, and `uv run ruff check tests/skills/test_iteration_clickup_protocol.py` and `uv run ruff format --check` on it pass with the repo's pinned ruff.
- T8.AC2: The file contains no test of a removed or structure checker that copies SKILL.md or a ref and edits a sentence (the negatives of the kept scanner and template checkers stay, and every kept test that edits `refs/read.md` or `refs/derive.md`, positive or negative, is retargeted to `refs/intake.md`) (F2, N1), and no check of a `refs/` file's cells against `data/error-codes.json`.
- T8.AC3: The test file still imports `DENY_BRANCHES`, `DENY_NAMES`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows` from `tests/skills/test_iteration_plan_protocol.py` only for what it uses, and `tests/skills/test_iteration_plan_protocol.py` is not changed.
Global constraints: - The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), the data files, the templates and every driver and library test under `tests/skills/iteration_clickup/` are not changed, except the one test file named in Task 10. Their tests must still pass.
- Delete, do not move. No new file, no new section, no new rule, no size number used as a limit in any file or test. A sentence that is removed but is the only place a needed session behaviour is stated is replaced by one short sentence in the place the exemplars put it.
- Edit only `src/`, `tests/` and `docs/`. The `.claude/` mirrors are produced by `make sync-dev` and are not edited by hand, except that Task 12 removes the mirror copies of the nine deleted refs (B2).
- Plain English, no wide dashes (en or em) in any file written.
- The removal list R1 to R24 and the template of `./source.md` sections 1 and 2 are the scope. Sections 3 to 8 of the source (counts, check rounds, test output, deviations, not verified) are the builder's report and are written by the person running this plan, outside these tasks.
Start sha: 2ccb0e3cdde82c3fc85284b63a91a904542641a6
Diff against the start snapshot: the output of `git diff 2ccb0e3cdde82c3fc85284b63a91a904542641a6` for the touched files is in the file /tmp/clk-impl/T8-diff-2-1.patch (Read it; it holds 602 lines)
Delta diff from the previous reviewed tree (empty on the first review): see the file /tmp/clk-impl/T8-delta-2-1.patch
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T8.AC2 at=tests/skills/test_iteration_clickup_protocol.py:806 anchor="every kept test that edits `refs/read.md` or `refs/derive.md`, positive or negative, is retargeted to `refs/intake.md`" chk=y,n,n,n family=retarget-derive fix=change the refs/texts.md row of test_telling_the_session_to_read_an_owner_file_fails to refs/intake.md first=A1 origin=new: the former refs/derive.md row was sent to refs/texts.md, not refs/intake.md
F1.2 sev=blocking trigger=B4 ac=T8.AC2 at=tests/skills/test_iteration_clickup_protocol.py:249 anchor="keep the matrix against data both ways, no duplicate code, and no code outside the table in prose or templates ... R22 removes only the tests of a removed checker" chk=n,n,n,y family=dropped-kept-negative fix=restore test_a_code_outside_the_table_in_a_ref_fails, retargeted to refs/intake.md first=A1 origin=new: the kept scan at lines 246-250 lost its only negative test
Saved-probe re-check hit locations (may be empty): tests/skills/test_iteration_clickup_protocol.py:249
tests/skills/test_iteration_clickup_protocol.py:465
tests/skills/test_iteration_clickup_protocol.py:583
tests/skills/test_iteration_clickup_protocol.py:812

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

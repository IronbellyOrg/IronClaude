5617b13786d77b140b5d6b1533cf336698d8a614
Review one task for spec compliance.

Task brief: ## Task 10: Remove the ref-pinning tests from test_inputs_contract.py

Depends on: Task 6

Edit `tests/skills/iteration_clickup/test_inputs_contract.py` (R24). Remove `RETURN_CONTRACT_REF`, `READ_SECTION`, `WRITTEN_FILE`, `_read_section`, `_read_blocks`, `check_read_section`, `READ_SECTION_BREAKS`, `test_the_return_contract_ref_states_what_the_contract_says_per_file`, `test_the_read_section_check_fails_on`, `DRIVER_USES`, `TMP_CLAUSE_BLOCKS`, `_block_texts`, `check_driver_uses`, `check_tmp_clause`, `DRIVER_USE_BREAKS`, `TMP_CLAUSE_BREAKS` and the tests that use them (`test_the_ref_names_how_the_driver_uses_the_files_inputs_py_does_not_read` and the two break tests). Keep the tests of `inputs.READ_CONTRACT` and `unwritten_keys()`, and the scan of the planning-run paths (`plan_run_chains`, `driver_plan_run_paths`, `check_driver_plan_run_paths`, `DRIVER_PLAN_RUN_PATHS`, `SCAN_FAILING`, `SCAN_PASSING` and their tests). Change the message of `check_driver_plan_run_paths` so it no longer says to describe the use in `refs/return-contract.md`.

Acceptance criteria:
- T10.AC1: `uv run pytest tests/skills/iteration_clickup/test_inputs_contract.py -q` passes and ruff check and format check pass on the file.
- T10.AC2: The file reads no file under `refs/` or `SKILL.md`.
- T10.AC3: `grep -n "return-contract.md" tests/skills/iteration_clickup/test_inputs_contract.py` finds nothing.
Global constraints: - The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), the data files, the templates and every driver and library test under `tests/skills/iteration_clickup/` are not changed, except the one test file named in Task 10. Their tests must still pass.
- Delete, do not move. No new file, no new section, no new rule, no size number used as a limit in any file or test. A sentence that is removed but is the only place a needed session behaviour is stated is replaced by one short sentence in the place the exemplars put it.
- Edit only `src/`, `tests/` and `docs/`. The `.claude/` mirrors are produced by `make sync-dev` and are not edited by hand, except that Task 12 removes the mirror copies of the nine deleted refs (B2).
- Plain English, no wide dashes (en or em) in any file written.
- The removal list R1 to R24 and the template of `./source.md` sections 1 and 2 are the scope. Sections 3 to 8 of the source (counts, check rounds, test output, deviations, not verified) are the builder's report and are written by the person running this plan, outside these tasks.
Start sha: 5617b13786d77b140b5d6b1533cf336698d8a614
Diff against the start snapshot: the output of `git diff 5617b13786d77b140b5d6b1533cf336698d8a614` for the touched files is in the file /tmp/clk-impl/T10-diff-1-1.patch (Read it; it holds 242 lines)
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

5fa7e11bcbdc7ee78234db0ae60cc7e438b8152e
Review one task for spec compliance.

Task brief: ## Task 6: Pin the helper to the contract and run the full set

Depends on: Task 3, Task 5

Add a short test in `tests/skills/test_api_error_detection_run.py` that points the `Constants` loader at a `tmp_path` copy of `src/superclaude/core/WORKER-CONTRACT.md` with the 10-minute W floor, the 5-minute sweep line or the fenced retry message edited, and asserts the loader raises or reports a mismatch, so the simulated run cannot silently drift from the contract. Then run `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_api_error_detection_run.py tests/skills/test_api_error_recovery_run.py -v` and `make lint`, and fix what they report in the new files only. If any run exposes a contract gap, apply the Constraints rule for contract edits.

Acceptance criteria:
- T6.AC1: The drift test fails when the contract copy's message text or W floor is changed and passes against the real contract.
- T6.AC2: The three test files pass (the real CLI case may be skipped only for a missing binary) and `make lint` reports nothing for `tests/skills/api_error_coordinator_sim.py`, `tests/skills/api_error_fake_worker.py`, `tests/skills/test_api_error_detection_run.py` and `tests/skills/test_api_error_recovery_run.py`.
- T6.AC3: `git status` shows no change under `src/` unless a contract gap was recorded, and no staged path under `.claude/`.
Global constraints: - Tests and fixtures only. No runtime detector in `src/`, no change to `src/superclaude/cli/observe/`, the ccsession proxy (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`) or `tests/unit/test_ccsession_tiers.py`.
- `src/superclaude/core/WORKER-CONTRACT.md` is read by the new tests and is not expected to change. If a run exposes a real gap in row S12 or the `**API-error continuation.**` subsection, fix the contract once there, add the matching pin in `tests/skills/test_worker_contract.py` and keep the unrelated WC-9 text from PR 912 intact.
- The simulated coordinator never types into a real worker session: the only process that receives input is a throwaway local process started by the test.
- Names, docstrings and test output say plainly that this is a simulated coordinator on a simulated clock with a scripted gateway. A scripted OK shows request resumption, not model reasoning.
- Run Python through `uv run` only.
Start sha: 5fa7e11bcbdc7ee78234db0ae60cc7e438b8152e
Diff against the start snapshot: The task edited one untracked file, `tests/skills/test_api_error_detection_run.py`, by adding a section "the simulated run is pinned to the contract text" (constants `PINNED` and `PINNED_MESSAGE`, helpers `assert_pinned` and `contract_copy`, and the tests `test_simulated_run_matches_the_real_contract`, `test_drift_in_a_contract_copy_is_reported` (three parameters: the W floor, the sweep line, the fenced retry message) and `test_missing_contract_sections_are_reported_not_ignored`). A plain `git diff` shows nothing because the file is untracked; the delta against the start snapshot is the file `/tmp/wf901/T6-delta.diff` (read it).
Orchestrator measurements (parent-run, you may re-run them): `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_api_error_detection_run.py tests/skills/test_api_error_recovery_run.py -q` printed `856 passed in 17.12s` (the installed `claude` is 2.1.332, so the real-CLI test ran and passed); `make lint` exited 0 (architecture check: 0 errors, 4 warnings that are not in the four new files; `ruff check .`: `All checks passed!`); `git status --short src` printed nothing; `git diff --cached --name-only` printed nothing (nothing is staged). No contract gap was found, so the contract and `tests/skills/test_worker_contract.py` are unchanged.
Codegraph context: index_state=fresh checked_at=2026-11-30T21:29:46Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-901 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-901. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: only new test functions and module constants were added.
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

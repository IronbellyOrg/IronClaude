23cfe1a8c6c5e1364c8e14a600e25b5df7ca4675
Review one task for spec compliance.

Task brief: ## Task 7: Run the entry-point, report, ledger and read-only regression checks

Depends on: Task 1, Task 4, Task 6

Confirm the combined change keeps explicit-Run and bound-Run precedence, saved-ledger fallback and missing-ledger errors (`tests/sweep/test_cli_contract.py`, `tests/sweep/test_ledger_input.py`), report headers and coverage output (`tests/sweep/test_report.py`), and read-only behaviour (`tests/sweep/test_readonly.py`, `tests/sweep/test_git_config_hole.py`), plus the adjacent `tests/run_ledger/`. Fix any fallout in `src/superclaude/cli/sweep/` or `tests/sweep/`. Then run `make test`, `make lint` and `make verify-sync` (B1). Write the commands and results to `./artifacts/regression-results.md`.

Acceptance criteria:
- `uv run pytest tests/sweep tests/run_ledger` passes.
- `make test`, `make lint` and `make verify-sync` pass (B1).
- `./artifacts/regression-results.md` lists each command run and its outcome.
- A search of `src/superclaude/cli/sweep/` shows no write call added to the collector path (`probes.py`, `classify.py`, `commands.py` `run`).

AC ids (source order):
T7.AC1: `uv run pytest tests/sweep tests/run_ledger` passes.
T7.AC2: `make test`, `make lint` and `make verify-sync` pass (B1).
T7.AC3: `./artifacts/regression-results.md` lists each command run and its outcome.
T7.AC4: A search of `src/superclaude/cli/sweep/` shows no write call added to the collector path (`probes.py`, `classify.py`, `commands.py` `run`).
Global constraints: - Keep all changes inside `src/superclaude/cli/sweep/` and `tests/sweep/`. Sweep collection stays read-only; permitted-root checks, the outside-root rejection in `_read_contracts` and the ambiguous-contract protections stay as they are.
- Two decisions belonged to the owner; both were ruled on 2026-11-28 in chat and are recorded by Tasks 2 and 3: (A) incomplete transcript-tail evidence may not override a worker proven finished by independent evidence (the answer was Yes to allowing the finished worker to keep its class), and (B) option A of the paging question: add one narrowly validated read-only worker-list cursor form to `ALLOWED_ORCA`, which waives the source's "keep exactly ten templates" line for that one call only.
- Preserve explicit-Run and bound-Run precedence, the saved Run-ledger fallback, the report source header and the separate ledger writer in `src/superclaude/cli/sweep/ledger.py`. Do not replace the collector with the ledger runner.
- Dated figures in the source (99 of 100 unknown, 35 bad paths, 61 overridden matches, 4.6x speed-up) are historical evidence, not a current baseline.
Start sha: 23cfe1a8c6c5e1364c8e14a600e25b5df7ca4675
Diff against the start snapshot: 
--- new file .dev/tasks/to-do/TASK-WF-issueSummary-20261128-133222/artifacts/regression-results.md ---
# Regression results (Task 7, issue 766)

Run on branch `ironbelly/issue-766-impl` after Tasks 1 to 6 (checkout of `origin/integration` at merge commit f41efd293 plus the working-tree changes of Tasks 1, 4, 5 and 6).

| Command | Outcome | Log |
|---|---|---|
| `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/sweep tests/run_ledger -q -p no:cacheprovider` | 831 passed, rc=0 | `./artifacts/t7-sweep-ledger.log` (last lines: `831 passed in 6.15s`, `rc=0`) |
| `make lint` (`lint-architecture`, then `uv run ruff check .`) | All checks passed, rc=0 | `./artifacts/t7-make-lint.log` |
| `make sync-dev` | rc=0. The worktree's gitignored `.claude/` mirror was empty; this only fills the gitignored copy and changes no tracked file | `./artifacts/t7-sync-dev.log` |
| `make verify-sync` | After `make sync-dev`: `All components in sync.`, rc=0. (Before `sync-dev` it reported the empty `.claude/skills/` mirror of this fresh worktree as drift; this change touches no skill, agent or command.) | `./artifacts/t7-verify-sync.log` |
| `make test` (`uv run pytest`, full suite) | `27030 passed, 58 skipped, 2 xfailed, 9 warnings in 1601.19s`, rc=0 | `./artifacts/t7-make-test.log` (last lines: the summary and `rc=0`) |
| `uv run ruff format --check src tests` (ruff 0.15.20, the version `pyproject.toml` pins) | 1084 files already formatted | not logged |

## First `make test` run (kept for the record)

The first full run, before ruff was installed in this worktree's virtual environment, ended `2 failed, 27028 passed`. Both failures were in `tests/cli/eval/test_claude_process_adapter.py` (`test_ruff_flags_synthetic_anthropic_import_under_cli_eval`, `test_ruff_passes_on_real_adapter_module`): they run `python -m ruff`, and the venv's Python printed `No module named ruff`. No file they cover is touched by this change. After `uv pip install ruff==0.15.20` (the pinned version; an environment fix, no tracked file changed) those tests pass and the second full run is green. The failing run's log is `./artifacts/t7-make-test-run1-2-failed.log`.

## No write call added to the collector path

`git diff origin/integration -- src/superclaude/cli/sweep`, added lines searched for `open(`, `write`, `.replace(` on paths, `os.rename/remove/unlink/mkdir/makedirs`, `shutil`, `flock`, `fcntl`, `touch(`, `chmod`: one hit, the module docstring sentence "Nothing here writes a file, takes a file lock or uses the network" (text, not a call). `tests/sweep/test_readonly.py` passes (inside the 831 above). `_publish` in `src/superclaude/cli/sweep/commands.py` is untouched.

## Entry-point checks inside the 831

`tests/sweep/test_cli_contract.py`, `test_ledger_input.py`, `test_report.py`, `test_readonly.py` and `test_git_config_hole.py` pass, so explicit and bound Run precedence, saved-ledger fallback, missing-ledger errors, report headers, coverage output and the git hole checks are unchanged. `tests/run_ledger/` passes.


Codegraph context
index_state: fresh
checked_at: 2026-11-29T04:09:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-766
Standing line: call codegraph only when index_state: fresh, never to widen scope
Q2b: this task changes no code symbol; its only new file is the results file above. Evidence logs it cites (read them for the outcome lines, do not rely on the results file): /home/coder/workspaces/worktrees/IronClaude/issue-766/.dev/tasks/to-do/TASK-WF-issueSummary-20261128-133222/artifacts/t7-sweep-ledger.log, t7-make-lint.log, t7-verify-sync.log, t7-sync-dev.log, t7-make-test.log (27k lines; read its last 6 lines), and t7-make-test-run1-2-failed.log (the earlier failing run, last 6 lines). The package-relative path of the results file is ./artifacts/regression-results.md.
The task also asks that no write call was added to the collector path: check with 'git diff origin/integration -- src/superclaude/cli/sweep' (added lines). Tasks 1, 4, 5 and 6 are earlier tasks of the same plan and are already reviewed; this task's diff is only the results file.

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

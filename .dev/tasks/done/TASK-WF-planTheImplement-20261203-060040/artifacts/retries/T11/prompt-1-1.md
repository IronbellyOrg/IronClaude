7c385575dbcb1dfd300f7958561b7dfa166db53f
Review one task for spec compliance.

Task brief: ## Task 11: Re-pin the existing tests that the Run rules change

Depends on: Task 7, Task 8, Task 9, Task 10

Task 4 moved the fixtures; this task owns the tests whose expected result changes only under the new Run rules. Run `uv run pytest tests/sweep/ -q`, then handle every failure by this list, and by nothing else:
- `tests/sweep/test_cli_contract.py` lines 313 to 320: a `--run` Run with no worker inside the scope no longer calls `task-list`; the assertion that `_task_list(RUN)` is called once becomes "called zero times", and the assertion that the two unscanned `task-list` rows exist stays. This is the one assertion allowed to change by count.
- `tests/sweep/test_cli_contract.py` lines 333 to 368 (unknown `--run` Runs): under Task 7 their task-list rows carry the synthetic reason `not tied to this project`, so the two reason assertions at line 359 (`orca call failed (exit 1)`) and line 363 (`None`) are allowed to change to that reason, the "Run not confirmed" note assertion (line 366) stays, and the test asserts that neither task-list call happens (N1). Lines 394 to 410 and 451 to 464 (`_assert_disk_only_continuation`), and `tests/sweep/test_probes_allowlist.py` lines 1017 to 1029 (an unavailable `worker-list` for RUN1; the `task-list` rows read `unscanned` / `orca unavailable` and `orca_available is False`): expected to pass unchanged because Task 7 writes the same unscanned rows and commits the `available` flag; if one fails, fix the code of Task 7, not the assertion.
- A failure not named here is a bug in the new code and is fixed in the new code. No assertion about shows, rows, notes or totals is loosened or deleted.

Acceptance criteria (ids):
T11.AC1: `uv run pytest tests/sweep/ -q` passes.
T11.AC2: `git diff tests/sweep/test_cli_contract.py tests/sweep/test_probes_allowlist.py` against the state after Task 4 shows only the one count change of lines 313 to 320 (the duplicate-Run call count), the two reason assertions at lines 359 and 363 changed to `not tied to this project` (N1), plus the new assertion that the two task-list calls of the unknown-Run test do not happen (R1), and no change to the `GOLDEN_V1` block or the 12-key assertion.
Global constraints: - The sweep stays read-only: no new subprocess, no entry added to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py`, no new flag on `superclaude sweep run`, no new key anywhere in the JSON v1 output (the golden tests in `tests/sweep/test_cli_contract.py` pin the exact key sets, for example the 12 top-level keys and `scope` = `{runs, root, worktrees}`).
- `probes.collect(ctx, runs, root, budget)` keeps its signature. `ledger.py`, `classify.py` and the `worktree ps` / `worker-list` call order in `collect` are not changed.
- Edit source files under `src/superclaude/`, `tests/` and `docs/` only. Run `make sync-dev` for the `.claude/` copies and never stage anything under `.claude/`. Do not commit anything under `.dev/issues/`.
- Python commands use UV (`uv run pytest`, `uv run python -c`); never bare `python` or `pip`.
- Project identity rule used everywhere: a path belongs to the project when its resolved path is inside the project's main checkout M, its Orca worktree folder W (`W = M.parent / "worktrees" / M.name`) or is the `--root` itself (the root may be a linked worktree that lies outside both, for example one made with `git worktree add ../x`); a repo id never admits a path alone; anything that cannot be tied to the project is foreign and is not read.
- Trust rule for Runs: a Run named with `--run` is always printed (the person asked for it) and is read for its `worker-list` only unless it is tied; a Run from the ledger is kept only when at least one of its worker rows has a path inside the scope (it is tied); the bound Run (the one `bind_run` found) is trusted even when untied. Ready Tasks that have no worker are published for the bound Run only.
- The design that this plan implements is the local file `.dev/issues/1103/design/design-spec.md` (not committed); every task below repeats the rules it needs.
Start sha: 7c385575dbcb1dfd300f7958561b7dfa166db53f
Diff against the start snapshot: The diff is saved in /tmp/impl1103_diff_T11.txt; read it. Touched file: tests/sweep/test_cli_contract.py. Full suite: 805 passed. Tasks 1 to 10 exist.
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

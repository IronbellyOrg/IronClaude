8fd145b17025b7bd26fc2f2c033c2909751366e4
Review one task for spec compliance.

Task brief: ## Task 4: Migrate the sweep test fixtures onto project-owned paths and bound Runs

Depends on: Task 1, Task 3

This task changes test fixtures only, before any collection code changes, so each later task can run the existing tests. Every edit here must pass with the old collection code and with the new one.

In `tests/sweep/conftest.py` change `SweepRoot.worktree(name)` (lines 224 to 229) to create `self.base / "worktrees" / self.root.name / name` (W of the fixture root `tmp_path/root`, whose `.git` is a folder, so M is the root); keep its `.git` pointer file. Then migrate the tests so that every worker row the sweep should read carries `resource.worktreeId` as `<repoId>::<absolute path inside W or the root>`, every path listed by `worktree ps` that a test wants read lies inside W, and every test that needs ready Tasks or a worker read uses a bound Run (answer `orchestration run-current` with the Run and pass no `--run`; read how the bound-Run tests in `tests/sweep/test_cli_contract.py` already do it and reuse that helper):
- `tests/sweep/test_probes_allowlist.py`: `_ctx` (lines 288 to 292) sets `bound_runs=tuple(runs)`, because `_ctx` defaults to `(RUN,)` while `_collect` (line 295) defaults to `(RUN1,)` and a literal `(RUN,)` would bind the wrong Run (for example in the test near line 1383). `_rows` (lines 307 to 311) takes the worker path as a new argument with a default of W of the fixture root, so existing call sites need no edit. The worker rows built by hand (near lines 1572 and 2922 to 2926) get a `worktreeId` through the same helper. The 60-worker test (lines 1224 to 1236) keeps its assertion of 60 shows and 60 observations, fed by 60 rows that carry paths inside W. This file has 49 `collect(` calls; fix them by changing the shared helpers, not each call.
- `tests/sweep/test_probes_allowlist.py` (N2): `_stock_captured` (lines 364 to 379) serves `tests/sweep/fixtures/captured-worker-list.json`, whose `resource.worktreeId` paths are under `/home/user/...`; rewrite those ids onto W of the fixture root in the loaded JSON only (as `_captured_world` does), so `test_full_sweep_records_only_template_argv` (lines 650 to 662, asserts `len(orca_argv) == 1+2+5+1`) and `test_a_middle_worker_show_failure_leaves_the_sweep_going` (lines 1043 to 1066, five shows and five rows) keep passing.
- `tests/sweep/test_readonly.py`: `_collect` (line 122) sets `bound_runs=(RUN,)`. The CLI test around lines 358 to 361 and 454 stops passing `--run RUN`, answers `run-current` with RUN, and its canned worker (in `_canned_orca`, line 112, which today answers `{"workers": []}`) has a `worktreeId` path inside W. The exact-set assertion at line 454 stays an exact-set check and its new set is the old four reads (`WORKER_LIST`, `TASKS_READY`, `TASKS_ALL`, `WORKTREE_PS`) plus the `run-current` read plus the `worker-show` call of that one worker. The path at lines 456 to 459 (`base/worktrees/wt-a`) becomes the new fixture path from `SweepRoot.worktree`.
- `tests/sweep/test_cli_contract.py`: `_captured_world` rewrites the captured worker ids (`<id>::/home/user/workspaces/worktrees/IronClaude/issue-504` and its siblings in `tests/sweep/fixtures/captured-worker-list.json`) onto W of the fixture root, in the loaded JSON only (the fixture file is not edited); the FR-005 test (lines 853 to 862, 4 rows of which 3 are `orca:`) and the `scope.worktrees == 2` assertion (line 860) keep their meaning; the tests at lines 886 to 909 (ready Task row, totals `(2, 1, 3)`) and 1091 to 1121 (worker with no path plus a ready Task) move to a bound Run with a worker path inside W and keep their counts; `test_window_reaches_the_classification` (lines 543 to 557, `--run RUN` with `_world`, no worker) also moves to a bound Run (answer `run-current`, no `--run`, no worker added), because under Task 7 its new unscanned row would add "Run not confirmed" and keep an older transcript visible (N1); `_single_worker_world` (lines 1124 to 1180) gives its workers a `worktreeId` inside W. The golden JSON tests (lines 998 to 1041) are not touched. Do not add workers to the shared `_world` (line 166): `test_zero_counts_are_present_for_every_class` (line 1081, `rows == []`) uses it.
- `tests/sweep/test_ledger_input.py` (lines 97 and 152): it imports `_world` from `test_cli_contract.py` (line 28); give this file its own `_world` variant that holds one worker row with a path inside W, so `scope.runs == [RUN, RUN2]` still holds under the tie rule of Task 7 for ledger entries that have no ids.
- Run `uv run pytest tests/sweep/ -q` after the edits. Any failing file not named above is fixed in its fixture, never by weakening an assertion. The tests whose expectations change only under the new collection rules are left alone here and owned by Task 11.

Acceptance criteria (ids):
T4.AC1: `uv run pytest tests/sweep/ -q` passes with the unchanged collection code (this task edits `tests/sweep/` only).
T4.AC2: `git diff --stat tests/sweep/` shows only fixture and helper edits: no assertion about the number of shows, rows or calls is loosened (the one new call-set assertion in `test_readonly.py` is an exact set), and the `GOLDEN_V1` block and the 12-key assertion in `tests/sweep/test_cli_contract.py` are untouched.
Global constraints: - The sweep stays read-only: no new subprocess, no entry added to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py`, no new flag on `superclaude sweep run`, no new key anywhere in the JSON v1 output (the golden tests in `tests/sweep/test_cli_contract.py` pin the exact key sets, for example the 12 top-level keys and `scope` = `{runs, root, worktrees}`).
- `probes.collect(ctx, runs, root, budget)` keeps its signature. `ledger.py`, `classify.py` and the `worktree ps` / `worker-list` call order in `collect` are not changed.
- Edit source files under `src/superclaude/`, `tests/` and `docs/` only. Run `make sync-dev` for the `.claude/` copies and never stage anything under `.claude/`. Do not commit anything under `.dev/issues/`.
- Python commands use UV (`uv run pytest`, `uv run python -c`); never bare `python` or `pip`.
- Project identity rule used everywhere: a path belongs to the project when its resolved path is inside the project's main checkout M, its Orca worktree folder W (`W = M.parent / "worktrees" / M.name`) or is the `--root` itself (the root may be a linked worktree that lies outside both, for example one made with `git worktree add ../x`); a repo id never admits a path alone; anything that cannot be tied to the project is foreign and is not read.
- Trust rule for Runs: a Run named with `--run` is always printed (the person asked for it) and is read for its `worker-list` only unless it is tied; a Run from the ledger is kept only when at least one of its worker rows has a path inside the scope (it is tied); the bound Run (the one `bind_run` found) is trusted even when untied. Ready Tasks that have no worker are published for the bound Run only.
- The design that this plan implements is the local file `.dev/issues/1103/design/design-spec.md` (not committed); every task below repeats the rules it needs.
Start sha: 8fd145b17025b7bd26fc2f2c033c2909751366e4
Diff against the start snapshot: The diff is saved in the file /tmp/impl1103_diff_T4.txt; read it. Touched files (Task 4 modified): tests/sweep/conftest.py tests/sweep/test_probes_allowlist.py tests/sweep/test_readonly.py tests/sweep/test_cli_contract.py tests/sweep/test_ledger_input.py. No file under src/ was changed by this task.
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

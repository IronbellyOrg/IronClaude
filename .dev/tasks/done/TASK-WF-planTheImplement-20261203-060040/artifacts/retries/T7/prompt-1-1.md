5fb29cc50cdaa7cbd4fa01fef1cf590c07fdfb97
Review one task for spec compliance.

Task brief: ## Task 7: Gate the Run family by worker path in `probes.py`

Depends on: Task 5

In `src/superclaude/cli/sweep/probes.py`, change `_orca_reads` (line 1314) to take keyword arguments `scope`, `bound` (a frozenset of Run ids) and `from_ledger` (bool), and `_run_rows` (line 1398) to take `hidden_task_ids`. In `collect`, pass `scope`, `frozenset(ctx.bound_runs)` and `ctx.run_source is not None`. Before editing, read how the failure path of `_orca_reads` writes the `orca task-list {run}` and `orca task-list --ready {run}` source rows (status `unscanned`, reason `orca unavailable`) and how `_origin_unknown` (`src/superclaude/cli/sweep/classify.py`, defined at line 697, its loop at line 713 and the "Run not confirmed" test at lines 718 to 728) reads them: the rows written below use exactly those names and fields.

For each Run, after its `worker-list` (all pages): `path(row)` is `_list_row_path(row)`; `admitted` are the rows whose path is contained in the scope; `pathless` are the rows with no path; the Run is tied when `admitted` is not empty and trusted when it is in `bound` or tied or was named with `--run` (`from_ledger` false).

Buffering (this closes the leak of a foreign Run id through the source rows): the source rows of one Run (`orca worker-list {run}`, `orca worker-list {run} rows`, task-list rows) and the `truncated` flag are collected in a per-Run buffer and committed only when the Run is trusted. The shared `available` flag is host state: it is committed whatever the trust of the Run. A ledger Run (`from_ledger` true) that is neither bound nor tied commits no source row and no `truncated` flag and makes no call after its `worker-list`; when its `worker-list` failed (unavailable), one generic row `SourceCoverage("orca worker-list (ledger Run)", "call failed", None, "orca unavailable")` with no Run id is committed instead.
- Untied, not bound, named with `--run`: make no `task-list` and no `worker-show` call and keep no worker; commit the `worker-list` rows; append `SourceCoverage(f"orca Run {run}", "not tied to this project", None, "not read")` and the two unscanned `task-list` rows (`orca task-list {run}`, `orca task-list --ready {run}`) with reason `not tied to this project`, so `_origin_unknown` still marks "Run not confirmed" without any change to `classify.py`. A named Run whose `worker-list` failed keeps the rows the failure path writes today (reason `orca unavailable`).
- Trusted and tied or bound: make both `task-list` calls as today; drop the pathless rows and the not-contained rows before any `worker-show`; pass only the admitted rows to `_show_jobs`, `_read_shows` and `_run_rows`; pass the `taskId` of every removed row as `hidden_task_ids` so `known` at line 1442 becomes `{r.get("taskId") for r in workers} | hidden_task_ids` and a removed worker's Task is not shown again as a ready Task. Task text enriches an admitted worker row only. Ready Tasks that have no worker are published for a Run in `bound` only; a tied Run that is not bound shows its admitted worker rows and nothing else, because a Run that holds one own worker can still hold another project's Tasks. When n such ready Tasks are not shown (n at least 1), append `SourceCoverage("orca ready Tasks", f"{n} not shown", None, "Run is not the bound Run")`.
- Record in `_OrcaState` (new fields) `admitted_dispatches` (the dispatch ids of the admitted worker rows, each mapped to its admitted list-row path) and `admitted_ready` (the Task ids of the workerless ready Tasks published for a bound Run, recorded where `_run_rows` builds those observations at lines 1443 to 1453, where `dispatch` holds the Task id).
- For a bound Run where some row has a path and none is admitted, append `SourceCoverage(f"orca Run {run}", "bound Run not tied to this checkout", None, "no worker worktree is inside the project folders")`.
- Sum the `pathless` rows of trusted Runs and, when the sum is at least 1, append `SourceCoverage("orca worker rows", f"{n} without a worktree path", None, "not read: unknown ownership is foreign")`.
- Set `SweepInput.trusted_runs` to the Runs named with `--run` plus the ledger Runs that were trusted, in their input order; `collect` still receives and returns through the same signature.
- `Budget.share_shows(runs, wanted)` (lines 190 to 217) needs no change: it reads `wanted.get(run, 0)`, so a skipped Run gets no shows.

Acceptance criteria (ids):
T7.AC1: A bound Run holding one own worker and one foreign worker: `worker-show` is called for the own dispatch only, and the foreign worker, its Task and its dispatch id appear in no row and no source row.
T7.AC2: A tied Run that is not bound and holds a ready Task with no worker: that Task is not a row and the row `orca ready Tasks` says `1 not shown`; the same Task in the bound Run is a row.
T7.AC3: `--run <id>` of a Run with no worker inside the scope: exactly one `worker-list` call for that Run, no `task-list`, no `worker-show`, the row `orca Run <id>` / `not tied to this project`, and the two unscanned `task-list` rows, so the transcripts of that sweep carry "origin unknown: Run not confirmed" (the same note as `tests/sweep/test_cli_contract.py` line 366).
T7.AC4: A ledger Run with no admitted worker produces no source row naming it, no `truncated` flag from its read, and is absent from `SweepInput.trusted_runs`; when its `worker-list` failed the only trace is the generic `orca worker-list (ledger Run)` row; a worker row with no path is not read and is counted in `orca worker rows`.
T7.AC5: `uv run pytest tests/sweep/test_probes_allowlist.py tests/sweep/test_readonly.py -q` passes; the only tests allowed to fail here are the ones Task 11 lists as changed by the Run rules, and they are left for Task 11.
Global constraints: - The sweep stays read-only: no new subprocess, no entry added to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py`, no new flag on `superclaude sweep run`, no new key anywhere in the JSON v1 output (the golden tests in `tests/sweep/test_cli_contract.py` pin the exact key sets, for example the 12 top-level keys and `scope` = `{runs, root, worktrees}`).
- `probes.collect(ctx, runs, root, budget)` keeps its signature. `ledger.py`, `classify.py` and the `worktree ps` / `worker-list` call order in `collect` are not changed.
- Edit source files under `src/superclaude/`, `tests/` and `docs/` only. Run `make sync-dev` for the `.claude/` copies and never stage anything under `.claude/`. Do not commit anything under `.dev/issues/`.
- Python commands use UV (`uv run pytest`, `uv run python -c`); never bare `python` or `pip`.
- Project identity rule used everywhere: a path belongs to the project when its resolved path is inside the project's main checkout M, its Orca worktree folder W (`W = M.parent / "worktrees" / M.name`) or is the `--root` itself (the root may be a linked worktree that lies outside both, for example one made with `git worktree add ../x`); a repo id never admits a path alone; anything that cannot be tied to the project is foreign and is not read.
- Trust rule for Runs: a Run named with `--run` is always printed (the person asked for it) and is read for its `worker-list` only unless it is tied; a Run from the ledger is kept only when at least one of its worker rows has a path inside the scope (it is tied); the bound Run (the one `bind_run` found) is trusted even when untied. Ready Tasks that have no worker are published for the bound Run only.
- The design that this plan implements is the local file `.dev/issues/1103/design/design-spec.md` (not committed); every task below repeats the rules it needs.
Start sha: 5fb29cc50cdaa7cbd4fa01fef1cf590c07fdfb97
Diff against the start snapshot: The diff is saved in the file /tmp/impl1103_diff_T7.txt; read it. Touched file (Task 7 modified): src/superclaude/cli/sweep/probes.py. Tasks 1 to 6 already exist; Tasks 8 (guard), 9 (commands.py wiring of bound runs and context rebuild), 10, 11 (re-pinning tests) come later and are not part of this task.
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

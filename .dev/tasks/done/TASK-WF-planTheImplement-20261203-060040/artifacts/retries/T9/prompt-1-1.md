6d850ce3f23fbf4823d31976a0f9658097a5cdf1
Review one task for spec compliance.

Task brief: ## Task 9: Derive the scope, filter the ledger and rebuild the context in `commands.py`

Depends on: Task 1, Task 3, Task 7

In `src/superclaude/cli/sweep/commands.py`, function `run` (line 245): after `checkout = _check_root(root)` (line 253) set `scope = project_scope(checkout)` (import from `.scope`). In the ledger fallback (line 279) keep an entry only when `ledger_entry_in_scope(entry, scope)`: `runs = tuple(entry["id"] for entry in data["runs"] if ledger_entry_in_scope(entry, scope))`. When `bind_run` succeeds (line 271) set `bound = (runs[0],)`, otherwise `bound = ()` (explicit `--run` ids and ledger Runs are never bound). Build the context as `SweepContext(now, span, now - span, checkout, runs, run_source, scope, bound)` (line 281). After `collect` returns and before classify and render (lines 282 to 287), when `run_source is not None` and `sweep_input.trusted_runs` is not None rebuild the frozen context with `dataclasses.replace(ctx, runs=sweep_input.trusted_runs)` and use it for classify and render, so the header line `Scope: Runs ...` and the JSON `scope.runs` hold only trusted Runs; an explicit `--run` Run stays printed. Do not change `ledger.py`, the flags, the exit codes or `_check_output`.

Acceptance criteria (ids):
T9.AC1: With a ledger holding one Run whose `live_worktree_ids` are inside the scope, one whose ids are all outside, and one with empty ids that has no admitted worker, `runs` in the first context holds the first and the third; the second id never reaches an Orca argv, and after the rebuild neither the Markdown header, nor the JSON `scope.runs`, nor the `sources` list names the second or the third Run.
T9.AC2: A `--run <id>` Run that failed its `worker-list` still gives the origin-call-failed note (`_origin_unknown`, `src/superclaude/cli/sweep/classify.py` line 697, reads the committed source row of a named Run), and an unknown `--run` id still gives "origin unknown: Run not confirmed".
T9.AC3: `uv run pytest tests/sweep/test_ledger_input.py tests/sweep/test_cli_contract.py -q` passes after Task 11 has re-pinned the tests it names, and the golden JSON tests in `tests/sweep/test_cli_contract.py` (lines 998 to 1041) pass unchanged.
Global constraints: - The sweep stays read-only: no new subprocess, no entry added to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py`, no new flag on `superclaude sweep run`, no new key anywhere in the JSON v1 output (the golden tests in `tests/sweep/test_cli_contract.py` pin the exact key sets, for example the 12 top-level keys and `scope` = `{runs, root, worktrees}`).
- `probes.collect(ctx, runs, root, budget)` keeps its signature. `ledger.py`, `classify.py` and the `worktree ps` / `worker-list` call order in `collect` are not changed.
- Edit source files under `src/superclaude/`, `tests/` and `docs/` only. Run `make sync-dev` for the `.claude/` copies and never stage anything under `.claude/`. Do not commit anything under `.dev/issues/`.
- Python commands use UV (`uv run pytest`, `uv run python -c`); never bare `python` or `pip`.
- Project identity rule used everywhere: a path belongs to the project when its resolved path is inside the project's main checkout M, its Orca worktree folder W (`W = M.parent / "worktrees" / M.name`) or is the `--root` itself (the root may be a linked worktree that lies outside both, for example one made with `git worktree add ../x`); a repo id never admits a path alone; anything that cannot be tied to the project is foreign and is not read.
- Trust rule for Runs: a Run named with `--run` is always printed (the person asked for it) and is read for its `worker-list` only unless it is tied; a Run from the ledger is kept only when at least one of its worker rows has a path inside the scope (it is tied); the bound Run (the one `bind_run` found) is trusted even when untied. Ready Tasks that have no worker are published for the bound Run only.
- The design that this plan implements is the local file `.dev/issues/1103/design/design-spec.md` (not committed); every task below repeats the rules it needs.
Start sha: 6d850ce3f23fbf4823d31976a0f9658097a5cdf1
Diff against the start snapshot: The diff is saved in the file /tmp/impl1103_diff_T9.txt; read it. Touched file (Task 9 modified): src/superclaude/cli/sweep/commands.py. Tasks 1 to 8 already exist (including SweepInput.trusted_runs set by probes.collect). Task 10 (report header) and Task 11 (re-pinning two tests) come later.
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

28d679f42fcb3d28968a5928c643d67cc19f5239
Review one task for spec compliance.

Task brief: ## Task 5: Admit `worktree ps` rows by project scope in `probes.py`

Depends on: Task 4

In `src/superclaude/cli/sweep/probes.py`:
- Change `_worker_worktree_path` (line 539) so its body is `return path_of_ident(_text(_get(show, "worker", "worktreeId")))`; behavior stays identical (its only caller is `parse_worker_show`, line 556, covered by tests such as `tests/sweep/test_probes_allowlist.py` lines 2624 and 2653).
- Add `_list_row_path(row)`: `path_of_ident` of `resource.worktreeId` of a `worker-list` row, else of `projection.workspace.id` (both are shaped `<repoId>::<absolute path>` in `tests/sweep/fixtures/captured-worker-list.json`).
- Change `_worktree_paths` (line 1551) to `_worktree_paths(root, result, scope)` returning `(paths, rows)`, where `rows` is a tuple of `SourceCoverage` rows. The root stays first. The reference row is the row whose resolved `path` equals `scope.root`, else the row whose path equals `scope.main`; its `repoId` and `repo` (non-empty strings) are the reference ids; a reference row with neither id counts as no reference row. For each listed row, resolve its `path`: a path not contained in the scope is dropped without any trace (not read, not counted, not named, even when its repo id equals the reference id). A contained path is admitted when there is no reference row, or when the row's `repoId` equals the reference `repoId` OR its `repo` equals the reference `repo`; a contained path that fails that check is not read and is counted. Add rows: `SourceCoverage("project worktrees", f"{n} not read", None, "repo id and repo name differ from the root's")` when n is at least 1; `SourceCoverage("project scope", "repo check not run", None, "root has no listing row")` when at least one row other than the root was admitted and there was no reference row.
- In `collect` (line 1565): `scope = ctx.scope if ctx.scope is not None else project_scope(root)` (import both from `.scope`); call the new `_worktree_paths(root.resolve(), ps_result, scope)`; extend `sources` with its rows; add `SourceCoverage("project scope", "root only", None, f"identity unknown: {scope.reason}")` when `scope.known` is false and `SourceCoverage("project scope", "listing truncated", None, "own worktrees may be missing")` when `worktree ps` answered `truncated: true`. When `worktree ps` fails (Orca unavailable), only the root is read and the existing failure row stays. Keep the order of the calls in `collect` as it is.

Acceptance criteria (ids):
T5.AC1: With a root that has a `.git` folder and a listing of the root (`repoId` R, `repo` equal to the root's folder name), two rows under `<root.parent>/worktrees/<root.name>/` that carry the same `repoId` R and `repo`, and one row elsewhere, `collect` runs `git status` for the root and the two inside rows only (`patch_git.calls` and `patch_git.precheck_calls` in `tests/sweep/conftest.py` hold no other `cwd`).
T5.AC2: A row inside the folders whose `repoId` differs but whose `repo` equals the reference `repo` is admitted; a row inside the folders with neither is not read and `project worktrees` says `1 not read`; a row outside the folders is never admitted even when its `repoId` equals the reference.
T5.AC3: A root that lies outside M and W is read and is not removed (its path is inside `scope.folders`).
T5.AC4: `uv run pytest tests/sweep/test_probes_allowlist.py -q -k "worktree_id or worker_worktree"` passes (behavior of `_worker_worktree_path` is identical).
Global constraints: - The sweep stays read-only: no new subprocess, no entry added to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py`, no new flag on `superclaude sweep run`, no new key anywhere in the JSON v1 output (the golden tests in `tests/sweep/test_cli_contract.py` pin the exact key sets, for example the 12 top-level keys and `scope` = `{runs, root, worktrees}`).
- `probes.collect(ctx, runs, root, budget)` keeps its signature. `ledger.py`, `classify.py` and the `worktree ps` / `worker-list` call order in `collect` are not changed.
- Edit source files under `src/superclaude/`, `tests/` and `docs/` only. Run `make sync-dev` for the `.claude/` copies and never stage anything under `.claude/`. Do not commit anything under `.dev/issues/`.
- Python commands use UV (`uv run pytest`, `uv run python -c`); never bare `python` or `pip`.
- Project identity rule used everywhere: a path belongs to the project when its resolved path is inside the project's main checkout M, its Orca worktree folder W (`W = M.parent / "worktrees" / M.name`) or is the `--root` itself (the root may be a linked worktree that lies outside both, for example one made with `git worktree add ../x`); a repo id never admits a path alone; anything that cannot be tied to the project is foreign and is not read.
- Trust rule for Runs: a Run named with `--run` is always printed (the person asked for it) and is read for its `worker-list` only unless it is tied; a Run from the ledger is kept only when at least one of its worker rows has a path inside the scope (it is tied); the bound Run (the one `bind_run` found) is trusted even when untied. Ready Tasks that have no worker are published for the bound Run only.
- The design that this plan implements is the local file `.dev/issues/1103/design/design-spec.md` (not committed); every task below repeats the rules it needs.
Start sha: 28d679f42fcb3d28968a5928c643d67cc19f5239
Diff against the start snapshot: The diff is saved in the file /tmp/impl1103_diff_T5.txt; read it. Touched file (Task 5 modified): src/superclaude/cli/sweep/probes.py. Context: Tasks 1 to 4 already exist (scope.py, model fields, fixtures).
Delta diff from the previous reviewed tree (empty on the first review): --- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -1584,7 +1584,8 @@ _worktree_paths
         found = next((_repo_ids(i) for p, i in listed if p == target), None)
-        if found is not None and (found[0] or found[1]):
+        if found is not None:
+            # The first target that has a row decides; a row with neither id is "no reference".
             reference = found
             break

Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=src/superclaude/cli/sweep/probes.py:1583-1589 anchor="a reference row with neither id counts as no reference row" chk=n,n,n,y family=reference-row fix=stop the loop at the first target whose row exists, so a root row with neither id gives no reference and does not fall through to the main checkout row covers="The reference row is the row whose resolved `path` equals `scope.root`, else the row whose path equals `scope.main`": When the root row exists but has neither id, the loop continued to the main checkout row and borrowed its ids.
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

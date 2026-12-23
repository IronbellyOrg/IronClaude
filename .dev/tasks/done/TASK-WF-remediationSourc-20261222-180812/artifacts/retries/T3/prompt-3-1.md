2f7301194ef6a69b6b51ecc796a07a95ccd847df
Review one task for spec compliance.

Task brief: Task 3: Read the top-level workspace string in the list-row path reader. Edit `_list_row_path` in `src/superclaude/cli/sweep/probes.py` (line 653): after the two existing sources (`resource.worktreeId`, then `projection.workspace.id`) add a third, `path_of_ident(_text(_get(row, "workspace")))`, using the existing helper `path_of_ident` from `src/superclaude/cli/sweep/scope.py`, unchanged. Keep the order so older shapes behave as before, and update the function's docstring to name all three sources. Its only caller is `_orca_reads` (call sites at lines 1693, 1695, 1723 and 1734), whose admission test `scope.contains(p)` still decides whether the path is in the project.
Acceptance criteria:
T3.AC1: `_list_row_path` returns the absolute path of a concise row, still returns the paths of the resource and projection shapes, and still returns None for a row without a readable path; the path-reader tests of Task 2 pass.
T3.AC2: `src/superclaude/cli/sweep/scope.py` is unchanged (`git diff --name-only` does not list it), and the Orca allowlist `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` is unchanged.
T3.AC3: The concise-ledger-Run test of `tests/sweep/test_probes_allowlist.py` and the first command-level test of `tests/sweep/test_cli_contract.py` pass: the Run is trusted and line 2 of the report is not `Scope: Runs none`.
T3.AC4: `uv run pytest tests/sweep/test_project_scope.py -q` passes (foreign Runs stay out, a pathless worker stays foreign and counted).

Global constraints: (plan `## Constraints`, `/home/coder/workspaces/worktrees/IronClaude/issue-1614/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-180812/TASK-WF-remediationSourc-20261222-180812.md` lines 17-24): the change is limited to the five files named under Files in `./source.md` (probes.py, test_probes_allowlist.py, test_cli_contract.py, captured-worker-list-concise.json, SOURCES.md) with fewer than 200 changed lines in all; line budget (M-2): `probes.py` 12, `SOURCES.md` 6, the fixture 56, `test_cli_contract.py` 55, `test_probes_allowlist.py` 60, 189 in all; do not change the sweep's classes, the classifier, `coord_watch`, `path_of_ident` in `scope.py`, or the allowed Orca command templates; another project's Run id, worker id or path must never reach the report; three other modules (ledger.py, owned.py, parse.py) stay unchanged.

Start sha: 2f7301194ef6a69b6b51ecc796a07a95ccd847df

Diff against the start snapshot: `git diff 2f7301194ef6a69b6b51ecc796a07a95ccd847df -- src` changes only `src/superclaude/cli/sweep/probes.py`, function `_list_row_path` (now at line 653): the docstring is now "The worktree path of a ``worker-list`` row: ``resource.worktreeId``, else ``projection.workspace.id``, else the top-level ``workspace`` string of a concise row." and the body is `return (path_of_ident(_text(_get(row, "resource", "worktreeId"))) or path_of_ident(_text(_get(row, "projection", "workspace", "id"))) or path_of_ident(_text(_get(row, "workspace"))))` written over five lines in ruff format (4 lines removed, 6 added). Read the live text of probes.py lines 650-665. Observed by the orchestrator (./artifacts/t3-green.log): `ruff format --check` on probes.py: already formatted; `uv run pytest tests/sweep -k "list_row_path or concise or project_scope or ledger"` on the three test files: 44 passed, 2 failed; the 2 failures are `test_ledger_run_with_concise_rows[None-False-False-True]` and `test_ledger_run_with_no_readable_path_is_counted_and_never_named`, the all-pathless count tests that Task 4 (not this task) makes pass; all other new tests pass, including the path-reader cases, the concise ledger-Run case and the first command-level test. The only caller of `_list_row_path` is `_orca_reads` (codegraph callers: `_orca_reads` and the new test). Codegraph context: index_state: fresh, checked_at: 2026-12-22T18:13:08Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1614, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1614; call codegraph only when index_state: fresh, never to widen scope.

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

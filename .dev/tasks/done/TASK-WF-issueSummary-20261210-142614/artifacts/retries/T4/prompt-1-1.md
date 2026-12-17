eecf290a52216405e7f5f9ed3e55cbbdb028d844
Review one task for spec compliance.

Task brief: ## Task 4: Extend tests/asks/test_run_discovery.py to the full matrix

Depends on: Task 3

Add mocked cases to `tests/asks/test_run_discovery.py`, all with fakes and no live Orca:

- Precedence: explicit `--run` wins over a bound Run and over a matching objective; a bound Run wins over a matching objective and no `run-list` call is made.
- Project match: exactly one match is used for both the sweep and the send; a Run whose objective names another project (`COORD-Other: x`) is never chosen; a longer lookalike (`COORD-IronClaude-tools: x`) is not a match; two matches are ambiguous and zero are missing, each sending nothing and printing a diagnostic that contains `--run`, with distinct wording for missing and ambiguous.
- Bad input: invalid Run id in a matching row, malformed `run-list` JSON, `ok` false, non-zero exit, a timeout, and an unreadable or non-GitHub `origin` each produce no send and a diagnostic.
- Modes: under `--check` every discovery failure exits 0 (fail open, never 1) and the sweep is not mistaken for a complete empty scan; under `--send` every failure exits 1 with `scan` `failed` and `relayed` empty.
- Binding read failure: the binding stand-in raises `BindingError` with the real `Orca unavailable (...)` message while `run-list` would return one matching Run; nothing is sent, `run-list` is never called, `--send` exits 1 with `scan` `failed`, and `--check` writes stderr and exits 0 (B2).
- Binding message pin: a case raises the real `bind_run` no-binding message by driving `probes.bind_run` with a fake `run-current` answer for no binding (not a hand-written string), and asserts discovery then runs; a future wording change of `no Run bound` fails this test (B2).
- Read-only: the fake `orca_runner` fails the test if it is ever asked for `run-create` or `run-use`.

Acceptance criteria (ids T4.AC1 to T4.AC4, in this order):
- T4.AC1: `uv run pytest tests/asks/test_run_discovery.py -q` passes with at least one test per bullet above.
- T4.AC2: Removing the boundary check from the resolver in `src/superclaude/cli/asks/relay.py` makes the lookalike test fail (confirm once locally, then restore it).
- T4.AC3: `uv run pytest tests/asks/ tests/sweep/ -q` passes; the dependents of `relay.py` named in the codegraph record (`tests/paid/test_terminal_asks_real.py`, `tests/sweep/test_report.py`) still collect and pass without edits.
- T4.AC4: `uv run ruff check tests/asks/test_run_discovery.py src/superclaude/cli/asks/` is clean and `uv run ruff format --check` on the same paths passes.

Global constraints: - Allowed files: `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and the new `tests/asks/test_run_discovery.py`. Keep the whole diff near 300 changed lines. Stop and report instead of editing outside these files.
- Read-only toward Orca: the relay never runs `run-create` or `run-use`, and never changes a binding. Orca is reached only through the existing `orca_runner` of `src/superclaude/cli/sweep/ledger.py`; tests use fakes and never call a live Orca.
- Precedence is fixed: explicit `--run`, then the Run bound to the terminal, then the one Run in `orca orchestration run-list --json` whose objective starts with `COORD-<RepoName>`. RepoName is the repository part of the `origin` remote URL, not the worktree folder name and not Orca's stored upstream.
- Unchanged by design: `src/superclaude/cli/asks/net.py` (the `ironclaude-ask-net` definition), the general sweep selection in `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/scope.py`, the Run ledger, ask content, deduplication and foreign-project filtering, and the `relay.check`, `relay.send` and `relay.run_sweep` signatures that `tests/asks/test_asks.py` calls.
- Every file under `src/superclaude/` is the source of truth: edit there, run `make sync-dev`, never stage anything under the project `.claude/` folder.
Start sha: eecf290a52216405e7f5f9ed3e55cbbdb028d844
Diff against the start snapshot: [the tracked files under src/ have no diff against the start snapshot (the saved diff /home/coder/workspaces/worktrees/IronClaude/issue-1263/.dev/tasks/to-do/TASK-WF-issueSummary-20261210-142614/artifacts/t4.diff is empty: the boundary check that the mutation check removed in src/superclaude/cli/asks/relay.py was restored). The only changed file is the untracked tests/asks/test_run_discovery.py: read it at its current content at /home/coder/workspaces/worktrees/IronClaude/issue-1263/tests/asks/test_run_discovery.py (at the start snapshot it held 2 tests; it now holds 10 test functions, 26 test cases with the parametrized ones). Saved evidence in /home/coder/workspaces/worktrees/IronClaude/issue-1263/.dev/tasks/to-do/TASK-WF-issueSummary-20261210-142614/artifacts/: t4-discovery.log, t4-boundary-mutation.log (the same module run with the boundary check removed: 2 failed, 24 passed), t4-asks-sweep.log, t4-dependents.log (128 passed, 7 skipped; the skipped ones are the live paid tests), t4-ruff.log. Codegraph context: index_state: fresh, checked_at: 2026-12-10T14:31:06Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1263, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1263; call codegraph only when index_state: fresh, never to widen scope. Q2b: no source symbol changed in this task, so there are no dependents outside the touched set.]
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

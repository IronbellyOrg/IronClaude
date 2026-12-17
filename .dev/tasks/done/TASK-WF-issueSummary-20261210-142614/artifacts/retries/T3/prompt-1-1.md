3dbd64b06824171cb353af5af34aca56f403e82f
Review one task for spec compliance.

Task brief: ## Task 3: Resolve the Run in relay_command and update the help text

Depends on: Task 2

In `relay_command()` of `src/superclaude/cli/asks/commands.py`, before the line that builds `functools.partial(relay.run_sweep, run_opt)`, resolve the Run when `--run` is absent:

- Bound Run second: ask the terminal for its binding through the existing `probes.bind_run(probes.Budget())` of `src/superclaude/cli/sweep/probes.py` (it raises `BindingError` when none is bound or Orca cannot answer). When a Run is bound, leave `run_opt` as `None` so the sweep binds it exactly as today and general sweep behaviour is unchanged.
- Tell the two `BindingError` cases apart without editing `probes.py`: `bind_run` raises the message starting `no Run bound` only for a confirmed no-binding answer; any other `BindingError` (its message starts `Orca unavailable`) is an unreadable binding (B2). Test the start of the message with `str(exc).startswith("no Run bound")` (B2).
- Only on a confirmed `no Run bound` call the Task 2 resolver. On a single match set `run_opt` to that id so the same id reaches the sweep (via `relay.run_sweep`) and delivery (`relay.single_run` reads the sweep scope, which now holds that one Run).
- On a missing, ambiguous or unreadable result, or on an unreadable binding (the resolver is not called then, so no send can reach the project Run) (B2): with `--send`, do not run the sweep and send nothing; print the summary JSON with `scan` `failed`, empty `relayed`, `failed` and `skipped`, and a `reason` holding the diagnostic, and exit 1 (the existing exit rule for a failed scan). With `--check`, keep the fail-open policy: write the diagnostic to stderr and exit 0 so the agent runs; never exit 1 for a discovery problem.
- Update the `--run` option help to say: explicit Run id wins, then the Run bound to this terminal, then the one Run whose objective starts with `COORD-<repo>` read from `origin`.

Acceptance criteria (ids T3.AC1 to T3.AC5, in this order):
- T3.AC1: The Task 1 test now passes: `uv run pytest tests/asks/test_run_discovery.py -q`.
- T3.AC2: With `--run run_aaaaaaaaaaaa` given, no `run-list` or binding call is made and the sweep recorder receives that id.
- T3.AC3: `uv run pytest tests/asks/ -q` passes, including `tests/asks/test_asks.py` (`test_run_sweep_passes_the_run_id_to_the_sweep`, `test_send_with_no_single_run_sends_nothing_and_says_so`, `test_relay_needs_a_mode`).
- T3.AC4: Dependents of `relay_command` still import and register: `src/superclaude/cli/asks/__init__.py` and `src/superclaude/cli/main.py` (the `test_the_asks_group_is_registered_and_install_net_dry_run_prints_the_command` test passes).
- T3.AC5: `uv run superclaude asks relay --help` shows the new fallback sentence.

Global constraints: - Allowed files: `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and the new `tests/asks/test_run_discovery.py`. Keep the whole diff near 300 changed lines. Stop and report instead of editing outside these files.
- Read-only toward Orca: the relay never runs `run-create` or `run-use`, and never changes a binding. Orca is reached only through the existing `orca_runner` of `src/superclaude/cli/sweep/ledger.py`; tests use fakes and never call a live Orca.
- Precedence is fixed: explicit `--run`, then the Run bound to the terminal, then the one Run in `orca orchestration run-list --json` whose objective starts with `COORD-<RepoName>`. RepoName is the repository part of the `origin` remote URL, not the worktree folder name and not Orca's stored upstream.
- Unchanged by design: `src/superclaude/cli/asks/net.py` (the `ironclaude-ask-net` definition), the general sweep selection in `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/scope.py`, the Run ledger, ask content, deduplication and foreign-project filtering, and the `relay.check`, `relay.send` and `relay.run_sweep` signatures that `tests/asks/test_asks.py` calls.
- Every file under `src/superclaude/` is the source of truth: edit there, run `make sync-dev`, never stage anything under the project `.claude/` folder.
Start sha: 3dbd64b06824171cb353af5af34aca56f403e82f
Diff against the start snapshot: [the diff of the tracked file src/superclaude/cli/asks/commands.py is saved at /home/coder/workspaces/worktrees/IronClaude/issue-1263/.dev/tasks/to-do/TASK-WF-issueSummary-20261210-142614/artifacts/t3.diff (Read it; it is the whole diff of the tracked files). The untracked file tests/asks/test_run_discovery.py is read at its current content; in this task it gained the assertion `assert fakes.bind_calls == 1` in its first test and a second test, `test_an_explicit_run_makes_no_binding_or_run_list_call`. Saved evidence in the same artifacts folder: t3-discovery.log (the two tests, verbose), t3-asks.log (the whole tests/asks folder), t3-help.log (the --help output) and t3-ruff.log. Codegraph context: index_state: fresh, checked_at: 2026-12-10T14:31:06Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1263, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1263; call codegraph only when index_state: fresh, never to widen scope. Q2b: the task changes `relay_command` (dependents outside the touched set: src/superclaude/cli/asks/__init__.py, src/superclaude/cli/main.py, tests/asks/test_asks.py; the registration test passes unchanged) and adds the helper `_resolve_run` and the constant `NO_BINDING_PREFIX`.]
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

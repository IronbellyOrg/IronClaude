2430f868afa050ec6a92ca7fb2c61f56cf941eed
Review one task for spec compliance.

Task brief: ## Task 2: Add project Run discovery to relay.py

Depends on: Task 1

In `src/superclaude/cli/asks/relay.py` add a read-only resolver beside `single_run` and `orca_send`. It reuses `orca_runner` (already imported from `superclaude.cli.sweep.ledger`) and `run_ledger.RUN_ID_RE`, and it reads the repository name from `git remote get-url origin` parsed with `parse_origin` of `src/superclaude/cli/issue_watch/launch.py` (the existing pattern also seen in `src/superclaude/cli/issue_watch/repos.py`; confirm the import creates no cycle, else copy the two-line parse). It returns either one validated Run id or a typed failure with a plain diagnostic. Rules:

- Name boundary: an objective matches when it starts with `COORD-` plus the repository name followed by the end of the text or a character that is not a letter, digit, `.`, `_` or `-`. So `COORD-IronClaude: relay` and `COORD-IronClaude` match and `COORD-IronClaude-tools` does not. Matching is case-sensitive on the exact origin name; record that choice in the function docstring.
- Validate the external answers the way `_call` in `src/superclaude/cli/sweep/ledger.py` does: exit code 0, JSON object with `ok` true, a `result.runs` list, every row a dict with a string `id` that fully matches `RUN_ID_RE` (a matching row with a bad id is an error, not a skip) and a string or missing `objective`. An unreadable or non-GitHub `origin`, a timeout, a non-zero exit, malformed JSON or a malformed row is a failure.
- Outcomes are distinct: exactly one match returns its id; zero matches is reported as project Run missing; two or more is reported as ambiguous with the matching ids; a read failure is reported as unreadable with its cause. Each diagnostic ends by naming `--run <id>` as the workaround.
- Nothing here runs `run-create`, `run-use` or `run-current`, writes a file, or changes `single_run`, `_scan`, `check` or `send`.

Acceptance criteria (ids T2.AC1 to T2.AC4, in this order):
- T2.AC1: The new function is importable from `superclaude.cli.asks.relay` and, given a fake `orca_runner` and origin, returns the id for one match and a typed failure with distinct missing, ambiguous and unreadable diagnostics, each containing `--run`.
- T2.AC2: An objective `COORD-IronClaude-tools: x` does not match origin name `IronClaude`; `COORD-IronClaude: x` does.
- T2.AC3: Existing callers keep working unchanged: `relay.check`, `relay.send`, `relay.run_sweep`, `relay.single_run` and `relay.orca_send` keep their signatures and behaviour, and `src/superclaude/cli/asks/net.py` is untouched (`uv run pytest tests/asks/test_asks.py -q` passes).
- T2.AC4: `uv run ruff check src/superclaude/cli/asks/relay.py` is clean.

Global constraints: - Allowed files: `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and the new `tests/asks/test_run_discovery.py`. Keep the whole diff near 300 changed lines. Stop and report instead of editing outside these files.
- Read-only toward Orca: the relay never runs `run-create` or `run-use`, and never changes a binding. Orca is reached only through the existing `orca_runner` of `src/superclaude/cli/sweep/ledger.py`; tests use fakes and never call a live Orca.
- Precedence is fixed: explicit `--run`, then the Run bound to the terminal, then the one Run in `orca orchestration run-list --json` whose objective starts with `COORD-<RepoName>`. RepoName is the repository part of the `origin` remote URL, not the worktree folder name and not Orca's stored upstream.
- Unchanged by design: `src/superclaude/cli/asks/net.py` (the `ironclaude-ask-net` definition), the general sweep selection in `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/scope.py`, the Run ledger, ask content, deduplication and foreign-project filtering, and the `relay.check`, `relay.send` and `relay.run_sweep` signatures that `tests/asks/test_asks.py` calls.
- Every file under `src/superclaude/` is the source of truth: edit there, run `make sync-dev`, never stage anything under the project `.claude/` folder.
Start sha: 2430f868afa050ec6a92ca7fb2c61f56cf941eed
Diff against the start snapshot: [the diff of the tracked file src/superclaude/cli/asks/relay.py is saved at /home/coder/workspaces/worktrees/IronClaude/issue-1263/.dev/tasks/to-do/TASK-WF-issueSummary-20261210-142614/artifacts/t2.diff (Read it; it is the whole diff, 115 added lines, none deleted). The untracked file tests/asks/test_run_discovery.py is unchanged by this task. Saved evidence in the same artifacts folder: t2-resolver-check.log (the new function run with fakes for git and Orca over 16 cases) and t2-asks.log (the asks tests). Codegraph context: index_state: fresh, checked_at: 2026-12-10T14:31:06Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1263, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1263; call codegraph only when index_state: fresh, never to widen scope. Q2b: the task adds symbols (Discovery, origin_repo_name, discover_project_run and two helpers) and an import; it changes no existing symbol, so there are no dependents outside the touched set.]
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

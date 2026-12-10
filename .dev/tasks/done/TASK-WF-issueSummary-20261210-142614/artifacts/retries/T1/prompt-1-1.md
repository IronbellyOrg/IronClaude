b1e216ede34a646eedbc74bd73e966f2aef19760
Review one task for spec compliance.

Task brief: ## Task 1: Add the red regression test for the fresh-session relay

Create `tests/asks/test_run_discovery.py`. Drive the real command with click's `CliRunner` against `superclaude.cli.main.main` (`["asks", "relay", "--send", "--ledger", <tmp file>]`, as `tests/asks/test_asks.py` does around its `test_relay_needs_a_mode`), with these stand-ins patched by `monkeypatch`: the terminal binding reports no bound Run; `relay.orca_runner` answers `orchestration run-list --json` with several Runs of which exactly one has an objective starting `COORD-IronClaude: ` and answers `orchestration send` with an accepted reply; `relay.run_sweep` is replaced by a recorder that returns a payload holding one pending ask (build it with the `payload_of`, `an_ask` and `sweep_of` helpers and the `files` fixture already in `tests/asks/test_asks.py`, importing them or copying the few lines needed) whose `scope.runs` lists that one id; the `origin` lookup returns an IronClaude GitHub URL. Because `relay.send` binds `orca_send` at definition time, patch `relay.orca_runner` (which `orca_send` calls), not `orca_send`. Assert that the recorded sweep call received the matching Run id, that the send went to `run:<that id>`, and that the summary lists the ask under `relayed`. The module also holds an autouse fixture that sets the `SUPERCLAUDE_RUN_LEDGER` environment variable (via `monkeypatch.setenv`) to a file under `tmp_path`, so the scan's Run-ledger writes never reach the developer's real state folder; it applies to every test in the module, including the red run and the Task 4 cases (B1). Run it against the unmodified code and save the output.

Acceptance criteria (ids T1.AC1 to T1.AC3, in this order):
- T1.AC1: `tests/asks/test_run_discovery.py` holds one test named for the fresh unbound single-match case and it fails against the current code because the sweep recorder is called without a Run id (or the summary shows `no single Run to send to`); the failing output is saved at ./artifacts/t1-red.log.
- T1.AC2: The test uses only fakes: no real `orca`, `git` call outside the patched seams, or network access, and no file outside `tmp_path` is created or changed (`--ledger` moves only the ask ledger; the Run ledger is moved by the autouse fixture) (B1).
- T1.AC3: `tests/asks/test_asks.py` still passes unchanged (`uv run pytest tests/asks/test_asks.py -q`).

Global constraints: - Allowed files: `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and the new `tests/asks/test_run_discovery.py`. Keep the whole diff near 300 changed lines. Stop and report instead of editing outside these files.
- Read-only toward Orca: the relay never runs `run-create` or `run-use`, and never changes a binding. Orca is reached only through the existing `orca_runner` of `src/superclaude/cli/sweep/ledger.py`; tests use fakes and never call a live Orca.
- Unchanged by design: `src/superclaude/cli/asks/net.py` (the `ironclaude-ask-net` definition), the general sweep selection in `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/scope.py`, the Run ledger, ask content, deduplication and foreign-project filtering, and the `relay.check`, `relay.send` and `relay.run_sweep` signatures that `tests/asks/test_asks.py` calls.
- Every file under `src/superclaude/` is the source of truth: edit there, run `make sync-dev`, never stage anything under the project `.claude/` folder.
- Existing tests that pin wording stay unchanged and must keep passing: `tests/skills/test_worker_contract.py`, `tests/skills/test_run_use_procedure.py`, `tests/skills/test_coordinator_startup_contract.py`.
Start sha: b1e216ede34a646eedbc74bd73e966f2aef19760
Diff against the start snapshot: [filled at review time: the new file tests/asks/test_run_discovery.py in full, and the saved log .dev/tasks/to-do/TASK-WF-issueSummary-20261210-142614/artifacts/t1-red.log in full; the diff of the tracked files is empty. Codegraph context: index_state: fresh, checked_at: 2026-12-10T14:31:06Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1263, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1263; call codegraph only when index_state: fresh, never to widen scope. Q2b: the task changes no existing symbol, so there are no dependents outside the touched set.]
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

e5735b010aca115c12a1c431fa11000904139954
Review one task for spec compliance.

Task brief: (Task 4 text and AC ids follow)

## Task 4: Build the row layout, environment, shims and process runner in `tests/lifecycle/conftest.py`

Covers: REQ-1271001, REQ-1271006

Depends on: Task 1, Task 2, Task 3

Create `tests/lifecycle/conftest.py` (the core of about 175 lines; Task 5 adds the rest) and create `tests/lifecycle/test_launch_paths.py` holding two layout tests. Design section 4.4 is the specification.

Layout under the case's `tmp_path`: `proj/IronClaude/` is the main repo (`git init` with no commit, a `.git/` directory, `git remote add origin https://github.com/IronbellyOrg/IronClaude.git`); `proj/IronClaude/.git/worktrees/issue-1/` is a hand-written admin directory with the files `HEAD` (`ref: refs/heads/main`), `commondir` (`../..`) and `gitdir` (the checkout's `.git` path); `proj/worktrees/IronClaude/issue-1/` is the checkout (the working directory of every command; its `.git` is a file reading `gitdir: <main>/.git/worktrees/issue-1`); `proj/worktrees/IronClaude/issue-2/` is a sibling checkout; `other/worktrees/OtherProject/issue-5/` is a foreign project; `other/worktrees/IronClaude-tools/issue-5/` is a look-alike project; `home/`, `state/`, `bin/`, `bin-old/` and `receipts/` sit outside `proj/`. The checkout's parent folder holds only the checkout and its siblings. A linked checkout is required because the sweep scope is `{root, main, <main.parent>/worktrees/<main.name>}` (`src/superclaude/cli/sweep/scope.py:35-43`, `63-110`) while the relay keeps every folder beside the root (`src/superclaude/cli/asks/relay.py:115-123`); a plain `git init` checkout would put siblings outside the sweep scope. If git or `project_scope` rejects the hand-written admin directory, fall back inside this task to `git worktree add` after a seed commit whose author comes from `GIT_AUTHOR_*` and `GIT_COMMITTER_*` variables set only in the fixture; if neither works, stop and send a `DECISION NEEDED:` line.

Environment, built from scratch and never copied from the pytest process: `PATH` is `bin/` only (`bin-old/:bin/` for row R7), where `bin/` holds symlinks to `git` and `sh` plus two-line `#!/bin/sh` shims named `superclaude` (`exec "<sys.executable>" -B "<launcher>" --shim-id <id> "$@"`, mode 0755) and `orca` (`exec "<sys.executable>" -B "<fake_orca.py>" "$@"`); there is no `/usr/bin:/bin` tail. `HOME` is `home/` and `XDG_STATE_HOME` is `state/` (the sweep reads both, `src/superclaude/cli/sweep/commands.py:532-533`); `SUPERCLAUDE_ASK_LEDGER` is `state/asks.json` and `SUPERCLAUDE_RUN_LEDGER` is `state/run-ledger.json` (`src/superclaude/cli/asks/store.py:32`, `src/superclaude/cli/sweep/ledger.py:402-405`); `ORCA_CLI_COMMAND` is the absolute path of `bin/orca`, so both `probes.orca_binary()` (`probes.py:296-298`) and `ledger.orca_binary_path()` (`ledger.py:193-205`) resolve to the fake; `GIT_CONFIG_GLOBAL` is an empty scratch file and `GIT_CONFIG_NOSYSTEM` is `1`; `PYTHONDONTWRITEBYTECODE` is `1` and the shims pass `-B` (not `-I`, which would ignore the variable); `LC_ALL` is `C.UTF-8`; `FAKE_ORCA_STATE` is `receipts/state.json`, `LIFECYCLE_RECEIPT` is `receipts/receipt.jsonl` and `LIFECYCLE_SUPERCLAUDE_SRC` is the selected tree.

A `Row` object (the test-facing handle) asserts at construction that every path-valued variable except `LIFECYCLE_SUPERCLAUDE_SRC` starts with `str(root)`, and that `LIFECYCLE_SUPERCLAUDE_SRC` names an existing directory. `Row.run(argv_or_command, shell=False)` starts the child with `subprocess.Popen(..., start_new_session=True, cwd=checkout, env=<the environment>)`, waits with `communicate(timeout=20)`, kills the whole process group on timeout, reaps it and fails the test, and fails when a case exceeds 60 seconds in total; it deletes `<state file>.counters` first and returns a `Proc` with `returncode`, `stdout` and `stderr`. Row also offers `receipt()` (the parsed receipt lines in file order; the file order is the sequence), `explain()` (the row id and the tail of the receipt, used in assertion messages) and a teardown check, `Row.check_receipts()`, run when the fixture is torn down: every path found in the receipts (except the `module_file` of `superclaude` lines, which must lie under the selected tree as Tasks 3 and 6 check), both ledgers, their lock sidecars and a sweep `report_path` lies under `root`, the receipts hold no `rejected` line, and a module-level fixture shows the real checkout's `.dev/sweeps/` listing did not change.

The two layout tests in `test_launch_paths.py`: `test_row_layout_is_a_linked_checkout` (inside the checkout `git rev-parse --show-toplevel` and `git remote get-url origin` succeed with the row's `PATH`; `.git` is a pointer file; `project_scope(checkout)` is known; the checkout's parent holds only the checkout and its sibling) and `test_row_environment_is_built_from_scratch` (every path-valued variable other than `LIFECYCLE_SUPERCLAUDE_SRC` lies under `str(root)`; `PATH` holds only the private folders; with the outer `SUPERCLAUDE_ASK_LEDGER` and `SUPERCLAUDE_RUN_LEDGER` set to non-existent sentinel paths in the pytest process, both sentinels are still absent after a child ran).

Acceptance criteria:
- `uv run pytest tests/lifecycle/test_launch_paths.py -k "layout or environment"` passes, and `git remote get-url origin` inside the checkout prints the fork URL so that `relay.origin_repo_name` (`src/superclaude/cli/asks/relay.py:157-177`) will read the name `IronClaude`.
- `project_scope` (`src/superclaude/cli/sweep/scope.py:73-110`) returns a known scope for the hand-written checkout, and `_find_root` (`src/superclaude/cli/sweep/commands.py:91-97`) finds the checkout from the working directory, so the sweep child inherits the right root.
- A child that never exits is killed with its whole process group within the 20 second limit and the test fails with `Row.explain()` output; a write-destination override outside `tmp_path` (for example `HOME` or `SUPERCLAUDE_RUN_LEDGER`) makes `Row` construction fail, while `LIFECYCLE_SUPERCLAUDE_SRC` pointing at a tree outside `tmp_path` (the real `src/`, or a scratch tree as the Task 7 runner sets it) is accepted.
- Run twice at once with `uv run pytest tests/lifecycle -k "layout or environment" -n 2` or as two concurrent processes, the cases do not interfere (each uses its own `tmp_path`).
- `uv run ruff check tests/lifecycle` is clean and no file under `src/` changed.

AC ids:
T4.AC1 = `uv run pytest tests/lifecycle/test_launch_paths.py -k "layout or environment"` passes, and `git remote get-url origin` inside the checkout prints the fork URL so that `relay.origin_repo_name` (`src/superclaude/cli/asks/relay.py:157-177`) will read the name `IronClaude`.
T4.AC2 = `project_scope` (`src/superclaude/cli/sweep/scope.py:73-110`) returns a known scope for the hand-written checkout, and `_find_root` (`src/superclaude/cli/sweep/commands.py:91-97`) finds the checkout from the working directory, so the sweep child inherits the right root.
T4.AC3 = A child that never exits is killed with its whole process group within the 20 second limit and the test fails with `Row.explain()` output; a write-destination override outside `tmp_path` (for example `HOME` or `SUPERCLAUDE_RUN_LEDGER`) makes `Row` construction fail, while `LIFECYCLE_SUPERCLAUDE_SRC` pointing at a tree outside `tmp_path` (the real `src/`, or a scratch tree as the Task 7 runner sets it) is accepted.
T4.AC4 = Run twice at once with `uv run pytest tests/lifecycle -k "layout or environment" -n 2` or as two concurrent processes, the cases do not interfere (each uses its own `tmp_path`).
T4.AC5 = `uv run ruff check tests/lifecycle` is clean and no file under `src/` changed.
Global constraints: ## Constraints

- Production code is read-only: change nothing under `src/`. Do not edit `tests/asks/`, `tests/sweep/`, `tests/paid/`, `pyproject.toml`, `.github/` or anything under `.claude/`. Reuse existing helpers by import and captured fixtures by reading them in place.
- Issue 1263 is already fixed (PR 1274, merge commit `f4aa02101`). No new test carries `xfail`, `skip`, `skipif`, `importorskip` or a 1263 mark; the zero- and several-Run rows are plain assertions that pass at HEAD and are red on code from before that fix. The issue text that asks for marked expected failures is superseded by this fact.
- `tests/lifecycle/fake_orca.py` and `tests/lifecycle/launch_superclaude.py` use only the standard library and run on Python 3.10 (the CI version; ruff targets py310 with line length 88). Add no pytest marker (`--strict-markers` is on). Run Python through `uv run`; never use `python -m` or bare `pip`.
- The tests never touch a real Orca, a model session or the network. Every child gets an environment built from scratch, with every write destination under the case's `tmp_path`; no write may land outside it. The selected source tree (`LIFECYCLE_SUPERCLAUDE_SRC`: the real `src/` at HEAD, or an eval tree under the runner's scratch folder) and the Python interpreter are read-only inputs and may lie outside `tmp_path`; `-B` and `PYTHONDONTWRITEBYTECODE=1` keep them unwritten.
- Build order: the eval runner (Task 7) is built right after the first delivery row so that eval point E2 can run early. The logs of eval points E1, E2 and E3 are written under `./artifacts/` by the tasks that reach them and are pasted into the eval report by Task 13.
- Stop rule: if the Task 6 spike cannot make a real sweep child surface the fixture ask (after adding the captured worker-show and tab-map recipes), stop and end the message with a `DECISION NEEDED:` line; never fall back to an in-process stand-in.
- The real-host step is read-only: run only the five commands of Task 12; never run `superclaude asks relay` or `superclaude sweep run` against the host.
- Make no commit and open no pull request as part of this plan. Never print or record a token, password, key or credential; name the file that holds one instead.
- Size: about 570 test and helper lines and about 940 lines in all, about 14 hours (13 to 16); the issue's under-250-lines estimate does not hold. No row is cut to meet an estimate; if the owner holds 15 hours, the cut order is the three ledger cases of Task 11, then row R7 as a document-only limit, then the idle half of R1.
- `tests/lifecycle/test_jobs.py` (about 25 lines) is one file the design did not list; it holds the reader's definition checks.
Start sha: e5735b010aca115c12a1c431fa11000904139954
Diff against the start snapshot: The diff is saved in full at /tmp/impl-1271/T4-diff.txt (tracked files as `git diff e5735b010aca115c12a1c431fa11000904139954`, new files as full contents); Read it completely before judging.

Codegraph context: index_state=fresh access=mcp checked_at=2026-12-11T18:16:51Z worktree_root=~/workspaces/worktrees/IronClaude/issue-1271 projectPath=~/workspaces/worktrees/IronClaude/issue-1271
Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: see the note at the end of the diff file.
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

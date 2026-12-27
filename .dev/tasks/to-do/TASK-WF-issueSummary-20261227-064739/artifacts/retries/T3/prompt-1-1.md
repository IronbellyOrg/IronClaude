77d853de60b7a85369a3d514b65e956846e39579
Review one task for spec compliance.

Task brief: ## Task 3: Correct the statements about `make test`

Depends on: Task 2

`make test` is no longer the same as a bare `uv run pytest`. Correct that statement in `docs/developer-guide/testing-debugging.md` (about line 347) and in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (about lines 305, 442 and 1050), and in `PROJECT_INDEX.md` (about line 107, F5). In `docs/developer-guide/test-suite-and-ci.md`, in the recording section (about lines 79-81), say that `make test` runs a parallel step and then the serial files, that neither records anything without `--ci-record`, and that the worker count can be lowered with xdist's `PYTEST_XDIST_AUTO_NUM_WORKERS` environment variable.

Acceptance criteria:
- No line in the four files (F5) says that `make test` runs the same command as `uv run pytest`.
- `uv run --extra dev pytest tests/docs/test_test_suite_and_ci_page.py` passes.
- Start state: none, reads no runtime id at start: docs/developer-guide/test-suite-and-ci.md:79


AC ids:
T3.AC1: No line in the four files (F5) says that `make test` runs the same command as `uv run pytest`.
T3.AC2: `uv run --extra dev pytest tests/docs/test_test_suite_and_ci_page.py` passes.
T3.AC3: Start state: none, reads no runtime id at start: docs/developer-guide/test-suite-and-ci.md:79
Global constraints: ## Constraints

- Exclude, skip or weaken no test to get a pass. The only file left out of the parallel step is one that the serial step runs.
- Do not change which tests the hosted checks run. The install and run lines of `.github/workflows/test.yml` and `.github/workflows/ci-trial.yml` stay as they are.
- Do not edit `CLAUDE.md` or `docs/developer-guide/technical-architecture.md`: their `make test` lines stay true and their text is hash-pinned.
- Ask the coordinator before each full run of the suite (`make test` or a bare `pytest`); at most two full runs at a time on this machine.
- File no follow-up issue.


Start sha: 77d853de60b7a85369a3d514b65e956846e39579
Diff against the start snapshot: diff --git a/PROJECT_INDEX.md b/PROJECT_INDEX.md
index 84b0aed27d..32890a230e 100644
--- a/PROJECT_INDEX.md
+++ b/PROJECT_INDEX.md
@@ -104,6 +104,6 @@ pytest>=7.0.0, click>=8.0.0, rich>=13.0.0, pyyaml>=6.0, jsonschema>=4.0.0, jinja
 
 1. `make install` - editable install with dev extras (`uv pip install -e ".[dev]"`)
 2. `make verify` - check package, version, and pytest plugin
-3. `make test` - run the test suite (`uv run pytest`)
+3. `make test` - run the test suite (in parallel, then the serial-only files)
 4. `make lint` / `make format` - ruff
 5. `make sync-dev` then `make verify-sync` - mirror `src/superclaude/` components into `.claude/`
diff --git a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
index 018f21c119..617a50d699 100644
--- a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
+++ b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
@@ -302,7 +302,7 @@ Run these steps in this order from the repository root:
 1. `make sync-dev` copies the command, the skill folder and the agent into `.claude/commands/sc/`, `.claude/skills/` and `.claude/agents/`.
 2. Make the two test edits. Print the hash of the body, then put it into `_BODY_SHA256` as the row for `greeter`. Add `"hello"` to the set `_POST_REFRESH_ADDITIONS` in `tests/recommend/test_routing_refresh.py`: `test_command_dispositions_trace_appendix_c_and_inventory` fails for a new command file that the set does not name.
 3. `make verify-sync` checks that `src/superclaude/` and `.claude/` agree, and it fails when they differ.
-4. `uv run pytest` runs the whole test suite; `make test` runs the same command.
+4. `make test` runs the whole test suite: a parallel step, then the serial-only files.
 
 ```bash plain
 make sync-dev
@@ -1047,7 +1047,7 @@ Run `make verify-sync` before you commit. CI runs `make sync-dev` and then `make
 
 7. **Try it in Claude Code.** Invoke the command, skill or agent with the arguments its file documents. Check that it does what it says, that a missing or wrong argument is handled, and that it does not do what its boundaries say it will not do. [Section 2.4](#24-sync-and-test) shows the sequence on a small example.
 
-8. **Run the checks.** The second line below runs a chosen set of test folders and files. `make test` runs the whole suite (`uv run pytest`).
+8. **Run the checks.** The second line below runs a chosen set of test folders and files. `make test` runs the whole suite (a parallel step, then the serial-only files).
 
    ```bash plain
    make lint
diff --git a/docs/developer-guide/test-suite-and-ci.md b/docs/developer-guide/test-suite-and-ci.md
index e2e7cb39e0..0f3a0ff250 100644
--- a/docs/developer-guide/test-suite-and-ci.md
+++ b/docs/developer-guide/test-suite-and-ci.md
@@ -76,7 +76,7 @@ The planner `plan` ("Plan the shards") checks the plan and runs `partition`; it
 
 ### Recording and the lane table
 
-- `pytest --ci-record DIR` (registered in `tests/conftest.py`, written by `tests/ci_support/record.py`) saves what a run collected and deselected in `DIR/record.json`, and the seconds of each test in `DIR/timing-*.json`. The environment variable `CI_LANE` names the lane in the record. Without the option nothing is recorded, so `make test` and `uv run pytest` behave as before. Under xdist only one process writes `record.json` and every worker writes its own timing file.
+- `pytest --ci-record DIR` (registered in `tests/conftest.py`, written by `tests/ci_support/record.py`) saves what a run collected and deselected in `DIR/record.json`, and the seconds of each test in `DIR/timing-*.json`. The environment variable `CI_LANE` names the lane in the record. Without the option nothing is recorded, so `make test` and `uv run pytest` record nothing. `make test` runs a parallel step (`-n auto --dist worksteal`) and then, alone, the serial files of the `Makefile` variable `SERIAL_TESTS`; set the environment variable `PYTEST_XDIST_AUTO_NUM_WORKERS` to use fewer workers. Under xdist only one process writes `record.json` and every worker writes its own timing file.
 - `tests/ci_support/lanes.yaml` is the one place that lists the paths that must not run in a shared run (loaded by `tests/ci_support/lanes.py`). Entries of kind `ignore-everywhere` feed `collect_ignore` in `tests/conftest.py`; the one entry of kind `serial-only` is `tests/cli/test_verify_sync_hooks.py`. It also names the recorded lanes and their artifacts: one template lane `shard` that the loader expands into `shard-0` to `shard-<K-1>` (artifacts `ci-record-shard-<i>`), where `shards` is the one place the count K is written, and which together form the lane group `big` (the meaning of the old single lane: the job "Test on Python 3.10"); `swarm-imm` (`ci-record-swarm-imm`), `swarm-inv` (`ci-record-swarm-inv`) and `lint-serial` (`ci-record-lint-serial`). A ledger destination that names `big` is met by the union of the shard lanes' records.
 - `tests/cli/test_verify_sync_hooks.py` raises `SerialOnlyError` when it is imported inside an xdist worker. Running the whole suite with `-n` and no `--ignore=tests/cli/test_verify_sync_hooks.py` therefore stops at that guard; the `shard` jobs pass the `--ignore`, and the serial step of the `lint` job runs the file alone.
 
diff --git a/docs/developer-guide/testing-debugging.md b/docs/developer-guide/testing-debugging.md
index bc98d0cf6e..01c075244d 100644
--- a/docs/developer-guide/testing-debugging.md
+++ b/docs/developer-guide/testing-debugging.md
@@ -344,7 +344,7 @@ Do not delete `~/.claude/`: it also holds your Claude Code settings, project mem
 The context files themselves do not execute, but the repository has a pytest suite for the `superclaude` CLI, its pipelines, hooks and skill structure. From a source checkout:
 
 ```bash
-make test                      # runs uv run pytest
+make test                      # parallel run, then the serial-only files
 uv run pytest tests/swarm/ -v # one area
 make verify-sync               # src/superclaude/ and .claude/ are in sync
 ```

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

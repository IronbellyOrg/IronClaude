a96cce9af291570f3a656643545e88edca1d46af
Review one task for spec compliance.

Task brief: T17 (Task 17: Refresh the dev copies and run the issue's test plan)

Depends on: Task 16

Run `make sync-dev` so the gitignored local dev copies follow `src/superclaude/` after the edits of Tasks 3 and 8 to 12, then run the issue's checks: the name grep over `src`, `plugins`, `tests` and `docs`, the focused test folders, and `make verify-sync`. Never stage or commit the dev copies. If a check fails, fix the file that the failure names and rerun; do not weaken a test.

Acceptance criteria: (AC ids below are T17.AC1, T17.AC2, ... in order)
- [T17.AC1] `git grep -l -w -e business-panel-experts -e frontend-architect -e learning-guide -e rf-analyst -e rf-assembler -e rf-task-researcher -- src plugins tests docs` prints only history records: `docs/developer-guide/agent-dispositions.md`, `docs/releases/v6.1.0.md`, `docs/testing/v5.0.0/c-e2e-transcript.txt`, `docs/testing/v6.0.0/c-e2e-transcript.txt`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (retained dated sentences only), `src/superclaude/cli/install_retired_data.py` and `tests/cli/test_install_retired_files.py` (the retired-name registry and its test).
- [T17.AC2] `uv run pytest tests/agents tests/unit tests/skills tests/audit tests/cli -q` passes, and `make verify-sync` exits 0.
Global constraints: - Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).
Start sha: a96cce9af291570f3a656643545e88edca1d46af
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t17-test.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t17-test.log
new file mode 100644
index 000000000..5342d0869
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t17-test.log
@@ -0,0 +1,58 @@
+== make sync-dev
+   Agents:    45 files
+   Commands:  38 files
+   Hooks:     20 files
+   Templates: 52 files
+make sync-dev exit code 0
+== T17.AC1: git grep -l -w -e business-panel-experts -e frontend-architect -e learning-guide -e rf-analyst -e rf-assembler -e rf-task-researcher -- src plugins tests docs
+docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
+docs/developer-guide/agent-dispositions.md
+docs/releases/v6.1.0.md
+docs/testing/v5.0.0/c-e2e-transcript.txt
+docs/testing/v6.0.0/c-e2e-transcript.txt
+src/superclaude/cli/install_retired_data.py
+tests/cli/test_install_retired_files.py
+== same search, case-insensitive and not limited to whole words (extra probe)
+docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
+docs/developer-guide/agent-dispositions.md
+docs/releases/v6.1.0.md
+docs/testing/v5.0.0/c-e2e-transcript.txt
+docs/testing/v6.0.0/c-e2e-transcript.txt
+src/superclaude/cli/install_retired_data.py
+tests/cli/test_install_retired_files.py
+== T17.AC2: uv run pytest tests/agents tests/unit tests/skills tests/audit tests/cli -q
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+= 2 failed, 9460 passed, 11 skipped, 2 xfailed, 7 warnings in 843.03s (0:14:03) =
+pytest exit code 1
+== make verify-sync
+  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+make verify-sync exit code 0
+== done
+== note on the 2 failures at line 27-28: the venv of this checkout has no ruff module (the tests run python -m ruff and the error is 'No module named ruff'); no repo file is named by the failure and neither test touches the six removed agents
+== rerun of the whole file with ruff supplied for this run only (uv run --with ruff, the venv is not changed): uv run --with ruff pytest tests/cli/eval/test_claude_process_adapter.py -q
+
+============================== 13 passed in 1.22s ==============================
+== all other tests of the five folders: 9460 passed, 11 skipped, 2 xfailed (line 29); with the 2 ruff tests above that is every test of the five folders passing once ruff exists
+== fix pass (review r1-1, finding F17.1): the required command rerun with the missing dev dependency supplied for this run only
+== uv run --with ruff pytest tests/agents tests/unit tests/skills tests/audit tests/cli -q  (the same five folders and flags as line 23; the only difference is --with ruff, because this checkout's venv lacks ruff, a dev dependency of the project; no test or file was changed)
+  /home/coder/workspaces/worktrees/IronClaude/issue-1188/tests/cli/reflect/test_contract_status_cli.py:259: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem() as fs:
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+===== 9462 passed, 11 skipped, 2 xfailed, 7 warnings in 849.81s (0:14:09) ======
+pytest exit code 0
+== make verify-sync (again)
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+make verify-sync exit code 0
+== fix pass done

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:02:25Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1188
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1188
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependents outside the touched files were found.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t17-test.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t17-test.log
deleted file mode 100644
index b3c44f682..000000000
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t17-test.log
+++ /dev/null
@@ -1,44 +0,0 @@
-== make sync-dev
-   Agents:    45 files
-   Commands:  38 files
-   Hooks:     20 files
-   Templates: 52 files
-make sync-dev exit code 0
-== T17.AC1: git grep -l -w -e business-panel-experts -e frontend-architect -e learning-guide -e rf-analyst -e rf-assembler -e rf-task-researcher -- src plugins tests docs
-docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
-docs/developer-guide/agent-dispositions.md
-docs/releases/v6.1.0.md
-docs/testing/v5.0.0/c-e2e-transcript.txt
-docs/testing/v6.0.0/c-e2e-transcript.txt
-src/superclaude/cli/install_retired_data.py
-tests/cli/test_install_retired_files.py
-== same search, case-insensitive and not limited to whole words (extra probe)
-docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
-docs/developer-guide/agent-dispositions.md
-docs/releases/v6.1.0.md
-docs/testing/v5.0.0/c-e2e-transcript.txt
-docs/testing/v6.0.0/c-e2e-transcript.txt
-src/superclaude/cli/install_retired_data.py
-tests/cli/test_install_retired_files.py
-== T17.AC2: uv run pytest tests/agents tests/unit tests/skills tests/audit tests/cli -q
-
--- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-=========================== short test summary info ============================
-FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
-FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
-= 2 failed, 9460 passed, 11 skipped, 2 xfailed, 7 warnings in 843.03s (0:14:03) =
-pytest exit code 1
-== make verify-sync
-  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
-
-=== Hooks Cross-Consistency ===
-  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
-
-✅ All components in sync.
-make verify-sync exit code 0
-== done
-== note on the 2 failures at line 27-28: the venv of this checkout has no ruff module (the tests run python -m ruff and the error is 'No module named ruff'); no repo file is named by the failure and neither test touches the six removed agents
-== rerun of the whole file with ruff supplied for this run only (uv run --with ruff, the venv is not changed): uv run --with ruff pytest tests/cli/eval/test_claude_process_adapter.py -q
-
-============================== 13 passed in 1.22s ==============================
-== all other tests of the five folders: 9460 passed, 11 skipped, 2 xfailed (line 29); with the 2 ruff tests above that is every test of the five folders passing once ruff exists

Earlier blocking findings of this start (empty on the first review): F17.1 sev=blocking trigger=ac-outcome-missing ac=T17.AC2 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t17-test.log:30 anchor="`uv run pytest tests/agents tests/unit tests/skills tests/audit tests/cli -q` passes, and `make verify-sync` exits 0." chk=y,n,n,n family=required-check-not-passing fix=Supply the missing test dependency in the test environment and record a successful run of the specified five-folder command without weakening tests first=A1 origin=new

Saved-probe re-check hit locations (may be empty): .dev/tasks/TASK-WF-issueSummary-20261204-055812/artifacts/t17-test.log:fix-pass section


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

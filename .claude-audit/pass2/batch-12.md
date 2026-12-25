# Batch 12 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 12

All paths are relative to `/home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable`. Searches used the Grep tool over `src/`, `tests/`, `scripts/`, `plugins/`, `docs/`, `.github/`, `Makefile`, `pyproject.toml` and `.pre-commit-config.yaml`. `.dev/` was not searched.

Shared CI/CD evidence, cited in each profile as "shared CI check": grep `pipeline/|prompt_policy|decide/eval/canary|recommend/models|decision_adapter|issue_pipeline/brief` in `Makefile`, `pyproject.toml`, `.pre-commit-config.yaml`, `.github/**` returned 0 matches. `pyproject.toml:65-71` has only three entry points (`superclaude.cli.main:main`, `superclaude.cli.ic:main`, the pytest plugin).

## Profiles

### `src/superclaude/cli/eval/suites/workflow_after_merge_rule.yaml`

| Field | Value |
|-------|-------|
| **What it does** | Lists five test cases (A1 to A5) for the rule that a plan's optional `## After merge` section is not blocked for being unrunnable before merge. Its own header (lines 20-25) says the shipped runner cannot replay it, so it is a checked description that a person replays by hand. |
| **Nature** | config (eval suite manifest, data) |
| **References** | Grep `workflow_after_merge_rule` in `{src,tests,docs,scripts,plugins,.github}/**`: `src/superclaude/cli/eval/suites/README.md:24` plus its own lines 3 and 36. No Python file names it. It is loaded by directory listing: `src/superclaude/cli/eval/commands.py:684` (`sorted(suites_dir.glob("*.yaml"))`) and by stem at `commands.py:1113`. |
| **CI/CD usage** | None by name (shared CI check). Not in the baseline list of `tests/unit/test_cli_install.py:71-83`, which is a minimum list from the 4.3.5 wheel, so its absence there is expected. |
| **Superseded by / duplicates** | No superseding file found. Its sibling `workflow_simple_plan_grading.yaml` covers a different rule of the same issue 1454. |
| **Risk notes** | Removing it changes the output of `superclaude eval list` and loses the only written case list for this rule. No test fails. |
| **Recommendation** | KEEP: VERIFIED OK: it is discovered by the suite glob, listed in the suite README, and it states its own limits accurately. |
| **Verification notes** | Read all 296 lines. Verified three header claims against code: `_NullLifecycleExecutor` exists (`commands.py:1363`, returned at `1408`); a `no_pty: skip` eval is skipped (`commands.py:1906`); `eval describe` exists (`commands.py:1211`). Stem equals the `name:` field (line 36), as README rule 3 requires. Not checked: whether a recorded manual replay exists under `.dev/`. |

### `src/superclaude/cli/eval/suites/workflow_simple_plan_grading.yaml`

| Field | Value |
|-------|-------|
| **What it does** | Lists five test cases (S1 to S5) for how a "Simple plan" is graded in the plan review: a method-only finding is Medium, while wrong-value, missing-behaviour and safety findings stay blocking. Its header (lines 19-24) says it is for manual replay only. |
| **Nature** | config (eval suite manifest, data) |
| **References** | Grep `workflow_simple_plan_grading` in `{src,tests,docs,scripts,plugins,.github}/**`: `src/superclaude/cli/eval/suites/README.md:23` plus its own lines 3 and 37. Loaded by the same glob, `src/superclaude/cli/eval/commands.py:684`. |
| **CI/CD usage** | None by name (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same as the file above: only `eval list` output and the written case list are affected. |
| **Recommendation** | KEEP: VERIFIED OK: discovered by the glob, listed in the README, self-described limits are true. |
| **Verification notes** | Read all 303 lines. Same three header claims verified at `commands.py:1363`, `1906`, `1211`. Stem equals `name:` (line 37). S5's prompt names `~/.claude/rules/prompts/document_review_loop_prompts.md`: not verified on disk (installed path outside the repo). |

### `src/superclaude/cli/issue_pipeline/brief.py`

| Field | Value |
|-------|-------|
| **What it does** | Builds the text brief the coordinator hands to a new worker, from a fixed template and validated inputs (issue number, stage, launch level, a 32-hex nonce). It refuses bad input with a closed reason word and never lets issue text into the brief. |
| **Nature** | source code |
| **References** | Grep `issue_pipeline[./]brief\|issue_pipeline import .*\bbrief\b` in `{src,tests,docs,scripts,plugins,.github}/**`. Instructions: `src/superclaude/core/WORKER-CONTRACT.md:459` and `:471`. Tests: `tests/issue_pipeline/test_brief.py:11`, `tests/issue_pipeline/test_handoff.py:873`, `tests/hooks/test_launch_level_guard_worker.py:16`, `tests/hooks/test_worker_stop_guard.py:131`, `tests/skills/test_issue_estimate_apply.py:26`, `tests/skills/test_launch_prompt_handoff.py:487`. No production Python module imports it. |
| **CI/CD usage** | None (shared CI check). Its tests run in the normal pytest run. |
| **Superseded by / duplicates** | No superseding file found. The docstring (line 67) says it mirrors checks of `orca_worktree.py`: deliberate parity, not a duplicate module. |
| **Risk notes** | Removing it breaks six test files and the documented coordinator procedure (steps "Status to command" and "H8 Start" of the worker contract). |
| **Recommendation** | KEEP: VERIFIED OK: reached by a documented agent procedure, not by a Python import. No production Python path and no CLI verb reaches it: grep `brief` in `src/superclaude/cli/issue_pipeline/cli.py` returned 0, so the coordinator must call `build` from Python by hand. |
| **Verification notes** | Read all 187 lines. Its template `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` exists (Glob). Its import `superclaude.cli.issue_watch.predicates.valid_issue_number` (line 22) is from a live package. `cli.py:23-36` import list confirmed not to include `brief`. |

### `src/superclaude/cli/issue_pipeline/claim_status.py`

| Field | Value |
|-------|-------|
| **What it does** | Reads one GitHub issue and reports six closed words about its claim-time state (approval, assignee, labels, edits since approval, open or closed, project Status). It makes read calls only and writes nothing. |
| **Nature** | source code |
| **References** | Grep `claim_status` in `src/`: imported at `src/superclaude/cli/issue_pipeline/cli.py:26`, called at `cli.py:1031`. Test: `tests/issue_pipeline/test_membership_parity.py:374`. |
| **CI/CD usage** | None directly (shared CI check). Reached by the `superclaude issue-pipeline` claim-status verb (`cli.py:1004`). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it breaks the claim-status verb and `cli.py` import. |
| **Recommendation** | KEEP: VERIFIED OK: live production caller. Minor: the `roles_timeout_for` parameter is passed by no caller anywhere; it can be dropped or left. |
| **Verification notes** | Read all 203 lines. Grep `roles_timeout_for` in `{src,tests,scripts,plugins}/**`: only lines 137 and 154 of this file. Grep `now=` in `tests/issue_pipeline`: one injection at `test_membership_parity.py:375`. |
| **Wiring path** | `now`: Declaration `claim_status.py:138` -> Registration `tests/issue_pipeline/test_membership_parity.py:375` (tests only; production `cli.py:1031-1033` passes none, default clock built at `claim_status.py:141`) -> Invocation `claim_status.py:159` (`clock()`). `roles_timeout_for`: Declaration `claim_status.py:137` -> Registration MISSING (0 callers pass it) -> Invocation `claim_status.py:154-159` (falls back to `gh.bounded_timeout_for`, then passed to `gh.approver_snapshot`). Both have working defaults, so production behaviour is complete. |

### `src/superclaude/cli/issue_pipeline/cli.py`

| Field | Value |
|-------|-------|
| **What it does** | Defines the `superclaude issue-pipeline` command group. Its verbs sequence calls into the package and print closed result words. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/main.py:592` (import) and `main.py:594` (`main.add_command(issue_pipeline_group, name="issue-pipeline")`). |
| **CI/CD usage** | None directly (shared CI check); reached through the `superclaude` entry point (`pyproject.toml:66`). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it removes a registered CLI command group. |
| **Recommendation** | KEEP: VERIFIED OK: registered command group; the one injectable callable is a test seam with a real default. |
| **Verification notes** | Read lines 1-70, 750-860, 995-1055. Grep `clock_now` in `src/`: lines 771, 773, 797, 798 only, so the production call at `cli.py:940` does not pass it. Grep `_stage_status\(` in tests: `tests/issue_pipeline/test_stage_status.py:1180`. Not read: the rest of this large file. |
| **Wiring path** | Declaration `cli.py:771` (`clock_now: Callable[[], datetime] \| None = None` on `_stage_status`) -> Registration `tests/issue_pipeline/test_stage_status.py:1189` (tests only; production call `cli.py:940` uses the default built at `cli.py:773`) -> Invocation `cli.py:797` and `cli.py:798`. |

### `src/superclaude/cli/issue_watch/github.py`

| Field | Value |
|-------|-------|
| **What it does** | Builds and parses every `gh` call of the issue watcher (issue re-reads, events, role holders, project items). |
| **Nature** | source code |
| **References** | `src/superclaude/cli/issue_pipeline/cli.py:20`, `src/superclaude/cli/issue_pipeline/claim_status.py:22`; Pass 1 cited `src/superclaude/cli/issue_watch/cycle.py:27` (not re-read by me). Tests: `tests/issue_watch/test_github.py`. |
| **CI/CD usage** | None directly (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it breaks the issue watcher and the issue-pipeline verbs. |
| **Recommendation** | KEEP: VERIFIED OK: the `on_fail` callable is fully wired in production. |
| **Verification notes** | Read lines 866-990. Grep `Callable\[.*\| None = None\|Optional\[Callable` in this file: one hit, line 878. Grep `on_fail` across `src/superclaude/cli` and tests confirmed the chain below. Not read: the rest of the file (over 1,600 lines). |
| **Wiring path** | Declaration `github.py:878` (`on_fail` on `_rest_read`) -> Registration `github.py:987` (`on_fail=_role_on_fail`, inside `repo_role_holders`; the function is defined at `github.py:931`) -> Invocation `github.py:902` (`return on_fail(reply)`). Also exercised at `tests/issue_watch/test_github.py:2676`. |

### `src/superclaude/cli/observe/commands.py`

| Field | Value |
|-------|-------|
| **What it does** | Defines the `superclaude observe` command: a read-only terminal view of Orca workers, with a one-shot mode and an interactive loop. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/main.py:621` (import) and `main.py:623` (`add_command`). Tests: `tests/observe/test_commands.py:21`, `tests/observe/test_registration.py:12`, `tests/observe/test_styled_capture.py:9`, `tests/observe/test_sweep_dir_worktree.py:17`, `tests/observe/live_child.py:16`. |
| **CI/CD usage** | None directly (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it removes a registered CLI command and breaks five test files. |
| **Recommendation** | KEEP: VERIFIED OK: the four `None`-default callables are test seams; each falls back to the real implementation. |
| **Verification notes** | Read all 566 lines. Grep `Deps\(` across `{src,tests,scripts,plugins}/**/*.py`: production builds `Deps()` with no arguments at `commands.py:437`. Two cited paths not verified because they are hidden paths outside the search rule: `.dev/issues/409/owner-pass-record-20261112.md` (line 67) and `.dev/issues/409/bmad/spec-orca-observer/release-gates.md` (line 70). |
| **Wiring path** | Declaration: `Deps.runner` `commands.py:152`, `Deps.discover` `:153`, `Deps.size` `:157`, `Deps.screen_factory` `:160`. Registration: production passes none (`execute(options)` at `commands.py:561`, `Deps()` at `:437`); tests inject at `tests/observe/test_commands.py:61`, `:460`, `:507`. Invocation with real fallback: `runner` -> `commands.py:186` (`deps.runner or production_runner`); `discover` -> `commands.py:184-186` (passed only when set, else `LiveSource`'s own default); `size` -> `commands.py:169` and `:172` (`deps.size or detect_size`); `screen_factory` -> `commands.py:420` (`(deps.screen_factory or LiveScreen)()`). |

### `src/superclaude/cli/observe/decision_adapter.py`

| Field | Value |
|-------|-------|
| **What it does** | Turns the list of outstanding decisions into dashboard rows, and holds the future entry point for answering a decision from a dashboard. That answer path refuses every request while a release switch is off. |
| **Nature** | source code |
| **References** | Grep `decision_adapter\|dashboard_rows\|submit_answer\|item_for_question` in `{src,tests,docs,scripts,plugins,.github}/**`: only `tests/observe/test_decision_adapter.py:21`, `tests/observe/conftest.py:56` (comment), `tests/ci_support/timings.json:1948`, `docs/testing/v6.5.0/post-release-manifest.json:39`, `docs/reference/complexity-consumer-inventory.md:258`. No importer in `src/`. |
| **CI/CD usage** | None (shared CI check). Its test file runs in the normal pytest run. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it breaks one test file and the v6.5.0 release manifest line. No CLI command or other production module would notice. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: the module is imported only by its own test; no production code path (CLI command, entry point, skill script, hook) reaches it. Action: the owner confirms the dashboard of issue 989 is still planned. If yes, keep it as declared scaffolding. If no, delete it with `tests/observe/test_decision_adapter.py`. |
| **Verification notes** | Read all 347 lines. The switch `DASHBOARD_ANSWERS_RELEASED = False` is at `src/superclaude/cli/asks/decision_record.py:35`. Its docstring (lines 18-21) says itself that no writer exists and `applied` is never returned, so the file is honest about being unfinished. Not checked: issue 989's current state on GitHub. |

### `src/superclaude/cli/pipeline/combined_m2_pass.py`

| Field | Value |
|-------|-------|
| **What it does** | Runs two analyses over a list of planned deliverables in one pass: a registry of state variables that must stay consistent, and a failure-mode review. Returns the combined result and a markdown section. |
| **Nature** | source code |
| **References** | Grep of 20 symbol and module names (pattern starts `combined_m2_pass\|run_combined_m2_pass\|conflict_detector\|...`) in `{src,scripts,plugins,.github}/**`: only `src/superclaude/cli/pipeline/__init__.py:23` (re-export). Test: `tests/pipeline/test_combined_m2_pass.py:13`. |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it requires editing `pipeline/__init__.py:23`, `:94`, `:152` and deleting its test. That `__init__` is imported whenever any live module imports `superclaude.cli.pipeline.process` or `.models`, so a missed edit breaks `reflect` and `eval`. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: imported only by the package `__init__` and its own test; no production code path reaches `run_combined_m2_pass`. See the group note under Summary for the single decision that covers this and nine sibling files. |
| **Verification notes** | Read lines 1-70. Confirmed there is no `src/superclaude/cli/roadmap`, `sprint` or `tasklist` package (Glob, 0 files) and no pipeline command among the 16 `add_command` lines of `src/superclaude/cli/main.py:570-631`. Outside importers of `superclaude.cli.pipeline` in `src/` use only `.models`, `.process` and `.frontmatter`. |

### `src/superclaude/cli/pipeline/conflict_detector.py`

| Field | Value |
|-------|-------|
| **What it does** | Compares what a writer says a variable means with what a reader assumes, and reports contradictions, scope, type and completeness mismatches. |
| **Nature** | source code |
| **References** | Same grep: `src/superclaude/cli/pipeline/dataflow_pass.py:22` and `pipeline/__init__.py:24`. Test: `tests/pipeline/test_conflict_detector.py:12`. |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. `conflict_review.py` has a similar name but does file-overlap checks, a different job. |
| **Risk notes** | Same `__init__` coupling as above; also imported by `dataflow_pass.py`. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: its only caller, `dataflow_pass.py`, has no production caller, so this is test-only code. |
| **Verification notes** | Read lines 1-30. `detect_conflicts` defined at line 206, called only at `dataflow_pass.py:199`. Its import `.contract_extractor` exists. |

### `src/superclaude/cli/pipeline/conflict_review.py`

| Field | Value |
|-------|-------|
| **What it does** | Checks whether a repair step changed the same files as tasks that ran in between, and says "re-check" or "pass through". |
| **Nature** | source code |
| **References** | Same grep: only `pipeline/__init__.py:25-29`. Test: `tests/pipeline/test_conflict_review.py:10`. |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same `__init__` coupling; one test file. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: `review_conflicts` and `detect_file_overlap` have no caller outside this file and its test. |
| **Verification notes** | Read all 107 lines. No imports from other project modules, so nothing else depends on it internally. |

### `src/superclaude/cli/pipeline/contract_extractor.py`

| Field | Value |
|-------|-------|
| **What it does** | For each link in the data flow graph that crosses a milestone, extracts what the writer means and what the reader assumes; marks low-confidence ones for human review. |
| **Nature** | source code |
| **References** | Same grep: `pipeline/conflict_detector.py:21`, `pipeline/dataflow_pass.py:23`, `pipeline/__init__.py:31`. Tests: `tests/pipeline/test_contract_extractor.py:12`, `tests/pipeline/test_conflict_detector.py:17`. |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same `__init__` coupling; two sibling modules import it. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: used only inside a chain (`dataflow_pass`) that no production code calls. |
| **Verification notes** | Read lines 1-30. `extract_implicit_contracts` defined at line 290, called only at `dataflow_pass.py:196`. |

### `src/superclaude/cli/pipeline/dataflow_graph.py`

| Field | Value |
|-------|-------|
| **What it does** | Builds a graph of where each state variable is created, written and read across deliverables, with cycle and dead-write detection. |
| **Nature** | source code |
| **References** | Same grep: `pipeline/contract_extractor.py:21`, `pipeline/dataflow_pass.py:27`, `pipeline/__init__.py:32-38`. Tests: `tests/pipeline/test_dataflow_graph.py:17`, `tests/pipeline/test_contract_extractor.py:20`. |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same `__init__` coupling. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: used only inside the `dataflow_pass` chain, which has no production caller. |
| **Verification notes** | Read lines 1-30. `build_dataflow_graph` defined at line 238, called only at `dataflow_pass.py:192`. |

### `src/superclaude/cli/pipeline/dataflow_pass.py`

| Field | Value |
|-------|-------|
| **What it does** | The top of the data flow chain: builds the graph, extracts contracts, detects conflicts and produces extra test deliverables. |
| **Nature** | source code |
| **References** | Same grep: only `pipeline/__init__.py:39`. Test: `tests/pipeline/test_dataflow_pass.py:11`. |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same `__init__` coupling. Removing it orphans `conflict_detector.py`, `contract_extractor.py` and `dataflow_graph.py` completely. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: `run_dataflow_tracing_pass` (line 150) has no caller outside its own file and its test. The docstring cites a `--dataflow-threshold` option (line 10) that no CLI command in `main.py` offers. |
| **Verification notes** | Read lines 1-40. Grep `run_dataflow_tracing_pass` in `{src,scripts,plugins,.github}/**`: definition and `__init__` only. The `--dataflow-threshold` claim was checked only against the absence of a pipeline command in `main.py:570-631`, not by a repository-wide grep of the flag. |

### `src/superclaude/cli/pipeline/deliverables.py`

| Field | Value |
|-------|-------|
| **What it does** | Decides by keyword whether a deliverable describes computed behaviour, and splits such deliverables into an "implement" and a "verify" pair. |
| **Nature** | source code |
| **References** | Same grep: `src/superclaude/cli/pipeline/fmea_domains.py:17` and `:127` (`is_behavioral`), `pipeline/__init__.py:40`. Tests: `tests/pipeline/test_behavioral.py:5`, `tests/pipeline/test_decompose.py:5`. |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same `__init__` coupling; `fmea_domains.py` imports it. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: `decompose_deliverables` (line 146) has no production caller, and `is_behavioral` is used only by `fmea_domains.py`, itself part of the same test-only chain. |
| **Verification notes** | Read lines 1-30. Confirmed both functions' callers with the 20-name grep. Not checked: whether `fmea_domains.py` has another production caller (it is outside this batch; the grep found no outside import of it either). |

### `src/superclaude/cli/pipeline/diagnostic_chain.py`

| Field | Value |
|-------|-------|
| **What it does** | Runs a four-stage failure analysis (troubleshoot, root causes, solutions, summary) for a step that keeps failing its repair, tolerating a failed stage. |
| **Nature** | source code |
| **References** | Same grep: only `pipeline/__init__.py:41-46`. Test: `tests/pipeline/test_diagnostic_chain.py:10`. |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same `__init__` coupling; one test file. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: `run_diagnostic_chain` (line 161) has no caller outside its file and its test. Its docstring refers to a "TurnLedger" budget (line 12). |
| **Verification notes** | Read lines 1-40. No imports from other project modules. Not checked: whether a `TurnLedger` class still exists anywhere. |

### `src/superclaude/cli/pipeline/executor.py`

| Field | Value |
|-------|-------|
| **What it does** | A generic step runner: runs steps in order or in parallel groups, checks each step's output gate, retries, and reports results. The caller supplies the function that actually runs a step. |
| **Nature** | source code |
| **References** | Grep `execute_pipeline\|pipeline\.executor\|from \.executor\|pipeline import executor` in `{src,scripts,plugins,tests}/**/*.py`: in `src/` only `pipeline/__init__.py:47` and two comments at `pipeline/gates.py:43` and `:118`. Tests: `tests/pipeline/test_executor.py:7`, `tests/pipeline/test_parallel.py:9`, `tests/pipeline/test_trailing_gate.py:440`. |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. The live commands (`reflect`, `eval`, `review decide`) each start `ClaudeProcess` themselves and do not use this runner. |
| **Risk notes** | Same `__init__` coupling; three test files. It is also the only code that calls `PipelineConfig.cosmetic_remediator` (see `models.py`). |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: `execute_pipeline` (line 63) has no production caller; `gates.py:43` still calls it a "live caller", which is no longer true. |
| **Verification notes** | Read lines 1-110 and 275-335. Grep `PipelineConfig` in `src/**/*.py`: no construction and no subclass outside `cli/pipeline`. |

### `src/superclaude/cli/pipeline/fmea_classifier.py`

| Field | Value |
|-------|-------|
| **What it does** | Classifies failure modes of computed deliverables by how hard they are to detect and how severe they are, using two independent signals. |
| **Nature** | source code |
| **References** | Same 20-name grep: `pipeline/combined_m2_pass.py:18`, `pipeline/fmea_promotion.py:17`, `pipeline/__init__.py:48-53`. Tests: `tests/pipeline/test_fmea_classifier.py:12`, `tests/pipeline/test_combined_m2_pass.py:16`. |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same `__init__` coupling; two sibling modules import it. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: used only by `combined_m2_pass.py` and `fmea_promotion.py`, a chain with no production caller. |
| **Verification notes** | Read lines 1-30. `classify_failure_modes` defined at line 129, called at `combined_m2_pass.py:111`. |

### `src/superclaude/cli/pipeline/models.py`

| Field | Value |
|-------|-------|
| **What it does** | Shared data classes for the pipeline package: step, step result, gate criteria, deliverable and the pipeline configuration. |
| **Nature** | source code |
| **References** | Live importers: `src/superclaude/cli/audit/reachability.py:700`, `src/superclaude/cli/audit/wiring_gate.py:1022` (both `GateCriteria, SemanticCheck`), `src/superclaude/cli/pipeline/gates.py:18`, and 17 sibling modules. Test: `tests/pipeline/test_models.py:8`. |
| **CI/CD usage** | None directly (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing the file breaks the audit commands and the whole pipeline package. Removing only the `cosmetic_remediator` field needs matching edits at `pipeline/executor.py:285-325`. |
| **Recommendation** | FLAG: UNWIRED_DECLARATION: keep the file, but `PipelineConfig.cosmetic_remediator` is never given a value by any code in `src/`, `tests/`, `scripts/` or `plugins/`, and its only reader (`executor.py`) has no production caller. The class docstring (lines 275-277) also names a `--strict-no-remediation` CLI option. Action: remove the field, the `CosmeticRemediator` protocol and the lane in `executor.py`, or wire a real remediator. |
| **Verification notes** | Read lines 1-60 and 255-289. Grep `cosmetic_remediator\|CosmeticRemediator` in `{src,scripts,plugins,tests}/**/*.py`: 5 hits, all in `models.py` and `executor.py`, none an assignment. Not checked: a repository-wide grep for `--strict-no-remediation`. |
| **Wiring path** | Declaration `models.py:288` (`cosmetic_remediator: Optional[CosmeticRemediator] = None`; protocol at `models.py:16`) -> Registration MISSING (no assignment or keyword argument anywhere, tests included) -> Invocation `executor.py:320` (guarded at `executor.py:287`), inside `execute_pipeline`, which itself has no production caller. |

### `src/superclaude/cli/pipeline/process.py`

| Field | Value |
|-------|-------|
| **What it does** | `ClaudeProcess`: starts one `claude -p` child process, feeds it the prompt, enforces a timeout and stops the whole child group cleanly. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/reflect/runner.py:31` (constructed at `:290`, `:645`, `:690`), `src/superclaude/cli/reflect/ensemble.py:38` (constructed at `:537`), `src/superclaude/cli/eval/claude_process.py:84` (constructed at `:294`), `src/superclaude/cli/review/decide/eval/runner_env.py:37`. Tests: `tests/pipeline/test_process.py:8`, `test_process_hooks.py:16`, `test_process_stdin.py:19`. |
| **CI/CD usage** | None directly (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. `eval/claude_process.py` is a wrapper around it, not a replacement. |
| **Risk notes** | Removing the file breaks `reflect`, `eval` and `review decide`. Removing only the three hooks needs edits at `eval/claude_process.py:185-187`, `:207-209`, `:304-306` and deletion of `tests/pipeline/test_process_hooks.py`. |
| **Recommendation** | FLAG: UNWIRED_DECLARATION: keep the file (heavily used), but the three lifecycle hooks `on_spawn`, `on_signal`, `on_exit` are never supplied by production code. Action: either remove the hooks and their pass-through in the eval wrapper, or record them as an intended extension point. |
| **Verification notes** | Read lines 1-125. Grep `on_spawn\s*=\|on_signal\s*=\|on_exit\s*=` in `{src,tests,scripts,plugins}/**/*.py`: the only keyword pass in `src/` is the forward at `eval/claude_process.py:304-306`, which forwards that wrapper's own `None` defaults; real values come only from `tests/pipeline/test_process_hooks.py:42`, `:74`, `:113`. Grep `ClaudeProcessAdapter` in `src/`: exported and described in comments, never constructed. |
| **Wiring path** | Declaration `process.py:97-99` (stored at `:114-116`) -> Registration MISSING in production (pass-through only at `src/superclaude/cli/eval/claude_process.py:304-306`; test-only values at `tests/pipeline/test_process_hooks.py:42`, `:74`, `:113`) -> Invocation `process.py:233-234` (`on_spawn`), `:314-315` (`on_signal`), `:299-300` and `:347-348` (`on_exit`). |

### `src/superclaude/cli/pipeline/validation_text.py`

| Field | Value |
|-------|-------|
| **What it does** | Two small text helpers: one wraps input files in fenced blocks for a prompt, the other strips chatty text that precedes the `---` header of an output file. |
| **Nature** | source code |
| **References** | None found. Grep `validation_text\|\bembed_inputs\b\|\bsanitize_output\b` in `{src,scripts,plugins,tests,docs,.github}/**` (all file types): only its own definitions at lines 14 and 25. The other hits are the unrelated `render_validation_text` in `src/superclaude/cli/audit/validation_output.py:67`. |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | No superseding file found, and no other definition of either function name. |
| **Risk notes** | None found: nothing imports it, `pipeline/__init__.py` does not re-export it, and it has no test. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: no importer anywhere, tests included. It is the strongest delete candidate of this batch, but there is no successor and no proof it is transient, so the rule forbids DELETE here. Action: a developer deletes the file after one `git log --follow` look confirms its callers were removed. |
| **Verification notes** | Read all 48 lines. Dynamic loading ruled out for: string references (the all-file-type grep above), entry points (`pyproject.toml:65-71`), package `__init__` re-export (read `pipeline/__init__.py`, not listed). Not checked: `importlib`/`pkgutil` walks over `cli/pipeline`, and git history. |

### `src/superclaude/cli/prompt_policy.py`

| Field | Value |
|-------|-------|
| **What it does** | Loads the packaged Bash inspection policy text at import time and exposes it as a constant, "for generated prompts". |
| **Nature** | source code |
| **References** | Grep `prompt_policy` in `src/` (all file types) and in `{src,scripts,plugins,tests}/**/*.py`: only `tests/cli/test_bash_inspection_policy.py:8` (uses the constant at `:20` and `:41`). No runtime consumer. |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | The policy reaches agents by another route: `src/superclaude/cli/install_core.py:17` installs `BASH_INSPECTION_POLICY.md`, and the installed `CLAUDE.md` imports it (`tests/cli/test_bash_inspection_policy.py:33`). So no prompt builder needs this loader today. |
| **Risk notes** | Removing it breaks one test file, which uses the constant as its expected text. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: imported only by its own test; no CLI command, entry point, skill script or hook reaches it. Action: either have a generated prompt use it, or delete it and let the test read `src/superclaude/core/BASH_INSPECTION_POLICY.md` directly. |
| **Verification notes** | Read all 17 lines. Confirmed the policy file is on the install list (`install_core.py:17`) and is read directly by `tests/hooks/test_freshness_subagent_start_policy.py:16`. |

### `src/superclaude/cli/recommend/models.py`

| Field | Value |
|-------|-------|
| **What it does** | Defines `RecommendConfig`, a holder of four file paths for the recommend command's lookup cache, plugin table, event log and eval-run folder. |
| **Nature** | source code |
| **References** | None found. Grep `RecommendConfig\|recommend\.models\|recommend import models\|from \.models\|from \. import` in `{src/superclaude/cli/recommend,tests,scripts,plugins,docs}/**`: only its own lines 1 and 20. Pass 1 reported the same for all of `src/`. |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | Duplicated in practice by `src/superclaude/cli/recommend/commands.py:25-26`, which defines its own `_DEFAULT_CACHE` and `_DEFAULT_EVENTS` with the same two paths. |
| **Risk notes** | None found: no importer and no test. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: dead data class; the commands keep their own default paths. Action: delete the file, or make `commands.py` use it so the paths live in one place. Not marked DELETE because my own grep of `src/` was limited to `cli/recommend`. |
| **Verification notes** | Read all 39 lines. Listed the 12 files of `cli/recommend` (Glob); none imports `.models`. Not checked by me: other `src/` folders for the name `RecommendConfig`. |

### `src/superclaude/cli/reflect/ensemble.py`

| Field | Value |
|-------|-------|
| **What it does** | Runs the second-tier review of `reflect`: sends the review to several model workers, merges their answers, scores agreement and writes the result contract. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/reflect/runner.py:42` (import) and `runner.py:640` (`run_tier2_ensemble(config)`). Tests: `tests/cli/reflect/test_ensemble_stub_integration.py:115`, `tests/cli/reflect/test_ensemble_fallback_engage.py:132`, `tests/cli/reflect/test_ensemble_fallback_stub.py`. |
| **CI/CD usage** | None directly (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it breaks `superclaude reflect` at standard depth and three test files. |
| **Recommendation** | KEEP: VERIFIED OK: both injectable callables are test seams with real production defaults. |
| **Verification notes** | Read lines 285-440. Grep `transport_for_slot\s*=\|adversarial_score_fn\s*=` in `{src,tests}/**/*.py` confirmed production passes neither. Not read: lines 1-284 and 440 onward. |
| **Wiring path** | `transport_for_slot`: Declaration `ensemble.py:300` (alias at `:120`) -> Registration tests only (`tests/cli/reflect/test_ensemble_stub_integration.py:115`, `:397`; production `runner.py:640` passes none and the default is resolved at `ensemble.py:334`) -> Invocation `ensemble.py:345` (handed to `dispatch_wave1`). `adversarial_score_fn`: Declaration `ensemble.py:302` (alias at `:121`) -> Registration tests only (`tests/cli/reflect/test_ensemble_stub_integration.py:116`, `:555`, `:619`; production default `run_adversarial_scorer` at `ensemble.py:426`) -> Invocation `ensemble.py:432`. |

### `src/superclaude/cli/review/decide/eval/canary.py`

| Field | Value |
|-------|-------|
| **What it does** | A hand-run check that a `decide` test session cannot read a private key folder: it plants a random marker, prints the probe prompt, searches the session's output for the marker and writes a two-line checklist. |
| **Nature** | script (a module with its own `__main__`, line 130) |
| **References** | Grep `canary` in `{src,scripts,plugins,docs,.github}/**`: no line outside this file names this module (the other hits are unrelated uses of the word). Only importer: `tests/review/decide/test_canary.py:9`. Pass 1 found it absent from the `decide eval` command table at `decide/eval/cli.py:37-78` (not re-read by me). |
| **CI/CD usage** | None (shared CI check). |
| **Superseded by / duplicates** | No superseding file found. `tests/paid/test_gate_canary.py` is unrelated (it tests the paid-test gate). |
| **Risk notes** | Removing it breaks one test file. No command or document tells anyone how to run it. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE: reachable only as `python -m superclaude.cli.review.decide.eval.canary`, which no document, skill or command mentions. Action: either add it to the `decide eval` command table and document it, or confirm with the owner of the decide study that the probe is finished and delete it with its test. |
| **Verification notes** | Read all 131 lines. Grep `holdback\|eval\.canary` in `src/`: only this file's docstring and an unrelated comment at `decide/eval/cases.py:4`. Not checked: `.dev/` for a past run record. |

## Broken References Found
- (none) No reference to a missing path was confirmed in the 25 files.
- Side note, outside this batch: `src/superclaude/cli/eval/suites/README.md:31`, `:40`, `:50`, `:137`, `:171`, `:173` cite `commands.py:606`, `591-606` and `1008-1044`. The cited functions now sit at `src/superclaude/cli/eval/commands.py:669-684` and `1091-1127`. The paths exist; only the line numbers are stale.

## Remaining / Not Audited
- (none) All 25 files have a profile.
- Limits that apply to several profiles: no shell was available, so git history was never consulted; `.dev/` was not searched; large files (`issue_pipeline/cli.py`, `issue_watch/github.py`, `reflect/ensemble.py`, `pipeline/executor.py`, `pipeline/models.py`, `pipeline/process.py` and nine pipeline modules) were read in the parts relevant to the Pass 1 doubt, not end to end.

## Summary
- KEEP: 8 | MOVE: 0 | DELETE: 0 | FLAG: 17 | Broken references: 0
- Group note for one decision: ten files under `src/superclaude/cli/pipeline/` (`combined_m2_pass.py`, `conflict_detector.py`, `conflict_review.py`, `contract_extractor.py`, `dataflow_graph.py`, `dataflow_pass.py`, `deliverables.py`, `diagnostic_chain.py`, `executor.py`, `fmea_classifier.py`) form one island that only `pipeline/__init__.py` and `tests/pipeline/` import. The roadmap, sprint and tasklist command packages they were written for no longer exist. The rest of the code base uses only `pipeline/models.py` (two classes), `pipeline/process.py` and `pipeline/frontmatter.py`. Removing the island is one change: the ten files, their sibling modules outside this batch (`fmea_domains.py`, `fmea_promotion.py`, `invariant_pass.py`, `guard_*.py` and others, to be confirmed in their own batches), the matching lines of `pipeline/__init__.py:23-58` and `:91-157`, and the test files under `tests/pipeline/`. Evidence that would settle it: the owner states whether a consumer of these analysis passes is planned.
- Two unwired features inside otherwise live files: `PipelineConfig.cosmetic_remediator` (`pipeline/models.py:288`) and the three `ClaudeProcess` lifecycle hooks (`pipeline/process.py:97-99`).
- Four small modules with no production caller: `observe/decision_adapter.py`, `prompt_policy.py`, `recommend/models.py`, `review/decide/eval/canary.py`; and one with no caller at all, tests included: `pipeline/validation_text.py`.

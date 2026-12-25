# Batch 09 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 09

Notes that apply to several profiles:

- **Pass 1 was wrong that `plugins/` is outside the wheel.** `pyproject.toml:75-78` includes `plugins/**` and `pyproject.toml:80-82` force-includes `plugins` as `superclaude/_plugins`. `tests/unit/test_cli_install.py:347-429` (`_PLUGIN_RESOURCES`) lists every plugin file of this batch by name, and `tests/unit/test_cli_install.py:859-865` fails if one is absent.
- **"Byte-identical to the source twin" is inferred, not compared by me.** I have no diff tool. It rests on the file being absent from the drift list in `docs/testing/release/plugin-drift.md:16-63`, which `tests/skills/test_release_testing_baselines.py:111` enforces.
- **No tests were run.** Every statement about a test is from reading it.
- `.dev/` was not searched for references, per AGENT-CONTEXT.

## Profiles

### `plugins/superclaude/mcp/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty file (0 bytes) marking the plugin copy's `mcp/` folder as a Python package. Nothing imports it. |
| **Nature** | source code (empty package marker) |
| **References** | `tests/unit/test_cli_install.py:394` lists `__init__.py` under `"mcp"` in `_PLUGIN_RESOURCES`; `:859-865` asserts it is present. Grep `from .*(plugins\|_plugins)\|import .*(mcp\|modes\|scripts\|skills)` over `plugins/superclaude/**/*.py`: 0 importers (1 comment hit). Grep `_plugins\|plugins/superclaude` over `src/superclaude/**/*.py`: only `cli/install_commands.py:136,150,154` (commands folder). |
| **CI/CD usage** | Not called. Shipped in the wheel by `pyproject.toml:77,82`. Not copied by `make build-plugin` (`scripts/build_superclaude_plugin.py:76` omits `mcp`). |
| **Superseded by / duplicates** | Twin `src/superclaude/mcp/__init__.py` (listed at `tests/unit/test_cli_install.py:131`). Not on the drift list, so the same bytes. |
| **Risk notes** | Removing it fails `test_plugins_duplicate_resource_class_present[mcp]` and changes the twin count in `plugin-drift.md:7`. No runtime effect. |
| **Recommendation** | KEEP — VERIFIED OK — inert, but pinned by the packaging baseline test and shipped in the wheel. |
| **Verification notes** | Confirmed empty (grep `.` gives 0 lines; glob confirms it exists). Read `pyproject.toml:73-82`. Read `test_cli_install.py:347-429,859-865`. Searched for importers in `src/` and `plugins/`. Read the build folder list. |

### `plugins/superclaude/mcp/configs/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty file marking the plugin copy's `mcp/configs/` folder as a package. Nothing imports it. |
| **Nature** | source code (empty package marker) |
| **References** | `tests/unit/test_cli_install.py:394` (`configs/__init__.py`), asserted at `:859-865`. `tests/cli/test_install_mcp_registry.py:54` reads the JSON files of the folder, not this file. 0 importers (same greps as above). |
| **CI/CD usage** | Not called. Shipped in the wheel (`pyproject.toml:77,82`). Not in the build folder list. |
| **Superseded by / duplicates** | Twin `src/superclaude/mcp/configs/__init__.py` (`tests/unit/test_cli_install.py:131`). Not on the drift list. |
| **Risk notes** | Removing it fails the packaging baseline test. No runtime effect. |
| **Recommendation** | KEEP — VERIFIED OK — inert but pinned by `tests/unit/test_cli_install.py:394`. |
| **Verification notes** | Confirmed empty. Read `test_install_mcp_registry.py:43-66` (it opens `morphllm.json` only). Read the `_PLUGIN_RESOURCES` baseline. Importer greps returned 0. |

### `plugins/superclaude/modes/MODE_Brainstorming.md`

| Field | Value |
|-------|-------|
| **What it does** | Describes a "brainstorming" interaction style: ask questions, do not assume, write a requirements brief. |
| **Nature** | doc (behaviour text for the model) |
| **References** | `tests/unit/test_cli_install.py:400` (presence pin, asserted at `:859-865`). `tests/skills/test_issue_worker_agents.py:797` (text scan of the folder for refused report names). No command, skill or `CLAUDE.md` reads it (`docs/developer-guide/technical-architecture.md:242`). |
| **CI/CD usage** | Not called. In the wheel (`pyproject.toml:77,82`). Not copied by the plugin build (`scripts/build_superclaude_plugin.py:76` has no `modes`). |
| **Superseded by / duplicates** | Twin `src/superclaude/modes/MODE_Brainstorming.md`. Not on the drift list, so the same bytes. |
| **Risk notes** | Removing it fails the packaging baseline test. No behaviour changes, because nothing loads it. |
| **Recommendation** | KEEP — VERIFIED OK — the Pass 1 doubt (no loader) is true, but the file is pinned by a test and matches its twin. Retiring modes is a whole-folder decision covering `src/` and `plugins/` together. |
| **Verification notes** | Read all 48 lines. Claims checked: (1) flags `--brainstorm`, `--bs` at line 12 have 0 hits in `src/superclaude/{core,commands}/**/*.md`, so they are hints only, as `technical-architecture.md:138` says; (2) the file names no path or tool; (3) not on the drift list. |

### `plugins/superclaude/modes/MODE_Business_Panel.md`

| Field | Value |
|-------|-------|
| **What it does** | Describes a multi-expert business analysis mode (nine named experts, three phases, output templates). |
| **Nature** | doc (behaviour text for the model) |
| **References** | `tests/unit/test_cli_install.py:400` (presence pin). `tests/skills/test_issue_worker_agents.py:797` (text scan). `docs/testing/release/plugin-drift.md:58` (listed as drifted). |
| **CI/CD usage** | Not called. In the wheel. Not in the plugin build folder list. |
| **Superseded by / duplicates** | Twin `src/superclaude/modes/MODE_Business_Panel.md`, and it differs. The plugin copy still has the line "**Sequential**: Primary coordination..." (line 328); grep `Sequential` on the source twin gives 0 hits. |
| **Risk notes** | Removing it fails the packaging test and the drift baseline (`plugin-drift.md:58` must shrink). Refreshing it from the twin also requires removing line 58 of the drift list. |
| **Recommendation** | FLAG — STALE — copy the source twin over it and remove `plugin-drift.md:58`, or retire the modes folder as a whole. The copy names two servers that the installer no longer offers. |
| **Verification notes** | Read all 363 lines. False claims: (1) line 328 "Sequential" and (2) line 330 "Magic" as servers. `tests/cli/test_install_mcp_registry.py:32-40` asserts `sequential-thinking` and `magic` are not in the registry, and `src/superclaude/cli/install_mcp.py:42-107` lists only context7, playwright, morphllm-fast-apply, tavily, auggie, codegraph, litellm. (3) "Wave Mode Integration" at lines 333-347 and "Primary Trigger: `/sc:business-panel`" at line 16 were not traced further. Not verified: whether the source twin's "Magic" line (source line 329) is also meant to go. |

### `plugins/superclaude/modes/MODE_DeepResearch.md`

| Field | Value |
|-------|-------|
| **What it does** | Describes a research mindset: plan the investigation, cite sources, state confidence. |
| **Nature** | doc (behaviour text for the model) |
| **References** | `tests/unit/test_cli_install.py:400` (presence pin). `plugins/superclaude/modes/MODE_Orchestration.md:42` (prose mention). `tests/skills/test_issue_worker_agents.py:797` (text scan). `docs/testing/release/plugin-drift.md:59`. |
| **CI/CD usage** | Not called. In the wheel. Not in the plugin build folder list. |
| **Superseded by / duplicates** | Twin `src/superclaude/modes/MODE_DeepResearch.md`, and it differs. The plugin copy has line 51 "Triggers Sequential for complex reasoning"; the twin has no `Sequential` hit. |
| **Risk notes** | Same as the business-panel mode: removal or refresh must be matched in `plugin-drift.md:59` and the packaging baseline. |
| **Recommendation** | FLAG — STALE — refresh from the source twin and drop `plugin-drift.md:59`, or retire the folder. Line 51 names a server removed from the installer. |
| **Verification notes** | Read all 66 lines. Claims checked: (1) line 51 "Sequential" is false, as above; (2) line 49 "Activates deep-research-agent automatically": the agent file exists (`tests/unit/test_cli_install.py:355`) but nothing loads this mode, so "automatically" is unsupported; (3) line 15 `--research`: the only definition found is the `/sc:brainstorm` option at `src/superclaude/commands/brainstorm.md:54`, which is a different flag. |

### `plugins/superclaude/modes/MODE_Introspection.md`

| Field | Value |
|-------|-------|
| **What it does** | Describes a self-reflection style: explain reasoning, look for repeated mistakes. |
| **Nature** | doc (behaviour text for the model) |
| **References** | `tests/unit/test_cli_install.py:401` (presence pin). `tests/skills/test_issue_worker_agents.py:797` (text scan). |
| **CI/CD usage** | Not called. In the wheel. Not in the plugin build folder list (`docs/developer-guide/plugin-mirror.md:11` agrees). |
| **Superseded by / duplicates** | Twin `src/superclaude/modes/MODE_Introspection.md`. Not on the drift list. |
| **Risk notes** | Removing it fails the packaging baseline test. No behaviour change. |
| **Recommendation** | KEEP — VERIFIED OK — Pass 1 said "no reader found"; two tests do read it. It is inert at runtime, which is the documented state of all modes (`technical-architecture.md:242,329`). |
| **Verification notes** | Read all 43 lines. Claims checked: (1) flags `--introspect`, `--introspection` at line 12 have 0 hits in `src/superclaude/{core,commands}`; (2) no file path or server is named except example text; (3) not on the drift list. |

### `plugins/superclaude/modes/MODE_Orchestration.md`

| Field | Value |
|-------|-------|
| **What it does** | Describes tool-choice rules: which tool for which task, when to run in parallel, a resource "zone" scale. |
| **Nature** | doc (behaviour text for the model) |
| **References** | `tests/core/test_codegraph_guide.py:141` (in `_MODES`; `:211-226` assert it does not name serena or `codegraph_explore` and that it holds the codegraph row). `tests/unit/test_cli_install.py:401`. `tests/skills/test_issue_worker_agents.py:797`. `docs/testing/release/plugin-drift.md:60`. |
| **CI/CD usage** | Not called. In the wheel. Not in the plugin build folder list. |
| **Superseded by / duplicates** | Twin `src/superclaude/modes/MODE_Orchestration.md`, and it differs. The plugin copy has the row "Deep analysis / Sequential MCP" (line 24); on the twin `Sequential` matches only "Sequential Edits". |
| **Risk notes** | Three tests read this exact path. Removal fails `tests/core/test_codegraph_guide.py` and the packaging test. A refresh must keep the codegraph row and drop `plugin-drift.md:60`. |
| **Recommendation** | FLAG — STALE — refresh from the source twin and remove `plugin-drift.md:60`. The tool table names servers the installer no longer offers. |
| **Verification notes** | Read all 74 lines. False claims: (1) line 23 "Magic MCP" and (2) line 24 "Sequential MCP" (`test_install_mcp_registry.py:32-40`). True: (3) line 25 codegraph row, required by `test_codegraph_guide.py:223-226`. Not verified: (4) line 29 "MultiEdit" as a current tool name. |

### `plugins/superclaude/modes/MODE_Task_Management.md`

| Field | Value |
|-------|-------|
| **What it does** | Describes a plan / phase / task / todo hierarchy that writes progress notes to `.superclaude/memory/*.md`. |
| **Nature** | doc (behaviour text for the model) |
| **References** | `tests/unit/test_cli_install.py:401` (presence pin). `tests/skills/test_issue_worker_agents.py:797` (text scan). `docs/testing/release/plugin-drift.md:61`. |
| **CI/CD usage** | Not called. In the wheel. Not in the plugin build folder list. |
| **Superseded by / duplicates** | Twin `src/superclaude/modes/MODE_Task_Management.md`, and it differs. The plugin copy has "Analysis / Sequential MCP" (line 59); the twin has no `Sequential` hit. |
| **Risk notes** | Removal or refresh must be matched in `plugin-drift.md:61` and the packaging baseline. |
| **Recommendation** | FLAG — STALE — refresh from the source twin and remove `plugin-drift.md:61`, or retire the folder. |
| **Verification notes** | Read all 108 lines. Claims checked: (1) line 59 "Sequential MCP" and line 61 "Magic MCP" are false; (2) line 10 `--task-manage` has 0 hits in `src/superclaude/{core,commands}`; (3) line 10 `--delegate` exists only as a `/sc:task` flag (`src/superclaude/commands/task.md:44`). Not verified: whether anything creates `.superclaude/memory/`. |

### `plugins/superclaude/modes/MODE_Token_Efficiency.md`

| Field | Value |
|-------|-------|
| **What it does** | Describes a compressed writing style using symbols and abbreviations. |
| **Nature** | doc (behaviour text for the model) |
| **References** | `tests/unit/test_cli_install.py:402` (presence pin). `tests/skills/test_issue_worker_agents.py:797` (text scan). |
| **CI/CD usage** | Not called. In the wheel. Not in the plugin build folder list. |
| **Superseded by / duplicates** | Twin `src/superclaude/modes/MODE_Token_Efficiency.md`. Not on the drift list. |
| **Risk notes** | Removing it fails the packaging baseline test. No behaviour change. |
| **Recommendation** | KEEP — VERIFIED OK — matches its twin and is pinned by a test; inert like every mode. |
| **Verification notes** | Read all 84 lines. Claims checked: (1) flags `--uc`, `--ultracompressed` at line 9 have 0 hits in `src/superclaude/{core,commands}`; (2) no file, command or server is named; (3) not on the drift list. |

### `plugins/superclaude/modes/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty file marking the plugin copy's `modes/` folder as a package. Nothing imports it. |
| **Nature** | source code (empty package marker) |
| **References** | `tests/unit/test_cli_install.py:402` (`__init__.py` under `"modes"`), asserted at `:859-865`. 0 importers. |
| **CI/CD usage** | Not called. In the wheel. `modes` is not in the build folder list. |
| **Superseded by / duplicates** | Twin `src/superclaude/modes/__init__.py` (`tests/unit/test_cli_install.py:140`). Not on the drift list. |
| **Risk notes** | Removing it fails the packaging baseline test. |
| **Recommendation** | KEEP — VERIFIED OK — inert but pinned. |
| **Verification notes** | Confirmed empty. Read the baseline entry. Importer greps over `src/` and `plugins/` returned 0. |

### `plugins/superclaude/scripts/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty file marking the plugin copy's `scripts/` folder as a package. Nothing imports it. |
| **Nature** | source code (empty package marker) |
| **References** | `tests/unit/test_cli_install.py:407`, asserted at `:859-865`. 0 importers. |
| **CI/CD usage** | `scripts` is in the build folder list (`scripts/build_superclaude_plugin.py:76`), reached by `Makefile:86`. That build cannot run today (see the build script profile). In the wheel. |
| **Superseded by / duplicates** | Twin `src/superclaude/scripts/__init__.py` (`tests/unit/test_cli_install.py:165`). Not on the drift list. |
| **Risk notes** | Removing it fails the packaging baseline test. |
| **Recommendation** | KEEP — VERIFIED OK — inert but pinned. |
| **Verification notes** | Confirmed empty. Read the build script and the baseline. Importer greps returned 0. |

### `plugins/superclaude/scripts/clean_command_names.py`

| Field | Value |
|-------|-------|
| **What it does** | Deletes `name:` lines from every `*.md` in a `commands/` folder next to a `plugin.json`. It rewrites the files in place. |
| **Nature** | script (one-time utility) |
| **References** | `tests/unit/test_cli_install.py:407` (plugin copy, presence only) and `:165` (source twin). `src/superclaude/scripts/README.md:7` (one-line description). Grep `clean_command_names` over Makefile, pyproject.toml, package.json, `.github/`, `.pre-commit-config.yaml`, `src/`, `tests/`, `scripts/`, `docs/`, `plugins/`, root `*.md`: 5 hits, all listed here or the script's own usage text. No caller. |
| **CI/CD usage** | Not called by any automation. It would be copied by the (broken) plugin build because `scripts` is in the folder list. |
| **Superseded by / duplicates** | Twin `src/superclaude/scripts/clean_command_names.py`. Not on the drift list, so the same bytes. No `_v2` or successor found. |
| **Risk notes** | Removing it fails the packaging baseline test unless `test_cli_install.py:165,407` are updated. If someone did make it run, the pattern at line 57 (`^\s*name\s*:\s*.*$` with MULTILINE) removes every line starting with `name:` anywhere in the file, not only in the header block. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — the script cannot find its root in any layout this repo produces. Retire both twins together (update `tests/unit/test_cli_install.py:165,407` and `src/superclaude/scripts/README.md:7`) or fix the root lookup. An owner statement on whether the "strip `name:`" step is still part of any release procedure would settle it. |
| **Verification notes** | Read all 168 lines. Lines 33-42 look for `plugin.json` in `plugins/superclaude/`, `plugins/` and the repo root. Glob `**/plugin.json` finds only `.claude-plugin/plugin.json`, so the lookup raises "Could not find project root". The build writes its manifest to `.claude-plugin/plugin.json` too (`scripts/build_superclaude_plugin.py:80-86`). Not run. |

### `plugins/superclaude/skills/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty file marking the plugin copy's `skills/` folder as a package. Nothing imports it. |
| **Nature** | source code (empty package marker) |
| **References** | `tests/unit/test_cli_install.py:412` (first entry under `"skills"` in `_PLUGIN_RESOURCES`), asserted at `:859-865`. Pass 1 said the plugin copy is named by nothing; that is wrong. 0 importers. |
| **CI/CD usage** | `skills` is in the build folder list (`scripts/build_superclaude_plugin.py:76`). In the wheel. |
| **Superseded by / duplicates** | Twin `src/superclaude/skills/__init__.py` (`tests/unit/test_cli_install.py:170`). Not on the drift list. |
| **Risk notes** | Removing it fails the packaging baseline test. |
| **Recommendation** | KEEP — VERIFIED OK — inert but pinned. |
| **Verification notes** | Confirmed empty. Read the baseline entry. Importer greps returned 0. |

### `plugins/superclaude/skills/confidence-check/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty file marking the plugin copy of the confidence-check skill folder as a package. The folder name has a hyphen, so it could not be imported by name anyway. |
| **Nature** | source code (empty package marker) |
| **References** | `tests/unit/test_cli_install.py:412` (`confidence-check/__init__.py`), asserted at `:859-865`. Pass 1 said the plugin copy is named by nothing; that is wrong. 0 importers. |
| **CI/CD usage** | Would be copied by the plugin build with the `skills` folder. In the wheel. |
| **Superseded by / duplicates** | Twin `src/superclaude/skills/confidence-check/__init__.py` (`tests/unit/test_cli_install.py:176`). Not on the drift list. |
| **Risk notes** | Removing it fails the packaging baseline test. |
| **Recommendation** | KEEP — VERIFIED OK — inert but pinned. |
| **Verification notes** | Confirmed empty. Read the baseline entry. Checked that `plugin-drift.md:62-63` lists only `SKILL.md` and `confidence.ts` of this folder as drifted. |

### `repro/boundary_fork_repro.py`

| Field | Value |
|-------|-------|
| **What it does** | Stand-alone stress script that reproduces a crash when a child process is started with `preexec_fn=os.setpgrp` while other threads are running. `MODE=fixed` runs the proposed fix (`start_new_session=True`) for comparison. |
| **Nature** | one-time artifact (bug reproduction script) |
| **References** | None found. Grep `boundary_fork_repro\|repro/` over Makefile, pyproject.toml, package.json, `.github/`, `.pre-commit-config.yaml`, `.gitignore`, `src/`, `tests/`, `scripts/`, `docs/`, root `*.md`: 0 hits for the file. The 3 hits are unrelated: `tests/estimate/test_classify_paths.py:119,124` use `repro/z.py` as a sample path, and `tests/pr_submit/test_pre_pr_checks.py:264` names another folder. |
| **CI/CD usage** | None. Not under `tests/` and not named `test_*.py`, so pytest does not collect it (`pyproject.toml:103-104`). |
| **Superseded by / duplicates** | No superseding file found. The fix it proposes is not applied: `src/superclaude/cli/pipeline/process.py:212-213` still sets `preexec_fn = os.setpgrp`. Other modules already use the safe form (`cli/engine/worker.py:584`, `cli/observe/adapter.py:237`, `cli/install_mcp.py:782`). |
| **Risk notes** | Removing it breaks nothing. It is the only written evidence for a defect that is still present, so deleting it before the fix loses the reproduction. |
| **Recommendation** | FLAG — STALE — the bug it targets is still live at `src/superclaude/cli/pipeline/process.py:213`. A developer should either apply the `start_new_session=True` change and then delete this file, or file an issue that links it. Its line citations are out of date (it cites `process.py:190`). A top-level `repro/` folder holding one file is also an odd home. |
| **Verification notes** | Read all 154 lines. Read `process.py:196-218`. Grep `preexec_fn\|start_new_session\|setpgrp` over `src/superclaude/**/*.py`. Not run. The other citations in its docstring (`tui.py:101`, `monitor.py:280`, `summarizer.py:596`, `executor.py:1815`) were not checked. |

### `return-contract.yaml`

| Field | Value |
|-------|-------|
| **What it does** | Result record of one finished pipeline run: 12 completed steps, `outcome: SUCCESS`, nothing remaining. The step names match the old `cli-portify` pipeline described in `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:25`. |
| **Nature** | one-time artifact (run output committed at the repository root) |
| **References** | None found for the root file. The file name is generic, so three narrower searches were used. (1) Its keys: grep `suggested_resume_budget\|remaining_steps` over `src/`, `tests/`, `scripts/`, `docs/`, `plugins/`, Makefile, root `*.md` gives 0 hits as a contract key (only a local variable at `src/superclaude/cli/pipeline/executor.py:145-155`); grep `completed_steps\|resume_command` over `src/superclaude` gives 0 hits. (2) A read of the root path: a grep for `Path("return-contract.yaml")`, `ROOT / "return-contract.yaml"` and similar forms over `src/`, `tests/`, `scripts/`, Makefile, `.github/` gives 1 hit, `tests/sweep/test_probes_allowlist.py:3142`, which passes the name as a label with inline text and opens no file. (3) Its step names: `user-review-p1` and `release-spec-synthesis` appear only in `docs/testing/v5.0.0/` records. |
| **CI/CD usage** | None. Not in Makefile or `.github/`. Not gitignored (grep `return-contract` in `.gitignore`: 0). |
| **Superseded by / duplicates** | No successor needed. Every current writer and reader uses `<output dir>/return-contract.yaml` (for example `src/superclaude/cli/reflect/models.py:122`, `cli/swarm/commands.py:92`, `cli/review/manifest.py:54`), never the repository root. |
| **Risk notes** | None found. No current code produces or reads a contract with these four keys. |
| **Recommendation** | DELETE — STALE — a transient run output at the repo root whose key set has no producer or consumer left in `src/`. Dynamic loading ruled out: (1) no import (YAML); (2) no folder glob over root `*.yaml` found in the patterns searched; (3) no entry point or registry names it; (4) no string-built root path found; (5) no Makefile, CI or pre-commit use. Caveat: a 0-count grep on the bare file name is not possible (hundreds of hits for output-folder contracts), so the proof is the three narrower searches. |
| **Verification notes** | Read all 17 lines. Ran the three searches above. Read `.gitignore` matches. Not checked: git history for which run wrote it. |

### `scripts/ab_test_workflows.py`

| Field | Value |
|-------|-------|
| **What it does** | Compares two workflow variants on one metric from `docs/memory/workflow_metrics.jsonl` using a t-test and prints which is better. |
| **Nature** | script |
| **References** | `tests/skills/test_decide_pipeline_suite.py:705-712` (two entries in a list of allowed uses of the number 20; `:730-768` scan every file under `scripts/` and fail on a listed use that is gone). Docs: `docs/memory/WORKFLOW_METRICS_SCHEMA.md:217`, `docs/memory/last_session.md:106,119,279`, `docs/memory/next_actions.md:131,263`. No Makefile, CI or `src/` caller. |
| **CI/CD usage** | None. Grep `ab_test_workflows` in Makefile, pyproject.toml, `.github/`, `.pre-commit-config.yaml`: 0. |
| **Superseded by / duplicates** | No superseding file found. It is the only importer of `scipy` (grep `^\s*(from\|import) scipy` over `src/`, `tests/`, `scripts/`, `plugins/`: 1 hit, line 20), which `pyproject.toml:49,55` installs "For A/B testing". |
| **Risk notes** | Deleting it requires removing `tests/skills/test_decide_pipeline_suite.py:704-713` or that test fails, and lets `scipy` leave `pyproject.toml:49,55`. |
| **Recommendation** | FLAG — STALE — it analyses a data file that nothing writes (`docs/memory/README.md:42`: "documented design; nothing writes it"). Decide whether workflow-metrics collection will ever be built. If not, delete this script with `analyze_workflow_metrics.py`, the two list entries in the test, and the `scipy` dependency. |
| **Verification notes** | Read all 290 lines. Confirmed `docs/memory/workflow_metrics.jsonl` exists (glob). Read the test's scan logic. Not run. Not checked: how many records the data file holds. |

### `scripts/analyze_workflow_metrics.py`

| Field | Value |
|-------|-------|
| **What it does** | Prints a summary (tokens, time, success rate by task type, complexity and workflow) of `docs/memory/workflow_metrics.jsonl` for the last week or month. |
| **Nature** | script |
| **References** | Docs only: `docs/memory/WORKFLOW_METRICS_SCHEMA.md:203,241`, `docs/memory/last_session.md:87,102,103,278`, `docs/memory/next_actions.md:92,262`, `docs/reference/complexity-consumer-inventory.md:268` (records that no job runs it). No Makefile, CI, `src/` or `tests/` hit for the name. |
| **CI/CD usage** | None. Grep `analyze_workflow_metrics` in Makefile, pyproject.toml, `.github/`, `.pre-commit-config.yaml`: 0. |
| **Superseded by / duplicates** | No superseding file found. Sibling of `scripts/ab_test_workflows.py` (same data file). |
| **Risk notes** | Removing it breaks no test found by name. `tests/skills/test_decide_pipeline_suite.py:730-768` scans `scripts/`, but its list has no entry for this file. Doc commands at the lines above would point at a missing script. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — the `--task-type` option is parsed (line 326) and advertised (line 10) but never used: `main` calls `generate_report(args.period)` only (line 335). The input file has no writer either. Decide together with `ab_test_workflows.py`: delete both, or wire `--task-type` and build the writer. |
| **Verification notes** | Read all 346 lines. Searched the file for any use of `args.task_type` (none). Grepped references across the live tree. Not run. |

### `scripts/build_superclaude_plugin.py`

| Field | Value |
|-------|-------|
| **What it does** | Copies six folders from `plugins/superclaude/` into `dist/plugins/superclaude/` and fills in two manifest templates to make a distributable Claude Code plugin. |
| **Nature** | script (build) |
| **References** | `Makefile:86` (target `build-plugin`); `Makefile:89` (`sync-plugin-repo` depends on it). `tests/skills/test_review_brief_placement.py:139-140` reads the script and asserts the text `"rules"` is in it. Docs: `docs/developer-guide/plugin-mirror.md:11,13`, `docs/developer-guide/technical-architecture.md:623`, `README.md:202`. |
| **CI/CD usage** | Makefile only. No `.github/` hit for `build_superclaude_plugin` or `build-plugin`. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Deleting it fails `tests/skills/test_review_brief_placement.py:139` and leaves two Makefile targets and several doc lines pointing at nothing. |
| **Recommendation** | FLAG — BROKEN REFS — line 18 sets `MANIFEST_DIR = plugins/superclaude/manifest`, and lines 22, 84 and 89 open three files there. The folder does not exist (glob `plugins/superclaude/manifest/*`: 0 files), so the script stops at line 22. `Makefile:607-608` already says the targets are broken. A developer should either restore the three manifest files, or retire the script with the two Makefile targets, the assertion at `test_review_brief_placement.py:139-140`, and the doc lines. Settled by an owner decision on whether the plugin is still shipped. |
| **Verification notes** | Read all 102 lines. Globbed the manifest folder. Read `Makefile:80-102`. Read the test. Not run (it writes files). Also noted: `VERSION` at the root exists and line 25-27 would use it; `docs/testing/v6.0.0/post-release-report.md:39` records that it says 3.7. |

### `scripts/cleanup.sh`

| Field | Value |
|-------|-------|
| **What it does** | Deletes Python caches, build folders, test caches, and every `*.tmp`, `*.temp`, `*~`, `*.bak`, `*.backup` file under the repository root. |
| **Nature** | script |
| **References** | None found. Grep `cleanup\.sh\|validate_pypi_ready` over Makefile, pyproject.toml, package.json, `.github/`, `.pre-commit-config.yaml`, `src/`, `tests/`, `scripts/`, `docs/`, `plugins/`, root `*.md`: 1 hit, the script's own line 99. |
| **CI/CD usage** | None (same grep). |
| **Superseded by / duplicates** | `Makefile:73-78` (`make clean`) removes `build/`, `dist/`, `*.egg-info`, `__pycache__`, `.pytest_cache`, `.ruff_cache`. `make clean` is the documented target (`CLAUDE.md:116`). |
| **Risk notes** | Removing it breaks nothing found. Keeping it is the risk: lines 66-70 delete every `*.bak`, `*.tmp`, `*.backup` file in the whole tree, including tracked files under `.dev/`, with no prompt. Line 46 (`safe_remove "*.egg-info"`) never matches because the pattern is quoted. |
| **Recommendation** | DELETE — STALE — no reference anywhere, replaced by `make clean`, and it points to a script that does not exist (line 99, `scripts/validate_pypi_ready.py`; glob: 0 files). Dynamic loading ruled out: (1) not importable (shell); (2) folder scans of `scripts/` read `*.py` only (`tests/skills/iteration_plan/test_approved_guard.py:84`) or scan content against a list that has no entry for this file (`tests/skills/test_decide_pipeline_suite.py:730-768`); (3) no entry point (`pyproject.toml:65-71`); (4) no string-built path found; (5) no Makefile, CI or pre-commit use. |
| **Verification notes** | Read all 101 lines. Ran the reference grep. Read `Makefile:73-78`. Globbed for `validate_pypi_ready.py`. Grepped for folder enumerations of `scripts/`. Not checked: whether the decide-suite scanner includes `.sh` files (the script has no listed entry either way). |

### `scripts/merged_pr_log.py`

| Field | Value |
|-------|-------|
| **What it does** | Reads merged pull requests from two GitHub organisations, groups them by day and person, writes `index.html` and `digest.md`, and replaces one ClickUp page with the digest. |
| **Nature** | script |
| **References** | `tests/merged_pr_log/test_merged_pr_log.py:27` (loads it by path), `:140,624,661,670,679,724` (call `main`). `scripts/merged_pr_log_orca_automation.md:22,41` (the scheduled command and the manual dry run). `tests/skills/test_decide_pipeline_suite.py:716-717`. |
| **CI/CD usage** | No Makefile or `.github/` use. Meant to be run by an Orca scheduled job that is "written, not switched on" (`scripts/merged_pr_log_orca_automation.md:9`). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it fails `tests/merged_pr_log/` and the two list entries in the decide suite, and orphans the automation definition. |
| **Recommendation** | KEEP — VERIFIED OK — tested, documented, and the optional `put` parameter is fully wired. |
| **Verification notes** | Read lines 560-690 and the symbol list of the whole file. Read the automation definition. Read the test's loader and its `main` calls. Not checked: whether the Orca job exists today. |
| **Wiring path** | Declaration: `main(..., put: Callable[[str, Mapping[str, Any]], Any] \| None = None, ...)` [`scripts/merged_pr_log.py:626`] → Registration: default built at `scripts/merged_pr_log.py:676` (`put = put or make_clickup_put(...)`, factory at `:540`); tests inject a fake at `tests/merged_pr_log/test_merged_pr_log.py:140,624,661` → Invocation: `publish_clickup(put, env, markdown)` [`:677`], which calls `put(path, {...})` [`:576`]. Complete. The sibling `get: GetFn \| None` [`:625`] is wired the same way (`:639`, used from `:645`). |

### `scripts/reflect_consumer_inventory.py`

| Field | Value |
|-------|-------|
| **What it does** | Searches `src/`, `tests/`, `scripts/`, `docs/` and `.dev/eval-workspaces/` for nine field names of the reflect result contract and writes a table of which files produce, check or use them. |
| **Nature** | script (inventory tool written for one task) |
| **References** | Imported only by its own test: `tests/review/test_reflect_consumer_inventory.py:12-15`. Grep `reflect_consumer_inventory` over Makefile, pyproject.toml, `.github/`, `.pre-commit-config.yaml`, `src/`, `tests/`, `scripts/`: 2 files, the script and that test. No CLI command, entry point, skill script or hook reaches it. |
| **CI/CD usage** | None beyond pytest collecting its test. |
| **Superseded by / duplicates** | No superseding file found. `scripts/reflect_stage0a_replay.py:68` belongs to the same task package. |
| **Risk notes** | Removing it requires removing `tests/review/test_reflect_consumer_inventory.py`. No production path changes. |
| **Recommendation** | FLAG — STALE — its default output folder (line 109, `.dev/tasks/to-do/TASK-WF-implementStages0-20261111-202912`) does not exist in this checkout, so a plain run writes to `./artifacts/consumer-inventory.md` in the current directory (lines 474-478). A developer should confirm whether the contract-compatibility check it served is finished. If yes, delete the script and its test together; if it is still rerun, remove the dead `PACKAGE` default. |
| **Verification notes** | Read all 506 lines and the first 100 lines of the test. Checked `.dev/tasks/to-do/<package>` and `.dev/tasks/done/<package>` with the search tool: both report "Path does not exist". Not checked: `.dev/tasks/archive/`. Not run. |

### `scripts/worktree_cleanup.py`

| Field | Value |
|-------|-------|
| **What it does** | Lists every git worktree of the project with a keep-or-remove decision, saves a worktree's unpushed work to an evidence repository, and removes worktrees that are safe to remove. |
| **Nature** | script (the engine behind the `/sc:worktrees` command) |
| **References** | `src/superclaude/commands/worktrees.md:49,56` (the command runs it). `src/superclaude/skills/sc-git-protocol/refs/branch.md` (3 hits). `tests/commands/test_worktrees_command.py`, `tests/worktree_cleanup/conftest.py` and six more test files there. `CHANGELOG.md:128,402`. In total 32 files under `src/`, `tests/`, `scripts/` match `worktree_cleanup\|merged_pr_log\|reflect_consumer_inventory` (count-mode grep). |
| **CI/CD usage** | No Makefile or `.github/` use by name. `scripts/worktree_cleanup_orca_automation.md` defines a scheduled job that `docs/designs/issue-closeout-coordinator-route.md:113` says is declared off. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing or moving it breaks `/sc:worktrees` (the command refuses to run without the file at `scripts/worktree_cleanup.py`, `worktrees.md:49`) and the whole `tests/worktree_cleanup/` folder. |
| **Recommendation** | KEEP — VERIFIED OK — actively used, heavily tested, all four optional callables are wired. |
| **Verification notes** | Read the four declarations with context, the call at lines 5795-5831, and `_ledger_guard` at 5732. Grepped every use of `uid_of`, `log`, `before_removal` in the file and in `tests/`. The 6,000-line file was not read in full. |
| **Wiring path** | (1) `scan_processes(..., uid_of: Callable[[str], int] \| None = None)` [`:1809`] → default set at `:1817`; production callers pass none (`:5075`, `:5617`, `:5978`); tests inject at `tests/worktree_cleanup/test_facts.py:669,696,790,799` → invoked at `:1833`. (2) `archive_worktree(..., log: Callable[[str], None] \| None = None)` [`:4372`] → provided at `:4956` (`log=say`) and `:6038` (`log=log`) → used through `say = log or ...` at `:4393`. (3) `remove_worktree(..., log=...)` [`:4900`] → provided positionally as `note` at `:5815-5817` → `say` at `:4926`. (4) `remove_worktree(..., before_removal=...)` [`:4902`] → provided positionally as `guard` at `:5817`, built at `:5811-5813` from `_ledger_guard` [`:5732`] → invoked at `:5091-5092`. All complete. |

### `skills/confidence-check/SKILL.md`

| Field | Value |
|-------|-------|
| **What it does** | Skill text telling the model to score its confidence on five checks before starting work and to stop below 90%. |
| **Nature** | doc (skill definition) |
| **References** | No file names this path. It is reached by convention in three ways. (1) `src/superclaude/cli/install_skill.py:91-95` adds the root `skills/` folder as a second source, and `:132-134` lists it. (2) `scripts/gen_retired_install_data.py:43,112` scans the root `skills/` folder. (3) `tests/skills/test_issue_worker_agents.py:800` scans `"skills"` as text. In addition, the repository root holds `.claude-plugin/plugin.json` (name `sc`, version `4.3.0`) beside `agents/`, `commands/` and `skills/`; that looks like a Claude Code plugin root, where this file would be the plugin's skill. I did not confirm that from Claude Code documentation. |
| **CI/CD usage** | None by name. Not in the wheel (`pyproject.toml:75-78` includes only `src/**` and `plugins/**`). |
| **Superseded by / duplicates** | `src/superclaude/skills/confidence-check/SKILL.md` is newer. It adds the "Scope of this metric" paragraph (source line 20) and names the current search tool at source line 50, where the root copy still says `codebase-retrieval` (root line 48). A third copy is `plugins/superclaude/skills/confidence-check/SKILL.md`, itself listed as drifted (`plugin-drift.md:62`). |
| **Risk notes** | For `superclaude install-skill confidence-check` the root copy is never chosen: the packaged folder is tried first (`install_skill.py:89`) and exists. Removing the root copy would change what the root-level plugin `sc` ships, if anyone still installs the repository that way. |
| **Recommendation** | FLAG — STALE — an out-of-date third copy. Pass 1 called it "shadowed", but it may be the live skill of the root-level plugin. A developer should decide whether that root-level plugin (`.claude-plugin/plugin.json`, version 4.3.0 against package 6.5.0 at `pyproject.toml:7`) is still a supported install path. If not, retire root `skills/`, `agents/` and `commands/` together; if yes, refresh this file from the source twin. |
| **Verification notes** | Read all 148 lines and the full source twin (150 lines), and compared them by reading. Read `install_skill.py` in full. Read `.claude-plugin/plugin.json`. Globbed root `skills/`, `agents/`, `commands/`. Claims checked: (1) line 138 says `confidence.ts` holds the implementation, and `skills/confidence-check/confidence.ts` exists; (2) line 72 names `PLANNING.md`, not checked; (3) lines 14-18 "Test Results (2025-10-21)" are qualified in the source twin as 8 hand-built cases. |

### `src/superclaude/cli/asks/relay.py`

| Field | Value |
|-------|-------|
| **What it does** | Finds questions that worker sessions are waiting on and sends each one once to the coordinator's Orca run, recording what was sent. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/asks/commands.py:20,137`; `asks/module.py:61,211`; `asks/decision_commands.py:43`; `asks/decision_ingest.py:94`; `asks/decision_store.py:53`; `cli/coord_standing/owned.py:19`; `cli/coord_watch/target.py:20`. |
| **CI/CD usage** | Not called by Makefile or CI directly. Reached through the `superclaude` command line (`pyproject.toml:66`) by the asks relay command (`commands.py:105-142`). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it breaks seven importing modules and the relay command. |
| **Recommendation** | KEEP — VERIFIED OK — imported by production code on two paths, and the optional `ready` callable is wired. |
| **Verification notes** | Read lines 530-623 and the symbol list of the whole file. Read `commands.py:100-142` and `module.py:200-224`. Grepped importers across `src/superclaude/cli`. Not checked: its tests (a glob for `test_*relay*.py` with `relay.send(` found none; tests may live under another name). |
| **Wiring path** | Declaration: `send(..., ready: Callable[[], bool] \| None = None, ...)` [`src/superclaude/cli/asks/relay.py:544`] → Registration: `src/superclaude/cli/asks/module.py:217` (`ready=lambda: call_timeout(ctx, wanted) >= wanted`); the command path at `src/superclaude/cli/asks/commands.py:137` passes none, which is the documented default (no time check) → Invocation: `if ready is not None and not ready():` [`relay.py:605`]. Complete. |

## Broken References Found

- [ ] `scripts/build_superclaude_plugin.py:18` -> `plugins/superclaude/manifest/` — the build opens `metadata.json` (line 22), `plugin.template.json` (line 84) and `marketplace.template.json` (line 89) there; the folder is absent, so `make build-plugin` cannot run.
- [ ] `scripts/cleanup.sh:99` -> `scripts/validate_pypi_ready.py` — "next steps" text names a script that does not exist.
- [ ] `scripts/reflect_consumer_inventory.py:109` -> `.dev/tasks/to-do/TASK-WF-implementStages0-20261111-202912` — default output package folder is absent; the script falls back to `./artifacts/`.
- [ ] `plugins/superclaude/scripts/clean_command_names.py:38` -> `plugin.json` in `plugins/superclaude/`, `plugins/` or the repo root — none exists (only `.claude-plugin/plugin.json`), so the script exits with an error.
- [ ] `repro/boundary_fork_repro.py:4` -> `src/superclaude/cli/pipeline/process.py:190` — stale line number; the line is now 213.
- [ ] `tests/review/test_reflect_cluster_pairs.py:21` -> `.dev/tasks/to-do/TASK-WF-implementStages0-20261111-202912/artifacts/cluster-pairs-50.csv` — outside this batch, found while tracing; same missing package folder. Whether the test skips or fails was not checked.

## Remaining / Not Audited

- (none)

## Summary

- KEEP: 12 | MOVE: 0 | DELETE: 2 | FLAG: 11 | Broken references: 6

# Codegraph grounding: TASK-WF-part05Source-20261226-102847

## Run state

- index_state: fresh (MCP status: 6923 files, "Changes since index: 0 added, 0 modified, 0 removed")
- access: mcp
- checked_at: 2026-12-26T10:28:55Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- head: b6d0f06aa
- tokens: none
- Method: one `codegraph_status` call and one `codegraph_node` file outline (`symbolsOnly: true`) of `src/superclaude/cli/install_mcp.py`; every row below was then confirmed with Read or Grep at head b6d0f06aa. Graph rows were used as leads only.

## Resolved symbols

The source's line numbers are from commit 62c0bbaaf. Current places, all in `src/superclaude/cli/install_mcp.py` unless a path is given:

| Source says | Symbol or text | Current place |
|---|---|---|
| `:136-148` | `_run_command`, the shell branch (`shell=True`, `executable=user_shell`) | function `:119-148`, shell branch `:140-148`, comment about aliases `:141` and `:144` |
| 15 call sites | calls of `_run_command` | `:154`, `:167`, `:185`, `:226`, `:278`, `:305`, `:398`, `:429`, `:467`, `:500`, `:554`, `:582`, `:763`, `:1202`, `:1297` (15, counted with Grep) |
| `:446-450` | gateway health warning | `:446-450` |
| `:468-477` | gateway registration result, "already exists" at `:470` | `:455-477`, "already exists" `:470` |
| `:479-486` | "installed successfully" and `return True` | `:479-486` |
| `:551-570` | `check_mcp_server_installed` (substring of `claude mcp list`) | `:551-570`, substring test `:567` |
| `:573` | `_run_mcp_get` (exact lookup) | `:573-593` |
| `:703-706` | `prompt_for_api_key`, the "proceeding without" branch | function `:685-706`, branch `:702-706` |
| `:744-757` | `read_user_mcp_entry` | `:744-757`; it reads `read_user_mcp_servers` `:709-741` |
| `:769` | `_bounded` | `:769-796` |
| `:896`, `:938` | codegraph step starts `claude` without a shell | `_claude_user_entry_cmd` `:893-898`; `install_codegraph_mcp` starts at `:922` |
| `:1175-1180` | "already up to date" exit | `:1175-1180` |
| `:1238` | the line where the key value enters the command | `:1238`; the key block is `:1218-1238`; the dry-run early return of an outdated entry is `:1188-1193`; the removal is `:1199-1215` |
| `:1448-1457` | failure of a server becomes a failed run | `:1448-1457` |
| `main.py:357-358` | exit code 1 | `src/superclaude/cli/main.py:356-358`; the `mcp` command is `:310-358` |
| `install_mcp.py:54` | unpinned playwright package | `:54` |
| `tests/cli/test_install_mcp_cli.py:151-164` | `test_mcp_menu_install_all_installs_the_individual_servers` | `:151-164` |
| `tests/cli/test_install_mcp_cli.py:266-277` | `test_mcp_other_servers_retain_requested_scope` | `:266-277` |
| `tests/cli/test_install_mcp_cli.py:208-223`, `:231-240` | the two dry-run tests that need exit code 0 | `:208-228` and `:231-240` |
| `tests/cli/test_install_mcp_tavily.py:104-132` | `test_default_parameters_without_api_key` | `:104-132` |
| `tests/cli/test_install_mcp_tavily.py:371-376` | `test_live_tavily_search_smoke` | `:371-376`; header sentence `:7-8`; `test_tavily_registry_pins_0_2_22` `:27-37` |
| `docs/user-guide/mcp-installation.md:127-153` | "API Key Management" section | `:127-153` |
| part 07 follow-up | `_write_report`, `_refuse_protected_scaffold` | `src/superclaude/cli/init_lite.py:244` and `:335`; `_is_protected_context_path` `:201`, `_leads_into_claude` `:268`, `_behind_a_claude_link` `:299` |

Other facts read at this head:

- `AIRIS_GATEWAY` (`:26-34`) holds `"transport": "sse"` and `"endpoint": "http://localhost:9400/sse"`.
- The registry entry `litellm` (`:104-115`) already stores the text `Bearer ${LITELLM_API_KEY}` in a header; that is a header of an HTTP server, not an environment value of a started server, so it does not replace the proof.
- The two keyed servers are `morphllm-fast-apply` (`:57-65`, `MORPH_API_KEY`) and `tavily` (`:66-75`, `TAVILY_API_KEY`).
- `_mask_secret` (`:1282-1287`) prints `NAME=***` for a keyed variable in the echoed command.
- `install_airis_gateway` imports `time` inside the function (`:424`) and sleeps with `time.sleep(5)` (`:444`).

## Dependents

Dependents of the symbols the plan changes (Grep over `src/` and `tests/`, each site read):

- `_run_command`: only called inside `install_mcp.py` (the 15 sites above). Replaced by a fake in `tests/cli/test_install_mcp_cli.py:93` and `:311`, `tests/cli/test_install_mcp_tavily.py:71`, `:191`, `:354`, `tests/cli/test_install_mcp_registry.py:82`, `:106`, `:122`, `:154`, `:171`, `:191`, `:287`, `:304`, `:344`, and `tests/cli/test_install_codegraph.py:672`. Callers that catch `FileNotFoundError` around it: `:158`, `:170`, `:188`.
- `check_mcp_server_installed`: called at `:1150`, `:1324`, `:1342` and in `src/superclaude/cli/recommend/plugin_eval.py:49`. Replaced by a fake in `tests/cli/test_install_mcp_cli.py:54` and `:232`, `tests/cli/test_install_mcp_tavily.py:72` and `:192`, `tests/cli/test_install_mcp_registry.py:155`, `:227`, `:288`, `:305`, `:356`.
- `prompt_for_api_key`: called only at `:1231`. Replaced by a fake in `tests/cli/test_install_mcp_cli.py:153` and `:268` and `tests/cli/test_install_mcp_tavily.py:73` and `:193`.
- `install_airis_gateway`: called at `:1439`; replaced by a fake in `tests/cli/test_install_mcp_cli.py:94`, with the real one put back at `:247` and `:302`.
- `install_mcp_server`: called at `:1441`.
- `read_user_mcp_entry`: also used by `src/superclaude/cli/doctor.py:163`; this plan only calls it.
- Other modules that import `install_mcp`: `src/superclaude/cli/install_retired_mcp.py:24-25`, `src/superclaude/cli/doctor.py:156`, `src/superclaude/cli/main.py:168`, `:257`, `:272`, `:341`. None of them uses a symbol this plan changes.

## Pre-check

Run after the Wave 3 gate, with Read, Grep and Glob on head b6d0f06aa (no new readiness check).

- Files named by tasks: the delivery files `src/superclaude/cli/install_mcp.py`, `tests/cli/test_install_mcp_tavily.py`, `tests/cli/test_install_mcp_cli.py`, `docs/user-guide/mcp-installation.md` and `CHANGELOG.md` exist; `tests/cli/test_mcp_honest_results.py` is new and does not exist yet, as planned. The earlier parts' test files that Task 4 re-runs exist: `tests/cli/test_install_skill_safety.py`, `tests/cli/test_install_user_setup.py`, `tests/cli/test_install_retired_files.py`, `tests/cli/test_install_failures.py`, `tests/cli/test_update_command.py`, `tests/cli/test_install_keep.py`, `tests/cli/test_init_lite.py`, `tests/cli/test_install_hooks.py`.
- Symbols named by tasks: all resolve at the places of the table above (8 of 8 tasks checked).
- Dependents no task names: none found. `tests/cli/test_install_mcp_registry.py` replaces `_run_command` and `check_mcp_server_installed` by fakes, so the plan does not edit it; whether one of its tests reaches the real key path of `install_mcp_server` is left to the review and to the Task 5 test run.
- Not confirmed here: the shape of a user entry for an SSE server in `.claude.json` (`"type": "sse"`, `"url": ...`) is taken from `_codegraph_entry` (`:862-874`, `"type": "stdio"`) and `AIRIS_GATEWAY` (`:26-34`); no real entry was read. Whether `claude mcp list` starts the servers it lists was not tried; Task 1 records it.
- Count: 8 tasks, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.

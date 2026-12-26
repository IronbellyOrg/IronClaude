# Codegraph grounding: TASK-WF-plan05GatewayHel-20261226-040709

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index)
- checked_at: 2026-12-26T04:07Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1779
- projectPath: session default (this worktree)
- access: mcp
- graph tokens: none

## Resolved symbols

All line numbers read from the files at commit 64727b3ee; they equal the numbers the source names.

`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` (1186 lines):

- `unreachable_message` line 73
- `SWITCH_RULES` lines 400 to 418; `switch_reason` line 433
- `Handler.log_message` line 602 (does nothing)
- `Handler._counted` line 635; `Handler.do_POST` line 680; `Handler._post` line 683 (`int(Content-Length)` at 684)
- `Handler._refresh_models` line 774 (`audit` under `_lock` at 781 to 782)
- `Handler._handle_models` line 786 (`urlopen` 790, `HTTPError` branch 793 to 797, `log_message` under `_lock` 808 to 809)
- `Handler._send_error_json` line 833; `Handler._open_upstream` line 839
- `Handler._forward_tier` line 888 (`switch_reason` call at 994)
- `Handler._stream` line 1103 (inline message-request test at 1139 to 1143)
- start block line 1155 (`e.errno == 48` at 1176, kill advice at 1180)
- `errno` is not imported (imports are lines 29 to 48)

`src/superclaude/skills/ccsession-tag/models.py` (1256 lines):

- `validate` line 147 (`list(p.get("aliases", []))` at 162)
- `refresh` line 301; `shim_port` line 946; `shim_upstream_problem` line 967
- `main` line 1049 (`float(argv[3])` at 1052, `int(argv[3])` at 1198, `int(argv[2])` at 1204)
- `threading` is imported (line 51)

`tests/unit/test_ccsession_tiers.py` (5153 lines): `StandInGateway` line 854, `_free_port` line 960, fixture `shim` line 993, `_ask` line 1035, `test_every_switch_rule_moves_to_the_next_model` line 1215, `test_unreachable_gateway_is_not_a_switch` line 1502, in-process loads of the helper with `runpy.run_path` (for example lines 1634 and 4116), `_allowed_env` line 159.

## Dependents

- `switch_reason`: one caller, `Handler._forward_tier` (call site read at line 994). Not edited.
- `validate` (models.py): two callers, `_read` (line 217) and `_fetch` (line 260). Both use the returned text; a text instead of an exception keeps them working.
- `Handler._refresh_models`: one call site, `Handler._post` line 719.
- `Handler._handle_models`: one call site, `Handler.do_GET` line 651.
- `Handler.log_message`: one call site in the skill, line 809 (the base class also calls it for request logging; the method itself stays).
- Command line of `models.py`, called by the launcher `src/superclaude/skills/ccsession-tag/ccsession`: `refresh --wait` at lines 2414 and 2480 (the second ends in `|| true`), `shim-upstream-check` at line 1308, `shim-port` at line 2494. The launcher is not edited.
- The kill advice (`lsof -ti:<port> | xargs kill`) appears only at helper line 1180. The `lsof` lines in the launcher (1250) and the README (996) only read a process id and are not part of this work.

## Pre-check

Checked 2026-12-26 after the gate, with the index state recorded above (no second readiness check).

- Files named by the 7 tasks: 3 delivery files, all exist (`local-gateway-alias-proxy.py`, `models.py`, `tests/unit/test_ccsession_tiers.py`); the data file `ccsession-models.json` named by Task 1 exists (the test file reads it at line 3913).
- Symbols named: all resolve at the lines listed under Resolved symbols.
- Dependents named by tasks: all real (call sites read). Dependents of touched symbols that no task names: none. `Handler._stream` is touched by Task 4 (its inline path test moves into a method); its callers `_proxy` (line 820) and `_forward_tier` (line 959) pass the same arguments and are covered by the existing tests the task names.
- Count: 7 tasks, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.

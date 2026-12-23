# Codegraph grounding: TASK-WF-issue1599WithThe-20261222-181438

## Run state

- index_state: fresh (MCP status: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-22T18:14:38Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
- access: mcp (lookup tools listed)
- tokens: graph:truncated applies to every caller list below. The status answer also reports "236960 references from an interrupted index run": caller and impact edges may be missing, so each caller row is a lead and was confirmed with Grep before use.

## Resolved symbols

Resolved by Read and Grep (the graph located them; each range was Read before it was cited).

| Symbol | File | Note |
|---|---|---|
| `SessionRow` | src/superclaude/cli/sweep/models.py:285 | frozen dataclass; every field after `row_id` has a default; built with keywords only |
| `OrcaObservation` | src/superclaude/cli/sweep/models.py:160 | `liveness_verdict`, `outcome`, `agent_wait` feed the working rule |
| `_rule_working` | src/superclaude/cli/sweep/classify.py:356 | needs liveness `live`, outcome `in_progress`, agentWait present and null |
| `_rule_idle` | src/superclaude/cli/sweep/classify.py:441 | excludes Orca rows (`row.orca is None`) |
| `_lifecycle` | src/superclaude/cli/sweep/classify.py:965 | `running` for an Orca row whose outcome is not settled |
| `_last_activity` | src/superclaude/cli/sweep/classify.py:959 | `last_record_ts`, else transcript `st_mtime`; set only for a row joined to a transcript tail |
| `classify_all` | src/superclaude/cli/sweep/classify.py:1052 | builds `SessionRow` at lines 1066 and 1103, classifies at 1136, builds `ClassifiedRow` at 1155 |
| `_row_detail`, `pull_request_row`, `inbox_row`, `to_json` | src/superclaude/cli/sweep/report.py:913, 942, 975, 1063 | the three places that write `detail.dimensions` (four keys today) |
| `WATCH_CONSUMED_FIELDS`, `QUIET_FINGERPRINT_FIELDS` | src/superclaude/cli/sweep/contract.py:50, 73 | outside the allowed files; issue 1443 pinned `lifecycle` in the tests only, and this plan does the same for `progress` |
| `quiet_step` | src/superclaude/cli/sweep/module.py:217 | a quiet tick rewrites `latest.json` from the fresh scan (line 330 to 333), so the watcher payload is current even when no new report pair is published |
| `FINGERPRINT_FIELDS`, `Row`, `_parse_row`, `observe`, `diff_fields`, `fold` | src/superclaude/cli/coord_watch/observation.py:100, 114, 197, 380, 466, 489 | six fields today |
| `detect` | src/superclaude/cli/coord_watch/changes.py:260 | `kind` is `result_changed` only when the diff is exactly `["result"]`, else `class_changed` (line 398); `class_changed` is not a kept obligation (pending.py:53) |
| `_lines` | src/superclaude/cli/coord_watch/pending.py:100 | wake text is `<kind> <row_id> <from> -> <to>` with dict values as sorted JSON |
| `_FRESHNESS_SCRIPTS` | src/superclaude/cli/install_hooks.py:42 | the install list; a name with no source file is a `failed` entry (line 281 to 283) |
| PreToolUse Bash registrations | src/superclaude/hooks/hooks.json:95 to 154 | block-bare-python, require-orca-worktree-agent, ask-format-check, launch-level-guard (second to last), launch-job-identity (last) |
| WC-10, Deadline W, Starting values, WC-16 | src/superclaude/core/WORKER-CONTRACT.md:49, 149, 151, 389 | 45-minute cap is on line 149 |

## Dependents

| Changed symbol | Dependents found (Grep, then Read) | Named by task |
|---|---|---|
| `SessionRow` (new field `progress`) | classify.py:1066 and 1103 (keyword construction); tests/sweep/test_classify.py `row()` helper (line 162); tests/sweep/test_report.py `srow` (line 157); tests/asks/test_asks.py:1941 reads the sweep JSON with row detail (extra key is harmless: it reads named keys) | Task 1, Task 3, Task 4 |
| `detail.dimensions` (new key `progress`) | tests/sweep/test_report.py:1891 (`DETAIL_DIMENSION_KEYS`), 2105 to 2136; tests/sweep/test_cli_contract.py:979 (schema); src/superclaude/cli/observe/sweepfile.py:219 (reads named keys only); src/superclaude/cli/coord_watch/observation.py:202 | Task 2, Task 4, Task 5 |
| `FINGERPRINT_FIELDS` / `Row.fields()` | tests/coord_watch/test_observation.py:873 (exact tuple pin), 881, 745; tests/coord_watch/test_changes.py:965; tests/coord_watch/test_pending.py:1179; `diff_fields` caller changes.py:394 | Task 5, Task 6 |
| PreToolUse Bash registrations | tests/hooks/test_launch_level_guard_registration.py:99 to 118 (exact command set, in both the src and the plugin file; identity hook last, guard second to last) | Task 8, Task 10 |
| `_FRESHNESS_SCRIPTS` | tests/cli/test_install_hooks.py:89 to 111 (fixture writes one fake source per script name; a name missing there makes the installer report a failed copy) | Task 8 |
| WC-10 text | tests/skills/test_worker_contract.py:218 (substring pins `at the cadence its preamble sets` and `split into waits of at most 4 minutes`); WC-16 pins at lines 433 and 2245 to 2250 | Task 12 |

## Pre-check

Run after the Wave 3 gate passed; read-only; Grep, Glob and Read (no second readiness check).

- Files named by tasks that exist: all of them, except the files the plan creates (`src/superclaude/hooks/scripts/block-detached-background.sh`, `tests/hooks/test_block_detached_background.py`, the `./artifacts/` evidence files).
- Symbols that resolve: `SessionRow`, `classify_all`, `_lifecycle`, `_row_detail`, `pull_request_row`, `inbox_row`, `FINGERPRINT_FIELDS`, `Row`, `_parse_row`, `observe`, `diff_fields`, `fold`, `_copy_scripts`, `_FRESHNESS_SCRIPTS`, `quiet_step`, `OBLIGATION_KINDS`, `LIFECYCLE` (tests/sweep/test_watch_contract.py:159), `DETAIL_DIMENSION_KEYS` (tests/sweep/test_report.py:1891), the named test functions in test_observation.py, test_launch_level_guard_registration.py and test_quiet_publication.py.
- Dependents not named by a task and judged harmless: tests/coord_watch/test_module.py:75, tests/engine/fake_modules.py:301 and tests/observe/test_sweepfile.py:62 build `detail.dimensions` by hand without `progress` (the watcher reads a missing key as `advancing`; the dashboard reader reads named keys only); tests/asks/test_asks.py:1941 reads named keys of the real sweep JSON.
- Open dependency (not a defect of the plan): issue 1614 is not merged; origin/integration equalled the branch head at plan time (`git fetch origin` at 2026-12-22T18:09Z), and no pull request for 1614 exists. Task 2's live check is the only step that needs it.
- One file outside the source's allowed list is needed and is named in the plan: tests/cli/test_install_hooks.py (Task 8, one line).
- 12 tasks, 6 phases; 0 tasks name a symbol that does not resolve.

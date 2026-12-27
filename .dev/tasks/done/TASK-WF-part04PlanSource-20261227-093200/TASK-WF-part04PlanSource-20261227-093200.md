---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part04PlanSource-20261227-093200
version: "1"
priority: High
created_date: "2026-12-27"
---

# Part 04: switch the gateway setup off until it is rebuilt against a reviewed version

Source: ./source.md
Goal: Choosing the AIRIS MCP Gateway downloads and runs nothing and says the setup is off; no menu or document offers it as the recommended choice.

## Constraints

- Nothing is built before the coordinator approves this plan.
- Existing installs and registrations are not touched. The hook matchers, eval suites and eval capability names for `mcp__airis-mcp-gateway__` tools are not changed.
- `src/superclaude/mcp/MCP_Airis-Agent.md` and `src/superclaude/mcp/MCP_Mindbase.md` are not changed.
- Never run `superclaude install`, `update`, `doctor` or `superclaude mcp` for real, and no Docker command; tests use a temporary HOME.
- No full local test run: the hosted checks on the pull request are the full gate. `.claude/` is never staged; `.dev/tasks` is always staged. No new GitHub issue. The pull request says "Refs IronbellyOrg/IronClaude#1766 (part 04)", with no closing word.

## Phase 1: The installer

## Task 1: Replace the gateway setup with the "off" message

Files: `src/superclaude/cli/install_mcp.py`, `tests/cli/test_install_mcp_cli.py`, `tests/cli/test_mcp_honest_results.py`.

First change the tests and see the new ones fail. Then:

- `install_airis_gateway` keeps its name and signature, runs no program, writes nothing, prints on the error stream the message below and returns False, with or without dry run: "AIRIS MCP Gateway setup is off until it is rebuilt against a reviewed version. Nothing was downloaded or started. An earlier install in ~/.superclaude/airis-mcp-gateway/ is left as it is."
- `check_prerequisites` drops its gateway branch (curl and Docker), and `check_docker_available`, which then has no caller, is deleted. `AIRIS_GATEWAY` keeps only `name`.
- In `list_available_servers` the gateway box says the setup is off and drops "Recommended" and the install command; the name `airis-mcp-gateway` stays in the box (`test_mcp_list_shows_every_registry_server` requires it), and so does the installed or not installed status. The total line no longer says the gateway is available.
- In `_show_mcp_install_choices` the `g` line keeps the name `airis-mcp-gateway` and says the setup is off. The menu prompt in `install_mcp_servers` loses its default of `g`, so an empty answer asks again.
- Tests: the gateway setup tests in `tests/cli/test_mcp_honest_results.py` (the fixture and the tests from `test_unhealthy_gateway_is_a_failure` to `test_project_entry_does_not_hide_a_different_user_entry`) test deleted code and are removed, with any import that then has no use (`import time`); the other tests stay. In `tests/cli/test_install_mcp_cli.py` the menu-default, gateway dry-run, curl preflight and Docker readiness cases are rewritten to the new behaviour.

Acceptance criteria:
- With and without `--dry-run`, choosing the gateway ends with exit code 1, prints the message, runs no program except the existing `claude --version` readiness check and leaves the temporary HOME unchanged, also when Docker and curl are missing; ./artifacts/t1-red.md shows these tests failing before the source change and ./artifacts/t1-tests.md shows both test files passing after it.
- Choosing the gateway together with `context7` still registers `context7` and names the gateway as the failed server.
- The `--list` output and the menu choices hold no "Recommended" for the gateway, and an empty answer at the server prompt starts no gateway step.
- The other callers of the changed code keep working: `install_mcp_servers` (the `use_gateway` argument included) and the `mcp` command.
- Start state: none, launch path unchanged: src/superclaude/cli/install_mcp.py:1657

## Phase 2: Documents

## Task 2: Say in the documents that the setup is off

Depends on: Task 1

Files: `README.md`, `docs/user-guide/mcp-servers.md`, `docs/user-guide/mcp-installation.md`, `docs/reference/mcp-server-guide.md`, `CHANGELOG.md`. `docs/developer-guide/technical-architecture.md` is not changed: its gateway lines are inside archived copies that `tests/core/test_project_claude_md_absolute_rules.py` locks by checksum.

In `docs/user-guide/mcp-servers.md`, section "Unified MCP Gateway (Alternative Setup)", replace the setup, verify and configuration steps with: the setup is off until it is rebuilt against a reviewed version; an earlier install is left as it is, and `docker compose down` in `~/.superclaude/airis-mcp-gateway/` stops it. In the other three documents change only the lines that tell the reader to run the setup, name it recommended or the default, or list its Docker and curl requirement. Add one entry at the top of `## [Unreleased]` in `CHANGELOG.md`: "Changed: the AIRIS gateway setup is off until rebuilt against a reviewed version (issue 1766, part 04)".

Acceptance criteria:
- No line in the four documents tells the reader to run `superclaude mcp --servers airis-mcp-gateway` or calls the gateway recommended or the default.
- `make lint` and `make verify-sync` end with exit code 0, and `tests/cli/test_verify_sync_hooks.py` and `tests/core/test_project_claude_md_absolute_rules.py` pass; ./artifacts/t2-checks.md is their evidence summary.

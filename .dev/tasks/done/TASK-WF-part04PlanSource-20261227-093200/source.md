# Part 04 of issue 1766: switch the gateway setup off until it is rebuilt against a reviewed version

## The decision

Made by `/sc:decide` (run 20261227T092720Z-1766-p04-1670-sec), relayed by the coordinator on 2026-12-27: "picked A: the installer says the gateway setup is off until rebuilt against a reviewed version (it replaces the earlier pin decision)."

## Why

`install_airis_gateway` in `src/superclaude/cli/install_mcp.py` downloads a compose file and a server configuration from the moving `main` branch of another project, then starts them with Docker. The premise check (`.dev/issues/1766/worker-spec/part04-premise-check.md`) found that the compose file of release v2.2.2 gives the containers write access to the person's Claude folder and GitHub folder and to the Docker socket, passes the GitHub token in, and uses moving image tags.

## What to build

- Choosing the gateway (`superclaude mcp --servers airis-mcp-gateway`, menu choice `g`, with or without `--dry-run`) prints that the gateway setup is off until it is rebuilt against a reviewed version, that nothing was downloaded or started, and that an earlier install in `~/.superclaude/airis-mcp-gateway/` is left as it is. It counts as a failed server, so the command does not report success.
- Nothing is downloaded, written, started or registered for the gateway.
- The command asks for neither Docker nor curl because of the gateway.
- Other servers chosen in the same command are still installed.
- The menu no longer defaults to the gateway, and neither the menu nor `superclaude mcp --list` calls it recommended.
- The code that only served the gateway setup is deleted (git history keeps it).
- The documents that tell people to run the setup, or call it the recommended or default choice, say it is off.

## Not in scope

Existing installs and registrations are not touched. The hook matchers and eval suites that name `mcp__airis-mcp-gateway__` tools stay, for existing installs. The manual `git clone` steps in `src/superclaude/mcp/MCP_Airis-Agent.md` and `MCP_Mindbase.md` are not installer behaviour; they are reported to the coordinator, not changed.

## Limits

Never run `superclaude install`, `update`, `doctor` or `superclaude mcp` for real; no Docker command; tests use a temporary HOME. No full local test run: the hosted checks are the full gate; run the tests of the changed files, lint, verify-sync and `tests/cli/test_verify_sync_hooks.py`. No new GitHub issue. The pull request says "Refs IronbellyOrg/IronClaude#1766 (part 04)", with no closing word. Nothing is built before the coordinator approves the plan.

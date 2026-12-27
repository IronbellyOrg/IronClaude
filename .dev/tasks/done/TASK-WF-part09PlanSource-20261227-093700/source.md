# Part 09 of issue 1766: keep removing the old codebase-memory-mcp entry and correct the description

## The decision

Made by `/sc:decide` (run 20261227T062024Z-1766-owner-queue, question q18), relayed by the coordinator on 2026-12-27: "Part 09: keep removing the old codebase-memory-mcp entry and correct the description." The question was: "The installer removes old codebase-memory-mcp registrations, even one a user added by hand; tests in tests/cli/test_install_retired_mcp.py require this. What should it do?" The chosen answer: "Keep removing it and correct the description that says otherwise."

## Checked against today's code

`_classify_cbm` in `src/superclaude/cli/install_retired_mcp.py` removes a user-scope entry named `codebase-memory-mcp` by its shape alone: the command is an absolute path to a file named `codebase-memory-mcp`, the type is stdio, there are no arguments and no `env` or `headers`. So an entry a person added by hand with that shape is removed. Two cases of that shape are kept: the path is `~/.local/bin/codebase-memory-mcp`, the binary exists and codegraph is not ready; or the path ends in `/.local/bin/codebase-memory-mcp` under a different home folder.

These places say only entries IronClaude can prove it wrote are removed, which is not true for this entry: the module docstring of `install_retired_mcp.py`, `docs/user-guide/mcp-installation.md` (section "What `superclaude install` Does With MCP"), `docs/getting-started/installation.md` (the cleanup step), `docs/getting-started/upgrading.md` (step "Retires old MCP registrations") and `docs/developer-guide/codegraph-integration.md` ("Tier R (provable shapes)"). Short forms of the same claim are also in `README.md` line 64, the `superclaude install --help` text and a comment in `src/superclaude/cli/main.py`, and `upgrading.md` lines 36 to 37.

## What to build

- Those places no longer claim proof of authorship for `codebase-memory-mcp`; the full ones state the shape rule and say it applies also to an entry added by hand. For `serena` the claim holds only until codegraph is ready.
- No behaviour change: only descriptions change (docstring, help text, a comment and guides); no runtime message and no test changes.
- `CHANGELOG.md` gets one entry under Unreleased.

## Limits

Never run `superclaude install`, `update` or `doctor`. No full local test run: the hosted checks are the full gate; run `tests/cli/test_install_retired_mcp.py`, lint, verify-sync and `tests/cli/test_verify_sync_hooks.py`. No new GitHub issue. The pull request says "Refs IronbellyOrg/IronClaude#1766 (part 09)", with no closing word. Nothing is built before the coordinator approves the plan.

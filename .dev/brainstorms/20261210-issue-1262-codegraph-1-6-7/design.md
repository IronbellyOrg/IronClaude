---
topic: "Issue 1262: move the codegraph installer pin from 1.6.2 to 1.6.7"
type: component
format: spec
source: merged-requirements.md
created: 2026-12-10T15:10:00Z
---

# Design: codegraph pin 1.6.2 to 1.6.7

Grounding: graph:stale (the fast-forward to `origin/integration` brought 1043 commits and the index was still syncing when the readiness check ran at 2026-12-10T15:07:56Z). Every claim below was read from the files with Read and Grep, and the codegraph behaviour was tested on the real 1.6.7 binary.

## Component

`src/superclaude/cli/install_codegraph.py` is a self-contained, stdlib-only installer. Its only version-specific data are the module constants `VERSION`, `TAG` (derived) and the `SHA256` table. All logic (discover, download, check members, extract, receipt, links, prune) is version-independent and is not edited. Its consumers read the constants, never copy them: `install_mcp.py` (registration text and the `Executable: ... (X)` line), `doctor.py` (`prints X, the pin is Y`), and the update command. So the code change is five lines; the rest of the change is the places that hold a copy of the number as text.

## Edit list (each file, each reason)

| # | File | Edit | Why it must change |
|---|---|---|---|
| 1 | `src/superclaude/cli/install_codegraph.py` | `VERSION = "1.6.7"`; four `SHA256` values from published v1.6.7 `SHA256SUMS`; comment `v1.6.2 tarball has 1380` to `v1.6.7 tarball has 1736` | The pin itself |
| 2 | `.dev/codegraph-migration/evidence/P2-release-SHA256SUMS.txt` | Four v1.6.7 lines, header names v1.6.7, date and command | `tests/cli/test_install_codegraph.py` compares `SHA256` with this file |
| 3 | `src/superclaude/core/CODEGRAPH.md` line 34 and `plugins/superclaude/core/CODEGRAPH.md` line 34 | `Pinned codegraph version: 1.6.7` | `sc-graph-protocol` R3 compares it with `codegraph --version`; `tests/core/test_codegraph_guide.py` reads it; the two files must stay byte-identical |
| 4 | `src/superclaude/commands/graph.md` line 55; `src/superclaude/skills/sc-graph-protocol/SKILL.md` lines 50, 51, 133, 134; `src/superclaude/skills/sc-impact-protocol/SKILL.md` lines 128, 129 | `1.6.2` to `1.6.7` | Behaviour notes and sample contract values; every behaviour they describe was re-tested on 1.6.7 |
| 5 | `tests/cli/test_install_codegraph.py`, `tests/unit/test_cli_doctor.py`, `tests/cli/test_update_command.py` | `1.6.2` to `1.6.7` in fixtures and expected strings | They assert the pin text. `1.5.0` fixtures (an older copy) and the `1.6.3` bump fixture stay |
| 6 | Docs: `docs/getting-started/{installation,upgrading}.md`, `docs/user-guide/{codegraph,mcp-installation,mcp-servers}.md`, `docs/reference/{common-issues,mcp-server-guide}.md`, `docs/mcp/mcp-integration-policy.md`, `docs/developer-guide/{codegraph-integration,testing-debugging}.md` | `1.6.2` to `1.6.7`, `v1.6.2` to `v1.6.7` | Docs tell users which version the installer wants; wrong text sends a person to install the wrong copy by hand |
| 7 | `CHANGELOG.md` | One entry under Unreleased | Records the bump |

Not edited on purpose: `CHANGELOG.md` history line for 5.0.0, `docs/releases/v5.0.0.md`, `docs/testing/v5.0.0/**` (records of what that release did), `sc-troubleshoot-protocol` `S1.6.2` (a step number, not a version), `.dev/**` other than item 2 and this record.

Mechanics: items 4 to 6 are mechanical text replacement of `1.6.2` in a fixed file list (one `sed`, then a `git grep` to prove no stray hit is left). The four hashes in item 1 are typed from the published file, never from the issue text.

## Interface and compatibility check

| Surface IronClaude relies on | Evidence on real 1.6.7 | Result |
|---|---|---|
| `codegraph --version` prints exactly the pin | prints `1.6.7` | holds |
| Tarball layout the installer accepts (`codegraph-<asset>/` prefix, only files and folders, under 20 000 members) | prefix `codegraph-linux-x64`, 1736 members | holds (macOS layout unchecked, see risk) |
| MCP registration `serve --mcp` + `CODEGRAPH_MCP_TOOLS=node,search,callers,callees,impact,files,status` | seven tools listed, `codegraph_explore` hidden and its call errors | holds |
| CLI forms in the guide and skills | `query --json`, `impact --json`, `affected --json --quiet`, `status`, `telemetry status`, `init --yes`, `init -i`, `version` all run; status text still has `Files:`/`Nodes:`/`Edges:`, `Index is up to date`, `Pending Changes:`, `Not initialized` | holds |
| Release notes 1.6.3 to 1.6.7 | no removed or renamed command, tool or env var; each says re-index after upgrading | no change needed |

## Verification plan (acceptance)

1. A1. `git grep -n 'VERSION = ' -- src/superclaude/cli/install_codegraph.py` prints `1.6.7`; the four digests equal the lines of the published v1.6.7 `SHA256SUMS`.
2. A2. `uv run pytest tests/cli/test_install_codegraph.py tests/unit/test_cli_doctor.py tests/cli/test_update_command.py tests/core/test_codegraph_guide.py tests/commands/test_graph_command.py -q` passes; then `make test` (full suite) has no failure that `origin/integration` does not already have.
3. A3. `git grep -n '1\.6\.2'` outside the not-edited list is empty.
4. A4. Real install: with a temporary `HOME`, `install_codegraph.acquire` downloads the real v1.6.7 tarball, passes its SHA-256 check and reports an installed binary that prints `1.6.7`.
5. A5. `make sync-dev` then `make verify-sync` clean; `make lint` clean; `.claude/` is never staged.

## Risks

- macOS: only the published checksums were checked; no Mac was available to run those binaries.
- Written-plan rule: this change touches more than 5 places in more than one source file, so the user's rule asks for a written plan. This design's edit list and acceptance checks are that plan; `/sc:workflow` was not run (the coordinator's steps name brainstorm, design, change, test, PR).

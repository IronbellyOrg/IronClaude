---
topic: "Issue 1262: move the codegraph installer pin from 1.6.2 to 1.6.7"
domain: code
strategy: agile
depth: quick
proposals_target: 1
handoff_target: design
created: 2026-12-10T15:08:00Z
---

# Seed Brief: issue-1262-codegraph-1-6-7

## Problem Statement

`src/superclaude/cli/install_codegraph.py` pins codegraph to exactly `1.6.2` (`VERSION`, `TAG`, four SHA-256 values). Coder PR 577 bakes 1.6.7 into the workspace image, so the installer finds 1.6.7 on PATH, wants exactly 1.6.2, tries to download v1.6.2 and fails offline. Coder contract tests 57 and 71 fail until IronClaude pins 1.6.7.

## Known Context

- Branch note: this worktree was cut from an old commit (1043 behind `origin/integration`, 0 commits of its own). It was fast-forwarded to `origin/integration` (8ba750f63) before any work. `master` and `integration` both still say 1.6.2.
- Published `SHA256SUMS` of codegraph v1.6.7 (fetched with `gh release download` on 2026-12-10) matches the issue's linux x64 and linux arm64 values. It also lists the two macOS values the installer table needs: darwin-x64 `7948dfea...430e`, darwin-arm64 `76ed0835...542e`.
- The issue lists only the two Linux values, but `SHA256` holds four platforms. Leaving the macOS pair at 1.6.2 would make every macOS install fail with a checksum error.
- The real 1.6.7 linux-x64 bundle was downloaded, hash-checked, extracted and run (script `/tmp/cg167-scripts/check.py`, log in the issue comment): `--version` prints exactly `1.6.7`; tarball top-level folder is `codegraph-linux-x64` (what `_check_members` requires); 1736 members (limit 20 000); `serve --mcp` with `CODEGRAPH_MCP_TOOLS=node,search,callers,callees,impact,files,status` lists exactly those seven tools, `codegraph_explore` stays hidden and its call errors, search/callers/status calls answer.
- CLI forms the guide and skills use still work on 1.6.7: `query --json` (`filePath`, `startLine`, `endLine`), `impact --json`, `affected --json --quiet`, `status` (`Files:`, `Nodes:`, `Edges:`, `Index is up to date`, `Pending Changes:`, `Not initialized`), `telemetry status` (blank line, then `Telemetry: enabled (your saved choice)`), `init --yes`, `init -i`.
- Release notes 1.6.3 to 1.6.7 list no removed or renamed command or tool. Every release says to re-index after upgrading (indexes built by an older version still answer; `codegraph status` and the agent say the index is old).
- `core/CODEGRAPH.md` carries `Pinned codegraph version: 1.6.2`; `sc-graph-protocol` step R3 compares it with `codegraph --version`, so leaving it at 1.6.2 would report `graph:version_mismatch` for every user. A test (`tests/core/test_codegraph_guide.py`) reads that line.
- `tests/cli/test_install_codegraph.py` compares `SHA256` with `.dev/codegraph-migration/evidence/P2-release-SHA256SUMS.txt`.

## Constraints

- Only the version pin moves; no installer logic change.
- Do not touch Coder's image pin (Coder PR 577 carries it).
- Never merge, never force-push; PR into `integration` via `/sc:pr-submit --monitor 3`.
- Edit `src/superclaude/` and the `plugins/superclaude/` mirror; never stage `.claude/`.

## Success Criteria

- `VERSION = "1.6.7"` and all four SHA-256 values equal the published v1.6.7 `SHA256SUMS`.
- Installer tests, doctor tests, update tests and guide test pass on 1.6.7.
- Every pin reference the installer or a skill compares against says 1.6.7; user docs say 1.6.7.
- Evidence of the 1.6.3 to 1.6.7 check is recorded on issue 1262.

## Open Questions

- None that need the owner. Unverified: macOS binaries (only their published checksum was checked, no Mac to run them).

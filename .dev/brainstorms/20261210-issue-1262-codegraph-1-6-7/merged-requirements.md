---
topic: "Issue 1262: move the codegraph installer pin from 1.6.2 to 1.6.7"
status: single-proposal (adversarial Wave 3 skipped: coordinator asked for a short record scaled to the change)
source: seed-brief.md
created: 2026-12-10T15:08:00Z
---

# Requirements: codegraph pin 1.6.2 to 1.6.7

## Chosen approach

One proposal, no alternatives worth debating: the issue's decision D1 (target version) is answered "1.6.7" by the owner, and the compatibility evidence in `seed-brief.md` shows 1.6.7 works. The only real choice was how wide the edit is. Narrow (two Linux hashes, as the issue words it) breaks macOS and leaves the guide's pin line mismatching `codegraph --version`; so the change is the whole pin plus everything that compares against it.

## Requirements

1. R1. `install_codegraph.py`: `VERSION = "1.6.7"`; all four `SHA256` values from the published v1.6.7 `SHA256SUMS`; the stale comment "the v1.6.2 tarball has 1380" becomes "the v1.6.7 tarball has 1736".
2. R2. `.dev/codegraph-migration/evidence/P2-release-SHA256SUMS.txt`: the four v1.6.7 lines with a header naming v1.6.7, the fetch date and command (the test compares the table with this file).
3. R3. `src/superclaude/core/CODEGRAPH.md` and the byte-identical `plugins/superclaude/core/CODEGRAPH.md`: `Pinned codegraph version: 1.6.7`.
4. R4. Tests: fixtures and expected strings move from 1.6.2 to 1.6.7 (`tests/cli/test_install_codegraph.py`, `tests/unit/test_cli_doctor.py`, `tests/cli/test_update_command.py`). No new test logic: the existing evidence-file test already guards the hashes.
5. R5. Behaviour notes that were verified on 1.6.7 say 1.6.7: `commands/graph.md:55`, `sc-graph-protocol` (lines 50-51, 133-134), `sc-impact-protocol` (128-129).
6. R6. User docs that state the pin or the `--version` string say 1.6.7 (`docs/getting-started/*`, `docs/user-guide/*`, `docs/reference/*`, `docs/mcp/*`, `docs/developer-guide/*`). Released notes and history stay as they were (`CHANGELOG.md` history lines, `docs/releases/v5.0.0.md`, `docs/testing/**`); a new `CHANGELOG.md` entry under Unreleased records the bump.
7. R7. Run the installer for real: with a temporary `HOME`, `install_codegraph.acquire` against the real v1.6.7 download must report an install with SHA-256 verified and a binary that prints 1.6.7.
8. R8. Record the compatibility evidence as a comment on issue 1262.

## Out of scope

- Coder's image pin (Coder PR 577) and Coder's IronClaude pin (owner).
- Re-indexing existing users' projects: no IronClaude primitive may run `codegraph index` (guide rule); users are told by `codegraph status`.
- Any installer logic, MCP tool list, or hook change.

## Risks

- macOS 1.6.7 binaries not run (no Mac here); checksums only.
- Users with a 1.6.2 copy on PATH will be treated as "mismatch" and get 1.6.7 downloaded; that is the intended pin behaviour, and the old version directory is pruned by the existing receipt logic.

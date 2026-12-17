# Summary: #1103 [FEATURE] Project filter on the sweep command: collect only the project's own worktrees and sessions

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1103
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`; changes a cross-project confidentiality boundary, so the security-change rule applies even at 16 hours)
- Effort estimate: 16 hours
- spec-route: brainstorm — Project identity and filtering order still need a decision; the issue expressly requests a quick brainstorm before design, and Complex work always takes this route before `/sc:design`.

## What the issue asks for

Make sweep read only the selected project's worktrees and sessions, before reading their status, contracts or transcript files, and keep every other project's paths, rows and text out of the report. Preserve the meaning of the four existing flags and make project isolation the default for a coordinator's run; any retained host-wide option must be explicit and outside coordinator use. Prove the boundary with two-project tests that check both absence of reads and absence of report content, and align WC-19 and the sweep documentation. The core gap is still present on integration, but the issue cites older probe locations and overlooks the WC-19 tests already delivered in PR #1100.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/sweep/commands.py` | CLI validation, existing flags, explicit/bound/shared-ledger Run selection, context construction and report publication. |
| `src/superclaude/cli/sweep/probes.py` | Read boundary: `_worktree_paths` at 1551 admits all discovered paths, `collect` at 1565 reads worktrees/contracts/transcripts, and `_read_transcripts` at 1702 calls `_transcript` directly. Filter before these reads, not just before rendering. |
| `src/superclaude/cli/sweep/probes.py` — `_orca_reads`, `_read_shows`, `_tab_map` | Other inputs that must obey the scope guarantee: Run/worker/Task details and the shared session-to-terminal map. A worktree-path-only filter is incomplete. |
| `src/superclaude/cli/sweep/report.py` | Pure Markdown/JSON rendering, including paths, evidence, retained problems and source coverage; it currently trusts the collected inputs. |
| `src/superclaude/cli/sweep/models.py` | SweepContext, TranscriptTail and WorktreeState carry scope and observations through classification/rendering; change only if the design requires it. |
| `src/superclaude/cli/sweep/ledger.py` | Shared Run-ledger fallback and worktree identifiers; a Run id or ledger inclusion alone does not establish project ownership. |
| `src/superclaude/core/WORKER-CONTRACT.md` | WC-19 at 326-339 requires project containment and warns that repo ids can be stale. Replace the collection exception and align related WC-16/report wording without changing unrelated rules. |
| `src/superclaude/commands/sweep.md` and `src/superclaude/skills/sc-sweep-protocol/SKILL.md` | Public flag surface, pass-through and whole-report read; document the new scope/default together. |
| `docs/user-guide/commands.md`, `docs/user-guide/orchestrator-mode.md` | User-facing command and coordinator behavior documentation. |
| `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | PR #1100's related project-scope wording; inspect for consistency rather than assuming only one sentence needs changing. |
| `tests/sweep/conftest.py` and `tests/sweep/fixtures/captured-worktree-ps.json` | Recording Git/Orca fakes, transcript and contract builders, plus an existing mixed IronClaude/Coder listing. Check inspection/precheck calls as well as status calls. |
| `tests/sweep/test_cli_contract.py`, `test_probes_allowlist.py`, `test_readonly.py`, `test_ledger_input.py`, `test_report.py`, `test_classify.py`, `test_git_config_hole.py` | Scope/flag compatibility, actual reader instrumentation, ledger fallback, no-foreign-output and read-only regression coverage. Preserve PR #1036's settled/no-contract behavior. |
| `tests/skills/test_worker_contract.py` and `tests/core/test_how_we_work_routing_table.py` | Existing WC-19 and guide wording tests from PR #1100. The old collection sentence is already pinned at test_worker_contract.py:788-793. |

Estimate breakdown: 3 hours identity/data-flow design, 6 hours collection and CLI work, 4 hours negative-read/regression tests, 3 hours docs, wording pins and validation. This replaces the scout's Medium guess because the supplied rubric classifies security-boundary changes as Complex, not because multiple files alone imply multiple subsystems.

## Analysis

- [Standard sweep analysis](analysis/analyze-sweep.md) — integration source check, confidentiality boundary findings, affected read paths and test roadmap. Absolute path: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1103/analysis/analyze-sweep.md`.
- Checked revision: `origin/integration` at `82d5d5990f6a764455b3de23cd3f729e2e90d932`. No integration commits have landed since issue creation in the fetched reference. Codegraph MCP/Augment tools are unavailable; the available CLI index covers the older working checkout, so git show/git grep and captured-source Read were used for the target revision.
- Static assessment only: no tests or live sweep were run. The filter identifier and unknown/conflicting-ownership handling remain design choices; repo id alone is expressly insufficient under current WC-19.

# Codegraph grounding (TASK-WF-implementIssue10-20261202-092310)

## Run state

- index_state: not fresh (codegraph_status listed 88864 unresolved references from an interrupted index run; caller and impact edges are incomplete)
- checked_at: 2026-12-02T09:23Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1007
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1007
- access mode: MCP `codegraph_status`
- token: graph:partial-index (Grep, Glob and Read used as the floor; no graph row is cited)

## Resolved symbols

| Source names | Resolved by | Where |
|---|---|---|
| `--t2-engine` flag, rejection of `panel` | Read | `src/superclaude/skills/sc-reflect-protocol/SKILL.md:87` |
| section 4.3a rules D1 to D5, table, shadow steps 1-10 | Read | SKILL.md:309-349 |
| `t2_engine_requested` / `t2_engine_effective` / `panel_fallback_reason` (section 5.4) | Read | SKILL.md:453-455 |
| telemetry engine fields (section 9.2) | Read | SKILL.md:952-955 |
| findings-block brief line | Read | `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md:39` |
| `lint_panel_contract`, `_ev1`, `STABLE_FIELDS_1_9_0`, `TELEMETRY_FIELDS` | Read | `src/superclaude/cli/reflect/panel_lint.py:34-371` |
| `ENGINES = ("legacy", "shadow", "panel")` | Read | `src/superclaude/cli/review/manifest.py:51` |
| `_REFLECT_MAX_REVIEWERS = 3` | Read | `src/superclaude/cli/review/panel.py:73` |
| `review panel resolve` options (no reviewer-count option) | CLI `--help` | `src/superclaude/cli/review/panel_cmd.py` |
| skill-edit confinement test, 1.9.0 pin, calibrator-line uniqueness | Read | `tests/cli/reflect/test_shadow_skill_contract.py:43-77, 184-197` |
| 44-defect ledger scoring inputs | Glob | `.dev/research/346-review-loop-experiments/p17/score/` |
| precedent for a pre-registered decision rule | Read | `.dev/research/346-review-loop-experiments/p20/live-evals/README.md` |

## Dependents

- Python under `src/superclaude/cli/reflect/` has no `t2-engine` or `t2_engine` hit and imports nothing from `cli/review/` (Grep). Only `src/superclaude/cli/review/manifest.py`, `manifest_cmd.py` and `scripts/reflect_shadow_exit.py` mention the engine names.
- Tests that pin the text this change edits: `tests/cli/reflect/test_shadow_skill_contract.py` (SKILL.md sections, brief line, calibrator line appears once, shadow-step needles), `tests/cli/reflect/test_panel_contract_lint.py` (lint constants vs SKILL.md 9.1 and 9.2), `tests/cli/reflect/test_verdict_mapping.py` (38 tests, unchanged), `tests/review/test_review_manifest.py:538` (`panel` accepted by `manifest init`).
- Workflow reaches reflect by defaults only (`docs/reference/review-panel-callers.md`), so nothing in workflow changes while the default stays `legacy`.

## Pre-check

Checked with Glob, Grep and Read (floor; no graph row used). 6 tasks, 0 problems:

- Every file a task edits or reads exists: SKILL.md (sections 3.1 line 75, 5.4 line 436, 9.2 line 923 resolve), `refs/reviewer-spec.md` (line 39 holds "A legacy run's briefs do not carry this line"), `tests/cli/reflect/fixtures/panel_lint_legacy/return-contract.yaml`, `stable_contract_1_9_0_block.yaml.txt`, `src/superclaude/cli/review/panel_cmd.py`, `src/superclaude/cli/reflect/contract.py`, the RP-1 record folder, `p17/score/ledger-blind.json`, `p18/debate/BRIEF.md`.
- Symbols resolve: `ENGINES`, `_REFLECT_MAX_REVIEWERS`, `lint_panel_contract`, `_ev1`; `manifest.py` refuses `reviewers_resolved` above `reviewers_requested` (line 315); the `reflect-pre` template exists under `src/superclaude/cli/review/data/`.
- Dependents not named by any task: `scripts/reflect_shadow_exit.py` (shadow aggregator, reads the manifest layout; unaffected by prose) and `docs/reference/review-panel-callers.md` (RP-12 updates it later; the plan leaves it alone).

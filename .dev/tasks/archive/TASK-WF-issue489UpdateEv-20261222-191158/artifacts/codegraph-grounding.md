# Codegraph grounding (workflow run for issue 489)

## Run state

- index_state: fresh (MCP `codegraph_status`: 0 added, 0 modified, 0 removed; also reported 71991 unresolved references from an interrupted index run, so caller and impact edges may be missing)
- checked_at: 2026-12-22T19:11:58Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-489
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-489
- access: mcp
- tokens: graph:empty (the targets are a Markdown spec, JSON data files and one new test file; Markdown and JSON hold no indexed symbols, so Grep, Glob and Read did the lookups)

## Resolved symbols

| Named by the source | Resolved to | Evidence |
|---|---|---|
| spec to update | `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md` (641 lines, last commit ec259f1b7) | Read; lines 97, 111, 164-206, 403, 427, 636-641 hold the tier text |
| tier to model lists | `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.4.0) | Read lines 4-14: tier1b, tier2, tier2b, tier3, tier4 lists and `classes` |
| tier ids and slot names | `src/superclaude/skills/ccsession-tag/ccsession-models.json` (tiers block lines 70-129, `T2bModel01..04`) | Read |
| ab5 harness, `decision.json`, panel template, `tests/test_ab5.py`, notes | deleted by commit e866961d8 (2026-12-17); recoverable at `e866961d8^` under `.dev/research/346-review-loop-experiments/p18/ab5/` | `git ls-tree -r e866961d8^` lists them; Glob finds none in the tree |
| eval framework (`superclaude lab`, issue 487) | no code: Glob `src/superclaude/cli/lab/**` finds nothing | Glob |
| policy checks for aliases | `tests/skills/test_model_alias_policy.py` (skill and agent frontmatter policy; `MODEL_ID_LOCATIONS` reserves `src/superclaude/cli/eval/slots/`, lines 45-50; `test_tier_ids_appear_only_in_allowed_paths` forbids `claude-gw-` text under `src/superclaude/{agents,commands,skills,cli,hooks,core}` outside allowed paths, lines 255-270) | Read |
| the #392 probe record | `.dev/issues/392/e2e/` (`live-final-tier-summary.json`, `live-final-proxy.log`, `run.py`) | Glob |

## Dependents

- The spec file has no programmatic reader: the only repository hits for its name are planning notes, issue-cleanup scratch files and a preservation snapshot of an earlier plan (a file hash list, not a check).
- `review-tiers.default.json` and `ccsession-models.json` are read by `tests/unit/test_ccsession_tiers.py`, `tests/skills/test_model_alias_policy.py`, `tests/review/test_review_panel_live7.py` and others; this plan only reads them and changes neither.
- The new test file is the only new reader of the spec; it must stay outside `src/` so `test_tier_ids_appear_only_in_allowed_paths` is not affected.

## Pre-check

Checked after the gate, with Grep, Glob and Read (floor; no codegraph symbol applies):

- Files named by tasks exist: the spec, `review-tiers.default.json`, `ccsession-models.json`, `tests/skills/test_model_alias_policy.py`, `tests/cli/eval/` (directory), `scripts/ci_selection.py`, `.dev/issues/392/e2e/live-final-tier-summary.json` and `live-final-proxy.log`. The new test file does not exist yet, as intended.
- Spec anchors resolve: sections A4, A5, B1, B3.2, B3.3, B5, B17, B19 (question 3), Appendix D with exactly four bullets dated 2026-11-10, the sentence "Until #488 is deployed the experiments use the earlier layout", the `when:` steps V2 and R3, rules R-POL-1 and R-POL-3.
- Old record paths named in Task 5 exist at `e866961d8^` (checked with `git cat-file -e`): `p17/LEDGER-RESULTS.md`, `p18/debate/BRIEF.md`, `p18/seams/DESIGN-AB6.md`, `p18/ab5/READY.md`, `p18/ab5/decision.json`, `p18/ab5/tests/test_ab5.py`, `p18/ab5/frozen/review-panel.ab5.json`. The issue text's `LEDGER-RESULTS.md` at the experiment root does not exist; the file is under `p17/`.
- Dependents not named by a task: none that read the spec. `pyyaml>=6.0` is a declared dependency (`pyproject.toml:38`), so the test may import `yaml`. A new file under `tests/` is picked up by the CI inventory (all test files minus the `exclusions` of `tests/ci_support/lanes.yaml`), so no lane entry is needed. The CI selection job runs on Python 3.10, noted in Task 8.
- Count: 8 tasks checked, 0 unresolved names, 0 unlisted dependents.

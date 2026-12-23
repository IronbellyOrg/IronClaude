# Codegraph grounding for TASK-WF-designSpec-20261222-195704

Carried from the archived package TASK-WF-designSpec-20261222-183248 (the repaired plan keeps the same grounding; the run did not repeat the readiness check).

## Run state

- index_state: fresh (codegraph_status: 5784 files, 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-22T18:31:19Z)
- checked_at: 2026-12-22T18:32Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1572
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1572
- access mode: MCP tools (codegraph_status)
- graph tokens: none. The files this plan touches are Markdown, shell, YAML and new Python test files; the existing Python helpers named below were resolved by Grep and Read (the permanent floor).

## Resolved symbols

Base drift check: the design was written on an older base. The checkout is 165 commits past the merge base the design cites (a6b379db9). Every anchor was re-read on 2026-12-22. Line numbers in the source are leads only; the tasks locate edits by content.

| Design claim | Current fact on this base |
|---|---|
| Makefile `lint-architecture:` at line 399 | now line 414; command size checks at about lines 450 to 459 (warn above 200, fail above 500) |
| `make lint` runs lint-architecture and `ruff check` | still, but through `scripts/ruff.sh` (version pinned in `.ruff-version`); CI runs `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh format --check src/ tests/` |
| CI test selection | new since the design: `make ci-check` (`scripts/ci_selection.py inventory`, `ledger --validate`, `check --phase plan`); lane `big` selects all of `tests/` |
| Branch names typed in installed text | forbidden in backticks, after `origin/`, `refs/heads/` or `--base` by `tests/identity/test_no_typed_names.py` (ten roots); roles come from `.github/branch-roles.conf` (`git config -f .github/branch-roles.conf --get roles.<role>`; model `read_role` in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`) |
| Routing table anchors | `<!-- routing-table:v1 -->` at 373, `<!-- /routing-table -->` at 408, `### 3.13 Specialist deliverables and operations` at 223, the `Tier-rule validation` row at 241, the `tier-validation` row at 406; plugin copy of the guide is byte-identical |
| `_POST_REFRESH_ADDITIONS` | `tests/recommend/test_routing_refresh.py` line 39 |
| Catalogue row G02 | line 6 of `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`; step file `docs/testing/release/G02-plan-implement.md` holds `#### skill: sc-task-protocol` (47), `### Tier B` (63), `#### cmd: task` (138), `#### agent: workflow-reviser` (156); counts pinned at 18 and 13 |
| `.gitignore`, CHANGELOG, user guide | `.dev/run-contracts/` at 265; `## [Unreleased]` at 5 with label rule in `scripts/release_prep.py`; user guide `### 3. IMPLEMENTATION` at 57, `/sc:design` row at 62 |
| Write-verb scan | `WRITE_VERB_RE` at `tests/skills/test_worker_contract.py:3269`, `WRITE_VERB_CLASSIFICATION` at 3410 |
| Plan gate, pr-submit flags | `remediate.py gate --root . --base <ref>`; pr-submit has `--monitor`, `--base`, `--head`, `--pr`, `--output-dir`, `--resume`, `--title`, `--body` |
| Helpers the design imports, fakes | all present (`install_skills.py`, `test_primitive_dual_surface_lookup.py`, `test_release_testing_baselines.py`, `release_testing_fakes.py`, `test_turn_end_marker.py`) |
| New paths | none of the fifteen new files exists; `skill-creator` is not a retired name |

## Dependents

- `src/superclaude/core/HOW-WE-WORK.md` and its plugin copy: `tests/core/test_how_we_work_routing_table.py`, `tests/commands/test_routing_plugin_parity.py`, `tests/recommend/test_routing_refresh.py`.
- The catalogue row and the G02 step file: `tests/skills/test_release_testing_coverage.py`, `tests/skills/test_release_testing_step_files.py`.
- `tests/skills/test_worker_contract.py` (`WRITE_VERB_CLASSIFICATION`) scans every file under skills, commands and agents.
- `tests/skills/test_turn_end_marker.py`, `test_mcp_proxy_names.py`, `test_model_alias_policy.py`, `test_review_severity_rule.py`, `tests/agents/test_tavily_tool_parity.py`, `tests/identity/test_no_typed_names.py` scan the creator's files; `tests/commands/test_frontmatter_delimiters.py` and `make lint-architecture` read the new command and skill.

## Pre-check

Run after Wave 3 for the original package (Grep, Glob and Read floor); 21 tasks, 7 phases. Every existing file a task edits or reads exists; every new path is absent; no dependent of a touched symbol is left unnamed by a task. The repair (surgical route, cycle 1) changed only plan text; the file set is unchanged.

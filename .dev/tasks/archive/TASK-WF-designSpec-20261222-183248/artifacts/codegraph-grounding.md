# Codegraph grounding for TASK-WF-designSpec-20261222-183248

## Run state

- index_state: fresh (codegraph_status: 5784 files, 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-22T18:31:19Z)
- checked_at: 2026-12-22T18:32Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1572
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1572
- access mode: MCP tools (codegraph_status)
- graph tokens: none. The files this plan touches are Markdown, shell, YAML and new Python test files. The existing Python helpers named below were resolved by Grep and Read (the permanent floor), because they are single-definition lookups in a design that cites line numbers of an older base.

## Resolved symbols

Base drift check: the design was written on an older base. The checkout is now 165 commits past the merge base the design cites (a6b379db9). Every anchor below was re-read on 2026-12-22. Line numbers in the source are leads only; the tasks locate edits by content.

| Design claim | Current fact on this base |
|---|---|
| Makefile `lint-architecture:` at line 399 | now line 414; the command size checks are at about lines 450 to 459 (warn above 200, fail above 500) |
| `make lint` runs lint-architecture and `ruff check` | still, but through `scripts/ruff.sh` (`RUFF := scripts/ruff.sh`, version pinned in `.ruff-version`); CI runs `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh format --check src/ tests/` (`.github/workflows/test.yml`) |
| Gate `uv run ruff format --check src/ tests/` | replace with `scripts/ruff.sh format --check src/ tests/` and `scripts/ruff.sh check src/ tests/` |
| CI test selection | new since the design: `make ci-check` runs `scripts/ci_selection.py inventory`, `ledger --validate` and `check --phase plan`; lane `big` selects all of `tests/` (`tests/ci_support/lanes.yaml`); CI passes `--ci-record` |
| Branch names `master`, `main`, `integration` typed in installed text | forbidden in backticks, after `origin/`, `refs/heads/` or `--base` by `tests/identity/test_no_typed_names.py` under `src/superclaude/{commands,skills,agents,core,hooks,templates,modes,rules,output-styles}`; the roles are read from `.github/branch-roles.conf` (`roles.development`, `roles.staging`, `roles.release`; shell read `git config -f .github/branch-roles.conf --get roles.<role>`; model in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh` function `read_role`; Python reader `src/superclaude/cli/branch_roles.py`) |
| Routing table anchors lines 362, 364, 223, 241 | now `<!-- routing-table:v1 -->` at 373, `<!-- /routing-table -->` at 408, `### 3.13 Specialist deliverables and operations` at 223, the `Tier-rule validation` row at 241, the `tier-validation` routing row at 406; guide copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is byte-identical today |
| `_POST_REFRESH_ADDITIONS` at line 39 of `tests/recommend/test_routing_refresh.py` | line 39, sorted set now holding `decide` and `closeout` among others |
| Catalogue row G02 | still line 6 of `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`; step file `docs/testing/release/G02-plan-implement.md` holds `#### skill: sc-task-protocol` (line 47), `### Tier B` (line 63), `#### cmd: task` (line 138), `#### agent: workflow-reviser` (line 156); group and cross-cutting counts are pinned at 18 and 13 (`tests/skills/test_release_testing_coverage.py:437`) |
| `.gitignore` anchor | `.dev/run-contracts/` at line 265 |
| CHANGELOG | `## [Unreleased]` at line 5; headings must start with `Breaking`, `New`, `Changed`, `Removed` or `Fixed` (`scripts/release_prep.py` `LABELS`) |
| User guide anchors | table `### 3. IMPLEMENTATION` at 57 with the `/sc:design` row at 62; section heading `### `/sc:analyze` - Code Analysis` (with backticks) near line 1273 |
| Write-verb scan | `WRITE_VERB_RE` at `tests/skills/test_worker_contract.py:3269`, `_ITERPLAN_REASON` at 3404, `WRITE_VERB_CLASSIFICATION` at 3410 |
| Plan gate | `remediate.py gate --root . --base <ref>`; `--base` defaults to the repository default branch from origin/HEAD; pr-submit runs it as `--base origin/<base>` (`src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, Wave 0 plan gate) |
| pr-submit flags | `--monitor`, `--base`, `--head`, `--pr`, `--output-dir`, `--resume`, `--title`, `--body` present in `src/superclaude/commands/pr-submit.md`; `--base` defaults to the repository default branch |
| `archive_workspace.py --print-state` | present (`src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py`) |
| Test helpers the design imports | `skill_activation_targets` and `_SKILL_ACTIVATION_RE` (`src/superclaude/cli/install_skills.py`), `_home_only_skill_lines` (`tests/skills/test_primitive_dual_surface_lookup.py`), `_GH_CMD` and `_repo_scoped` (`tests/skills/test_release_testing_baselines.py`), `FakeGh`, `GIT_WRAPPER`, `FAKE_UV`, `ScratchRepo` (`tests/skills/release_testing_fakes.py`), `PAUSE_PATTERNS`, `scan` (`tests/skills/test_turn_end_marker.py`) all exist |
| Worker contract | `src/superclaude/core/WORKER-CONTRACT.md` exists; no creator-specific exclusion is added |
| New paths | none of the fifteen new files exists yet; `skill-creator` is not a retired name (`src/superclaude/cli/install_retired_data.py`) |
| Plugin copy | `plugins/superclaude/skills/` holds eight skills only; the creator gets no plugin copy (the design's decision) |

## Dependents

- `src/superclaude/core/HOW-WE-WORK.md` and its plugin copy: read by `tests/core/test_how_we_work_routing_table.py`, `tests/commands/test_routing_plugin_parity.py`, `tests/recommend/test_routing_refresh.py`.
- `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` and `docs/testing/release/G02-plan-implement.md`: read by `tests/skills/test_release_testing_coverage.py` and `tests/skills/test_release_testing_step_files.py`.
- `tests/skills/test_worker_contract.py` (`WRITE_VERB_CLASSIFICATION`): scans every file under skills, commands and agents, so the creator's refs and script are dependents.
- `tests/skills/test_turn_end_marker.py`, `tests/skills/test_mcp_proxy_names.py`, `tests/skills/test_model_alias_policy.py`, `tests/skills/test_review_severity_rule.py`, `tests/agents/test_tavily_tool_parity.py`, `tests/identity/test_no_typed_names.py`: scan the creator's files.
- `tests/commands/test_frontmatter_delimiters.py` and `make lint-architecture`: read the new command file and skill folder.

## Pre-check

Run after Wave 3 (Grep, Glob and Read floor; no second readiness check). 21 tasks, 7 phases.

- Every existing file a task edits or reads exists: `src/superclaude/core/HOW-WE-WORK.md`, its plugin copy, `tests/recommend/test_routing_refresh.py`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`, `docs/testing/release/G02-plan-implement.md`, `.gitignore`, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`, `tests/skills/release_testing_fakes.py`, `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`, `src/superclaude/cli/install_retired_data.py`, `src/superclaude/cli/install_skill.py`, `src/superclaude/cli/install_commands.py`, `scripts/release_prep.py`, `tests/release_prep/`, `.github/branch-roles.conf`.
- Every new path is absent today (Task 1 to Task 18 create them).
- Dependents of the touched symbols that a task names: the write-verb classification (Task 10), the routing table readers (Task 19), the catalogue readers (Task 20), the typed-names scan (named in the acceptance of every task that writes installed text), the CI selection (`make ci-check`, Task 21).
- Dependents not named by a task: none found. `tests/skills/test_release_testing_baselines.py` and `tests/skills/test_mcp_proxy_names.py` scan the new files and are run in Task 21.
- Notes: no graph token needed; the design cited line numbers that moved on this base (table in Resolved symbols), so no task cites a line number of the repository except the `./source.md:643` evidence pointer of the Start state bullets.

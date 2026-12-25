# Codegraph grounding

## Run state

- index_state: fresh (MCP status: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-25T03:35:48Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1442
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1442
- access: mcp
- tokens: none

## Resolved symbols

Each row was Read or grepped in this run at the line given.

| File | Line | What is there |
|---|---|---|
| `scripts/worktree_cleanup.py` | 427 | `SHADOW_DIR = ".dev/decide/shadow"` |
| `scripts/worktree_cleanup.py` | 1702 | `git status --porcelain -z --ignored --untracked-files=all`, the status the save step is built from |
| `scripts/worktree_cleanup.py` | 2568-2590 | `read_shadow_state`: lists the Decide results with `git ls-files -z --others --cached -- .dev/decide/shadow` in the main repository |
| `scripts/worktree_cleanup.py` | 3510, 3535 | `tarfile` stream modes `r\|gz` and `w\|gz` (worktree backups only) |
| `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | 1787 | `TOUCHED_RE = ^\.dev/tasks/(to-do\|done)/([^/]+)/` |
| `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | 1847-1873 | `_gate_touched`: diff names plus `ls-files --others --exclude-standard` of the main repository |
| `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | 1847 | plugin mirror of the same function |
| `src/superclaude/cli/evidence/cli.py` | 454 | `_check_changes` skips mode `160000` (a submodule entry) |
| `src/superclaude/cli/sweep/probes.py` | 109-117 | `ALLOWED_GIT[0]`: status with `--ignore-submodules=all` (issue 547) |
| `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` | 17-18, 62, 65-66 | `LINE_LIMIT = 1000`, `BYTE_LIMIT = 200000`, `*.tsv` generated anywhere under `.dev/`, capture folders `artifacts` and `retries`, capture names include `*.tgz` and `*.zip` |
| `src/superclaude/hooks/scripts/launch-level-pre-push.sh` | 284-294 | `l2_refuse` messages `L2-IGNORED` and `L2-IGNORE-RULES` |
| `src/superclaude/cli/main.py` | 570-614 | `main.add_command(<group>, name=...)` registration pattern |
| `.gitignore` | 35, 149, 150 | `*.tar.gz`, `*.tar.gz`, `*.zip` |
| `.pre-commit-config.yaml` | 30-31 | `check-added-large-files`, `--maxkb=1000` |
| `.gitmodules` | 1-3 | one submodule, `.vendor/anthropic-skills` |
| `CLAUDE.md` | 35-37 | the "`.dev/tasks/` Is Always Staged" rule |
| `src/superclaude/core/CLAUDE.md` | 37 | the same rule, extended to `.dev/decide/shadow/` |
| `tests/test_precommit_evidence_exclusions.py` | 62 | `assert (ROOT / path).is_file()` |
| `tests/core/test_project_claude_md_absolute_rules.py`, `tests/skills/test_plan_gate.py`, `tests/worktree_cleanup/test_shadow_rule.py`, `tests/worktree_cleanup/test_archive.py` | - | exist |
| `.dev/tasks/done-archive/` | - | `README.md`, `INDEX.tsv` (header `package	archive`), seven `.tgz` files `2026-W44` to `2026-W50`, 89,167,158 bytes together |

Tool availability checked with `command -v zip unzip 7z 7za 7zr`: nothing printed.

## Dependents

| Symbol | Dependents (codegraph `codegraph_callers`, shown/total 1/1 per definition) |
|---|---|
| `_gate_touched` (`src/.../remediate.py:1847`) | `gate` at `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:2211`; the plugin mirror has the same pair |
| `read_shadow_state` (`scripts/worktree_cleanup.py:2568`) | tests in `tests/worktree_cleanup/test_shadow_rule.py`; callers inside `scripts/worktree_cleanup.py` not listed by line (lead only, the task Reads them) |

## Pre-check

### Pre-check of the regenerated plan (this package, 2026-12-25T04:23Z)

Read and Grep only; the readiness check above was not run again.

- Files named by tasks that exist today: 42 (the list is `.dev/reflect/pre-TASK-WF-issueSummary-20261225-041602/artifacts/input-snapshot.yaml`), among them `tests/unit/test_shadow_results_rules.py`, `tests/worktree_cleanup/test_rules.py`, `tests/worktree_cleanup/test_removal.py`, `tests/skills/test_implement_unattended.py`, `tests/skills/test_worker_contract.py` and the three "read before deciding" test files of Task 14.
- Files tasks create (absent today, as expected): `scripts/archive_format_bench.py`, `scripts/dev_submodule_probe.py`, `scripts/dev_repo_migrate.py`, their three tests under `tests/unit/`, `src/superclaude/cli/dev_archive/`, `tests/dev_archive/`, four pages under `docs/developer-guide/`, and the `./artifacts/t*.md` records.
- Lines the plan cites, read in this pass and found to say what the plan says: `scripts/worktree_cleanup.py` 122, 1644-1645, 2377-2378, 4376, 4406-4414; `remediate.py` 1895-1900, 2222, 2233-2234; `src/superclaude/cli/evidence/cli.py` 74-90; `src/superclaude/cli/sweep/probes.py` 1664-1685; `tests/unit/test_shadow_results_rules.py` 11-24; `tests/worktree_cleanup/test_rules.py` 90; `.gitignore` 93-94, 150, 259-267. The lines listed under "Resolved symbols" were read in the first pass.
- Dependents of touched paths that no task names: `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1283-1291` (matches `.dev/tasks/<state>/<package>` paths of the HEAD tree) and `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:438-444` (`git ls-files .dev/issues/<N>`). Both read `.dev` paths through the main repository; their behaviour with a submodule at `.dev` was not run.
- Count: 0 named files missing, 2 dependents not named. Tokens: none.

### Pre-check of the first plan (package `TASK-WF-issueSummary-20261225-033515`, kept for the record)

Checked on 2026-12-25 after the plan passed its gate (Grep, Read and `ls`; codegraph for the two symbols above).

- Files named by tasks that exist today: all checked ones exist (the rows of "Resolved symbols", plus `docs/developer-guide/documentation-index.md`, `scripts/worktree_cleanup_PROVENANCE.md`, `tests/conftest.py`, `tests/evidence/`, `tests/sweep/`, `tests/unit/`, and the six "always staged" primitives named in Task 13).
- Files tasks create (absent today, as expected): `scripts/archive_format_bench.py`, `tests/unit/test_archive_format_bench.py`, `docs/developer-guide/dev-archive-format.md`, `src/superclaude/cli/dev_archive/`, `tests/dev_archive/`, `docs/developer-guide/dev-archive.md`, `docs/developer-guide/dev-repository/`, `docs/developer-guide/dev-submodule-worktree-test.md`, `docs/developer-guide/dev-repository.md`, `scripts/dev_repo_migrate.py`, `tests/unit/test_dev_repo_migrate.py`.
- Symbols: `read_shadow_state`, `_gate_touched`, `gate`, `_check_changes`, `ALLOWED_GIT`, `TOUCHED_RE`, `SHADOW_DIR` all resolve at the lines given.
- Dependents no task names: the callers of `read_shadow_state` inside `scripts/worktree_cleanup.py` were not listed by line (Task 7 reads them). Wordings of the staging rule outside the six files are left to the search Task 13 names.
- Tokens: none.

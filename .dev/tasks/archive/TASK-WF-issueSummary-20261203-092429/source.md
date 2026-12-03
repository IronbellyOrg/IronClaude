# Summary: #881 [FEATURE] /sc:worktrees also handles finished worktrees with no merged pull request, and generated .superclaude files

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/881
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex (script, command file, tests and an outside repo), plus open decision 1 on who may pass `--as`; hands off to `/sc:design`

## What the issue asks for

Make `/sc:worktrees` able to save and remove finished or abandoned worktrees that have no merged pull request, but only when a person states the reason with `--as <label>` on `archive` and `retire` (with `--apply`). It must save uncommitted edits as a patch and unpushed commits as a bundle, and refuse when anything would be lost. It must also save ignored `.superclaude/` files with `.dev/`, stop counting the uv cache and `.superclaude/.gitignore` as local state, and ignore an unreadable process entry outside the worktree. All four gaps still exist on `origin/integration`. Open decision 1: whether a coordinator may pass `--as` (today the coordinator route allows no other flag).

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `scripts/worktree_cleanup.py` | Main change: `archive_worktree` (line 2274, merged check 2290), rule 2 (1688), `_rule5` (1731), `classify_status` and `BUILD_OUTPUT_*` (73-93, 953), `scan_processes` (1177-1189), `_rule6` (1755), removal (2592-2642) |
| `src/superclaude/commands/worktrees.md` | Document `--as`; coordinator wording and "no other flag" boundary (line 79) |
| `tests/commands/test_worktrees_command.py` | Pins the coordinator boundary (line 116); changes only if option (b) is chosen |
| `tests/worktree_cleanup/` | New cases next to `test_archive.py`, `test_rules.py`, `test_removal.py`, `test_pipeline.py` |
| `docs/designs/issue-closeout-coordinator-route.md` (D4, line 69) | Coordinator route from issue 771 (PRs 978, 987, 1012); `src/superclaude/core/WORKER-CONTRACT.md` also changes under option (b) |
| `scripts/worktree_cleanup_PROVENANCE.md` | Only if adapted Apache-2.0 text changes |
| `IronbellyOrg/run-evidence` (outside repo) | Retire `tools/archive-workspace.sh`, update `README.md` |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

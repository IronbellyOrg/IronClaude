## Accuracy check for #881

**Verdict:** current

Checked against `origin/integration` at c3b20c856, and the pull requests merged since the issue was opened (147, list truncated: no). The issue body was already refreshed on 2026-12-03 (relevance review note at its top); that refresh matches today's code. Code was read with `git show`/`git grep` on `origin/integration` because the local Coordinator checkout is behind it (the design doc is missing locally).

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "`archive_worktree`, the check `pr.state != \"MERGED\"` near line 2290" | still true | `scripts/worktree_cleanup.py:2274` (def) and `:2290` (`if pr is None or pr.state != "MERGED"`) on `origin/integration`; file last changed by PR #711 |
| 2 | "rule 2 keeps anything with 'no pull request'" | still true | `scripts/worktree_cleanup.py:1688` (`if pr.state != "MERGED"` in the rule 2 path) |
| 3 | Ignored files outside `.dev/` keep a worktree as "ignored local state" (near line 1746) | still true | `scripts/worktree_cleanup.py:1739-1746` (`_rule5` returns "ignored local state" for `ignored_unknown`); `classify_status` at `:953-983` |
| 4 | `.superclaude/.gitignore` and `relative-home/.cache/uv/` are not treated as build output | still true (gap remains) | `BUILD_OUTPUT_NAMES` and `BUILD_OUTPUT_PATHS` (`scripts/worktree_cleanup.py:73-93`) list neither; no `.superclaude` or `relative-home` string anywhere in the script |
| 5 | Ignored `.superclaude/` files are not saved with `.dev/` | still true (gap remains) | `scripts/worktree_cleanup.py:2299-2306`: `archive_worktree` saves only `untracked` and `ignored_dev` |
| 6 | An unreadable process entry (same user's `chrome-sandbox`) makes the scan fail (near lines 1761 and 2574) | still true | `scripts/worktree_cleanup.py:1177-1189`: permission denied for the scan user's own uid returns `ProcScan(False, ...)`; `:1759-1761` turns that into "in use: the process scan failed ... everything is kept". Only another user's entry is ignored (`:1184-1186`). Line 2574 not re-read. |
| 7 | No `--as` option exists | still true | no `--as` in `src/superclaude/commands/worktrees.md` (argument-hint line 9 lists `[--apply] [--out <dir>]`) or in the script's CLI |
| 8 | The coordinator route lets the coordinator run exactly `archive <worktree>` then `retire <worktree> --apply`, "never any other flag" (section D4) | still true | `docs/designs/issue-closeout-coordinator-route.md:69` on `origin/integration` (PR #978, #987, #1012) |
| 9 | `tests/commands/test_worktrees_command.py` pins that boundary | still true | `tests/commands/test_worktrees_command.py:116` pins "Add `--apply`, a force flag or any other flag of its own" (`worktrees.md:79`) |
| 10 | `tests/worktree_cleanup/` has `conftest.py` and `fixtures/` | still true | directory also holds `test_archive.py`, `test_removal.py`, `test_rules.py`, `test_pipeline.py` and others |
| 11 | The 687 spec file `.dev/issues/687/SPEC-worktree-cleanup.md` is not in the repository | still true | `.dev/issues/687` does not exist in this checkout |
| 12 | The script was last changed by PR #711 | still true | `git log origin/integration -- scripts/worktree_cleanup.py` shows only 6b17a7449 (#711) |
| 13 | 44 of 62 worktrees kept; `issue-393`, `issue-758`, `iteration-3-work-files`; 13 saved folders in `run-evidence` | Not known yet | Point-in-time observations from 2026-11-26 and an outside repo; not re-checked (read-only, in-repo scope) |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1012 | feat(coordinator): post-merge finish rule, worktrees route, rule tests and the archive fix (issue 771) | `docs/designs/issue-closeout-coordinator-route.md`, `src/superclaude/commands/worktrees.md`, `tests/commands/test_worktrees_command.py` | Fixes the coordinator's allowed commands and flags; makes who passes `--as` an open decision (already recorded in the issue). Delivers none of the four gaps. |
| #987 | docs(design): apply the owner's answers on closeout, unfinished work and cleanup (issue 771) | `docs/designs/issue-closeout-coordinator-route.md` | Records the owner's chat yes for D4; same boundary. |
| #978 | docs(design): coordinator route for closeout, unfinished work and cleanup (issue 771) | `docs/designs/issue-closeout-coordinator-route.md` | Origin of the "never any other flag" wording. |

No other merged PR or default-branch commit in `scout.md` touches `scripts/worktree_cleanup.py` or `tests/worktree_cleanup/`.

<!-- sc:issue:accuracy-check -->

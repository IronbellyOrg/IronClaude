## Accuracy check for #1162

**Verdict:** out_of_date

Checked against `origin/integration` at `dc167d4cae50190f690d1e72e05407e23b9034df`, and the pull requests merged since the issue was opened (159 exact-time matches in the scout's 192 records; PR list truncated: no; individual file connections: yes).

This is the requested `/sc:analyze` pass, without a depth flag, on the swarm package and its tests. It uses the issue protocol's accuracy-check template as its registered evidence-table structure; that protocol ships no separately named analysis template. The pass followed discovery, static scanning, evaluation, and recommendations from `/home/coder/.claude/commands/sc/analyze.md`. It modifies no source.

Codegraph: index_state=fresh, checked_at=2026-12-16T07:25:44Z; degraded: graph:unlisted

Codegraph access: cli. The pinned CLI reports version 1.6.2 and an up-to-date index for `/home/coder/workspaces/worktrees/IronClaude/Coordinator`. The graph lookup MCP tools and Auggie are not available in this worker's tool list, so this pass used Glob, Grep, Read, and read-only Git inspection instead of graph lookups. Git comparison established that the inspected swarm source and tests match the fetched integration tree; the differing integration CLI entry point was read directly with `git show`.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "A completed swarm result contract can leave its manifest, state and two event-log references blank even when those files exist." | changed | Quality, resolved original defect: `src/superclaude/cli/swarm/reduce.py:644-660` discovers exactly four known siblings before merge or emission. `:649` resolves the root and `:657-659` records only available files. `:716-720` attaches the bundle and saves it. No second implementation is justified by the inspected code. |
| 2 | "Trace the fresh and relevant resume reduction paths" | changed | Architecture: both fresh (`src/superclaude/cli/swarm/commands.py:2245-2260`) and resumed (`:3002-3017`) runs use the same reducer. The fix is shared rather than duplicated in callers. Explicit bundles remain caller-controlled. |
| 3 | "actual absolute paths" | still true | Security boundary: `reduce.py:657` calls `confine_path`, the output-directory path check. `src/superclaude/cli/swarm/state.py:114-124` resolves links and rejects paths outside the output root. `tests/swarm/test_reduce.py:537-561` checks rejection before merge or saved-output changes for fresh and resumed calls. This is static evidence, not a new security test result. |
| 4 | "preserve existing behavior for optional or unavailable artifacts" | still true | Quality: capture is gated on automatic bundles, an output root, and enabled emission (`reduce.py:645-646`). `tests/swarm/test_reduce.py:564-593` protects explicit bundles and disabled/no-output calls. Fresh availability checks are at `tests/swarm/test_e2e_user_guide.py:134-226`; resume combinations at `tests/swarm/test_resume_context.py:735-868`. |
| 5 | "Do not change completion-marker semantics." | still true | Ordering: fresh reduction precedes terminal persistence and marker publication (`commands.py:2245-2284`); resume keeps the same sequence (`:3002-3030`). Discovery names only four ordinary fields, not the separate completion marker. Tests assert its reference remains empty during capture. |
| 6 | "`models.py:1539-1567` describes absolute paths" | still true | Low-priority documentation mismatch: `src/superclaude/cli/swarm/models.py:1552-1555` still calls the event-log files `event-log.*`; the working filenames are `execution-log.*` in `reduce.py:654-655` and `commands.py:131-132`. This is adjacent documentation, not an unimplemented acceptance criterion and not changed here. |

Metrics and limits: automatic discovery considers a fixed set of four sibling paths, using one shared path for fresh and resumed callers. No unbounded directory scan was added to the inspected reducer. This is a static performance observation, not a benchmark. No current runtime failure, fresh pass count, production-impact measurement, or whole-repository security conclusion is established.

Recommendation: verify the existing focused swarm acceptance tests before reconciling the issue's status. Do not repeat the merged implementation or alter marker policy, raw-file retention, output filenames, or dataclass defaults. Remaining verification is estimated at 2 hours; the old medium implementation estimate no longer describes the current code.

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| [#1265](https://github.com/IronbellyOrg/IronClaude/pull/1265) | fix(swarm): populate saved references at shared reduction boundary | `src/superclaude/cli/swarm/reduce.py`; five swarm test files; `tests/cli/reflect/test_ensemble_stub_integration.py` | Direct repair. Merge `b97628535fc8e0ae9f2af606492ebf5e09dcacc1` is an ancestor of fetched integration. The full paginated file inventory has seven non-task files; both scout repair/formatting commits belong to this PR. |
| [#1308](https://github.com/IronbellyOrg/IronClaude/pull/1308) | fix(reflect): small type-annotation follow-up to #1265 | `tests/cli/reflect/test_ensemble_stub_integration.py` | Type-only test follow-up. The saved-reference test at lines 177-217 checks the shared reducer's reflect consumer with present/absent sibling files and preserves the separate completion marker. |
| [#1251](https://github.com/IronbellyOrg/IronClaude/pull/1251) | docs(swarm): clarify bare review checksum contracts | `src/superclaude/cli/swarm/recipes/bare_review_v1.py` | Adjacent recipe documentation, not a later regression in ordinary reference capture. |
| [#1148](https://github.com/IronbellyOrg/IronClaude/pull/1148) | test(swarm): retain genuine detached-child output regression | `tests/swarm/test_tmux_detached.py`; retained historical bundle | Evidence of the older behavior and a separate output-delivery regression, not a missing implementation after #1265. |

Discovery result: `git ls-tree` confirms the swarm package and tests remain on integration, and its CLI entry point still imports and registers swarm. The issue must not be described as obsolete because swarm was deleted. Its concrete defect and missing-test claims are superseded by the merged repair instead.

Inventory limits: all 192 scout PR records and 9,804 listed changed-file entries were classified; 159 merges follow exact issue creation. Fifty file lists were capped at 100 entries. The decisive #1265 connection was expanded completely, #1308 was read directly, and scoped Git history over swarm and the adjacent reflect source/test cross-checked implementation changes. The unexpanded remainder is not claimed complete. A direct Read of the one-line scout JSON failed its size limit; bounded isolated UV parsing succeeded. No missing source was replaced with a placeholder.

No tests, lint, sync checks, builds, or live model runs were performed. Existing tests were read, not passed in this run. Runtime acceptance remains unverified; the smaller remaining task is verification of merged work, not another repair.

<!-- sc:issue:accuracy-check -->

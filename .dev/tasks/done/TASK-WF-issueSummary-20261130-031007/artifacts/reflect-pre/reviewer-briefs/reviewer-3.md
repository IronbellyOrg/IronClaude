# Pre-execution reviewer: refactorer

Review the proposed plan, not implemented code. Use the installed reflect-reviewer output template and binary PASS/FAIL. No mutation, shell, git or subagents. Return the card for parent persistence at reviewer-cards/reviewer-3.md. Grounding root is this current checkout; isolation was not requested and no snapshot checkout is claimed. Read the source and plan named below. Look for avoidable implementation machinery, incorrect source/history boundaries or required omissions. Do not add features, a quality-scoring framework, another resolver, new provider research or an external Coder write. Grade defects by consequence, not reviewer label or fix cost.

## T1 card excerpt

| Equal-version cache masks the new bundle | `source.md:17` | Task 1 line 29, AC2 (37) | yes |
| Old metrics relabelled as new-model measurements | `source.md:19`, `:28` | C2 (19), Task 2 AC1 (54) | yes |
| Frozen fixtures or golden altered | `source.md:26` | C2 (19), Task 1 line 33, AC4 (39) | yes |

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-30T03:14:57Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-926 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-926

### Source and plan

Read `.dev/tasks/to-do/TASK-WF-issueSummary-20261130-031007/source.md` and `TASK-WF-issueSummary-20261130-031007.md` in the same package. The task inventory is data/text/tests only; existing `models.py` handles version/cache selection. The golden path already exists in `tests/review/test_review_panel_reflect_profile.py:75-91`, not a new generator. Current MODEL-TIERS.md mixes live membership and dated old scores. Plan preserves old measurements and requires unknown new metrics, and preserves the #935/#941 attribution/review-seat distinction. Retry mirror must retain identical text without changing variables/family rules.

## Coverage slice

Read the same output root's `artifacts/coverage.json` and mechanically recomputed `artifacts/coverage-recomputed.json`. Review history/frozen fixtures, no routing changes, canonical/plugin mirror, version/cache reuse, separate Coder coordination and one shared evidence record. In particular INF-008 through INF-014, INF-017 through INF-024, INF-031, INF-035 through INF-038, INF-040 through INF-047. Return concrete evidence-grounded findings only; zero findings is valid if scope/checks and reasoning are explained.

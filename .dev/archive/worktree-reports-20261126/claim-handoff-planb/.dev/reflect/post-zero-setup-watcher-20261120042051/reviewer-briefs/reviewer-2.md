# Reviewer brief (UC-2 post-execution deviation audit)

You audit completed work. You are read-only: use Read, Grep, Glob and codegraph only. Audit ONLY the files named here; do not run commands.

## What was built
The zero-setup issue watcher (plan of 28 tasks) plus a follow-up removal pass (R36, Task "T1" of a second run). The work is UNCOMMITTED in the worktree /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb on branch ironbelly/issue-watcher-zero-setup-plan.

## Sources
- Tasklist (the 28 tasks, acceptance criteria, Constraints): /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/tasks/done/TASK-WF-requirements-20261119-143917-2/TASK-WF-requirements-20261119-143917-2.md
- Ledger of the 28 tasks (per-task evidence): /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/tasks/done/TASK-WF-requirements-20261119-143917-2/progress.md ; per-task notes and reviews: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/tasks/done/TASK-WF-requirements-20261119-143917-2/artifacts/retries/T<id>/
- Requirements (owner decisions R1 to R36): /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md
- R36 amendment (withdraws R31, removes the void-on-change rule): /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/releases/backlog/issue-watcher-zero-setup/amendment-r36-withdraw-r31.md ; its ledger: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/implement/apply-owner-decision-r36-223ffc4c/progress.md
- The diff of everything (12359 lines, 91 files, untracked files included, .dev/tasks .dev/implement .dev/releases excluded): /tmp/zero-setup-post.diff . Read it in ranges; the live files are in /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb.

## Grounding hunks
### Codegraph run state
index_state: fresh  checked_at: 2026-11-20T04:01:20Z  worktree_root: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb  projectPath: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb
(Call codegraph only when index_state is fresh; confirm every result with Read before citing it. Rows about files changed in this run are leads, not citations.)
### Verification results (produced by the orchestrator, not by you)
- ruff check src tests: exit 0, All checks passed
- pytest tests/issue_watch tests/issue_pipeline tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_launch_level_observations.py tests/skills/test_worker_contract.py tests/docs: 4281 passed, 12 skipped, exit 0
- Earlier full run of tests/issue_watch tests/issue_pipeline tests/hooks tests/skills tests/commands tests/docs: 10656 passed, 15 skipped
- The 12 skips are in tests/hooks/test_launch_level_observations.py (the closed ship gate keeps them skipped by design)
### Known facts (do not re-report as defects)
- Ship gate is closed on purpose: GOVERNED_LEVELS_ALLOWED = False in src/superclaude/cli/issue_watch/launch.py; only Pipeline None launches.
- R36 withdrew R31: value_changed_after and the value-time reads were removed on purpose; an approval still counts after a later Status or Pipeline change.
- source.md inside the tasklist package is pinned and still has old label wording by design.

## Deviation taxonomy (classify every divergence between the tasklist and the work)
authorized (explicitly approved scope addition) | necessary (forced by a constraint, documented inline) | drift (silent change not in the tasklist, no rationale, contradicts no criterion) | regression (contradicts an acceptance criterion, a Constraint or a previously passing test). Precedence: regression > drift > necessary > authorized. A finding you cannot tag Grounded (real path:line you Read) must be tagged [INFERRED] or dropped. If evidence is insufficient to classify, put it under "Grounding gaps" instead of inventing a class.

## Output (return as your final message, plain markdown, this exact shape)
```
# Reviewer card <N> (<persona>)
reviewer_model_class: <your class>
self_reported_confidence: <0-1>
## Per-task verdicts
T1..T28 plus R36 pass: one line each: `T<id> | met|partially|unmet | deviation_class or none | path:line evidence`
## Deviations
one entry each: path:line | class | rationale | default remediation
## Grounding gaps
## Notes
```
Every path:line must be one you Read in this review.

## Your persona
qa. Your lens: tests and behaviour. Check that the tests really assert the acceptance criteria (not just run), that new modules (dispatch.py, first_run.py, generate.py, repo_init.py, complete.py, defaults.py, repos.py) have failure-path tests, and that nothing that passed before is now silently weakened (look at deleted and edited tests in the diff, especially the R36 removal). Check the loop lock, rate wait, dry run and approval-field read for logic defects.

# Summary: #751 [BUG] The issue watcher never retries a failed first run, so the label, state and enabled flag stay manual

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/751
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`; one bounded issue-watcher setup area, over 4 and up to 16 hours, with existing security boundaries preserved rather than redesigned)
- Effort estimate: 8 hours
- spec-route: design — Medium, with a stated acceptance criterion: after a missing worktree appears, a later sweep completes first-run setup automatically while intentionally disabled projects and dry runs remain unchanged.

## What the issue asks for

Make the watcher retry unfinished automatic setup on a later sweep instead of leaving a generated project configuration disabled forever after its first check fails. The concrete acceptance case is to generate a configuration before its Coordinator worktree exists, observe `worktree_invalid`, create a valid matching worktree, and let the next sweep create the trigger label and initialize the store and lock without manual commands. Recovery must use the existing first-run setup path, leave deliberately disabled projects disabled, preserve existing state, and make no writes during a dispatcher dry run. The accuracy check found the defect still present; the exact historical workspace actions and timestamps were not independently reproduced.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_watch/dispatch.py` | `run_sweep` invokes `first_run` only after generating a missing config; existing disabled configs become `not_enabled`. `_precheck` reads the label state and does not create it. Retry eligibility must happen without defeating the intentional-disable or dry-run rules. |
| `src/superclaude/cli/issue_watch/first_run.py` | Checks config/worktree, ensures the trigger label, initializes state, runs dry-run/lock/restart checks, writes the first-run report and enables only on success. Already-enabled configs return immediately. This is the setup path to reuse. |
| `src/superclaude/cli/issue_watch/generate.py` | Generates disabled configs with explicit per-repo state and Coordinator worktree paths. Relevant if the design needs durable evidence that setup is unfinished; the exact eligibility representation is Not known yet. |
| `src/superclaude/cli/issue_watch/repo_init.py` | Owns trigger-label creation; ordinary loop checks use its read-only label lookup. Today's approval mechanism is an Approved field, not the historical approval-label wording in R11. Do not add GitHub writes directly to the loop or cycle. |
| `src/superclaude/cli/issue_watch/record.py` | `init_state` creates the private state directory, lock and dispatch store, refuses existing lock/store files, and must not reset existing launch history or its creation time. Missing locks produce `lock_missing`. |
| `src/superclaude/cli/issue_watch/cycle.py` | `validate_setup` rejects missing worktrees; `run_cycle` propagates lock errors. The first-run checker uses dry-run cycles from this module. |
| `src/superclaude/cli/issue_watch/cli.py` and `audit.py` | Expose the manual `init-state` workaround and define reason/exit mappings, including `lock_missing` → 6 and `cycle_complete` → 0. They are context, not necessarily files needing a change. |
| `tests/issue_watch/test_dispatch.py` | Existing generation-order and disabled-config tests are the starting point for the failed-first-run → later-sweep recovery case, repeated failure, deliberate disablement and dispatcher dry-run coverage. |
| `tests/issue_watch/test_first_run.py` | Already covers missing-worktree failure, successful initialization, enabled idempotency and preservation of existing state. Extend for safe retries and incomplete setup as required by the design. |
| `tests/issue_watch/test_security_invariants.py` | Keeps the existing GitHub-write boundary: label creation stays in `repo_init`, not the ordinary cycle or dispatcher. Uses scripted fake dependencies rather than real GitHub/Orca. |
| `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` | R7 asks for automatic initial checks/state/shadow run; R11 covers per-project label initialization; R18/R28 explain first-run enablement, lock and restart checks. This issue concerns the trigger label only. |
| GitHub #450 and #717 | Related rollout and future-feature work, respectively; neither is the specific failed-first-run retry fix. |

The 8-hour estimate allows approximately 2 hours to define safe retry eligibility, 2 hours for the bounded implementation, 3 hours for recovery/failure/disabled/dry-run/state-preservation tests, and 1 hour for regression checks. No coordinator lifecycle redesign, approval-mechanism change, new scheduler or broader rollout is requested. An unresolved design point is how to distinguish an unfinished generated configuration from a project someone intentionally disabled; indiscriminately calling first_run for every disabled config is not sufficient.

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

Evidence and merged-PR relevance are recorded in [accuracy-check.md](accuracy-check.md). The inspected checkout is `0dd726d181a15e4cb2c0cf9e4b9fb0ed0f91cfe6`; after fetching origin, `origin/master` is `5bae2f9c35b544c8a76e0e323ff852b5f8b97d72`, with only an unrelated architecture glossary change between them. Codegraph and Auggie tools were unavailable, so this check used Grep, Glob, Read and read-only GitHub/git inspection. No tests or live initialization were run; test success and live recovery remain unverified.

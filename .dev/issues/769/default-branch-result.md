# Default branch change: result (issue 769 follow-up)

## Outcome
Done. PR https://github.com/IronbellyOrg/IronClaude/pull/824 (base `integration`, head `fix/default-branch-integration`, two commits) is open, not merged. Both reviewers (Augment, Codex) are clean on the final head 709266609, CI is green (6 checks), the PR is mergeable. Targets `IronbellyOrg/IronClaude` only; `origin` and `gh repo view` both showed the fork (default branch `integration`).

## What changed
- Safety: `launch-level-pre-push.sh` (src and the committed plugin mirror, byte-identical; no generator exists, `build_superclaude_plugin.py` writes `dist/` only) now protects `refs/heads/integration`. Hook version 1 -> 2, sha256 pin re-pinned in `tests/cli/test_install_hooks.py`, `L2_VERSION_LINE` and the installer self-test refusal loop updated in `orca_worktree.py`.
- Tests: the real L2 tests are in `tests/hooks/test_launch_level_pre_push.py` (not `test_launch_level_guard.py`, which covers the separate L1 guard). `BRANCHES` now includes `integration` and the fixture remote seeds it; existing tests already prove a feature-branch push stays allowed.
- `reflect/config.py`: `_DEFAULT_BASE_BRANCH = "integration"` (no default-branch helper exists; readers and tests mock git, none read the value).
- `CLAUDE.md`: fallback `--base integration`, pre-PR check 2 (`git log HEAD..origin/integration`, works with no local `integration`; fix from Augment review), worktree example `origin/integration`, Git Workflow step 1. `.github/PULL_REQUEST_TEMPLATE.md` line 23.
- New test `tests/core/test_default_branch_agreement.py`; fails when any one of the four sources is changed (checked by mutation).

## Tests run
- Targeted: tests/hooks (first run: 12 failures because the fixture remote lacked `integration`, fixed), tests/core + tests/pr_submit 2353 passed, tests/cli/reflect 361 passed, hook-pin/installer tests 440 passed.
- Full `uv run pytest`: 25142 passed, 2 failed: `tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval` and `::test_ruff_passes_on_real_adapter_module` ("No module named ruff": `python -m ruff` is not installed in this venv). Not caused by this change; not re-run on a clean baseline (UNVERIFIED there). `make lint` passes. `make sync-dev` and `make verify-sync` pass; no `.claude/` path staged.

## Deviations and honest notes
- The branch was renamed from the checkout's `ironbelly/fix-default-branch-integration` to `fix/default-branch-integration` (`git branch -m`; no worktree created).
- The advisory `/sc:reflect --mode pre` step of `/sc:workflow` was not run (cost, and its Tier 2 rotation can select an Opus class, which was forbidden); recorded as `reflect_status: skipped` in the package contract.
- The plan text claimed the installer replaces an installed hook when its version line differs. That is wrong: a stale version-1 hook is reported as a conflict and a person removes it (docs/designs/sc-issue-launch-level-hook.md). Stated as a risk in the PR body. The plan was not edited (immutable after the first task start).
- Task package archived at `.dev/tasks/done/TASK-WF-makeTheRepoAgree-20261124-221427/` and staged.

## Follow-ups
- L1 command guard `launch-level-guard.sh` (lines 59, 736) still lists only master and main as PROTECTED.
- Release tooling still assumes master (`/sc:post-release`, `release-procedure.md`); `docs/designs/sc-issue-launch-level-hook.md` still quotes version 1 and two refs.
- Existing installed version-1 pre-push hooks need the manual `rm` before the new hook installs.
- The two ruff tests fail where `python -m ruff` is missing.

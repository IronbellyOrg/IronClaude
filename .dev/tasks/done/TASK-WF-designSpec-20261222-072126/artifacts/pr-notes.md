# Pull-request notes for issue 1392

## Measured diff size

`git diff --numstat HEAD -- src tests CLAUDE.md` plus the new untracked `tests/identity/test_no_typed_names.py`, nothing under `.claude/` or `.dev/`:

| Path | Added | Deleted |
|---|---|---|
| CLAUDE.md | 3 | 3 |
| src/superclaude/cli/reflect/config.py | 32 | 14 |
| src/superclaude/commands/auggie-review.md | 2 | 2 |
| src/superclaude/commands/impact.md | 1 | 1 |
| src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md | 1 | 1 |
| src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md | 2 | 2 |
| tests/cli/reflect/test_base_precedence.py | 110 | 8 |
| tests/cli/reflect/test_cli_smoke.py | 17 | 6 |
| tests/core/test_default_branch_agreement.py | 25 | 5 |
| tests/skills/test_issue_protocol.py | 3 | 1 |
| tests/skills/test_launch_prompt_handoff.py | 3 | 2 |
| tests/skills/test_worker_contract.py | 1 | 1 |
| tests/identity/test_no_typed_names.py (new) | 123 | 0 |
| **Total** | **323** | **46** |

Added plus deleted is 369, over the 300-line budget by 69. The tests were already compressed by parameterizing (the precedence tests from 143 to 118 changed lines, the scan test from 161 to 123 lines), and no scope was cut. The split that would bring it under 300: the scan test (123 lines, Task 10) with its allowlist moves to a second pull request; Tasks 1 to 9 and 11 are 246 changed lines. The owner decides whether to split.

## Changed paths

Source: `CLAUDE.md` (lines 128, 132 and 135 only; 18836 bytes, under the 18846 ceiling), `src/superclaude/cli/reflect/config.py`, `src/superclaude/commands/auggie-review.md`, `src/superclaude/commands/impact.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md` (line 5 only), `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (lines 20 and 55 only). Tests: the files listed in the table above. No `.github/` file, no safety-floor file, no `src/superclaude/cli/issue_watch/defaults.py`, no evaluation fixture, no `src/superclaude/core/WORKER-CONTRACT.md` and no `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` changed. The work is independent of the GitHub-file and safety-floor slices, and nothing creates or depends on a staging branch. No `plugins/superclaude/` copy of `merge-gate.md`, `auggie-review.md`, `impact.md` or `launch-prompt.md` exists, so nothing was mirrored.

## Owner answers used (2026-12-22, relayed by the coordinator with the plan approval ap-1392-plan-797fbff9f609)

- OD-1 yes: `tests/cli/reflect/test_cli_smoke.py` changed (3 git calls instead of 2, merge-base argument checked).
- OD-2 yes: both pins changed with the launch prompt wording: the whole-file digest of `launch-prompt.md` in `tests/skills/test_issue_protocol.py` (new `df335706ca1b67df024ad069b0644bed37a8f1ae2461ac041c43112c28adbd32`, previous `05140e0297f7d9c1703d0061990be697a33e70cbce44604c65fe952de13bf4b6`) and the exact-text key in `tests/skills/test_worker_contract.py` (line 4606, the new line 55 text). The pull request body names both pins.
- OD-3 no: `CLAUDE.md` lines 67, 73 and 158 to 159 stay unchanged (hash-pinned). The owner wrote "CLAUDE.md stays unchanged"; the plan's default for OD-3 also converts lines 128, 132 and 135 (Task 3, no byte growth), which is what was done. If the owner meant no `CLAUDE.md` edit at all, revert those three lines.
- OD-4 no: `worker-brief.txt` and `WORKER-CONTRACT.md` stay; the brief conversion is incomplete, so the pull request says `Refs`, not `Fixes`. The coordinator raises the contract change with the owner separately.

## Stated limits

- The bare local development branch name can be stale, as it is today.
- A project with no roles file now gets `base-unresolved:` on reflect's default path (pass `--base <ref>` or set `start_commit`).
- Unquoted prose such as "never on master or main" is not detected by the scan.
- `docs/testing/master-51f0c9a1/user/D09-reflect.md` (lines 45, 62, 593, 596) and `docs/guides/reflect-cli-tools-guide.md` (line 127) still quote the old default and its error; for a follow-up issue.
- `GIT_DIR` set without `GIT_WORK_TREE` fails closed.
- An invalid `staging` or `release` value in the roles file also blocks reflect's default path.
- The first archive-gate review (FINAL) returned `issues` for a comment in `tests/cli/reflect/test_cli_smoke.py` that still said "total call_count == 2"; the comment was corrected, the test file was formatted (CI runs `ruff format --check src/ tests/`, which the plan's gate list did not name), Task 7 was re-reviewed and the FINAL review was run again.
- The launch-prompt lines 20 and 55 no longer name `master` or `main`; the hook floor (`launch-level-pre-push.sh`) still blocks them.
- Follow-up from the plan review: the Task 11 pytest list is the plan's list, not the issue's exact command; both lists were run (see the gate output).

## Regression gate

Output summary: `.dev/issues/1392/gate-output.md`. `make test`: 5 failed, 44979 passed; the 5 failures were environmental (no `ruff` in the worktree `.venv`, 178 scripts at mode 700 instead of 755) and pass after `uv sync --extra dev` and `chmod 755`. `make lint`, `make verify-sync`, `git diff --check` and `uv run ruff format --check src/ tests/` pass.

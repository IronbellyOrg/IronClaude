# Reflect report: zero-setup issue watcher plus R36 removal (UC-2, post-execution)

mode: post | tier reached: 2 (rule 4: 91 files, many areas) | status: partial | calibrated confidence: 0.90 (base card; cards 0.70, 0.80, 0.90) | convergence: 0.895 (17 of 19 diff points) | citations: 195 re-read, 0 dropped (zero-drop flagged as suspect, see artifacts/evidence-validation.md) | promotion: skipped (--no-promote)

Inputs: diff /tmp/zero-setup-post.diff (12359 lines, 91 files, uncommitted worktree); tasklist .dev/tasks/done/TASK-WF-requirements-20261119-143917-2/TASK-WF-requirements-20261119-143917-2.md. Verification run: ruff clean; 4281 tests passed, 12 skipped (scoped); earlier full run 10656 passed, 15 skipped.

Deviation counts: authorized 0, necessary 1, drift 9 (2 Medium, 7 Notes), regression 3 (2 blocking, 1 Medium). The full register with citations is adversarial/merged-verdict.md (the merged verdict card). Per-task verdicts are in the same file.

## Blocking findings (both fail closed; neither is a Safety finding)
1. The machine's own watcher config no longer loads. /home/coder/.config/superclaude/issue-watch.json:6 has `labels.approval: issue-watch:approved`; the loader (cycle.py:251-254) rejects it. `superclaude issue-watch check-config` exits 2 (run by the orchestrator, 2026-11-20). Plan Task 16 said the hand-written config stays valid. Fix: remove the key from that file.
2. The runbook still teaches label approval. docs/designs/issue-watcher-setup.md:77, :94, :176, :182, :574, :721 and docs/designs/issue-watcher.md:138 give `labels.approval` the old label and tell approvers to add it; line 721 says the manual fallback "remains valid". It does not. Fix: rewrite sections 2, 5, 6 and 13 for the `Approved` field.

## Other findings
- Regression, Medium-High: a child killed by a signal bypasses the store check (runner.py:122-129, dispatch.py:318 and :447-450), so a second launch can follow in the same sweep. Needs a test with a negative exit code.
- Drift, Medium (owner question): the 270 s loop cap only stops starting children; setup and pre-checks are unbounded and each child gets 255 s (dispatch.py:398, :316), so a sweep can run about 525 s. The next tick is skipped by the locks, so nothing launches twice.
- Drift, Medium (narrow): fractional-second sweep start versus whole-second stored times (dispatch.py:229, :359; record.py:292).
- Notes: T9 warning suppressed for an excluded account; T11 test cannot exercise the agent's spec judgment; requirements R11 row and a ledger path stale; run-all exit 1 outside the plan; launch-prompt.md header says "Four blocks"; unrelated untracked files in the diff; reuse misses; five advisory gaps (outcome value in result file ignored, repo-name path check, missing O_NOFOLLOW on two temp files, approval field name configurable in one place only, chmod on an existing folder).

## What held up
R36 removal is complete (no value-time code or tests left; the keep list is intact). The ship gate is closed. github.py stays read-only; the only GitHub writers are complete.py and repo_init.py; subprocess only in runner.py. The guard and its plugin mirror are identical at version 2.

## Grounding gaps and limits
See artifacts/grounding-gaps.yaml. Test bodies were mostly not read; T4, T6, T15 and T22 are reported unverified, not met. A separate Tier-1 card was not produced (deterministic escalation). The calibrator class collided with reviewer 3 (calibrator_diversity degraded); all reviewers are Anthropic models (single vendor); the invariant probe and the full 30-criterion rubric were skipped at depth quick; the executor class is unknown. The reviewer worktree was live, not a snapshot.

Remediation was not requested (--remediate absent). Nothing was changed, committed or promoted.

## Resolution log (2026-11-20, after the rebase onto origin/master)
- Finding 1 (host config): the `labels.approval` line was removed from /home/coder/.config/superclaude/issue-watch.json (backup next to it). `check-config` now passes the config load and stops at `worktree_invalid` (the old `.../IronClaude/issue-watch` path does not exist; the requirements row R10 already says the `Coordinator` worktree is not created yet).
- Finding 2 (runbook): docs/designs/issue-watcher-setup.md sections 2 to 6, 13, 14 and 17 and the config table of docs/designs/issue-watcher.md now describe approval as the `Approved` field.
- Finding 3 (signal-killed child): dispatch.py now treats a negative return code like a timeout (`child_signal`); two tests added.
- Not changed: finding 4 (270 s cap, owner question) and the fractional-second note.

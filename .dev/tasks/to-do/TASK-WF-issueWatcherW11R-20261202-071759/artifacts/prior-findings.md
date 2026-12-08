# Merged findings card: scoped re-review of the regenerated W11R plan

Plan: /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/TASK-WF-issueWatcherW11R-20261202-065326.md
Spec: /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/source.md
Cards merged: reviewer-cards/reviewer-1.md (analyzer, sonnet), reviewer-2.md (qa, haiku), reviewer-3.md (refactorer, opus), all in /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/reflect/pre-issueWatcherW11R-20261202065600/
Merge method: orchestrator merge by hand, NOT the sc-adversarial pipeline. Reason: the three cards agree on every verdict (six prior blockers B1-B6 resolved by all three; one new blocking finding raised by all three with the same evidence); there was no disagreement to debate. This is a degraded merge and the contract says so.

Tally: Blocking 1, Medium 0, Note 4 (5 merged findings).

## Prior blockers

B1 to B6: resolved (all three reviewers).

## Blocking

| ID | Claim | Citations | Consequence | Raised by |
|----|-------|-----------|-------------|-----------|
| N-01 | Task 9's replay dry-run step sets `would_launch = n` and `would_retry` but not `self.halt`, so `_candidates` goes on to an eligible fresh issue; the dry-run `_launch` then overwrites `would_launch` and appends to `shadow_launches`; the new `_commit_shadow` early return drops that candidate's record. | plan Task 9 (plan line 123 and acceptance line 130); cycle.py:854-856, :874-875, :1264-1270, :1403-1419; source.md:146, :165, :177 | The dry-run acceptance can fail its own check when a fresh issue coexists with the retry; summary shows the wrong issue. Grade (a) Decision. Fix: set `self.halt = True` in the replay dry-run step (as a dry-run candidate launch does) and add a mixed case (retryable N plus eligible fresh M, assert `would_launch == N` and `shadow_launches` empty). | R1 F1, R2 F1, R3 F1 |

## Note

| ID | Claim | Citations | Raised by |
|----|-------|-----------|-----------|
| N-02 | Task 4 says leave unchanged "any `entries` that is not a dict"; the named damaged input has no `entries` key at all: wording should read "missing or not a dict". | plan:62, :67; test_cycle.py:1690 | R3 F2 |
| N-03 | Task 9 cites `_commit_shadow` as cycle.py:1407-1419; the function starts at cycle.py:1403. | cycle.py:1403 | R3 F3 |
| N-04 | The early return in `_commit_shadow` also skips the `shadow_reset` write; a corrupt shadow file warning repeats while a retry is due. Fits the no-shadow-write rule. source.md:177 still cites cli.py:140-143 (real: cli.py:147-148). | cycle.py:1408, :765-766; cli.py:147-148 | R1 F2, F3 |
| N-05 | The coverage matrix dropped inferred row INF-024 (the damaged-store requirement) because its quote did not match line 452 verbatim, so no retained row inventories it; Task 4 carries it in substance. | artifacts/coverage-matrix.json; source.md:452 | R2 F2 |

## Not verified by anyone

Tests were not run; reply shapes of Orca are UNVERIFIED in the source itself.

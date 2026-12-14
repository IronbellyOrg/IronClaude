# Evidence behind the 2026-11-26 recommendations on the open decisions

Read 2026-11-26 from origin/integration, GitHub and the gateway. Names only; no host, key or token is recorded.

## D-24 Muse model identity check (read-only, one tiny message per model)
- The gateway echoes the asked model name in every reply, so that field proves nothing.
- muse-wonder-1.0: "I am Muse Wonder, made by Meta."
- muse-spark-1.3: "I am Muse Spark, built by Meta."
- muse-wonder-full-1.0: "I am Muse Wonder, an AI assistant created by Muse."
- muse-ember-1.0: "I am Muse Ember, made by Anthropic." (answered only with a 3,000 token limit; it thinks first and used about 600 output tokens)
- The earlier evaluation answer "muse-wonder-1.0 answered as gpt-6.1-terra" did not repeat on one probe.
- The gateway's /model/info returned 404, so the real routing could not be read. Self-reports are not proof.

## D-20 issue 523 (muse-ember-1.0 as a Tier 4 model)
- Closed COMPLETED by the owner's login at 2026-11-24T15:55:26Z, no comment, no linked PR (issue timeline).
- Four issues closed COMPLETED in 82 seconds: 501 (15:54:05Z), 421 (15:54:39Z), 387 (15:55:10Z), 523 (15:55:26Z). Issue 470 closed NOT_PLANNED at 14:54:34Z.
- The backlog review of the same day (11:26Z) said still-relevant, P2, Simple/S.
- src/superclaude/skills/ccsession-tag/ccsession-models.json on integration still lists tier 4 as T4Model01 to T4Model03. muse-ember-1.0 exists only as review-panel seat tier5c in src/superclaude/cli/review/data/review-tiers.default.json (PR 623, the wonsol panel).

## D-03 and D-10 evaluation branch (ironbelly/eval-tasklist-review-panel)
- 34 commits ahead of integration, 4 existed only on this machine (2026-11-16): Recipe Ledger freeze, hold-out ground truth, debate of cuts, frozen hold-out comparison.
- Hold-out result: Recipe Ledger NOT adopted (failed time, effect, consistency, non-regression; passed precision and one more check; a strict format reading would fail 46 percent of its reports).
- 12,643 files changed, 600,962 lines added, all under .dev/. Trial merge into integration: no conflicts. One link to a private repository found and removed. Pull request 873.

## D-12 shadow-runs branch
- 13 files differ from integration; all 10 files present on integration were changed again later there; the blockerStage3 package is on integration (139 files).
- The three answer packets were searched in 308 refs, all Claude session and subagent logs, the paste cache, Orca config and the worktree archives. Only the routing table and sections 1 and 7 exist (paste of 2026-11-16, /home/coder/.claude/paste-cache/41cef70c356afd5a.txt).
- Issue 549 comments of 2026-11-14 and 2026-11-15 hold the owner approvals (shared core, thin modules, finish and push both worktrees, new unification worktree).
- The research report itself (Q-40 row) still asks the owner whether to accept "thin shared contract with per-module engines" as the reading of "one core". The approval only fixes the wording.

## D-14 issue 520
- Body said PR 519 was open; PR 519 merged 2026-11-12. Corrected in four places on 2026-11-26. Copies: .dev/archive/issue-bodies-20261126/520-before.md and 520-after.md.

## D-04 local branch
- ironbelly/issue-394-launch-level-hook (tip e6febfa2f7770ef8f8b3f845a89a1ee3e8342e9d): 201 files touched, 0 differ from the squash commit 3b344dd4e. Deleted.

## D-51 Q22
- src/superclaude/cli/observe/export.py defines SNAPSHOT_NAME = "snapshot.json" (the writer). No reader found in src by one search.

# Reflect report (UC-1, pre-execution): issue watcher W11R plan

Run: pre-issueWatcherW11R-20261202063418. Date: 2026-12-02. Engine: legacy Tier 2.
Plan: /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844/TASK-WF-issueWatcherW11R-20261202-062844.md
Spec: /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844/source.md

## Verdict

FAIL: 6 blocking findings, 9 Medium, 1 Note (16 merged findings, none refuted). The plan's structure is sound (13 tasks, acyclic order, real files and line ranges), but six statements in it would make an acceptance check unsatisfiable, omit a spec-named deliverable, or act outside the declared scope.

## Tier path

- Tier 1 card: /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/reflect/pre-issueWatcherW11R-20261202063418/t1-card.md. Self confidence 0.78, blind calibration 0.58.
- Tier 2 forced by: calibrated confidence below threshold and `coverage_degraded: parsed-sparse` (parsed 6 of which 4 matched; inferred 18; union 24 with 18 matched = 0.75; S_dev_density 0.25). Tier decision file: tier_decision.yaml.
- Reviewers (briefs under reviewer-briefs/, cards under reviewer-cards/): analyzer on sonnet, qa on haiku, refactorer on opus.
- Calibration of reviewer cards: card 2 scored 0.67; the calibrators for cards 1 and 3 returned no number (they asked for a rubric), so those two have no calibrated score. Not hidden: weight of cards 1 and 3 rests on the evidence check, not on calibration.

## Blocking findings (to repair)

| ID | What | Where |
|---|---|---|
| M-01 | Replay dry run sets `would_launch`; `_commit_shadow` then saves the shadow file, so Task 9's unchanged-bytes check cannot pass | cycle.py:1407-1419; plan:128 |
| M-02 | Acceptance says dry run prints "would retry"; nothing prints it (`would_launch: N`) | cli.py:147-148; plan:128 |
| M-03 | Tasks 12 and 13 edit docs without the owner approval the source requires | source.md:379; plan:157-177 |
| M-04 | Schema 2 to 3 migration has no rule for a damaged store, so it crashes (exit 1) instead of `store_invalid` (exit 6) | record.py:272-274, :399-400; test_cycle.py:1690; test_no_text.py:692 |
| M-05 | Task 3 requires dispatch.json byte-identical across a cycle, but a normal cycle updates considered and completed times | cycle.py:1391-1400; plan:54 |
| M-06 | Spec-named tests missing from acceptance (deadline rollback, day-cap, lease expiry, reply envelopes, no-relaunch, `test_security_invariants.py`) | source.md:346-354; plan:87-91, :123-129 |

Medium and Note findings (M-07 to M-16) are in /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/reflect/pre-issueWatcherW11R-20261202063418/merged-card.md and are not repaired by the workflow route.

## Evidence gate

Evidence validator re-read 69 citations: 0 dropped. Narrowed: M-06 (plan:127 does list crash-boundary cases), M-13 (only the 75% figure is supported; the mismapping sub-claim is withdrawn), M-14 (owner answer is at plan:23, not plan:20). M-12 kept but unconfirmed (discovery selection not read).

## Degraded components (disclosed)

- Executor class not resolved (anti-self-confirmation weaker).
- Adversarial merge ran in fallback mode: the orchestrating agent did not run separate rebuttal rounds, the invariant probe or the merge step as separate agents; it settled the two open points from its own re-read. Convergence 0.875 is therefore the orchestrator's count.
- Coverage numbers are mechanical string matches with quote-pinned inferred rows; the denominator is the matrix's, not the full spec's.

## Not verified

Orca reply shapes; doc line numbers (Tasks 12, 13); status_report cites; discovery selection for M-12.

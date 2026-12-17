- Added the "Updated 2026-12-03" block at the top | review verdict relevant_but_needs_edit; owner answer on #777 comment of 2026-12-02
- Reworded the ship gate bullet: open since PR 851, GOVERNED_LEVELS_ALLOWED = True | origin/integration:src/superclaude/cli/issue_watch/launch.py:67; PR 851 merged 2026-11-26
- Added a "Pieces added since this issue was filed" list: Implement Status, Ready Status, handoff record, closeout finish rule and plugin copy, worker-stop guard, claim estimator, blocked-by check, ask routing, daily claim cap, stage-claim check | PRs 944, 1066, 968, 1012, 1025, 981, 982, 850, 1111, 1015 (all MERGED, checked with gh pr view); predicates.py:321-327 lists "Ready" in ALLOWED_STATUSES; issue 772 body item (c) for the stage-claim check
- Added a note that the gap review found no map file in the repository (gap 7 stays UNVERIFIED) | .dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md (exists on origin/integration)
- Added that R38 pieces stay unless Clay rules again | origin/integration:.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64; Clay's comment on #777, 2026-12-02
- Marked issues 773, 776, 770, 775, 772, 771, 733 as open; 771 partly merged; 761 and 698 closed; 722 open | gh issue view on each (states checked 2026-12-03)
- Recorded that 773's whole-chain review is folded into 777 | Clay's comment on #777, 2026-12-02
- Replaced open question 1 with the owner's answer; kept questions 2 and 3 open and moved them under "Open decisions for the owner" with options | Clay's comment on #777, 2026-12-02
- Changed base branch from master to integration | CLAUDE.md git workflow; all merged PRs above have base integration
- Added acceptance criteria for the Ready Status and the stage-claim check, and for taking in the 773 review; reworded the last criterion to cover only the questions still open | Clay's comment on #777, 2026-12-02
- Added reading sources: docs/designs/issue-closeout-coordinator-route.md and issue_watch/predicates.py | both exist on origin/integration (checked with git cat-file and git grep)
- Added Related issues: 774 (open, wording overlap, coordinate only), 1078 (open, relay refused as Ruling, current manual step) | gh issue view 774, 1078
- Added the merged-since-filing PR list under Related Issues/PRs | gh pr view on each
- Fix approach steps 1, 3, 4 and 5 updated for the answered question, the new pieces and the cut decision | same evidence as above
not applied: Add a note that the map must treat the owner's go, rulings and approvals as chat or dashboard actions (relay counts) | no repository file or issue text states this rule, so it cannot be verified from the code; only issue 1078 (relay refused as Ruling) is cited as a current manual step. The owner can add it under open decisions if wanted.
not applied: Update the status line for 722 | 722 is still open, so the text already holds; only the state was added.
not applied: Mention PR 1027 as a piece | listed under merged-since-filing for the map; no change to the two-approvals bullet, because the review cites it only as "second-approver rule dropped" and the issue text does not mention that rule.
not applied: PRs 968, 1012 and 1111 were judged by the review from titles and file lists; I checked titles and merge state only, not the full diffs, so the wording for them stays at title level.
open decisions: Question 2, where the map lives (options: new file under docs/designs/, a section in docs/designs/issue-watcher.md, or another place the owner names)
open decisions: Question 3, whether to re-review the map after 773, 776, 770, 775 and 772 are built (options: review after they are built, review once now, or another trigger)
title: keep

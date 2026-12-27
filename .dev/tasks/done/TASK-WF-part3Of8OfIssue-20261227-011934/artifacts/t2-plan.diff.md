# Task 2: the change of plan.md

Command: `git diff -- .dev/eval-workspaces/exp-claim-preflight/plan.md` (against the last commit, e6395fc463fcc727b322241d723774b175b16e9c).
Hunks: 3 (the status paragraph, the new entry under Plan changes, the paragraph of part 2.6).
Lines: 4 added, 2 removed.

```diff
diff --git a/.dev/eval-workspaces/exp-claim-preflight/plan.md b/.dev/eval-workspaces/exp-claim-preflight/plan.md
index 045512b7b1..811d2840b5 100644
--- a/.dev/eval-workspaces/exp-claim-preflight/plan.md
+++ b/.dev/eval-workspaces/exp-claim-preflight/plan.md
@@ -12,7 +12,7 @@ Risks: The experiment may stop early with FAIL if fewer wasted starts are found
 
 ## Status of this plan
 
-The current fingerprint of this plan is the single line of `artifacts/plan.sha256` in the task package `TASK-WF-amendTheFrozenPl-20261226-223033` under `.dev/tasks/`, the package that made the latest change to this plan (the entry of 2026-12-26 below). The last task record of that package's `progress.md` cites that file. The plan was first written from the task package `TASK-WF-subIssue1855Part-20261225-155530`, and that package's `artifacts/plan.sha256` keeps the earlier fingerprint. The sub-issue text says the hash is written into `progress.md` itself. It is not a raw line there, because that ledger accepts only its own record kinds, and any other last line would make it unreadable.
+The current fingerprint of this plan is the single line of `artifacts/plan.sha256` in the task package `TASK-WF-part3Of8OfIssue-20261227-011934` under `.dev/tasks/`, the package that made the latest change to this plan (the entry of 2026-12-27 below). The record of Task 3 in that package's `progress.md` cites that file. The task package `TASK-WF-amendTheFrozenPl-20261226-223033` keeps the fingerprint before this change in its `artifacts/plan.sha256`. The plan was first written from the task package `TASK-WF-subIssue1855Part-20261225-155530`, and that package's `artifacts/plan.sha256` keeps the fingerprint from before the 2026-12-26 change. The sub-issue text says the hash is written into `progress.md` itself. It is not a raw line there, because that ledger accepts only its own record kinds, and any other last line would make it unreadable.
 
 ### Plan changes
 
@@ -40,6 +40,8 @@ Every change made to this plan after the first fingerprint is added to this list
   12. Part 8.4, Block 4: the author of a related pull request is shown. Reason: the layout line did not name the author, although the made-up histories show it and the label questions need it. Plan-faults entry 8.
 
   The comment list that round 1 reads (every issue and pull request comment last updated since 2026-11-04, from which the claim comments are picked) held 8,503 comments on 2026-12-26 at 22:10 UTC and grows by about 570 a day. The collector can read fewer than 20,000 of them (`COMMENT_PAGES = 200` in `collect.py`, 100 comments a page). So round 1 of part 03 (the first real collection) must run by 2027-01-15, or the limit must be raised first, which is a collector change and a new plan change.
+- 2026-12-27, one change, made before any real data was collected. Reason: the coordinator's order for the task plan of part 03 (the first real collection), in these words: "Its plan comes first and must hold the seeded rule for picking the 30 presumed-good claims, frozen before any real collection, and a fresh count of the comment list (limit 20,000, date 2027-01-15)." The fingerprint before this change was sha256 `4195e8ec75df0d511f6330db01c605d738aaf1872c2d294a124251da9eb7b164`; the fingerprint file named in the first paragraph of this section holds the hash of this changed text. No pass number and no pass line changed. `collect.py` changed by one added command, `check-sample`, which reads no GitHub data. The one part:
+  1. Part 2.6, the paragraph on presumed-good claims: it now gives the rule for picking the 30 claims and names the collector command that carries it out. Reason: the check of 30 claims had no rule and no program that picks them.
 
 ## 0. What this is, and the one thing to know first
 
@@ -143,7 +145,7 @@ Two small models from different families read each case: Claude Haiku and GPT 6
 - A label whose saved model id differs from the model id that answered for that reader at the trial is read again.
 - Rejected: letting the person take over a failed reader's seat (the person would then check their own labels); two people (much more human time); two large models (forbidden); one reader (the issue asks for two); any GLM 5.4 seat (forbidden).
 
-To save labelling, a claim is "presumed good" when a pull request from its own `issue-<N>` branch, created after T, merged. Only the rest go to the readers at first. This filter looks at what happened to the claim's own work, not at what side B could see at T, so it does not steer the result toward B. It is checked by reading 30 randomly chosen presumed-good claims. The collector has no command that picks these 30 claims; its `draw` command stops with an error when a presumed-good claim carries a wasted label while any claim is still unread. If even one is labelled wasted, the filter is dropped and every claim is read.
+To save labelling, a claim is "presumed good" when a pull request from its own `issue-<N>` branch, created after T, merged. Only the rest go to the readers at first. This filter looks at what happened to the claim's own work, not at what side B could see at T, so it does not steer the result toward B. It is checked by reading 30 randomly chosen presumed-good claims. The 30 claims are picked by the collector's command `check-sample` from the saved seed (section 4, 1673). The candidates (every claim of the groups "presumed good" and "to be read") are sorted by T and then by issue number, and the seed sets their random order, which is the same order the draw uses. The first 30 presumed-good claims in that order are the check; with 30 or fewer presumed-good claims all are read. The pick uses no label and nothing that happened after the collection. The collector's `draw` command stops with an error when a presumed-good claim carries a wasted label while any claim is still unread. If even one is labelled wasted, the filter is dropped and every claim is read.
 
 The draw of the scored set happens at the end of the labelling deliverable (D4), not at collection time:
 
```

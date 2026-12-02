# Reviewer 3 card (UC-1 plan review)

**persona**: refactorer
**reviewer_model_self_report**: claude-gw-tier1a
**model_class**: opus
**Verdict: FAIL** (F1 and F2 are blocking)

**F1. Blocking (Decision).** Task 7's rule for the wonsol checks leads the executor to edit two test files the plan does not allow, so the plan's own changed-files check fails.
- Plan task: Task 7, plus the allowed-files list in Constraints.
- Task 7 says to relax a check "only when it pins the default's name and nothing else". Two checks meet that rule: `tests/review/test_review_panel.py:360` (`assert pnl.load_panel()["template_id"] == "wonsol"`) and `tests/review/test_review_panel_live7.py:44` (the size checks are on separate lines, 45-47). Neither file is on the allowed list. Task 7's check that `git diff --name-only` lists only allowed files would then fail, which also breaks the 800-line budget report.
- Citations: plan lines 19, 131 and 136; test_review_panel.py:360; test_review_panel_live7.py:44-47.
- Fix: either add the two files to the allowed list, or tell the executor to record "kept" for both and leave them unchanged.

**F2. Blocking (Missing).** The fields Task 5 lists for the ledger that `from_stoprule` returns leave out keys that `capture` and `render_merged_report` read, so Task 5's own acceptance check fails if the list is followed as written.
- Plan task: Task 5 (the acceptance check runs in Task 6).
- The round entry lists n, doc_sha256, verdict, decision and brief_ids, but no `reviewers` list. `capture` reads `rnd["reviewers"]` (ledger.py:380), and `render_merged_report` reads it too (ledger.py:417, 421). Rows have no `confidence` field, which `render_merged_report` prints (ledger.py:435). "members naming reviewer stoprule" does not say each member needs `round`, `fid` and `blocking`; `capture` and `_confidence` read `m["round"]` (ledger.py:383, 89), and `capture` also reads `m["blocking"]` (ledger.py:390).
- Citations: plan lines 97 and 103; ledger.py:89, 380, 383, 390, 417, 421, 435.
- Fix: one round entry with a single `stoprule` reviewer (reviewer_id, block_ok true, report, report_sha256); rows with confidence "single", span and span2 null, and refs empty; members with round, reviewer_id, fid and blocking.

**F3. Medium.** The shortcut in Task 5 (merge_round refuses to continue an imported ledger) is only true for some review numbers.
- Plan tasks: Tasks 5 and 6.
- merge_round only accepts round `len(ledger["rounds"]) + 1` (ledger.py:114-118). The imported ledger has one round numbered `begin.review`, so merge_round always accepts round 2. A review-1 import accepts the real next round (2); a review-3 import refuses round 4 but accepts round 2, which adds a round 2 after round 3. Task 6's test only checks the review-3 case with round 4, so it passes while the general claim is false.
- Citations: plan lines 99 and 118; ledger.py:114-118.

**F4. Medium.** Task 2 says the merged report never prints a null anchor, but it forbids storing citations on ledger rows.
- Plan task: Task 2.
- A blocking row still open from an earlier round is printed from the row itself (`_quote(row['anchor'])`, ledger.py:462), and the row has no citation to fall back on, so it still prints `null`. The same happens for stoprule rows built from a frozen prior with no quote (`final_records` copies `info.get("quote")`, stoprule.py:1325). In a ledger built by `from_stoprule`, every blocking row goes through this path, because `result["_members"]` is empty. Task 2's acceptance test only covers findings reported in the current round (ledger.py:452).
- Citations: plan line 49; ledger.py:445-466; stoprule.py:1316-1331.

**F5. Medium.** The Depends on lines leave Tasks 3 and 4 outside the chain that leads to the final check, and both edit findings.py.
- Plan tasks: Tasks 3, 4 and 7.
- Task 7 owns the whole-change check but depends only on Task 6. Its chain is 6, 5, 2, 1. Tasks 3 and 4 depend only on Task 1. An executor that schedules by Depends on could run Task 7's final check before Tasks 3 and 4 finish, or run Tasks 3 and 4 at the same time against findings.py and the two findings test files.
- Fix: make Task 7 depend on Tasks 3, 4 and 6, and make Task 4 depend on Task 3.
- Citations: plan lines 59, 70 and 129.

**F6. Note.** Task 1 moves `_check_citation` "with its small helpers" but does not say what happens to them in findings_v2.py. `findings_v2.check_finding` keeps using `_one_of` (lines 103, 109, 144, 150, 157, 185, and `channel_of` at 193), so the helper must stay or be imported back. Once the function moves, the imports `PurePosixPath` and `PureWindowsPath` and the helper `_is_int` are unused there; ruff flags the unused imports in Task 7's `make lint`. Citations: findings_v2.py:12, 51-56, 59-81, 103.

**No problems found:** no import cycle (findings.py imports nothing from findings_v2); the alias keeps `cluster.py:65`, `card_convert.py:61` and the import check at `test_review_cluster.py:794` working; no test calls `verify_cmd._check`, `_norm`, `_one_of`, `_is_int` or `ROLES` directly; the other uses of a finding's anchor are only those Task 2 names; Task 5's digest definition matches stoprule's `ledger_text` and the sentinel's `ledger=` value (stoprule.py:170-173, 1541).

**self_confidence: 0.8**
Not checked: issue 520's AC1b, the RP-4 plan on the other branch, and how `label_counts` and the ctl-r1 claim labels compare in Task 6.

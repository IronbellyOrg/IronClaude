# Invariant Re-check against merged-output.md

| ID | Original severity | Status in merged text | Evidence (merged-output.md line or section, quote 15 words max) |
|----|-------------------|-----------------------|----------|
| INV-001 | HIGH | PARTIAL | D1.2 table, lines 26-34: "So a rerun never refuses itself: the same sha resumes". Lock is three-part, line 104. Hole: D2.5 line 83 says steps 1 to 5 are the `check` with no skip for rows 3 and 4, so a rerun after the merge hits `staging_has_unmerged_fixes` (line 88) and `no_new_tree` (line 90). See NEW-001. |
| INV-002 | HIGH | ADDRESSED | Line 338: "it merges only that sha: a fix landing in between fails the merge". Line 332: `RECORD ok commit=<sha>`; D8.7 item 1, line 348. |
| INV-003 | MEDIUM | ADDRESSED | Line 325: "`comment_id` and `result_sha256` bind a row to its evidence comment"; token `row_changed`, line 336. Residual gap is NEW-003. |
| INV-004 | MEDIUM | ADDRESSED | Line 94: "`no_pr_checks`" and "at most 30 minutes for the `Tests` run to list"; owner column P3, line 118. |
| INV-005 | MEDIUM | PARTIAL | Lines 123 and 279: "Risk, not solved here". Open question 8, line 442. Named and put to the owner, but no rule: a one-login run cannot finish a no-go or supersede (line 106) without a second reviewer or bypass. |
| INV-006 | MEDIUM | ADDRESSED | Line 91: "`git ls-remote --tags` does not list it", token `version_already_tagged`; line 101 repeats it. |
| INV-007 | HIGH | ADDRESSED | Line 206: "read against `X`, never the promotion merge commit `M`"; items 2 and 3, lines 208-209 use `<release-tip>..<X>`. |
| INV-008 | MEDIUM | ADDRESSED | D5.1 and D5.2, lines 224-231: one formula, no criteria table. I recomputed 12x3+12x2+6=66, 60/66=90.9, 63/66=95.5: all correct. |
| INV-009 | MEDIUM | ADDRESSED | Line 247: "At most 2 distinct rows ... (counted by row, not comment)"; line 271: "A round is one rerun cycle". |
| INV-010 | MEDIUM | ADDRESSED | Rows Q5 and Q6, lines 176-177, marked head-bound line 162; exact counts line 200 (30 rows, 17 `every`); rerun line 265. I recounted the table: counts agree. |
| INV-011 | MEDIUM | ADDRESSED | Line 106: "Even a candidate with zero fixes needs this PR"; line 277 repeats it with "Its content diff is empty." |
| INV-012 | MEDIUM | ADDRESSED | Line 267: "The list is short on purpose; a path not on it means rerun." Q5 and Q6 always rerun, line 265. The list's claim that only two docs are test-pinned is wrong: see NEW-006. |
| INV-013 | LOW | ADDRESSED | Line 139: "Limit 100 sub-issues per parent ... at most 30 rows"; line 139 ends "A row that could not be filed has no result, which gives INCOMPLETE". |
| INV-014 | MEDIUM | PARTIAL | Line 261: "Q5 reruns on every new head, so a head with red CI cannot be recorded". That stops the record, not the merge into staging: nothing gates the fix merge itself. See NEW-005. |
| INV-015 | MEDIUM | ADDRESSED | Line 325: "`blocks` and `status` ride in each row so `check` recomputes the score without the catalogue"; token `scorecard_version`, line 336. |
| INV-016 | HIGH | ADDRESSED | Line 300: "S9 ... is `n/a` ... costs no waiver"; "A waiver is never used for 'not built yet'"; line 186 S9 row; counts line 200 recomputed. |
| INV-017 | MEDIUM | PARTIAL | Line 63: "UNVERIFIED: whether a claimed worker can run a test row at all"; P6 line 121 must show it. One poster is stated (line 62), but claimability of a row (brief item 2) stays unproven and "should still work" is asserted without evidence. |
| INV-018 | LOW | ADDRESSED | Line 139: "the installed `gh` 2.103.0 lists `--parent`, `--type` and `--add-blocked-by` in its help". |
| INV-019 | MEDIUM | ADDRESSED | Line 338: "`release` treats exit 1, exit 2, a missing script, any other nonzero exit ... as refuse"; D8.7 item 2, line 349. |
| INV-020 | MEDIUM | ADDRESSED | Line 344: "The closing note lists what the rehearsal did not cover: ... `Test` issue type, the staging ruleset and the `Tests` trigger". |

## NEW findings introduced by the merge

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| NEW-001 | state_variables | A rerun in D1.2 rows 3 and 4 (PR already merged) proceeds with the D2.5 `check` unchanged. | UNADDRESSED | HIGH | Lines 29-30 (rows 3 and 4 resume after the merge) against lines 83-90 ("Steps 1 to 5 are the `check`"). After the merge staging is `M`, which is not an ancestor of `X`, so step 2 refuses `staging_has_unmerged_fixes` (line 88); `tree(M)` equals `tree(X)`, so step 4 refuses `no_new_tree` (line 90). The text that promises "a rerun never refuses itself" (line 34) cannot be followed as written. Needed: one sentence that rows 3 and 4 skip steps 1 to 5 of D2.5 and read the merged PR instead. |
| NEW-002 | state_variables | The resume table covers every state a candidate can be in. | UNADDRESSED | MEDIUM | Lines 26-32 list five states, all about the promotion PR, bookmark and parent. Lines 104-107 and 276-278 add an open flow-back PR, "merged but parent not yet closed", and `--supersede` that must wait for a person's merge. No table row says what a rerun does with an open flow-back PR or a merged flow-back with an open old parent, and `--supersede` is both a flag and a wait state. Row 5 would refuse such a rerun with `candidate_open`. |
| NEW-003 | interaction_effects | `check` recomputing "from the record's own rows" detects a changed or false record. | UNADDRESSED | MEDIUM | Line 336: "`check` recomputes verdict and score from the record's own rows". The only link to evidence is a hash (line 325): `row_changed` fires when a comment is missing or changed, never when the row's recorded `status` disagrees with the `RESULT` line inside that comment. A row marked PASS that points to an unchanged FAIL comment passes `check`. WAIVED rows have no `comment_id`, so no waiver comment is checked at all (line 325, "a row with no evidence carries neither"). The earlier consensus text recomputed from the row comments; the merge made it circular. Needed: `check` parses the `RESULT` line of each hashed comment and compares it with `status`. |
| NEW-004 | interaction_effects | Q5 as a `hard`, never-waivable row (line 176) can always be satisfied. | UNADDRESSED | MEDIUM | Q5 needs `Tests` `success` on `<M>` and is never waivable (line 242), while Q1 is waivable because the same suite has load-sensitive failures (line 172, "load-sensitive (R6:152)"; the earlier debate cited 9 to 13 in 6.0.0). A flaky red `Tests` run on `<M>` blocks with no exit. No rule says the newest run attempt decides or that a rerun is allowed (`release-procedure.md` G2 has that rule). |
| NEW-005 | sufficiency_challenge | Fix PRs into staging are "merged with `/sc:pr-submit --monitor 3`" (line 261). | UNADDRESSED | MEDIUM | `src/superclaude/commands/pr-submit.md:55` shows only a draft-hold `--merge-guard`; the command opens the PR, reads reviews and CI and fixes, and the repo rules say it does not merge. So no step or actor merges a fix PR, and the pre-merge checks of D2.5 step 9 (head pin, `reviewDecision`) apply to the promotion PR only. Any PR merged into staging, including an unrelated one, moves the head. Together with zero approvals (line 421) this is the hole left in INV-014. |
| NEW-006 | boundary_note (collection_boundaries) | The no-effect list `docs/**` except two pinned docs is accurate, and docs-only fixes skip the 15 rows (line 267). | UNADDRESSED | LOW | Tests reference many other docs (`docs/designs/*`, `docs/eval/*`, `docs/reference/*`, `docs/developer-guide/technical-architecture.md`; I did not check which pin content). And D2.6, line 101, makes every fix PR add a changelog line: `CHANGELOG.md` is not on the list, so the exception never applies. Harm is small because Q5 and Q6 always rerun, but the sentence is wrong. |
| NEW-007 | state_variables | `check` finds "the open or just-closed candidate parent" (line 331) and D1.2 keys a candidate by `<sha7>`. | UNADDRESSED | LOW | "Just-closed" is never defined. D1.2 (lines 28-32) keys by `<sha7>`, but the marker holds `promo=<PR number>` (line 141) and the sha is only in the title; how a `--commit` rerun reaches the parent (via the PR head `promote-<sha7>`) is not written, and the search that finds the marker is "fuzzy" (line 147). Fails safe (`none`), but a rerun may file a second parent. |
| NEW-008 | count_divergence | The catalogue has "at most 30 rows" (line 139). | UNADDRESSED | LOW | Line 211 adds owner extras `X1`, `X2` "on top of the 30", and the weights and counts of line 200 and the 90 examples (lines 231-234) cover only 30. A tier with extras has a different total weight; the text does not say that the score formula includes them. Still far below the 100 sub-issue limit. |

## Summary

- **Original findings (20)**: ADDRESSED 16, PARTIAL 4 (INV-001, INV-005, INV-014, INV-017), UNADDRESSED 0.
- **NEW findings (8)**: UNADDRESSED 8 (HIGH 1, MEDIUM 4, LOW 3).
- **HIGH not ADDRESSED**: INV-001 (PARTIAL, fully shown by NEW-001) and NEW-001 (UNADDRESSED).

## Second re-check

Read against merged-output.md at 465 lines and merge-parts/log-fix.md (F1 to F17).

| ID | Status now | Evidence (line or section, 15 words max) |
|----|------------|----------|
| INV-001 | ADDRESSED | Line 36: "So a rerun never refuses itself: it takes `X` from the open candidate". Rows 3 and 4 skip steps 1 to 5 (lines 30-31, 87). |
| INV-005 | PARTIAL | Line 284: "Risk, not solved here". Still an owner question 8 (line 448); no rule lets a one-login no-go finish. |
| INV-014 | ADDRESSED | Line 266: skill merges a fix PR "only when the newest `Tests` attempt for the PR head is `success`". A person merging, or a third party, is detected by Q5 and `head_moved`, not blocked. |
| INV-017 | PARTIAL | Line 67: "UNVERIFIED: whether a claimed worker can run a test row at all". P6 (line 125) is now due only before 429 closes, not before the first real run. |
| NEW-001 | ADDRESSED | Line 87: "the run skips steps 1 to 5 ... reruns steps 10 and 11 first, read from the merged PR". |
| NEW-002 | ADDRESSED | Rows 6 and 7, lines 33-34: open flow-back PR waits; merged flow-back closes the old parent. |
| NEW-003 | ADDRESSED | Line 340: "`check` ... parses the `RESULT` line of each hashed evidence comment and compares". WAIVED rows hash the `WAIVE` comment. |
| NEW-004 | ADDRESSED | Line 180 (Q5): "the newest attempt of the `Tests` run for `<M>` decides ... a rerun is a new attempt". |
| NEW-005 | ADDRESSED | Line 266: "does not itself merge"; "The skill merges a fix PR into staging with the D2.1 merge line". |
| NEW-006 | ADDRESSED | Line 272: no-effect list is ".dev/**" only; "A docs-only fix still reruns the `every` rows by design". |
| NEW-007 | PARTIAL | Line 38: reach the parent "through the promotion PR whose head is `promote-<sha7>`". That needs a sha7 a plain rerun does not have (see NAF-001). "Just-closed" is gone, line 340. |
| NEW-008 | ADDRESSED | Lines 143, 215, 234, 261: extras `X1`, `X2` counted in the score and exempt from the parse test. |

### NEW after the fixes

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| NAF-001 | state_variables | A plain rerun (no `--commit`) finds the open candidate when no promotion PR is open and no bookmark exists, and also in the window after the bookmark is deleted and before the parent is filed. | UNADDRESSED | MEDIUM | Line 24 takes `X` from "the head of the open promotion PR, or the bookmark, or the head of the promotion PR whose number is in the open parent's marker"; line 38 reaches the parent only through `promote-<sha7>`. In the long steady state of testing (merged PR, bookmark deleted, parent open) a plain run has no sha7 and no rule to list open issues by marker prefix. Line 108 defines "open" as an open PR, a bookmark or an open parent, so after step 11 (line 101) and before the parent exists nothing is open: row 1 applies (line 28) and step 2 refuses `staging_has_unmerged_fixes` (line 92). Fix: say that the run lists open issues for the marker prefix `sc:release-testing candidate` first, and that the parent is filed before the bookmark is deleted. |
| NAF-002 | interaction_effects | Q5 can tell which first-parent commits after the promotion are "merged fix PR[s]" (line 180) and so can fail on a foreign PR (line 266). | UNADDRESSED | MEDIUM | The skill has no state file (line 24, line 390). Nothing marks a PR as a fix PR: no label, no body marker, no field of the record other than `fixes` (line 324), which is written by `record.sh build` from the same unmarked history. Q5 is `hard` and never waived (line 247), so either it passes any PR or fails every fix. Needed: a fix PR carries the row issue number in its body and `build` reads it, or `fixes` is built from PRs the skill merged. |
| NAF-003 | interaction_effects | `row_changed` does not fire for rows that legitimately have no evidence comment. | UNADDRESSED | LOW | Line 340: `row_changed` when "a row's evidence or `WAIVE` comment is missing". Line 329 says a row with no evidence and no waiver carries no `comment_id`, and a `not_applicable` row (S9) has none by design (line 233). The text does not exempt MISSING, STALE and `not_applicable` rows from "missing comment", so `check` could refuse an honest INCOMPLETE or S9 record with the wrong token. Harm is small: it fails closed. |

## Second summary

- **Re-checked (12)**: ADDRESSED 9, PARTIAL 3 (INV-005, INV-017, NEW-007), UNADDRESSED 0.
- **NEW after the fixes (3)**: UNADDRESSED 3 (HIGH 0, MEDIUM 2, LOW 1).
- **HIGH not ADDRESSED**: none.

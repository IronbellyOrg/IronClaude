# Post-merge contradiction rescan of merged-output.md

Reader: independent (took no part in the debate or the merge). Read in full: `merged-output.md` (459 lines, sections 0 to 12) and `refactor-plan.md` "Shared decisions" (17 items). Line numbers are lines of `merged-output.md`. Nothing was edited except this file.

Categories: (1) opposing claims, (2) token or field defined differently or not at all, (3) numbers that disagree, (4) impossible sequence, (5) text that still follows a retired base rule.

| ID | Category | Where (section and line in merged-output.md) | What disagrees (quote both sides, 20 words each) | Severity | Suggested one-line fix |
|---|---|---|---|---|---|
| RS-001 | 4 impossible sequence | D1.2 (lines 24, 34) against D2.3 (line 77) and D2.7 (line 107) | D1.2: "`--commit` defaults to the daily tip" and "a rerun never refuses itself: the same sha resumes". D2.3: "the daily branch can keep moving". | High | A rerun after daily moved has a new default `X`, so row 5 refuses `candidate_open` against its own candidate. Make the run take `X` from the open candidate, and use `--commit` only to start one. |
| RS-002 | 4 impossible sequence | D1.2 table row 3 (line 29) against D2.5 intro (line 83) and steps 10 and 11 (lines 96-97) | Row 3: "promotion PR for that `<sha7>` is merged, no parent: Files the parent and rows". D2.5: "A refusal at steps 8 to 11 leaves the PR as it is, so the same command resumes". | Medium | After the merge, a refusal at step 10 (`tree_differs`) or 11 (`branch_moved`) resumes into row 3 and files the parent without the verify. Say row 3 first reruns steps 10 and 11. |
| RS-003 | 2 field defined differently | D8.2 (line 316) against Shared decision 17(a); D5.2 (line 229); D7.2 (line 300) | D8.2: "not_applicable: [{row, reason}]" as a top-level list. Shared 17(a): "each row in the record may carry `not_applicable: <reason>`". Nobody is named as setting `n/a`. | Medium | Use the per-row field the Shared decision agreed, say whether an `n/a` row stays in `rows`, and name who sets it (for example `record.sh build` from `coder_template: none`). |
| RS-004 | 2 token defined differently | D6.2 (line 268) against D8.2 status list (line 315), D5.3 (line 240) and D7.1 (line 297) | D6.2 prints "`CURRENT` ... `STALE` ... `RERUN` (the row failed on the older head". D8.2 statuses: "PASS\|FAIL\|SKIP\|WAIVED\|MISSING\|STALE". D7.1: Coder rows "stay `RERUN`". | Medium | `CURRENT` and `RERUN` are print labels, not record statuses, and D7.1 uses `RERUN` for rows that never failed. State which record status a `RERUN` row holds (MISSING) and use it in D7.1. |
| RS-005 | 2 token not defined | D7.1 (line 297) against D7.2 (line 300) and D4.2 (line 203) | D7.1: Coder rows "stay `RERUN` until their evidence carries `coder_pin=match`". D7.2: before the template exists they run as stand-in, evidence "carries `where=stand-in`". | Medium | `coder_pin=match` is not in the D4.2 evidence format or in the `result` checks, and a stand-in row cannot carry it. Say D7.1 applies only once P5 exists, and add the field to D4.2. |
| RS-006 | 4 impossible sequence | D4.2 (line 203) against S4 and H1 evidence (lines 181, 197) | D4.2: `record.sh result` refuses when "N differs from the number of `- [ ]` lines in the row's body". S4 and H1 evidence: "checklist boxes", "ticked steps". | Medium | A person who ticks the boxes turns `- [ ]` into `- [x]`, so N no longer matches and the post is refused. Count both `- [ ]` and `- [x]` lines. |
| RS-007 | 2 token defined differently | D5.6 (line 256) against S6 and M2 `when` cells (lines 183, 188); D4.1 (line 158) | D5.6 parse test: "`when` is `every` or starts with `paths:`". S6: "paths as S2, `agents/**`, `skills/**`, or over 50 commits"; M2: "paths as M1". | Medium | S6 and M2 do not start with `paths:`, and `file-tests.sh` reads pipe-separated rows with no "as S2" indirection. Write the globs out in each cell and drop "or over 50 commits" (D4.3 step 3 already selects all). |
| RS-008 | 2 broken reference | D5.3 (line 242) against section 12 question 6 (lines 435-438) | D5.3: "Whether issue 429 wants even these to block goes to the owner with the pass-mark question (section 12)". Question 6 lists only pass mark 95, 80 and the waiver cap. | Medium | Add the "should a failed `no` row block" option to question 6, or point D5.3 at no question. |
| RS-009 | 1 opposing claims | D2.8 intro and P6 (lines 112, 121) against D8.6 (line 344) and section 12 question 12 (lines 455-457) | D2.8: each prerequisite "is due before the first run except P5"; P6 is the rehearsal. Question 12: "No: the first real promotion is the rehearsal." | Medium | Either P6 is mandatory (drop the "No" answer and D8.6 stays as is) or optional (say so in D2.8 and D8.6). |
| RS-010 | 3 numbers and claims | D4.3 step 1 (line 207) and D6.2 item 3 (line 267) against counts paragraph (line 200) | D4.3: "the light tier, 17 rows". D6.2: "The 15 other `every` rows (17 less Q5 and Q6)". Counts: "While the Coder test template is missing S9 is `n/a`: light 16 rows". | Low | Say "17 rows (16 while S9 is `n/a`)" in D4.3, and "15 (14 while S9 is `n/a`)" in D6.2. |
| RS-011 | 3 numbers | D3.2 (line 139) against D4.3 items 4 and 5 (lines 210-211) and D5.6 (line 256) | D3.2: "the catalogue has at most 30 rows". D4.3: extras `X1`, `X2` are added "on top of the 30"; D5.6 test: "every row id named anywhere ... exists in the table". | Low | Say the catalogue file has 30 rows and a run may add more; exempt `X<n>` ids from the D5.6 test. |
| RS-012 | 2 field not defined | D4.3 steps 3 and 5 (lines 209, 211) against D8.2 `selected_by` (line 314) and section 11 (line 385) | D4.3: full tier also when "the version in `X` is a major or minor step", and "Owner-named extras". D8.2 `selected_by`: "[every, paths:<glob hits>, count:<n>, judgment:<reason>]". Section 11 cuts `--extra`. | Low | Add a `version:` entry to `selected_by`, and say in D4.3 how the owner names an extra (in chat, since `--extra` is cut). |
| RS-013 | 1 opposing claims | Section 0 (lines 14, 16) against D5.2 (line 230), D4.3 (line 209), D6.3 (line 271) and rows A7, Q1 (lines 172, 195) | Section 0: "the 90, the 50 ... and the 3 all cite this section" and "`blocks` values follow this ranking". No section cites it; A7 (static scan, found nothing) is `hard`, Q1 (found PR 646) is `yes`. | Low | Add "(section 0)" to the three judgment numbers, and say A7 is `hard` for the fork rule and not for this ranking. |
| RS-014 | 3 numbers and counts | D9 item 4 (line 360) against D3.3 (line 144) | D9: "`templates/test-body.md` has the same four parts (FTC 3)". D3.3 lists Summary, Acceptance Criteria, Test plan, Evidence format, Boundaries: five headings. | Low | Say "the same parts plus Evidence format and Boundaries" or drop the count. |
| RS-015 | 1 opposing claims | D9 item 1 (line 357) against H1 and S4 rows (lines 181, 197) | D9: release-testing owns "everything workstreams D and E tried to cover (user and sysop hand tests)". H1 paths cover only `docs/user-guide/**` and `docs/getting-started/**`; no row names sysop steps. | Low | Add a sysop row or say sysop hand tests are not carried (list them in D4.4 as dropped). |

## Checked and clean
- **Category 3 (numbers), checked and agreeing:** 30 rows (U1 to U4, Q1 to Q6, S1 to S9, M1, M2, A1 to A8, H1); 17 `every` and 13 `paths:`; 12 `hard`, 12 `yes`, 6 `no`; weights 36 + 24 + 6 = 66 (full), 33 + 12 = 45 (light), 43 and 64 with S9 `n/a`; both worked cases and the effect-of-90 sums (60 of 66, 59 of 66, 41 of 45, 40 of 45); 2 waivers, 3 rounds, 90, 50 commits and 30 minutes are the same in every section and in Shared decisions 5, 7, 12, 13; 12 files, 3 scripts and the script subcommand names match between D1.3, D4.3, D3.4, D6.4, D8.3, D8.4 and section 11; section 12 holds 12 questions and every "question N" pointer in sections 1, 2, 7 and 11 hits the right one (except RS-008).
- **Category 5 (retired base rules), none found:** the six-criterion table, `by_criterion` and `computed` appear only in "dropped" or "cut" sentences (lines 307, 327, 399); `agent-here` and `agent-worker` do not appear; flow-back after every fix or at once for a `hard` fix appears only in section 11 as cut, and D2.7 and D6.4 agree on end-only; `Closes #429` appears only as "does not carry" (line 344); the fallback prep PR appears only as cut in D2.6 and section 11 and as the answer to question 1.
- **Category 1, checked and agreeing:** evidence is posted only by the session through `record.sh result` (D1.5, D1.6, D3.3, D3.6, D4.1, D4.2, section 11); the parent is closed by the skill on no-go or supersede and by `release` at the tag (D2.7, D8.6, D8.7); flow-back only at the end of a candidate (D2.7, D6.4); a round is defined once (D6.3); `hard` is never waived and a third waiver gives FAIL (D5.3, D5.4); the tier is read from `X` (D4.3).
- **Category 2, checked and agreeing:** all `promote.sh` refusal tokens of Shared decision 11 exist in D2.5; `record.sh check` exit codes, output line and the eight tokens match Shared decision 8 and D8.7; `never_waived` is used the same way in D5.4 and D8.6; `--head` is optional in the text and always passed by `release`; verdict words PASS, FAIL, INCOMPLETE match the evaluation order of Shared 17(e).

## Summary
Counts by severity: High 1 (RS-001), Medium 8 (RS-002 to RS-009), Low 6 (RS-010 to RS-015). Total 15.

Counts by primary category: 1 opposing claims 3 (RS-009, RS-013, RS-015); 2 token or field 6 (RS-003, RS-004, RS-005, RS-007, RS-008, RS-012); 3 numbers 3 (RS-010, RS-011, RS-014); 4 impossible sequence 3 (RS-001, RS-002, RS-006); 5 retired base rule 0.

Verdict: 1 High item (RS-001, the default `--commit` breaks the "a rerun never refuses itself" promise once daily moves).

## Second pass

Re-read `merged-output.md` (465 lines) after fixes F1 to F17 (log: `log-fix.md`). Line numbers below are lines of the fixed file.

### (1) Were the 15 first-pass items fixed?

| ID | Fixed? | Evidence (line, 15 words max) |
|---|---|---|
| RS-001 | FIXED | Line 24: `X` comes from the open candidate; line 36 says rerun takes `X` from it. New gap: RS-016. |
| RS-002 | FIXED | Row 3 (line 30) and D2.5 (line 87) now rerun steps 10 and 11 first. New gap: RS-017. |
| RS-003 | FIXED | Per-row `not_applicable` in D8.2 (lines 320, 329), D5.2 (line 233), D7.2 (line 305). New gap: RS-019. |
| RS-004 | FIXED | Line 273: `CURRENT`, `RERUN` are print labels; stored status `STALE` or `MISSING`; D7.1 matches. |
| RS-005 | FIXED | Line 207: `coder_pin=<40-hex>` or `where=stand-in`; line 302 limits D7.1 to after P5. |
| RS-006 | FIXED | Line 207: `- [ ]` and `- [x]` lines both count. |
| RS-007 | FIXED | S6 and M2 `when` cells (lines 187, 192) now start with `paths:`. New gap: RS-020. |
| RS-008 | FIXED | Line 439: question 6 asks whether a failed `no` row may block; D5.3 pointer (line 247) now lands. |
| RS-009 | FIXED | Lines 116, 125, 348, 461 all say P6 is due before 429 closes, not before first run. |
| RS-010 | FIXED | Line 211 "17 rows (16 while S9 is `n/a`)"; line 272 "14 while S9 is `n/a`". |
| RS-011 | FIXED | Line 143 and 215: catalogue has 30 rows, owner extras on top; line 261 exempts `X<n>`. |
| RS-012 | FIXED | Line 319: `selected_by` has `version: major\|minor\|none`; line 215 says owner names extras in chat. |
| RS-013 | FIXED | "(section 0)" now at lines 213, 235, 276; line 16 explains A7 `hard`. |
| RS-014 | PARTLY | Line 364 says "four parts plus" two = six; D3.3 (line 148) lists five headings. |
| RS-015 | FIXED | Lines 220 and 361 say sysop steps are covered by U1 to U4 and A1 to A8. |

Result: 14 FIXED, 1 PARTLY, 0 NOT FIXED. RS-014 is Low and a count of "parts" that FTC 3 defines; I could not check FTC 3, so it stays PARTLY.

### (2) NEW after the fixes

NEW after the fixes:

| ID | Category | Where (section and line in merged-output.md) | What disagrees (quote both sides, 20 words each) | Severity | Suggested one-line fix |
|---|---|---|---|---|---|
| RS-016 | 4 impossible sequence | D1.2 lines 24, 30, 38 and D2.7 line 111 against D2.5 step 11 (line 101) | D1.2: `X` comes from "the head of the open promotion PR ..., or the bookmark, or" the open parent's marker. Step 11 deletes the bookmark; D2.7: "Crashed before the parent existed: run the same command again". | Medium | After step 11 with no parent there is no open PR, bookmark or parent, so the run is row 1 and `staging_has_unmerged_fixes` refuses. File the parent before step 11, or find the newest merged `promote-*` PR. |
| RS-017 | 4 impossible sequence | D1.2 row 4 (line 31) against D2.5 step 10 (line 100) | Row 4: "The same verify first if the rows are missing". Step 10 requires "`origin/<staging>` is `M`", which is false once any fix PR has merged into staging. | Medium | On a rerun, verify that `M` is an ancestor of the staging head and the first-parent chain holds; require `origin/<staging>` is `M` only before any fix. |
| RS-018 | 1 opposing claims | D6.2 item 2 (line 271) against D7.1 (line 302) and D4.2 (line 207) | D6.2: a `paths:` row "keeps its old PASS" if no glob matches. D7.1: Coder rows "stay `STALE` or `MISSING` until their evidence carries `coder_pin=<40-hex>` equal to the staging head". | Medium | State that Coder rows (S1, S2, S3, S5, S6, S9, M2) are the exception to D6.2 item 2 once P5 exists, or say a kept PASS may carry an older `coder_pin`. |
| RS-019 | 2 field not checked | D8.2 line 329 against D8.4 line 340 | D8.2: `record.sh build` sets `not_applicable` "only from `coder_template: none`" for S9. D8.4: `check` "recomputes verdict and score from the record's own rows". | Medium | Nothing stops a record from carrying `not_applicable` on a `hard` row and `check` would drop it from the score. Make `check` accept it only for S9 with `coder_template: none`, else `row_changed`. |
| RS-020 | 2 token defined differently | D4.3 item 2 (line 212) against `when` cells of S2, S3, S5, S6, M1, M2 (lines 183 to 192) | D4.3: a row is selected when `git diff --name-only` "matches a glob" (repo-root paths). S6: `src/superclaude/hooks/**`; S5: `commands/*.md`; M2: `hooks/scripts/codegraph*`; S2 and S6: "settings templates". | Medium | Cells mix `src/superclaude/...` and bare prefixes, and "settings templates" is not a glob. Write every glob from the repo root (`src/superclaude/commands/*.md`) and give the settings templates a real path. |
| RS-021 | 1 opposing claims | D1.2 table rows 4 to 7 (lines 31 to 34) against D2.7 (lines 108, 110) | D2.7: "No-go, or replaced with `--supersede`: first the flow-back". Table: row 5 says "`--supersede` is the way out"; no row says which run opens the flow-back PR, or what a NO-GO record does. | Medium | Add a row: open candidate with `--supersede`, or a NO-GO record, runs `promote.sh flowback`. Say row 6 wins over row 4 when a flow-back PR is open, and that D2.7's "three things" become four. |
| RS-022 | 1 opposing claims | D9 item 5 (line 365) against D8.4 (line 335) and D8.7 item 4 (line 355) | D9: "`record.sh check` (D8.4) is the only interface" for post-release, which runs after the tag. D8.4: reads "the open candidate parent"; D8.7: `release` closes the parent at the tag. | Low | After the tag `check` finds no open parent and prints `none`. Say post-release reads the record URL from the closed parent and does not call `check`. |
| RS-023 | 2 token defined differently | D5.3 rule 2 (line 245) and D5.2 first bullet (line 232) against D6.2 (line 273), D8.2 (line 329) and D8.4 (line 340) | D5.3: STALE is "a PASS for an older head". D6.2: STALE has "a PASS or FAIL". D5.2: SKIP "count 0 and stay in the division"; D8.2: an `n/a` row has status SKIP and leaves the score. | Low | Say STALE covers a PASS or a FAIL; except `not_applicable` rows from the SKIP rule; and let `check` skip the RESULT-versus-status compare for STALE rows. |
| RS-024 | 4 impossible sequence | D2.5 step 6 and step 10 (lines 96, 100) against D1.2 "no state file" (line 24) | Step 6: "Staging tip `T` (recorded)". Step 10: "`M^1 == T`". On a rerun the rows read the merged PR only, so `T` is not stored anywhere. | Low | Name where `T` is kept (a PR comment written at step 7), or say the rerun checks only `M^2 == X`, `tree(M) == tree(X)` and that `M` is an ancestor of staging. |
| RS-025 | 3 numbers | D7.2 (line 305) and question 9 (section 12) against S9 `n/a` (line 305) | D7.2: S9 "leaves the selection" yet "five blocking Coder rows and a cap of 2 waivers would make every early go impossible". Without S9 there are four. | Low | Say "four blocking Coder rows (S1, S2, S5, S6) once S9 is `n/a`" in D7.2 and question 9. |

### (3) Verdict

Counts of the NEW table: High 0, Medium 6 (RS-016 to RS-021), Low 4 (RS-022 to RS-025). Total 10. Categories: 1 opposing claims 3 (RS-018, RS-021, RS-022); 2 token or field 2 (RS-020, RS-023); 3 numbers 1 (RS-025); 4 impossible sequence 3 (RS-016, RS-017, RS-024); 5 retired base rule 0 (re-grepped: `computed`, `agent-here`, `agent-worker`, `just-closed`, the six-criterion table and `Closes #429` appear only as dropped or negated).

Verdict: no High items after the fixes. The 15 first-pass items are 14 FIXED and 1 PARTLY (RS-014, Low). The 6 new Medium items are all gaps in the resume path (RS-016, RS-017, RS-021), the Coder rerun rule (RS-018), the `check` recompute (RS-019) and the glob cells (RS-020).

## Third pass

Re-read the changed parts of `merged-output.md` (466 lines) after fixes G1 to G12 (log: `log-fix.md`): D1.2 and its table, D2.5, D2.7, the section 4 table, D4.2, D4.3, D5.2, D5.3, D6.1, D6.2, D7.1, D7.2, D8.2, D8.4, section 9 and question 9. Judged strictly: the rule must be in `merged-output.md`. Line numbers are lines of the 466-line file.

| ID | Fixed? | Evidence (line, 15 words max) |
|---|---|---|
| RS-014 | FIXED | Line 365: no count of parts conflicts with D3.3 now. The four part names were not checked against FTC 3. |
| RS-016 | FIXED | Lines 39 and 109: newest promotion merge is a fourth source, so the window after step 11 is covered. |
| RS-017 | FIXED | Line 101: a rerun checks `M^2`, no `M^3`, tree, and `M` ancestor of staging head. |
| RS-018 | FIXED | Line 272: Coder rows (S1, S2, S3, S5, S6, S9, M2) rerun on every new head once P5 exists. |
| RS-019 | FIXED | Lines 330 and 341: `check` accepts `not_applicable` only on S9 with `coder_template: none`, else `row_changed`. |
| RS-020 | FIXED | Lines 184 to 199, 213: every glob is from the repo root; the settings path is a real file. |
| RS-021 | FIXED | Line 35 row 8 runs `promote.sh flowback` on `--supersede` or NO-GO; line 33 row 6 wins; line 109 says four things. |
| RS-022 | FIXED | Line 366: post-release does not call `check`; it reads the record URL from the closed parent. |
| RS-023 | FIXED | Lines 233, 246, 341: STALE is PASS or FAIL; SKIP exception for `not_applicable`; STALE skips the compare. |
| RS-024 | FIXED | Lines 97 and 101: `T` is kept for step 10 of the same run only; a rerun does not use it. |
| RS-025 | FIXED | Lines 306 and 454: "four blocking Coder rows (S1, S2, S5, S6) once S9 is `n/a`". |
| NAF-001 | FIXED | Lines 28, 39, 109: row 1 needs the newest promotion merge's parent closed; merge found by `--first-parent --merges`. |
| NAF-002 | FIXED | Lines 181 and 267: a fix PR body carries `candidate #<parent>`; any other merge is foreign and fails Q5. |
| NAF-003 | FIXED | Line 341: only a row that carries a `comment_id` is checked; MISSING, SKIP, `not_applicable` rows are not. |

Result: 14 FIXED, 0 PARTLY, 0 NOT FIXED.

NEW after cycle 2 (High items, or two sections that now say opposite things): none. I looked for opposite statements between D1.2 rows 1 to 8 and D2.7, D6.2 item 2 and D7.1, D8.2 and D8.4, D6.1 and Q5, and section 9 item 5 and D8.4, and found none. Not reported by instruction (Low wording): D8.4 says SKIP rows carry no `comment_id` while D4.2 allows a `RESULT ... SKIP` comment; line 24 does not list the newest promotion merge among the sources of `X`.

Verdict: CLEAN (0 High; all 14 re-checked items FIXED).

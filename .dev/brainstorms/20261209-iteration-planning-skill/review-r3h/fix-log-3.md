# Fix log, cycle 3 (past the cap by Clay's word of 11 December 2026), for H-8 of review-r3h-3

Brief: review-r3h/h8-apply-brief.md. Fix text: review-r3h/h8-fix-text-prepared.md (edits 1 to 7; edit 8 replaced by the brief's line 3 sentence). Review: review-r3h/review-r3h-3.md (H-8).
Editor: single editor, 11 Dec 2026.
Files edited: design-spec.md only (added-by-design.json only if a name is added).
Backup: review-r3h/design-spec-before-fix3.md (cmp identical to design-spec.md before any edit; 1252 lines).
Not applied, as the brief says: the optional M-7 and N-7 (recorded follow-ups).

## Engine facts verified by Read

`src/superclaude/cli/review/ledger.py` in this worktree, lines 195 to 280 and 650 to 700, plus a grep for `report`:

- Row category from the first member: a new row takes `"category": first["category"]` with `first = group[0]` (lines 211 to 221). True.
- A joining finding never changes it: the re-found path (lines 242 to 273) extends `members`, recomputes `blocking`, `severity_max` and `confidence`, re-anchors and may set `regressed`, and never touches `category`. True, for a join in the same round (several clusters of one round matching one row, line 249 comment) and in a later round.
- Members hold round, reviewer id, finding id and blocking (`member_recs`, lines 202 to 210), and no category. True.
- The round's `reviewers` entries hold the reviewer id and `report` (the report path, lines 171 to 176; printed at line 650). True, so the prepared text's lookup (members give round and finding id; the round's `reviewers[].report` gives the report) works; this design merges one reviewer per round (`--report qa=...`), so the round alone names the report.
- The merged report prints no category: its ledger table has the columns lid, status, blocking, confidence, severity, refs and reviewers (lines 656 to 664), and the blocking-findings part prints claim and anchors only (lines 669 to 697). True.

No stated fact was wrong, so the prepared text is applied without correction.

## Edits 1 to 7

1. Section 10: a new bullet directly after "Grades and categories", exactly the prepared text ("**A row is graded by its strictest member.** The engine keeps a ledger row's `category` from the first finding ... whatever its `category` field says."). Applied as given.
2. Section 8 `ruling approve` row: "whose category in that target's ledger is not `other`" replaced by "whose strictest member's category (section 10) is not `other`". Applied as given.
3. Section 10 "Accepting at the cap": "a row of any other category in its target's ledger" replaced by "a row whose strictest member's category (section 10) is not `other`". Applied as given. Propagated in the same bullet: its first sentence "Only Decision rows (category `other`)" now reads "Only Decision rows (rows whose strictest member's category is `other`, above)", since it reads a row's category too.
4. Section 10 "What blocks later steps": "A ledger row of category `missing-requirement`, `safety` or `data-loss`" replaced by "A ledger row whose strictest member's category (section 10) is `missing-requirement`, `safety` or `data-loss`". Applied as given.
5. Section 5, the review cap wait (the cap brief): the rows that still block head the brief "each with its strictest member's category, the category it counts at (section 10)"; "accept the Decision rows (category `other`)" now reads "(strictest member's category `other`)". Applied as described in the prepared item, which gave the rule, not exact words.
6. Section 14: `test_rulings.py` and `test_review_loop.py` each gain the prepared case, word for word ("a row whose first member is `other` and whose other member (in the same round, or re-filed in a later round on the same text) is `safety` is refused by `accept-findings` before any `ledger defer` and makes `brief` and `apply` refuse, beside a row whose members are all `other`"). `test_rulings.py`'s existing case now says "whose strictest member's category is not `other`".
7. Section 18 engine-facts paragraph: "Two engine facts" became "Three engine facts ... read in the engine's code by the reviews of revisions 3f and 3g and checked again for their fix cycles"; added "Third, a ledger row keeps the category of its first finding (line 221): a finding that joins the row, in the same round or a later one, never changes it (lines 242 to 273), and the merged report prints no category (lines 656 to 664); so the driver grades a row by its strictest member (section 10, ...), found by the third review of revisions 3f and 3g (`review-r3h/review-r3h-3.md`, H-8)."

## Edit 8 (line 3)

- The three sentences "H-8 is OPEN: ...", "The fix text is prepared and not applied (...)" and "Until H-8 is fixed and reviewed, this design is not accepted for the review-loop gate text of section 10." are replaced by one sentence, as the brief gives it: "H-8 was fixed by the strictest-member rule (section 10, "A row is graded by its strictest member") in a third fix cycle that Clay allowed past the cap on 11 December 2026 (`review-r3h/fix-log-3.md`; the text before it `review-r3h/design-spec-before-fix3.md`), and one more review of the review-loop passages follows (its verdict is in `result-r3i.md`)." The sentence that describes H-8 (the third review's finding) is kept.

## Propagation (other places that read a row's category)

Grep of `categor`, "Decision row", "category `other`" and "category in" over design-spec.md; each hit judged:

- D16 (section 2): "only Decision-graded findings (engine category `other`) can be accepted at the cap" is about findings and stays; added "so a ledger row counts at the category of its strictest member (section 10)".
- DV10 (section 2): "for Decision rows only" gains "(a row counts at the category of its strictest member, section 10)".
- Section 15 I-1: "`accept-findings` by category in its target's ledger" now reads "`accept-findings` by the strictest member's category in its target's ledger (the strictest-member rule of section 10, with its cases in `test_rulings.py` and `test_review_loop.py`)". I-1 already owns both test files and `ruling approve`.
- Unchanged, since they speak of a finding's category, not a row's: section 9 `prompt-qa.md` row (the four categories a finding may use), section 10 "The reviewer", "Grades and categories" and `check qa`, `test_review_loop.py`'s `check qa` cases, D23 (the confirmed four categories), the trials table case 9 and the trials paragraph ("the category check before any defer"). G5, G10 and the end checks read the verdict and `deferred` rows, not a category, so they are unchanged.
- No new name: "strictest member" is a description; added-by-design.json and the check script are unchanged.

## Final check output

`cd BS && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"`: no FAIL row; last line `Result: PASS`.

`grep -n -i epic design-spec.md`: lines 3, 54, 73, 91, 288, 407, 482, 568, 898, 977, 996 and 1112, the same allowed lines as before (the last four moved down one line with the new section 10 bullet); the check's epic row passes.

No em or en dash in design-spec.md or this log; no TODO or TBD in design-spec.md. design-spec.md is 1253 lines (1252 before; one new bullet line).

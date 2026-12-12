# H-8 fix text, PREPARED ONLY (not applied; not reviewed)

Status: prepared 11 December 2026 at the general IronFlow session's word ("you may prepare the fix text"; Clay has not yet allowed a fourth review). Apply it only when told to, then run the name check and one fresh review. It is the "Minimal fix text" of `review-r3h-3.md` finding H-8, with the places named by their anchor words in `design-spec.md` (line numbers as of the 1,252-line file, they may shift).

**The defect.** The engine (`src/superclaude/cli/review/ledger.py` line 221 and lines 242 to 273) sets a ledger row's `category` from the first finding that opened the row and never changes it when another finding joins the row (same round or later). So a `safety` or `missing-requirement` finding that joins a row opened as `other` hides inside an `other` row, and the design's category gate (section 10, `ruling approve`, "What blocks later steps") lets the approver accept it at the cap.

**Edits (design-spec.md):**

1. Section 10, directly after the paragraph "Grades and categories" (about line 609), add:
   "**A row is graded by its strictest member.** The engine keeps a ledger row's `category` from the first finding that opened it and never changes it when another finding joins the row, in the same round or a later one (`ledger.py` line 221; lines 242 to 273). So wherever this design reads a row's category, the driver reads every member's category instead: the row's `members` give each round and finding id, and the round's `reviewers[].report` gives the report holding that finding. A row with any `safety`, `data-loss` or `missing-requirement` member counts as that category for `ruling approve`'s `accept-findings` check, for "What blocks later steps" and in the cap brief, whatever its `category` field says."
2. Section 8, the `ruling approve` row (about line 455): replace "whose category in that target's ledger is not `other`" with "whose strictest member's category (section 10) is not `other`".
3. Section 10, "Accepting at the cap" (about line 615): replace "a row of any other category in its target's ledger" with "a row whose strictest member's category (section 10) is not `other`".
4. Section 10, "What blocks later steps" (about line 616): replace "A ledger row of category `missing-requirement`, `safety` or `data-loss`" with "A ledger row whose strictest member's category (section 10) is `missing-requirement`, `safety` or `data-loss`".
5. The cap brief description (about line 178): the category shown for a row is the strictest member's category.
6. Section 14, `test_rulings.py` (about line 872) and `test_review_loop.py` (about line 890): add beside the existing cases: "a row whose first member is `other` and whose other member (in the same round, or re-filed in a later round on the same text) is `safety` is refused by `accept-findings` before any `ledger defer` and makes `brief` and `apply` refuse, beside a row whose members are all `other`".
7. Section 18, the engine-facts paragraph (about line 1220): add the engine fact "a ledger row keeps the category of its first finding".
8. Line 3 (review state): replace the sentence "H-8 is OPEN ..." with one saying H-8 was fixed by the strictest-member rule and reviewed (only after the review has passed).

**Optional in the same pass (both are one-liners from review 3):** M-7: in Q22 and decision 12 say "rules 4 and 5 of REQ 5.4 change: rule 4 no longer matches those issues and rule 5 also takes them in as `carried-over`", and read "whose board Iteration is not the ending or the planned one" in place of "earlier than the ending one". N-7: line 351, "a story brought in by an approver's `include` ruling from another iteration".

**Then:** `cd BS && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"` must print `Result: PASS`; one fresh independent review of sections 8 (ruling approve), 10 and 14 (tests), 15 (owning increments) for the strictest-member rule; record the verdict in `result-r3h.md`.

Status: complete

# Result, review of revisions 3f and 3g: FAIL at the review cap, one blocking finding open (H-8)

Written 11 December 2026, 2:20 PM Central. Design only: nothing built, committed, pushed, or written to GitHub or ClickUp. Reports are in `review-r3h/` in `.dev/brainstorms/20261209-iteration-planning-skill/`.

| Status | Result |
|---|---|
| DONE | Three fresh reviews of the passages that revisions 3f and 3g changed, with two fix cycles: 8 blocking findings found, 7 fixed. |
| OPEN | **Verdict FAIL.** The third review found one more blocking finding, H-8, in the review loop. The house cap (3 reviews, 2 fix cycles) is reached, so I stopped and applied nothing further. |
| NEXT | Your word: allow one more fix and one more review for H-8 (recommended), or not. |

## 1. Verdict

- **Review 1 (`review-r3h-1.md`): FAIL, 6 blocking (H-1 to H-6).** Fixed in cycle 1 (`fix-log-1.md`).
- **Review 2 (`review-r3h-2.md`): FAIL, 1 blocking (H-7).** H-1 to H-6 confirmed fixed. H-7: the "move this story's Iteration" escalation covered only carried-over stories, not stories brought in by an `include` ruling. Fixed in cycle 2 (`fix-log-2.md`).
- **Review 3 (`review-r3h-3.md`): FAIL, 1 blocking (H-8).** H-7 confirmed fixed. The board-write rules hold: no `Approved` while a value the watcher needs differs; nothing written over a set value outside the two ruled exceptions (`move`, `assignee-remove`); the re-read rows, the write order, the one-second gap and `Approved` last; a ruled `assignee-remove` reaching `Approved`; the publish call with `--base`. The name check prints PASS.

## 2. The open finding, H-8, in plain words

The design says a finding graded Safety, Data loss or Missing can never be accepted at the cap; only a Decision finding can. It enforces that by reading the `category` of the engine's ledger row. The engine (`src/superclaude/cli/review/ledger.py` line 221, lines 242 to 273) sets a row's category from the first finding that opened the row and never changes it when another finding joins the row, in the same round or a later one. Two findings anchored within 3 lines of each other join one row, and category is not part of that match. So a Safety finding that joins a row opened as a Decision finding hides inside a row marked `other`. A trial on the real engine reproduced it: the row stayed `other` with two members, and `ledger defer` stored PASS. The approver could then accept the row at the cap, `apply` and `publish-prep` would not refuse, and the board write would go ahead with a Safety finding still open.

This is in the review-loop text added by revision 3f; earlier reviews did not report it. It is not in the release-write rules of 3g.

**Exact fix (from the review; about half a page of text, no change to the engine):**
- Section 10, after "Grades and categories": a row is graded by its strictest member. The driver reads every member's category (the row's members name the round and finding id; the round's report holds the finding), and a row with any `safety`, `data-loss` or `missing-requirement` member counts as that category for `ruling approve`'s `accept-findings` check, for "What blocks later steps" and in the cap brief, whatever the row's own `category` field says.
- The three places that say "category of the row" (`ruling approve` row in section 8, "Accepting at the cap" and "What blocks later steps" in section 10) say "strictest member's category" instead.
- Tests in `test_rulings.py` and `test_review_loop.py`: a row whose first member is `other` and whose other member is `safety` (same round, or re-filed later on the same text) is refused by `accept-findings` before any `ledger defer` and makes `brief` and `apply` refuse, beside a row whose members are all `other`.

## 3. Follow-up candidates (recorded, not applied; none blocks)

From review 1 (not applied): a story held back by a blocking left-alone value still gets the trigger label and Pipeline (M-1); `assignee-remove` can name a login outside the team, which the requirements forbade (M-3); a fixed row the fix map does not name stays open (M-4); `check qa`'s anchor test is stricter than the engine's (M-5); `fixcheck` can also exit 2 (N-3); where the current ledger's path is recorded (N-6). From review 3: the durable option of question 22 also changes select rule 5 and only covers earlier iterations (M-7); one clause of line 351 overstates (N-7). I filed no issue.

## 4. What I did and did not do

I applied no fix for H-8 because the cap forbids a fourth review and passing with an open blocking finding, and a third fix cycle with no review after it would do the same thing. I only recorded the open state in line 3 of `design-spec.md`, which now says the design is not accepted for the review-loop gate text until H-8 is fixed and reviewed. Nothing else changed.

## 5. Question for you

**Allow one more fix cycle and one more review for H-8?** The fix is small and mechanical, and I recommend yes.
- Yes: I apply the text above, run the name check, and run one fresh review of the review-loop passages, then report the verdict in this file.
- No: H-8 stays open, the design is not accepted for its review-loop gate text, and the owner takes it from here.

If the answer is yes it also covers M-7 and N-7 (two one-line fixes) if you want them in the same pass.

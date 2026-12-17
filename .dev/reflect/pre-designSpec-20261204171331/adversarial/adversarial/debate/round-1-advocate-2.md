# Round 1: Advocate for Variant 2

## Position summary
Variant 2's PASS is the correct verdict. Neither of Variant 1's two Blocking findings meets the Blocking rule once checked against the plan: the Task 7 gap is caught by a gate the plan makes mandatory, and the Task 5 defect is a false comment, not a wrong acceptance number. Variant 2 also covers more ground. It missed the Task 5 arithmetic, and I concede that.

## Steelman of Variant 1
F2 (Task 7) is a real defect, and Variant 1 found it independently. Plan:100 says "read the ids in one `_read(...)` call" and plan:100 again "call it over the working and staged patches", with no empty-set guard. `need_input()` refuses empty stdin (script:534-535) and `_check_object_ids` refuses an empty list (script:605-606). A literal implementer breaks every text-only save. F1 (Task 5) is real arithmetic: 126 one-character labels, 126 dots and `test` make 256 characters, beyond 253. Yet plan:79 promises a comment saying "names beyond the DNS limit are not exempt". Variant 2 found neither.

## Strengths claimed
1. **Correct grading of Task 7.** Plan:25 says "Gates that every task must leave green: `uv run pytest tests/worktree_cleanup tests/commands`". The text-only test (test_archive.py:1841-1849) fails at the first run, so the defect cannot ship. No task, template or acceptance line names an empty-set step, and the spec itself says "one `git cat-file --batch` call per save" unconditionally (source.md:122). That makes it Medium, which is what Variant 2 said: "the plan inherits the gap rather than creating it".
2. **Fix modelled on existing code.** Variant 2 points at `_object_hit`'s `if not ids: return None` (script:2957-2958), which I confirmed. The fix is one line that copies a pattern already in the script.
3. **A unique, real Medium (C-003).** source.md:338 allows the packed fixture to be skipped "with the recorded reason". Plan:47 requires "(loose and packed)" with no fallback, while plan:138 gives that fallback only to Task 10.
4. **A correct Note (C-004).** source.md:270 asks nested tests to check notes and output. Plan:23 covers only the reason text. Variant 2 correctly says no outcome changes.
5. **Broader coverage.** Variant 2 adjudicates all 18 unmapped coverage rows with plan citations, and it lists the anchors it re-read.

## Weaknesses identified in Variant 1
1. **F1 is over-graded.** The probes and the regex agree: with `{0,125}`, the 126-label probe is exempt and the 130-label probe is refused (plan:79). The stated reason for widening, "any documentation name up to the DNS limit … is exempt", is true. It is over-inclusive, never under-inclusive. The only false text is the promised `shortcut:` comment. A name longer than 253 characters cannot resolve, so exempting it exposes no real host. Fixing the comment changes no decision, check or behaviour, so the grade is Medium (a misleading code comment), not Blocking. Variant 1's fix, which replaces the probe and adds a total-length check, adds behaviour nobody requires.
2. **F2's own evidence defeats its grade.** Variant 1 writes "breaking the plan's unchanged-test gate". A gap that the gate catches is not absent in substance from a shipped result.
3. **Grade and label disagree.** F1 is graded "Blocking (Decision)" but labelled MEDIUM.
4. **Narrow coverage.** Variant 1 adjudicates only 5 rows and lists no verified anchors.

## Concessions
- Variant 2 missed the Task 5 boundary error completely, and that is a real defect: the comment would ship false.
- Variant 2 labels F2 (graded Medium) as LOW. That has the same grade-and-label mismatch I criticise in Variant 1.
- Variant 2 did not check the regex timing claim, and did not check whether the review-1206 overrides had been accepted.
- Variant 1 may have been assigned only a slice of the rows, which would explain its narrower coverage.

## Shared assumptions (A-001..A-003)
- **A-001: QUALIFY.** A literal implementer may well skip the guard, because plan:100 says to call the helper unconditionally. But the plan:25 gate turns that into a red test, not a shipped bug. Two models to copy are right beside it: `if binary_s:` (script:3042) and the `_object_hit` early return (script:2957).
- **A-002: ACCEPT.** Plan:20 declares MR "the normative requirements". Plan:21 says the review-1206 findings take precedence where they differ, and MR:94-98 matches the plan's reading.
- **A-003: ACCEPT.** It is the stated rule. Applied with the plan:25 gate in view, it gives Medium for Task 7.

## Per-point positions
S-001: winner=V2; confidence=70%; reason=Its verified-anchors list gives positive evidence where V1 gives none.
S-002: winner=V2; confidence=65%; reason=V2 adjudicates all 18 rows with citations, though V1 may have been scoped to a slice.
C-001: winner=V2; confidence=75%; reason=The plan:25 gate catches the empty read and no named step is missing, so Medium is right.
C-002: winner=V1; confidence=80%; reason=V1 found a real arithmetic error V2 missed, though Medium, not Blocking, is the right grade.
C-003: winner=V2; confidence=80%; reason=source.md:338 allows the skip and plan:47 omits it.
C-004: winner=V2; confidence=70%; reason=A real traceability gap, correctly graded Note.
C-005: winner=V2; confidence=55%; reason=True but low value; a Note.
C-006: winner=V2; confidence=70%; reason=V2 re-read the anchors and confirmed them.
X-001: winner=V2; confidence=70%; reason=Neither V1 finding meets a Blocking clause, so PASS stands.
X-002: winner=V2; confidence=75%; reason=A gap that the mandatory gate catches is a non-blocking defect.
X-003: winner=neither; confidence=60%; reason=Both cards mislabel grades, and labels are information, not the grade.
A-001: winner=V2; confidence=65%; reason=V2 also names the gate and the sibling guard that bound the consequence.
A-002: winner=both; confidence=70%; reason=Plan:20 makes MR normative, and both relied on it correctly.
A-003: winner=V2; confidence=65%; reason=Same rule, but V2 applies it consistently to the evidence.

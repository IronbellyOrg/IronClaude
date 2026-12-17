# Round 2: Advocate for Variant 2 (rebuttal)

## Response to criticisms

I concede the Task 7 grade. My Round 1 case was that the mandatory gate (plan:25) catches the gap, so it cannot ship. The grading rule has no clause that lowers a grade because a later test catches the defect. It asks what changes if the text is corrected. Correcting Task 7 changes its required behaviour from "read the ids in one `_read(...)` call" (plan:100) to "zero reads when no id remains, one read otherwise". The text-only save outcome rests on that change, and the plan names that outcome: plan:84 requires `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` to "pass unchanged". That is Blocking (Decision).

My other points do not rescue the grade. The `if binary_s:` guard (script:3042) and `_object_hit`'s early return (script:2957-2958) show the pattern, but Task 7 says "call it over the working and staged patches" with no guard, so a literal implementer is not told to copy either. The spec's "one call per save" (source.md:122) means the plan inherits the gap; inheriting a defect does not make it smaller. The one-sentence fix makes the correction cheap, but the rule grades by consequence, not by fix cost.

Variant 2's sentence "Nothing named rests on it" (variant-2-original.md:11) was therefore wrong.

## Updated assessment

Variant 2's PASS does not stand. The correct verdict is FAIL on one Blocking finding (Task 7). The opponent's withdrawal on Task 5 matches my Round 1 argument: the probes and the `{0,125}` bound agree, and only the promised `shortcut:` comment and the "253 characters, 126 labels" explanation are false. Variant 2 still contributes the packed-fixture skip gap, the two Notes, the 18-row coverage adjudication and the verified anchor list, which the merged card should keep.

## New evidence

- test_archive.py:1841-1849: a text-only edit with no binary must return `wc.UnsharedWork`. With no binary path the id set is empty; script:533-536 refuses empty stdin and script:603-606 refuses an empty id list, so the save is refused instead.
- Task 7's own named test edit (plan:100, test_archive.py:1910-1920) is unaffected: the working deletion of `tokenbin.dat` keeps a real old id, so its set is non-empty. The break is confined to saves with no old binary id, which is the common case.

## Final proposed grades

- Task 7 empty-set gap: Blocking (Decision).
- Task 5 length error: Medium.
- Task 2 packed skip clause: Medium.
- Notes-and-output rule: Note.
- Requirement-id traceability: Note.
- Overall verdict: FAIL.

Points on which I now agree with the opponent:
1. A gate that detects a defect does not lower its grade.
2. plan:84 makes the text-only test a named acceptance outcome that Task 7 contradicts.
3. Decision is a more precise clause than Missing for Task 7.
4. Task 5 is Medium, not Blocking.
5. Grade-and-label mismatches in both cards are immaterial.

No commands were run; only this file was written.

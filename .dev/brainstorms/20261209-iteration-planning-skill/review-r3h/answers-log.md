# Answers log: Clay's answers of 11 December 2026 recorded in the planning design

Brief: review-r3h/decisions-brief-1.md. Editor: single editor, 11 Dec 2026.
File edited: design-spec.md only. No rule changed; the H-8 fix (`review-r3h/h8-fix-text-prepared.md`) is not applied; no review started.
Backup: review-r3h/design-spec-before-answers.md (cmp identical to design-spec.md before any edit; 1252 lines).

## 1. Revision 3f answers: yes to all five

The five questions are those of `result-r3f.md` section 4 (read): `check qa` with the four categories; one ledger per loop; the script-built fix map; the `publish_skill` and `publish_monitor` defaults with `none` calling nothing; one small independent review.

- D23 (the row that states `check qa`, the ledger and the fix map), Why column: added "The new verb `check qa` with the four categories a finding may use, one ledger per loop and the fix map built by a script (`prepare qa` from `fixmap.md`) were confirmed by Clay on 11 December 2026, relayed by the general IronFlow session".
- D26 (the row that states the publish defaults), Why column: added "The defaults (`publish_skill` `pr-submit`, `publish_monitor` 3, and `none` calling nothing) were confirmed by Clay on 11 December 2026, relayed by the general IronFlow session".
- D24 and D25 state none of the five choices, so they are unchanged. "One ledger per loop" is also stated in section 10's bullet of that name and D16 states the ledger per target and input hash; the brief asks for the decisions table only, and D23 is the review-loop row, so the confirmation sits there once.
- Sections 17 and 19 do not list any of the five as pending (grep for the five choices, "pending", "needs Clay", "not ruled" and "working assumption" before the edit: the only "needs Clay" is Q11, the model pin, which is unrelated). So nothing there changed.
- Line 3: one short sentence after the revision 3f sentences: "Clay answered yes to all five revision 3f questions on 11 December 2026, relayed by the general IronFlow session (D23, D26; the small independent review is the `review-r3h/` loop)."

## 2. The two 3g choices marked as working assumptions

The two choices are those of `result-r3g.md` section 3 (read): the approver's `move` ruling stays the one other exception beside `assignee-remove`; any set Status other than empty, `Backlog` or the planned word blocks `Approved`, and a Pipeline of `None` cannot be accepted by a ruling.

- D27: one sentence added at the end of the Decision column: "Two choices in this decision are a working assumption, Clay has not ruled (11 December 2026): the approver's `move` ruling stays the one other exception beside `assignee-remove` (section 11, "Moves, messages, status"), and any set Status other than empty, `Backlog` or the planned word blocks `Approved`, while a Pipeline of `None` cannot be accepted by a ruling (section 7.1)." D27 itself did not state the `move` exception, so the sentence names where it is stated; this is the one mark for the `move` choice.
- Section 7.1 "Values already set": the Status row of the table ("yes (row 7; "The Status", above; working assumption, Clay has not ruled (11 December 2026))") and the `None` sentence ("a Pipeline of `None` cannot be accepted, since a `pipeline` ruling of `None` is refused; working assumption, Clay has not ruled (11 December 2026)").
- Not marked again, as the brief allows one mark per place: line 23, section 7.1 "The Status" paragraph, section 11's shared rule and "Moves, messages, status" paragraph, and the order table row 2. No rule text changed.

## 3. H-8 and line 3

- Line 3's H-8 sentences are kept as they are. Added after "the exact fix text is in that review file and in `result-r3h.md`.": "The fix text is prepared and not applied (`review-r3h/h8-fix-text-prepared.md`)." The H-8 fix itself is not applied, and no review was started.

## Final check output

`cd BS && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"`: last line `Result: PASS` (every row PASS).

`grep -n -i epic design-spec.md`: only lines 3, 54, 73, 91, 288, 407, 482, 568, 897, 976, 995 and 1111, the same allowed lines as before.

No em or en dash in design-spec.md or this log. No new names. design-spec.md keeps its 1252 lines (the edits are inside existing lines).

472f6ce4aaafd5e98e6968634539d2361100b930
## Family notes-wording (from review r2-1, finding F2.1)
defect form: a bullet in facts-notes.md that says what an item body contains, in words the body does not support (a claim of open questions where the body answers them, or a quote joined from a heading and its text).
command: grep -n -F -e 'open questions' -e 'paid plan' -e 'Proposed Solution: Not decided' -- artifacts/facts-notes.md
before:
11:- 826 "Define the release path ...": issue type Feature, but its body says "Proposed Solution: Not decided. The owner needs to pick the promotion rule first; options to choose from", so it is a **decision**.
14:- 723 "Protect master and integration with GitHub rules (parked ...)": titled `[FEATURE]`, but its body says "Nothing below is built or decided", lists options and open questions (is it allowed by the plan, does it need a paid plan) and records that the owner "shelved it for later"; it asks the owner to decide whether to switch on server-side rules, so it is a **decision**. Closed NOT_PLANNED, that closure is the recorded answer (no), so the item stays with `outcome: answered-no`.
coupled sites: facts-notes.md bullets for 357, 826, 571, 574/575, 723 (lines 10-14); the 826 quote joins the heading "Proposed Solution" to the text "Not decided." (facts.json body of 826, lines 12-15), so it is reworded in the same pass.
after:
14:- 723 "Protect master and integration with GitHub rules (parked ...)": titled `[FEATURE]`, but its body says "Nothing below is built or d
(no line names open questions; 'Proposed Solution: Not decided' no longer appears; the 'paid plan' hit is the corrected 723 bullet)

bbd39d39ede2eeea9aaab6583e2335588722e706
## Family band-criterion-misapplied (from review r1-1, finding F1.1)
defect form: a band reached through a criterion that the row's own evidence says is absent, or applied to one row and not to a row with the same kind of evidence.
command: grep -n -F -e 'closing text of 3+ steps' -e 'backlog review' -e 'status review' -- artifacts/reference-bands.md
before:
20:- Items marked weak have a last comment that is a backlog review or a claim summary, not a closing note (545, 387, 523, and the claim summaries 926
28:| 1 | 545 | bug | Simple | done | fit | none reached | no work PR (closing PR 640 is a release PR, skipped); 2 comments; last comment is a status r
30:| 3 | 387 | bug | Medium | done | holdout | closing text of 3+ steps | no linked PR; 3 comments; last comment is a backlog review with 4 planned st
37:| 10 | 523 | feature | Medium | done | fit | closing text of 3+ steps | no linked PR here (the dependency is a Coder PR); 2 comments; last comment 
58:| 31 | 444 | question | Medium | answered-no | fit | answered-no count 4-8 | closed as not planned after a status review, the evaluation was not do
61:| 34 | 574 | question | Medium | done | fit | closing text of 3+ steps | no linked PR; 1 comment: verdict REJECT with measured results on developme
62:| 35 | 575 | question | Medium | done | fit | closing text of 3+ steps | no linked PR; 1 comment: verdict REJECT with measured results on model-vis
coupled sites: rows 387, 523, 545, 574, 575; rule section; disclosure bullets; totals; ledger.txt.
## Family owner-comment-count (from review r1-1, finding F1.2)
defect form: an answered-no count that counts agent-written or third-party comments as owner comments.
command: grep -n -F -e 'owner comments' -- artifacts/reference-bands.md
before:
12:- answered-no items (no work was done, the closure is the answer): count = options + decisions the body asks for + owner comments. 3 or fewer Simpl
53:| 26 | 580 | decision | Medium | answered-no | fit | answered-no count 4-8 | closed by the owner without building; options 2 (build a rule-based pr
54:| 27 | 551 | decision | Complex | answered-no | holdout | answered-no count 9+ | closed as not planned, dropped for now; 11 restrictions to decide,
55:| 28 | 723 | decision | Medium | answered-no | fit | answered-no count 4-8 | closing text says closed as a duplicate of #702 with the plan copied t
58:| 31 | 444 | question | Medium | answered-no | fit | answered-no count 4-8 | closed as not planned after a status review, the evaluation was not do
59:| 32 | 463 | question | Medium | answered-no | fit | answered-no count 4-8 | closed by the owner as not needed now, no research completed; proposal
60:| 33 | 320 | question | Medium | answered-no | holdout | answered-no count 4-8 | closed as no longer wanted; 6 comparison asks, owner comments 2: c
63:| 36 | 573 | question | Medium | answered-no | holdout | answered-no count 4-8 | closed by Clay's decision, optional input to #571 and #572; option
coupled sites: rows 580, 551, 723, 444, 463, 320, 573; the rule line for answered-no counts; totals; ledger.txt.
after:
10:- Medium: 2 or 3 counted areas; or 100 to 299 counted lines; or 6 to 9 comments; or a closing note or resul
12:- answered-no items (no work was done, the closure is the answer): count = options + decisions the body ask
20:- Items marked weak have a last comment that is a backlog review, status review or claim summary, not a clo
28:| 1 | 545 | bug | Simple | done | fit | none reached | no work PR (closing PR 640 is a release PR, skipped)
30:| 3 | 387 | bug | Simple | done | holdout | none reached | no linked PR; 3 comments; last comment is a back
37:| 10 | 523 | feature | Simple | done | fit | none reached | no linked PR here (the dependency is a Coder PR
54:| 27 | 551 | decision | Complex | answered-no | holdout | answered-no count 9+ | closed as not planned, dro
55:| 28 | 723 | decision | Medium | answered-no | fit | answered-no count 4-8 | closing text says closed as a 
58:| 31 | 444 | question | Simple | answered-no | fit | answered-no count 3 or fewer | closed as not planned a
60:| 33 | 320 | question | Medium | answered-no | holdout | answered-no count 4-8 | closed as no longer wanted
61:| 34 | 574 | question | Medium | done | fit | closing text of 3+ steps | no linked PR; 1 comment: verdict R
62:| 35 | 575 | question | Medium | done | fit | closing text of 3+ steps | no linked PR; 1 comment: verdict R
63:| 36 | 573 | question | Simple | answered-no | holdout | answered-no count 3 or fewer | closed by Clay's de
12:- answered-no items (no work was done, the closure is the answer): count = options + decisions the body ask
53:| 26 | 580 | decision | Medium | answered-no | fit | answered-no count 4-8 | closed by the owner without bu
54:| 27 | 551 | decision | Complex | answered-no | holdout | answered-no count 9+ | closed as not planned, dro
55:| 28 | 723 | decision | Medium | answered-no | fit | answered-no count 4-8 | closing text says closed as a 
58:| 31 | 444 | question | Simple | answered-no | fit | answered-no count 3 or fewer | closed as not planned a
59:| 32 | 463 | question | Simple | answered-no | fit | answered-no count 3 or fewer | closed by the owner as 
60:| 33 | 320 | question | Medium | answered-no | holdout | answered-no count 4-8 | closed as no longer wanted
63:| 36 | 573 | question | Simple | answered-no | holdout | answered-no count 3 or fewer | closed by Clay's de

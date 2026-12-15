23b5bbfee7884ef3fc14f0d027add4f9ec4388b4 tree=c1ce6e4f4cc78aa3a25141769138e1644883724a
AC marks (reviewer, verbatim):
- T5.AC1 met. t5-pointers.log:2 records the heading "## The worker loop" (cards.md:11); the pointers at themes.md:3, links.md:3 and review.md:3 name it.
- T5.AC2 unmet, because of F1.1. The code half holds: workers.py:41 defines GUARD_SHA256, workers.py:170 compares it in preflight. The sentence is live at cards.md:5. The saved log does not show it.
- T5.AC3 met. t5-citations.log is empty.
- T5.AC4 met on the log alone (t5-test.log:2, "1468 passed").
F1.1 sev=blocking trigger=B1 ac=T5.AC2 at=.dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t5-guardhash.log:1 anchor="shows a sentence that names the guard script hash check" chk=y,n,n,n family=evidence-log fix=re-run the cards.md grep so the full matching sentence is saved first=A1 origin=new: Line 1 of the log is cut off at "one prompt pro" and never reaches the sha256 sentence.
F1.2 sev=minor trigger=none ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:327 anchor=scripts/lib/cards.py:333-352 chk=n,n,n,n family=ref-completeness fix=optional first=A1 origin=new: cards.md:7 does not list the open-question rules check_card enforces (kind from question_kinds, an answered link on the card's own issue, a gate-kind question never answered inside the work).
F1.3 sev=minor trigger=none ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py:33 anchor=scripts/lib/links.py:32-35 chk=n,n,n,n family=ref-completeness fix=optional first=A1 origin=new: links.md:11 lists "lifts, clears, grants, sets or decides"; the code refuses a wider set of verbs.

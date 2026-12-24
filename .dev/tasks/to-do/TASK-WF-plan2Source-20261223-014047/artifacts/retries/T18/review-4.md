29f92c55f286eff01a3104eb27397bd7043530e3 tree=32752d9051006b1079ddcb34a8bd88c3c0f4772d
The reviewer numbered these F5.1 to F5.3; they are F4.4 to F4.6 (attempt 4, re-review of the repair).
T18.AC1 met: `src/superclaude/cli/review/decide/pipeline/cards.py:142`, `src/superclaude/cli/review/decide/pipeline/cards.py:277`, `tests/review/decide/test_cards.py:227`, `tests/review/decide/test_cards.py:242`
T18.AC2 met: `src/superclaude/cli/review/decide/pipeline/cards.py:420`, `tests/review/decide/test_cards.py:201`, `tests/review/decide/test_cards.py:706`, `tests/review/decide/test_cards.py:744`
T18.AC3 met: `src/superclaude/cli/review/decide/pipeline/cards.py:105`, `tests/review/decide/test_cards.py:781`
F4.1 resolved
F3.1 resolved
F3.2 resolved
F3.3 resolved
F2.1 resolved
F2.2 resolved
F2.3 resolved
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F1.6 resolved
F1.7 resolved
F1.8 resolved
F1.9 resolved
F1.10 resolved
F4.4 sev=blocking trigger=B2 ac=scope at=.dev/issues/917/spec/decide-spec.md:163 anchor=src/superclaude/cli/review/decide/pipeline/cards.py:29 chk=n,y,n,n family=spec-overclaim fix=name the lists that may say none and say the premise lists may not first=A4 origin=late: the added spec sentence says any list with nothing to hold says `none: <reason>`, but the gate refuses that for premises, premise_ids and authority_labels.
F4.5 sev=note trigger=none ac=scope at=src/superclaude/cli/review/decide/pipeline/cards.py:271 chk=n,n,n,n first=A4 origin=late: a DECIDED card with every claim unverified fails the card gate because its owner labels become Unverified; that follows the spec rule, and the all-unverified test covers only an open card.
F4.6 sev=minor trigger=none ac=scope at=src/superclaude/cli/review/decide/pipeline/render.py:123 chk=n,n,n,n first=A4 origin=late: after a card is rewritten and before it is checked again, its page still lists the old version's unverified values under Unknowns; the page is marked not passed.
F4.4 resolved
F4.1 resolved

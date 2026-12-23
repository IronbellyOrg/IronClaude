29f92c55f286eff01a3104eb27397bd7043530e3 tree=5c2cb17538bf829a3217962da9efdb18cff8526a
T18.AC1 met: `src/superclaude/cli/review/decide/pipeline/cards.py:235`, `tests/review/decide/test_cards.py:219`, `tests/review/decide/test_cards.py:234`, `tests/review/decide/test_cards.py:240`
T18.AC2 met: `src/superclaude/cli/review/decide/pipeline/cards.py:276`, `tests/review/decide/test_cards.py:193`, `tests/review/decide/test_cards.py:490`
T18.AC3 unmet (F1.2, F1.3, F2.1): `src/superclaude/cli/review/decide/pipeline/cards.py:40`, `src/superclaude/cli/review/decide/pipeline/cards.py:158`, `src/superclaude/cli/review/decide/pipeline/render.py:203`
F1.1 resolved
F1.2 open
F1.3 open
F1.4 resolved
F1.5 resolved
F1.6 resolved
F1.7 resolved
F1.8 resolved
F1.9 resolved
F1.10 resolved
F1.2 sev=blocking trigger=B1 ac=T18.AC3 at=src/superclaude/cli/review/decide/pipeline/cards.py:158 anchor="The rendered pack and chat view contain no text that says or implies owner approval of a pick" chk=y,n,n,n family=approval-check fix=check the label of every premise row, not the last row of each id, and refuse two rows with one id first=A1 origin=new: two premise rows with the same id let a forged owner label through: an `Owner answer` row with no evidence placed before the normal row passes the gate and is printed.
F1.3 sev=blocking trigger=B1 ac=T18.AC3 at=src/superclaude/cli/review/decide/pipeline/cards.py:40 anchor="The rendered pack and chat view contain no text that says or implies owner approval of a pick" chk=y,n,n,n family=approval-check fix=catch these phrasings too and test them first=A1 origin=new: these pass: 'The pick carries the owner's approval.', 'The owner gave the approval.', 'The owner has given the go-ahead.', 'Owner sign-off received.' The reviewer notes that a wording check can never catch every paraphrase.
F2.1 sev=blocking trigger=B1 ac=T18.AC3 at=src/superclaude/cli/review/decide/pipeline/render.py:203 anchor="The rendered pack and chat view contain no text that says or implies owner approval of a pick" chk=y,n,n,n family=echoed-text fix=remove approval wording from every defect line in the banner, whether or not the card fails the gate, and test a contradicted claim the verifier added first=A2 origin=fix-induced: the claim check now copies claim text into the defect list (claims.py:412-416); for a claim the verifier added that is the verifier's own words, and the card can still pass the gate, so 'a checked claim is contradicted: The owner approved green.' appears in pack.md and the chat view. Old gate defects that quote a bad value take the same route after a rewrite.
F2.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/pipeline/cards.py:249 anchor="each labelled premise has words" chk=n,n,n,y family=premise-words fix=require a `premises` row for every id in `premise_ids` and `flips[].premises` first=A2 origin=late: an id that exists only in the evidence file passes the gate without a row: a decided card never shows 'Owner answer' or the premise's words, and a flip line prints the raw '(premise: e1)'.
F2.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/render.py:7 anchor=src/superclaude/cli/review/decide/pipeline/cards.py:128 chk=n,y,n,n family=unexplained-code fix=also scan the `none: <reason>` texts of options, pick, flips and glossary for unexplained codes first=A2 origin=late: the renderer says it stops on any code the glossary does not explain, but 'none: Q9 settled it' passes and Q9 is printed.

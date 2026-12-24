29f92c55f286eff01a3104eb27397bd7043530e3
reviewed=262876cc7be3c248093bbc984e00ca15a4a47a7e ref=r4-1
F4.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/pipeline/cards.py:363 anchor="a test shows a card with every claim marked unverified still passes the card format check" chk=n,n,n,y family=unverified-rewrite fix=leave the leading 'UNVERIFIED:' mark out of the word count, and test a card at the 700-word limit with every claim unverified first=A4 origin=new: a 700-word card passed the gate, then failed at 746 words once its claims were marked unverified, which uses one of its two repairs.
applied tree=32752d9051006b1079ddcb34a8bd88c3c0f4772d

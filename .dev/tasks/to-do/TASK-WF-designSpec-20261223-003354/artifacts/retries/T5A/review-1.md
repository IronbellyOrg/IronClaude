e8549df0e652265aee462426ed96af77c36177c2 tree=40f1bf106119eac975fb629e3610a4b795a99522
A.AC1 met src/superclaude/cli/review/handoff/facts.py:336 (also facts.py:304-311, publish.py:452-456, contract.py:180-185)
A.AC2 met src/superclaude/cli/review/handoff/facts.py:317-327 (test_review_handoff_facts.py:340-353)
A.AC3 met tests/review/test_review_handoff_facts.py:293-337
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/handoff/contract.py:120 anchor=src/superclaude/cli/review/handoff/contract.py:120-128 chk=n,y,n,n family=gate-rejects-genuine-instruction fix=longest match first first=A1 origin=new: an instruction contained in a later one makes the gate reject the later one.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/handoff/contract.py:119 anchor=src/superclaude/cli/review/handoff/contract.py:119 chk=n,y,n,n family=gate-rejects-genuine-instruction fix=match the quote with and without its list marker first=A1 origin=new: an instruction typed as a list item is rejected.
F1.3 sev=minor trigger=none ac=scope at=src/superclaude/cli/review/handoff/facts.py:65 anchor=none chk=n,n,n,n family=typed-placeholder-drops-message fix=match only known sender tags first=A1 origin=new: a typed placeholder such as <output-dir> drops the whole message.
F1.4 sev=minor trigger=none ac=scope at=src/superclaude/cli/review/handoff/contract.py:128 anchor=none chk=n,n,n,n family=empty-section-wording fix=compare in lower case first=A1 origin=new: "None" is rejected for an empty section.
F1.1 resolved
F1.2 resolved

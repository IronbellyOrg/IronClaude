c12533262957d07ebd0c0b2ded18be8f91217894
A1 r1-1 F1.3 medium src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:200 ac=scope n,n,n,n check cards does not flag a card whose area differs from an area whose title_words the issue title holds (REQ 7.5; design silent)
A1 r1-1 F1.4 medium src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:605 ac=scope n,n,n,n check cards prints the count and the first problem only; the rest are in the receipt
A1 r1-1 F1.5 medium src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:537 ac=scope n,n,n,n a run with no open in-scope issues writes no manifest, so check cards fails and wave 2 cannot end
A1 r1-1 F1.6 medium src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:61 ac=scope n,n,n,n labels, milestone, issue type, picked-up evidence and the stub Title line sit outside the data blocks
A1 r1-1 F1.7 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:245 ac=scope n,n,n,n a key table mismatch shows as a usage error code
A1 r1-1 F1.8 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:34 ac=scope n,n,n,n batches are by repository only; a rebuild with fewer batches leaves old batch files that ends_2 still globs
A2 r2-1 F2.1 medium src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:51 ac=scope n,n,n,n read_comments writes no comment link or id, so the answered link check is format only
A2 r2-1 F2.2 medium src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:252 ac=scope n,n,n,n known keys include pull request keys, so a card can name a pull request as an issue dependency

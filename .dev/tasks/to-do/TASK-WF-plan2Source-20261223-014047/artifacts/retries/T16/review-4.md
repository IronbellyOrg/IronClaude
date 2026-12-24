331b72e45836afd6f6e78bd77420acf2319b4488 tree=29985d1e9e7c32ccc0baf51f6141da3e69b050cf
- **T16.AC1 (the judge gets objections with no stance names, after the four criteria): met.** `src/superclaude/cli/review/decide/pipeline/debate.py:262` keeps only the card id and objection text. The criteria are at `src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:14`, and the test is at `tests/skills/test_decide_debate.py:87`.
- **T16.AC2 (a pick said to have won by number of advocates is rejected, and a combined option must be new): unmet, because of F4.1.** The combined-option half works (`tests/skills/test_decide_debate.py:304`). The gap is in the count check at `src/superclaude/cli/review/decide/pipeline/debate.py:80`.
- **T16.AC3 (seats use only the four slot names, and a missing slot gives a named error): met.** See `src/superclaude/cli/review/decide/pipeline/debate.py:92` and `tests/skills/test_decide_debate.py:365`.
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F1.6 resolved
F2.1 resolved
F2.2 resolved
F3.1 resolved
F3.2 resolved
F3.3 resolved
F3.4 resolved
F4.1 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:80 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Stop listing phrasings. On a decision that is not about advocates or stances, refuse any mention of either word in a reply, objection or rebuttal answer (make the first count pattern in `TOPICS` just `_WHO`), say so in `advocate.md` and `judge.md`, and add these sentences to the rejection test first=A4 origin=new: Some results that name advocates and say a pick won on their numbers are still accepted. The reply check passed "It won three to one among the advocates.", "Among the advocates, it won three to one.", "It was the most backed option among the advocates." and "It won on advocate count." The code's stated limit only covers vote counts that name no advocate.
F4.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/debate.py:126 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:126 chk=n,y,n,n family=vote-count fix=Skip the patterns that name no advocate or stance in a sentence that really is a question (it opens with Should, Does, Do, If, Is, What, When or Which), keep the earlier rejection sentences rejected, and add these questions to the accepted test first=A4 origin=new: Ordinary technical questions cannot be debated at all, and the error wrongly says they argue "from a number of advocates". The first-round advocate brief refuses "If no node has a majority, should the leader step down?", "If the replicas were unanimous, do we skip the repair job?" and "Does the outvoted replica get rebuilt, or dropped?". It also refuses "The blue logo got 12 votes in the user poll. Which logo do we ship?", which this fix would not cover because the count sits in a plain statement.
F4.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/debate.py:248 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:248 chk=n,y,n,n family=seal fix=Store only `id`, `name` and `description` for each advocate option, and test that an extra key does not reach the judge brief first=A2 origin=new: The file's opening note says "the judge never learns which stance wrote what", but any extra field an advocate puts inside its option is copied into the judge brief. A reply with `"stance": "change"` inside the option passed the advocate check, and the judge brief printed it.

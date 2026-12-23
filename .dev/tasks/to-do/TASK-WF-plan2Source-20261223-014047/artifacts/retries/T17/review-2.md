f0d39e5e41e54ac3d65d71a72c9f9f313a693ae6 tree=60bf63379e0da3e7a84bd8e3f88038d79f82800f
T17.AC1 met: T17.AC1@src/superclaude/cli/review/decide/pipeline/claims.py:262, T17.AC1@src/superclaude/cli/review/decide/pipeline/claims.py:321, T17.AC1@tests/review/decide/test_claims.py:79, T17.AC1@tests/review/decide/test_claims.py:92
T17.AC2 met: T17.AC2@src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md:5, T17.AC2@src/superclaude/cli/review/decide/pipeline/claims.py:189, T17.AC2@tests/review/decide/test_claims.py:157
T17.AC3 met: T17.AC3@src/superclaude/cli/review/decide/pipeline/claims.py:215, T17.AC3@tests/review/decide/test_claims.py:193
F1.1 resolved
F1.3 resolved
F1.5 resolved
F1.6 resolved
F1.9 resolved
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:54 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:53 chk=n,y,n,n family=extraction fix=do not take a date or an unrelated count as a further list number (for example, add `(?!-\d)` after the further number, and for issue lists require `#` or at least three digits), and add a test first=A2 origin=fix-induced: the new list matching invents claims. "It merged in issue 1623, 2026-12-23." yields the claim "issue 2026-12", and "Issue 409 and 3 tests cover it." yields "Issue 3" (both reproduced in memory). The verifier must give each invented claim a row, and a "contradicted" or "unverified" answer then sends the card back to the judge or marks its field UNVERIFIED for a reference the card never made.
F2.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:86 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:94 chk=n,y,n,n family=extraction fix=split only at list separators (comma, "and", "or") so that "a to b" and "a-b" stay one claim, and add a test first=A2 origin=fix-induced: the list splitting breaks up a line range. "See lines 91 to 93." now yields "lines 91" and "lines 93" (reproduced in memory), so the range the card cites is no longer a claim of its own and line 92 appears only inside the sentence text.

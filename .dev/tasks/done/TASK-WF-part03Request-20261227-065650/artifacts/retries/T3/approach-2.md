7ea8a1b6a3f706b68b752208d76b3ef9a7d6a6ff
Implementer claims (attempt 2, the one fix pass after the first review):
- Built wordlist.txt, ftd/protect.py and tests/test_protect.py in attempt 1; the review raised three blockers (path strip, spaced phrase, capitalised prefix).
- The fix pass removed only the first location key's path, collapsed white space before the word match and let a prefix start at a lower-to-upper change.
- The new test cases were written in the same edit as the code and were not run against the old code first.
- Believed met: all eight criteria, by tests/test_protect.py, ./artifacts/t3-red.md and ./artifacts/t3-green.md.

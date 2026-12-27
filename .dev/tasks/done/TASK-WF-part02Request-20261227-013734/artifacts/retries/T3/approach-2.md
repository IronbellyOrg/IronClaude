00cb8ae77a6cb5f3deeb77135e33ae4a42746868
Implementer claims (attempt 2, the one fix pass after the first review):
- Built ftd/reply.py (the reader of a reviewer's reply) and tests/test_reply.py in attempt 1; the first review met all 14 criteria and raised three blockers.
- F1.1: the end check of the mark pattern was changed from (?![A-Za-z0-9_]) to (?!{_RUN}[A-Za-z0-9]) so that underscore bold after met or unmet is read.
- F1.2: the look-behind of the finding id pattern dropped the underscore.
- F1.3: the docstring sentence that pointed to LEFT-OUT-RULES.md was replaced by a plain list of accepted differences.
- F1.4 (minor, same line as F1.1): the mark pattern was rewritten so that no two runs of marks stand side by side.
- Why this approach: the run of marks was put inside the look-ahead to refuse metx and met_x while skipping marks; it also refuses a code-marked citation that touches the word, which the second review found (F2.1).
- Believed met: T3.AC1 to T3.AC13 by tests/test_reply.py, T3.AC14 by ./artifacts/t3-red.md and ./artifacts/t3-green.md.

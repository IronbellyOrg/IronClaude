model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

The finding is correct. The test asserts only `worst < LARGE_LIMIT_S` (3.5 s), so a guard that is slower on every run but stays under 3.5 s passes.

T7.AC1: earlier attempts missed it because a scope finding sits on the note's risk line (review-2.md:8): the line promised that a guard slower on every run "is still caught", but the code compares only the slowest timed run with 3.5 s (tests/hooks/test_launch_level_guard.py:1309, :1321). Change: keep LARGE_RUNS = 10, make fresh recordings, write the risk line from the assertion itself and check every other claim the same way.
T7.AC2: the reviewer marked it met (review-2.md:6); the same note failed on the risk line. Change: keep the owner-approval sentence as its own bullet, with no claim about what the test still catches.

differs-by: every factual sentence in the note and the patch comment is written from a named source line or saved output line, and a sentence with no such line is cut.

The numbered steps are copied into ../T7_brief-3.md.

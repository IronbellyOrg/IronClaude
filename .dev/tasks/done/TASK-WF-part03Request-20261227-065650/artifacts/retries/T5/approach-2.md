f8797dbfa94c1298e3fdd759ee4ef6e427b02691
Implementer claims (attempt 2, the one fix pass after the first review):
- Built parse_disprove in ftd/reply.py and check_rulings, outcome and b_today in ftd/disprove.py, tests in tests/test_disprove.py.
- The first review raised two blockers: the trigger text ran across the later fields; bold marks around the path were not stripped.
- The fix made the trigger stop before `path=` or `wrong=` that follows white space and marks, and stripped stars from the path. New cases were seen to fail first (t5-red-2.md).
- Believed met: all ten criteria.

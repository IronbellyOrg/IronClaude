035e839118a5c84199f94026f1b9fc0e315ee75c
Implementer claims (attempt 2, the one fix pass after the first review):
- Attempt 1 wrote LEFT-OUT-RULES.md, tests/test_arm_a_purity.py and the README lines and saved the checks of the whole change; the first review met 8 of 9 criteria and raised five blockers, all in LEFT-OUT-RULES.md.
- F1.1: added a reduced-rule line on the widened quote checks (live lines 58, 61, 140).
- F1.2: added a left-out line on the route to cannot-verify for a criterion that cannot be observed (live lines 54, 121, 128).
- F1.3: rewrote the sentence on the origins inherited, new and unknown from the live file.
- F1.4: rewrote the sentence on a line with a finding id and a chk= key, and added "Such a line that starts with a criterion id is read as a mark", which the second review found false (F2.1): it is read as a mark only when met or unmet follows the criterion id.
- F1.5: narrowed the limit on a forbidden path in code marks.
- Not seen by either attempt: the live rule of line 350 (a citation into a forbidden folder gives cannot-verify without condition) is reduced by "blocks first" and has no line (F2.2).
- Believed met: T5.AC2 to T5.AC9 as the second review marks them.

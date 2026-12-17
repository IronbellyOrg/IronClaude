45f948b731c85068bb74101d8c19975f28fda879
family: counts-asserted-against-themselves
defect form: a test compares a computed value with the function that computes it instead of with a literal.
command: grep -n "board_counts" tests/skills/iteration_plan/test_wave_11_end.py
before: five = closeout.board_counts(planned); assert body["board"] == five
coupled sites: the clean-run block test (journal counts in board) and the escalation counts item.
after (counts-asserted-against-themselves): the failed, drifted and restricted test asserts the literal counts (written 4, unchanged 2, closed 0, restricted 2, mismatches 6) in the journal and in the block; the other findings of the first review (SKILL.md wording, per-kind restricted wording, the interrupted item, the full not-built sentences, the outcome, ends_11 edges) are fixed in the same pass.

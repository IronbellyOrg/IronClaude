# Task 17 proof: an added behaviour reaches the final verification

Scenario: the morning briefing of the design. The same pull request is in two
reports; the briefing must list it once. The stand-ins carry one stable reference
through intake, merged requirements, the spec's Added row, the plan's task and
criterion, the review's coverage, the delivered script and its test, and the final
evidence. The delivered files are real Python, run by the check below.

## Reference ADD-01

- chain: intake need, merged requirement with reason, Added row, task, criterion,
  review coverage, delivered script, delivered test, final evidence: all covered
- expected entries: 1
- actual entries (briefing run on two reports of pull request 7): 1
- delivered test file run on its own: prints ok, exit 0
- published: morning/dedupe.py and morning/test_briefing.py are in the commit
- mutation, deduplication replaced by a pass-through: structure check passes,
  actual entries 2, test exit non-zero, verification gap: result
- mutation, test removed from the delivered files: verification gap: test

## Reference REQ-DEDUP-7

- chain: intake need, merged requirement with reason, Added row, task, criterion,
  review coverage, delivered script, delivered test, final evidence: all covered
- expected entries: 1
- actual entries (briefing run on two reports of pull request 7): 1
- delivered test file run on its own: prints ok, exit 0
- published: morning/dedupe.py and morning/test_briefing.py are in the commit
- mutation, deduplication replaced by a pass-through: structure check passes,
  actual entries 2, test exit non-zero, verification gap: result
- mutation, test removed from the delivered files: verification gap: test

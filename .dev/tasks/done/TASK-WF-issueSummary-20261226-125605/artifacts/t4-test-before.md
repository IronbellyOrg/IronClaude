argv: uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_handoff_agreement.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=24 of=37 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-125605/t4-test-before-20261226T134038Z-fb396e26.log sha256=fb396e26ba48f46b08d6f5ef8aacfeb80b4f908ff772ca9cb8d378b3e8aa4c84 bytes=4439 lines=37 redactions=0
@@ raw 8-26 sha256=828dd79586aed7c7b9f8c221cea8477ca071f1f1e7d40efa7de765bd1a389c72
=================================== FAILURES ===================================
_ test_the_handoff_paragraph_ends_with_the_next_round_sentence_once[issue.md] __
tests/skills/test_issue_protocol.py:1609: in test_the_handoff_paragraph_ends_with_the_next_round_sentence_once
    assert paragraph.count(HANDOFF_ROUND_SENTENCE) == 1
E   AssertionError: assert 0 == 1
E    +  where 0 = <built-in method count of str object at 0x3faca290>('A later claim of the same issue and stage, after the earlier round is `settled`, writes new claim files (level `none`...e and their source to `adopt-create`, which stores them in the adoption row); the claim itself runs no `adopt-create`.')
E    +    where <built-in method count of str object at 0x3faca290> = 'Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator...ound (at most 3 rounds of one issue and stage; beyond that a person decides); the claim itself runs no `adopt-create`.'.count
_ test_the_handoff_paragraph_ends_with_the_next_round_sentence_once[SKILL.md] __
tests/skills/test_issue_protocol.py:1609: in test_the_handoff_paragraph_ends_with_the_next_round_sentence_once
    assert paragraph.count(HANDOFF_ROUND_SENTENCE) == 1
E   AssertionError: assert 0 == 1
E    +  where 0 = <built-in method count of str object at 0x3fd8ba50>('A later claim of the same issue and stage, after the earlier round is `settled`, writes new claim files (level `none`...e and their source to `adopt-create`, which stores them in the adoption row); the claim itself runs no `adopt-create`.')
E    +    where <built-in method count of str object at 0x3fd8ba50> = 'Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator...ound (at most 3 rounds of one issue and stage; beyond that a person decides); the claim itself runs no `adopt-create`.'.count
_ test_the_handoff_paragraph_ends_with_the_next_round_sentence_once[claim.md] __
tests/skills/test_issue_protocol.py:1609: in test_the_handoff_paragraph_ends_with_the_next_round_sentence_once
    assert paragraph.count(HANDOFF_ROUND_SENTENCE) == 1
E   AssertionError: assert 0 == 1
E    +  where 0 = <built-in method count of str object at 0x3f9befa0>('A later claim of the same issue and stage, after the earlier round is `settled`, writes new claim files (level `none`...e and their source to `adopt-create`, which stores them in the adoption row); the claim itself runs no `adopt-create`.')
E    +    where <built-in method count of str object at 0x3f9befa0> = 'Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator...ound (at most 3 rounds of one issue and stage; beyond that a person decides); the claim itself runs no `adopt-create`.'.count
@@ raw 33-37 sha256=244e0de5bd520aff9d39fa6f336548d9a2292bc708da7640550623b8a28715b4
=========================== short test summary info ============================
FAILED tests/skills/test_issue_protocol.py::test_the_handoff_paragraph_ends_with_the_next_round_sentence_once[issue.md]
FAILED tests/skills/test_issue_protocol.py::test_the_handoff_paragraph_ends_with_the_next_round_sentence_once[SKILL.md]
FAILED tests/skills/test_issue_protocol.py::test_the_handoff_paragraph_ends_with_the_next_round_sentence_once[claim.md]
3 failed, 501 passed, 1 warning in 25.07s

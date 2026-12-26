argv: uv run pytest tests/skills/test_worker_contract.py tests/skills/test_issue_handoff_agreement.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=55 of=86 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-125605/t3-test-before-20261226T133320Z-fd5c0c1b.log sha256=fd5c0c1bf20897ccf33227f3f54d340fbb5b7bf736ea0d573b9d85a1818f442c bytes=9599 lines=86 redactions=0
@@ raw 26-69 sha256=4bc12051ef59a27044b450e6854a76c66aea8406ded705c75564dd95983176c7
=================================== FAILURES ===================================
____ test_h4_h6_and_h9_state_the_round_rule_and_drop_the_old_key_sentences _____
tests/skills/test_worker_contract.py:8449: in test_h4_h6_and_h9_state_the_round_rule_and_drop_the_old_key_sentences
    assert _round_rule_problems(_duties()) == []
E   assert ['H6 Enforce ...approvals.md'] == []
E     
E     Left contains 4 more items, first extra item: "H6 Enforce and reserve: the person's quoted words, their date and their source as `--approval-words`, `--approval-date` (`YYYY-MM-DD`) and `--approval-source`"
E     Use -v to get more diff
_ test_round_rule_phrase_deletion_is_detected[H6 Enforce and reserve-phrase14] _
tests/skills/test_worker_contract.py:8458: in test_round_rule_phrase_deletion_is_detected
    assert phrase in line
E   assert "the person's quoted words, their date and their source as `--approval-words`, `--approval-date` (`YYYY-MM-DD`) and `--approval-source`" in '  6. **H6 Enforce and reserve.** Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number ...ds `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached.'
_ test_round_rule_phrase_deletion_is_detected[H6 Enforce and reserve-the adoption row stores all three] _
tests/skills/test_worker_contract.py:8458: in test_round_rule_phrase_deletion_is_detected
    assert phrase in line
E   AssertionError: assert 'the adoption row stores all three' in '  6. **H6 Enforce and reserve.** Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number ...ds `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached.'
_ test_round_rule_phrase_deletion_is_detected[H6 Enforce and reserve-refused as `approval-missing` and writes nothing] _
tests/skills/test_worker_contract.py:8458: in test_round_rule_phrase_deletion_is_detected
    assert phrase in line
E   AssertionError: assert 'refused as `approval-missing` and writes nothing' in '  6. **H6 Enforce and reserve.** Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number ...ds `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached.'
_____________ test_h6_uses_the_words_the_adopt_create_command_uses _____________
tests/skills/test_worker_contract.py:8477: in test_h6_uses_the_words_the_adopt_create_command_uses
    assert ROUND_APPROVAL_PHRASE in _step_line("H6 Enforce and reserve")
E   assert "the person's quoted words, their date and their source" in '  6. **H6 Enforce and reserve.** Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number ...ds `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached.'
E    +  where '  6. **H6 Enforce and reserve.** Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number ...ds `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached.' = _step_line('H6 Enforce and reserve')
_______ test_the_contract_says_how_the_round_rule_works_in_h4_h6_and_h9 ________
tests/skills/test_issue_handoff_agreement.py:282: in test_the_contract_says_how_the_round_rule_works_in_h4_h6_and_h9
    check_round_text(_read()[2])
tests/skills/test_issue_handoff_agreement.py:272: in check_round_text
    assert phrase in steps[n][1], f"H{n} lost {phrase!r}"
E   AssertionError: H6 lost "the person's quoted words, their date and their source as `--approval-words`, `--approval-date` (`YYYY-MM-DD`) and `--approval-source`"
E   assert "the person's quoted words, their date and their source as `--approval-words`, `--approval-date` (`YYYY-MM-DD`) and `--approval-source`" in " Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number <N> --source <the claim's issue ... `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached.\n"
_________ test_losing_a_round_phrase_fails_the_round_check[6-phrase12] _________
tests/skills/test_issue_handoff_agreement.py:291: in test_losing_a_round_phrase_fails_the_round_check
    assert phrase in step
E   assert "the person's quoted words, their date and their source as `--approval-words`, `--approval-date` (`YYYY-MM-DD`) and `--approval-source`" in " Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number <N> --source <the claim's issue ... `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached.\n"
_ test_losing_a_round_phrase_fails_the_round_check[6-the adoption row stores all three] _
tests/skills/test_issue_handoff_agreement.py:291: in test_losing_a_round_phrase_fails_the_round_check
    assert phrase in step
E   assert 'the adoption row stores all three' in " Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number <N> --source <the claim's issue ... `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached.\n"
_ test_losing_a_round_phrase_fails_the_round_check[6-refused as `approval-missing` and writes nothing] _
tests/skills/test_issue_handoff_agreement.py:291: in test_losing_a_round_phrase_fails_the_round_check
    assert phrase in step
E   assert 'refused as `approval-missing` and writes nothing' in " Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number <N> --source <the claim's issue ... `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached.\n"
@@ raw 76-86 sha256=b9040ff60755db2ff6370a7819f791950d808ee5a8688f9a57b7dc48a511eede
=========================== short test summary info ============================
FAILED tests/skills/test_worker_contract.py::test_h4_h6_and_h9_state_the_round_rule_and_drop_the_old_key_sentences
FAILED tests/skills/test_worker_contract.py::test_round_rule_phrase_deletion_is_detected[H6 Enforce and reserve-phrase14]
FAILED tests/skills/test_worker_contract.py::test_round_rule_phrase_deletion_is_detected[H6 Enforce and reserve-the adoption row stores all three]
FAILED tests/skills/test_worker_contract.py::test_round_rule_phrase_deletion_is_detected[H6 Enforce and reserve-refused as `approval-missing` and writes nothing]
FAILED tests/skills/test_worker_contract.py::test_h6_uses_the_words_the_adopt_create_command_uses
FAILED tests/skills/test_issue_handoff_agreement.py::test_the_contract_says_how_the_round_rule_works_in_h4_h6_and_h9
FAILED tests/skills/test_issue_handoff_agreement.py::test_losing_a_round_phrase_fails_the_round_check[6-phrase12]
FAILED tests/skills/test_issue_handoff_agreement.py::test_losing_a_round_phrase_fails_the_round_check[6-the adoption row stores all three]
FAILED tests/skills/test_issue_handoff_agreement.py::test_losing_a_round_phrase_fails_the_round_check[6-refused as `approval-missing` and writes nothing]
9 failed, 1773 passed, 1 warning in 7.46s

argv: uv run pytest tests/skills/test_stoprule_script.py -q -p no:cacheprovider -k 'over_25 or 25_word or every_other_fault or overlong_why'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=47 of=54 truncated=no
raw: .dev/evidence/TASK-WF-issue1944OfIronb-20261226-213827/t1-red-20261226T214708Z-edb8647f.log sha256=edb8647f21ab9022a0e8fc009c39393ebff129dcfc85951644f5fa2bf98bbc06 bytes=4488 lines=54 redactions=0
@@ raw 2-38 sha256=13c0fb6cb46917144a73d1809022a40726e1affe67084d3c81fa6e3cc1a47f94
=================================== FAILURES ===================================
__________________ test_over_25_word_why_is_accepted_and_cut ___________________
tests/skills/test_stoprule_script.py:852: in test_over_25_word_why_is_accepted_and_cut
    assert code == 0, out
E   AssertionError: apply-grades: batch B1 rejected (why missing or over 25 words for C1); rerun this batch once with grade-prep
E     
E   assert 3 == 0
_ test_every_other_fault_still_rejects_the_reply[repeated-cid-unknown or repeated cid-overlong] _
tests/skills/test_stoprule_script.py:930: in test_every_other_fault_still_rejects_the_reply
    assert reason in reject["reason"]
E   AssertionError: assert 'unknown or repeated cid' in 'why missing or over 25 words for C1'
_ test_every_other_fault_still_rejects_the_reply[why-not-a-string-why missing or not a string-short] _
tests/skills/test_stoprule_script.py:930: in test_every_other_fault_still_rejects_the_reply
    assert reason in reject["reason"]
E   AssertionError: assert 'why missing or not a string' in 'why missing or over 25 words for C1'
_ test_every_other_fault_still_rejects_the_reply[why-not-a-string-why missing or not a string-overlong] _
tests/skills/test_stoprule_script.py:930: in test_every_other_fault_still_rejects_the_reply
    assert reason in reject["reason"]
E   AssertionError: assert 'why missing or not a string' in 'why missing or over 25 words for C1'
_ test_every_other_fault_still_rejects_the_reply[missing-line-no line for-overlong] _
tests/skills/test_stoprule_script.py:930: in test_every_other_fault_still_rejects_the_reply
    assert reason in reject["reason"]
E   AssertionError: assert 'no line for' in 'why missing or over 25 words for C1'
_ test_every_other_fault_still_rejects_the_reply[wrong-canary-wrong canary answer-overlong] _
tests/skills/test_stoprule_script.py:930: in test_every_other_fault_still_rejects_the_reply
    assert reason in reject["reason"]
E   AssertionError: assert 'wrong canary answer' in 'why missing or over 25 words for C1'
_ test_check_passes_on_a_report_that_rejected_an_overlong_why_before_the_change _
tests/skills/test_stoprule_script.py:1440: in test_check_passes_on_a_report_that_rejected_an_overlong_why_before_the_change
    assert code == 6 and "grade records do not follow" in out
E   assert (0 == 6)
_________ test_check_passes_on_a_report_that_accepted_an_overlong_why __________
tests/skills/test_stoprule_script.py:1450: in test_check_passes_on_a_report_that_accepted_an_overlong_why
    assert code == 0, out
E   AssertionError: apply-grades: batch B1 rejected (why missing or over 25 words for C1); rerun this batch once with grade-prep
E     
E   assert 3 == 0
@@ raw 45-54 sha256=49ddeb2112f396725636efefb177653ed73df554e107d404aa14410b6b367436
=========================== short test summary info ============================
FAILED tests/skills/test_stoprule_script.py::test_over_25_word_why_is_accepted_and_cut
FAILED tests/skills/test_stoprule_script.py::test_every_other_fault_still_rejects_the_reply[repeated-cid-unknown or repeated cid-overlong]
FAILED tests/skills/test_stoprule_script.py::test_every_other_fault_still_rejects_the_reply[why-not-a-string-why missing or not a string-short]
FAILED tests/skills/test_stoprule_script.py::test_every_other_fault_still_rejects_the_reply[why-not-a-string-why missing or not a string-overlong]
FAILED tests/skills/test_stoprule_script.py::test_every_other_fault_still_rejects_the_reply[missing-line-no line for-overlong]
FAILED tests/skills/test_stoprule_script.py::test_every_other_fault_still_rejects_the_reply[wrong-canary-wrong canary answer-overlong]
FAILED tests/skills/test_stoprule_script.py::test_check_passes_on_a_report_that_rejected_an_overlong_why_before_the_change
FAILED tests/skills/test_stoprule_script.py::test_check_passes_on_a_report_that_accepted_an_overlong_why
8 failed, 14 passed, 79 deselected, 1 warning in 7.69s

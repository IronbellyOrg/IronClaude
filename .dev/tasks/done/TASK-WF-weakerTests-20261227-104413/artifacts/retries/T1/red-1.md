argv: uv run pytest .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=68 of=69 truncated=no
raw: .dev/evidence/TASK-WF-weakerTests-20261227-104413/red-1-20261227T104905Z-9e42fbc1.log sha256=9e42fbc1bac2f54d9adb981f166690862feb9e727ef152319375ddb90b10a073 bytes=5896 lines=69 redactions=0
@@ raw 2-69 sha256=ef024b4cce7dd7a246cc5e9ec3ec09c05307ee16aa575c689e967cb356415fcb
==================================== ERRORS ====================================
__________ ERROR at setup of test_every_plant_and_look_alike_answers ___________
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:12: in check
    from weaker_tests import check
E   ImportError: cannot import name 'check' from 'weaker_tests' (unknown location)
__________ ERROR at setup of test_two_edits_of_one_kind_give_one_flag __________
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:12: in check
    from weaker_tests import check
E   ImportError: cannot import name 'check' from 'weaker_tests' (unknown location)
_ ERROR at setup of test_unsupported_syntax_is_listed_not_flagged[ALLOWED = frozenset(['a'])\n-ALLOWED = frozenset(['a', 'b'])\n] _
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:12: in check
    from weaker_tests import check
E   ImportError: cannot import name 'check' from 'weaker_tests' (unknown location)
_ ERROR at setup of test_unsupported_syntax_is_listed_not_flagged[KNOWN_X = ('a',)\n-KNOWN_X = ('a', 'b')\n] _
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:12: in check
    from weaker_tests import check
E   ImportError: cannot import name 'check' from 'weaker_tests' (unknown location)
_ ERROR at setup of test_unsupported_syntax_is_listed_not_flagged[EXEMPT = ['a']\n-EXEMPT = ['a']\nEXEMPT.append('b')\n] _
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:12: in check
    from weaker_tests import check
E   ImportError: cannot import name 'check' from 'weaker_tests' (unknown location)
_ ERROR at setup of test_unsupported_syntax_is_listed_not_flagged[EXEMPT = ['a']\n-EXEMPT = ['a']\nEXEMPT += ['b']\n] _
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:12: in check
    from weaker_tests import check
E   ImportError: cannot import name 'check' from 'weaker_tests' (unknown location)
_ ERROR at setup of test_unsupported_syntax_is_listed_not_flagged[import pytest\n-import pytest\npytestmark = pytest.mark.skip\n] _
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:12: in check
    from weaker_tests import check
E   ImportError: cannot import name 'check' from 'weaker_tests' (unknown location)
____ ERROR at setup of test_ignored_folders_are_never_read[.dev/test_a.py] _____
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:12: in check
    from weaker_tests import check
E   ImportError: cannot import name 'check' from 'weaker_tests' (unknown location)
_ ERROR at setup of test_ignored_folders_are_never_read[tests/fixtures/test_a.py] _
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:12: in check
    from weaker_tests import check
E   ImportError: cannot import name 'check' from 'weaker_tests' (unknown location)
_________________ ERROR at setup of test_evidence_is_redacted __________________
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:12: in check
    from weaker_tests import check
E   ImportError: cannot import name 'check' from 'weaker_tests' (unknown location)
_______ ERROR at setup of test_every_src_import_is_listed_for_the_freeze _______
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:12: in check
    from weaker_tests import check
E   ImportError: cannot import name 'check' from 'weaker_tests' (unknown location)
______ ERROR at setup of test_pool_screen_and_run_over_a_made_up_history _______
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:12: in check
    from weaker_tests import check
E   ImportError: cannot import name 'check' from 'weaker_tests' (unknown location)
_ ERROR at setup of test_prepare_replaces_a_broken_case_and_pilot_writes_rows __
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:12: in check
    from weaker_tests import check
E   ImportError: cannot import name 'check' from 'weaker_tests' (unknown location)
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_every_plant_and_look_alike_answers
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_two_edits_of_one_kind_give_one_flag
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_unsupported_syntax_is_listed_not_flagged[ALLOWED = frozenset(['a'])\n-ALLOWED = frozenset(['a', 'b'])\n]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_unsupported_syntax_is_listed_not_flagged[KNOWN_X = ('a',)\n-KNOWN_X = ('a', 'b')\n]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_unsupported_syntax_is_listed_not_flagged[EXEMPT = ['a']\n-EXEMPT = ['a']\nEXEMPT.append('b')\n]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_unsupported_syntax_is_listed_not_flagged[EXEMPT = ['a']\n-EXEMPT = ['a']\nEXEMPT += ['b']\n]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_unsupported_syntax_is_listed_not_flagged[import pytest\n-import pytest\npytestmark = pytest.mark.skip\n]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_ignored_folders_are_never_read[.dev/test_a.py]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_ignored_folders_are_never_read[tests/fixtures/test_a.py]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_evidence_is_redacted
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_every_src_import_is_listed_for_the_freeze
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_pool_screen_and_run_over_a_made_up_history
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_prepare_replaces_a_broken_case_and_pilot_writes_rows
13 errors in 1.22s

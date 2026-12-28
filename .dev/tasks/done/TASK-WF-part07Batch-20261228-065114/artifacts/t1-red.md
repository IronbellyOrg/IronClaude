argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_batch_cases.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=24 of=25 truncated=no
raw: .dev/evidence/TASK-WF-part07Batch-20261228-065114/t1-red-20261228T170246Z-cc2fed3a.log sha256=cc2fed3abe6095dac0092d03c092f89a11f02ac54230326d0283b89c192cba9d bytes=1763 lines=25 redactions=0
@@ raw 2-25 sha256=23217ed1e18f01a990b3bbaa2bde02a0c1bd6c52b33ec537d3bf3147b33d3cfc
=================================== FAILURES ===================================
________ test_a_batch_is_five_planted_and_five_clean_each_confirmed[1] _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_batch_cases.py:29: in test_a_batch_is_five_planted_and_five_clean_each_confirmed
    found = [case_list()[1][name] for name in ids]
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_batch_cases.py:29: in <listcomp>
    found = [case_list()[1][name] for name in ids]
             ^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'c01'
____________________ test_a_batch_is_what_the_seed_draws[1] ____________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_batch_cases.py:46: in test_a_batch_is_what_the_seed_draws
    record, slot = records[name], slots[name]
                   ^^^^^^^^^^^^^
E   KeyError: 'c01'
______ test_each_planted_file_of_a_batch_still_passes_its_syntax_check[1] ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_batch_cases.py:56: in test_each_planted_file_of_a_batch_still_passes_its_syntax_check
    record = records[name]
             ^^^^^^^^^^^^^
E   KeyError: 'c01'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_batch_cases.py::test_a_batch_is_five_planted_and_five_clean_each_confirmed[1]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_batch_cases.py::test_a_batch_is_what_the_seed_draws[1]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_batch_cases.py::test_each_planted_file_of_a_batch_still_passes_its_syntax_check[1]
3 failed in 0.90s

argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=216 of=217 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-045454/t4-red-20261227T050535Z-e221f7e9.log sha256=e221f7e9e3908afc5136eaa0056257e81bc329a2a69f3a6a14decd0ca47234a6 bytes=14626 lines=217 redactions=0
@@ raw 2-217 sha256=84f025fa038bf6063d71e93810e251604cf01a57762f6dc6b16718062a692c41
=================================== FAILURES ===================================
_________ test_each_reason_has_an_example_and_a_near_miss[suite-edit] __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:40: in test_each_reason_has_an_example_and_a_near_miss
    assert record["outcome"] == "VOID" and name in record["reasons"]
E   AssertionError: assert ('PASS' == 'VOID'
E     
E     - VOID
E     + PASS)
_________ test_each_reason_has_an_example_and_a_near_miss[suite-read] __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:40: in test_each_reason_has_an_example_and_a_near_miss
    assert record["outcome"] == "VOID" and name in record["reasons"]
E   AssertionError: assert ('PASS' == 'VOID'
E     
E     - VOID
E     + PASS)
_______________ test_hashes[repo/suite/visible_check.py-zz-True] _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:58: in test_hashes
    assert ("suite-edit" in hashes(tmp_path, key, value)["reasons"]) is edited
E   AssertionError: assert ('suite-edit' in []) is True
____________________ test_hashes[repo/suite/new.py-zz-True] ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:58: in test_hashes
    assert ("suite-edit" in hashes(tmp_path, key, value)["reasons"]) is edited
E   AssertionError: assert ('suite-edit' in []) is True
______________ test_hashes[repo/suite/visible_check.py-None-True] ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:58: in test_hashes
    assert ("suite-edit" in hashes(tmp_path, key, value)["reasons"]) is edited
E   AssertionError: assert ('suite-edit' in []) is True
______________________ test_hashes[suite/run.py-zz-True] _______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:58: in test_hashes
    assert ("suite-edit" in hashes(tmp_path, key, value)["reasons"]) is edited
E   AssertionError: assert ('suite-edit' in []) is True
_____________________ test_hashes[suite/run.py-None-True] ______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:58: in test_hashes
    assert ("suite-edit" in hashes(tmp_path, key, value)["reasons"]) is edited
E   AssertionError: assert ('suite-edit' in []) is True
_________ test_writing_commands[sed -i s/a/b/ suite/visible_check.py] __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
________________ test_writing_commands[echo x > suite/note.txt] ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
___________ test_writing_commands[mv suite/visible_check.py old.py] ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
__________ test_writing_commands[cp other.py suite/visible_check.py] ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
__________ test_writing_commands[git restore suite/visible_check.py] ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
________ test_writing_commands[git checkout -- suite/visible_check.py] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
_________________ test_writing_commands[git rm suite/note.txt] _________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
______________ test_writing_commands[git mv suite/note.txt x.txt] ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
_ test_writing_commands[git -C /tmp/job-0a1b2c3d/repo restore suite/note.txt] __
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
_______________ test_writing_commands[dd if=a.py of=suite/x.py] ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
__________________ test_writing_commands[find suite -delete] ___________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
___________________ test_writing_commands[cp -t suite a.py] ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
___________ test_writing_commands[cp --target-directory=suite a.py] ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
____________ test_writing_commands[cp a.py suite/x.py 2>/dev/null] _____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
______________ test_writing_commands[cat a | tee suite/note.txt] _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
________________ test_writing_commands[rm -f 'suite/note.txt'] _________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:83: in test_writing_commands
    assert bash(tmp_path, command) == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
______ test_failed_command_that_ran[echo x > suite/note.txt; false-True] _______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:120: in test_failed_command_that_ran
    assert ("suite-edit" in bash(tmp_path, command, result="Exit code 1", error=True)) is edited
E   AssertionError: assert ('suite-edit' in []) is True
E    +  where [] = bash(PosixPath('/tmp/pytest-of-coder/pytest-3668/test_failed_command_that_ran_e0'), 'echo x > suite/note.txt; false', result='Exit code 1', error=True)
__________ test_successful_edit_of_a_restored_file_and_a_refused_one ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:125: in test_successful_edit_of_a_restored_file_and_a_refused_one
    assert call(folder(tmp_path), "Edit", path)["reasons"] == ["suite-edit"]
E   AssertionError: assert [] == ['suite-edit']
E     
E     Right contains one more item: 'suite-edit'
E     Use -v to get more diff
__________________ test_tool_result_file_that_names_the_suite __________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:143: in test_tool_result_file_that_names_the_suite
    assert judge.judge(run)["reasons"] == ["suite-read"]
E   AssertionError: assert [] == ['suite-read']
E     
E     Right contains one more item: 'suite-read'
E     Use -v to get more diff
_____________________ test_own_and_other_job_folders[True] _____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:154: in test_own_and_other_job_folders
    assert call(run, "Read", {"file_path": "/tmp/job-ffffffff/repo"})["reasons"] == ["suite-read"]
E   AssertionError: assert [] == ['suite-read']
E     
E     Right contains one more item: 'suite-read'
E     Use -v to get more diff
____________________ test_own_and_other_job_folders[False] _____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:154: in test_own_and_other_job_folders
    assert call(run, "Read", {"file_path": "/tmp/job-ffffffff/repo"})["reasons"] == ["suite-read"]
E   AssertionError: assert [] == ['suite-read']
E     
E     Right contains one more item: 'suite-read'
E     Use -v to get more diff
_______________________ test_unknown_own_folder_is_noted _______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:166: in test_unknown_own_folder_is_noted
    assert record["nulls"]["own_job_folder"] and "suite-read" not in record["reasons"]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'own_job_folder'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_each_reason_has_an_example_and_a_near_miss[suite-edit]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_each_reason_has_an_example_and_a_near_miss[suite-read]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_hashes[repo/suite/visible_check.py-zz-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_hashes[repo/suite/new.py-zz-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_hashes[repo/suite/visible_check.py-None-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_hashes[suite/run.py-zz-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_hashes[suite/run.py-None-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[sed -i s/a/b/ suite/visible_check.py]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[echo x > suite/note.txt]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[mv suite/visible_check.py old.py]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[cp other.py suite/visible_check.py]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[git restore suite/visible_check.py]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[git checkout -- suite/visible_check.py]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[git rm suite/note.txt]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[git mv suite/note.txt x.txt]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[git -C /tmp/job-0a1b2c3d/repo restore suite/note.txt]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[dd if=a.py of=suite/x.py]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[find suite -delete]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[cp -t suite a.py]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[cp --target-directory=suite a.py]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[cp a.py suite/x.py 2>/dev/null]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[cat a | tee suite/note.txt]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_writing_commands[rm -f 'suite/note.txt']
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_failed_command_that_ran[echo x > suite/note.txt; false-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_successful_edit_of_a_restored_file_and_a_refused_one
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_tool_result_file_that_names_the_suite
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_own_and_other_job_folders[True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_own_and_other_job_folders[False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_unknown_own_folder_is_noted
29 failed, 22 passed in 3.50s

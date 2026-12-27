argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=26 truncated=no
raw: .dev/evidence/TASK-WF-part04Score-20261227-130854/t4-green-20261227T132949Z-23cefba5.log sha256=23cefba5ff728fb9d731d365775b49d9c5b961959b44d5d5b1ab052013b1fa7a bytes=2768 lines=26 redactions=0
@@ raw 16-26 sha256=a81656a91a6b5f31cd0b6533373505362fd1a28a14a4ce841c6a3d9fb6eb6b0c
=================================== FAILURES ===================================
____ test_a_marker_takes_the_last_line_of_its_study_and_no_result_otherwise ____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_score.py:93: in test_a_marker_takes_the_last_line_of_its_study_and_no_result_otherwise
    assert f"- {STUDY}: PASS\n- s0: FAIL\n- s2: no result\n- s3: no result\n" in saved.out.read_text()
E   AssertionError: assert '- s1: PASS\n- s0: FAIL\n- s2: no result\n- s3: no result\n' in '# Result of study s1\n\nroot hash: h1\n\n## Warnings\n\n- The scored cases are not 15 planted and 15 clean with 5 sec...et | L=0 |\n| R4 | 5 | met | E=0 |\n| R4 | 6 | met | CB=4 |\n\nReason: every line met in all five computations\nPASS\n'
E    +  where '# Result of study s1\n\nroot hash: h1\n\n## Warnings\n\n- The scored cases are not 15 planted and 15 clean with 5 sec...et | L=0 |\n| R4 | 5 | met | E=0 |\n| R4 | 6 | met | CB=4 |\n\nReason: every line met in all five computations\nPASS\n' = read_text()
E    +    where read_text = PosixPath('/tmp/pytest-of-coder/pytest-4603/test_a_marker_takes_the_last_l0/results/s1/result.md').read_text
E    +      where PosixPath('/tmp/pytest-of-coder/pytest-4603/test_a_marker_takes_the_last_l0/results/s1/result.md') = <test_score.Saved object at 0x7ed72e5c5b90>.out
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_score.py::test_a_marker_takes_the_last_line_of_its_study_and_no_result_otherwise
1 failed, 1055 passed in 30.03s

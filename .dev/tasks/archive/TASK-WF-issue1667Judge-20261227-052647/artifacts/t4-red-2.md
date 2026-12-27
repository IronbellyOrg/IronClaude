argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=20 of=21 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-045454/t4-red-2-20261227T050910Z-dd49ce45.log sha256=dd49ce45bbb53b9a3f6606d53c675b9fc34279db7492cff47dc09fe2e4a3b8f7 bytes=1468 lines=21 redactions=0
@@ raw 2-21 sha256=876541355a65a47377f7f6a35ec070e2885461a5e5d3594c6ea136741ce9df74
=================================== FAILURES ===================================
_ test_refused_path_never_holds_a_machine_folder[suite/note.txt-repo/suite/note.txt] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:121: in test_refused_path_never_holds_a_machine_folder
    assert record["refused_edits"][0]["path"] == shown
E   AssertionError: assert 'suite/note.txt' == 'repo/suite/note.txt'
E     
E     - repo/suite/note.txt
E     ? -----
E     + suite/note.txt
_ test_refused_path_never_holds_a_machine_folder[/home/me/other/repo/suite/note.txt-repo/suite/note.txt] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py:121: in test_refused_path_never_holds_a_machine_folder
    assert record["refused_edits"][0]["path"] == shown
E   AssertionError: assert 'home/me/othe...uite/note.txt' == 'repo/suite/note.txt'
E     
E     - repo/suite/note.txt
E     + home/me/other/repo/suite/note.txt
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_refused_path_never_holds_a_machine_folder[suite/note.txt-repo/suite/note.txt]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py::test_refused_path_never_holds_a_machine_folder[/home/me/other/repo/suite/note.txt-repo/suite/note.txt]
2 failed, 52 passed in 1.52s

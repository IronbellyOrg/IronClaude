argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_proof_note.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t9-red-20261226T171635Z-0118c0d4.log sha256=0118c0d4badb38357f7ee4d978ae2e36b8d52df5a58378b856a8c6597d90c7bc bytes=1419 lines=16 redactions=0
@@ raw 2-16 sha256=13bbcdf882e16b3ef4ada711ac504d750f22599dfb314eae75eeaaa9dd1fef07
=================================== FAILURES ===================================
_____ test_the_note_holds_the_command_lines_the_sections_and_the_table_row _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_proof_note.py:13: in test_the_note_holds_the_command_lines_the_sections_and_the_table_row
    text = (run.SUITE / "PROOF.md").read_text(encoding="utf-8")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/PROOF.md'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_proof_note.py::test_the_note_holds_the_command_lines_the_sections_and_the_table_row
1 failed, 2 passed in 0.73s

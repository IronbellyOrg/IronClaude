# Failing run of the --out test, before the option

```text
----------------------------- Captured stderr call -----------------------------
Traceback (most recent call last):
  File "/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/review_packet.py", line 53, in <module>
    (ROOT / "review/review-packet.md").write_bytes(build(sys.argv[1:]).encode())
                                                   ^^^^^^^^^^^^^^^^^^^
  File "/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/review_packet.py", line 39, in build
    folder = next(path for path in (ROOT / "cases").glob(f"*/{name}") if path.is_dir())
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
StopIteration
=========================== short test summary info ============================
FAILED tests/test_batch_cases.py::test_the_packet_program_writes_to_the_named_file_and_leaves_the_saved_packet
1 failed, 3 deselected in 1.75s
```

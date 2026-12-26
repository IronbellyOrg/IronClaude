argv: uv run pytest tests/unit/test_ccsession_tiers.py -p no:cacheprovider -q -k 'test_bad_numbers_give_one_line or test_valid_waits_give_no_warning'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=117 of=141 truncated=no
raw: .dev/evidence/TASK-WF-plan05GatewayHel-20261226-051104/t2-failing-run-20261226T053048Z-c95c047d.log sha256=c95c047d60e96fca7429e78f5ed14f46419128f7ea54394083dc87349d4a0181 bytes=8570 lines=141 redactions=0
@@ raw 19-126 sha256=e6e31064a7d96a2a7924ffca076c5725e839459be4667df515632fe583ec69ab
=================================== FAILURES ===================================
___________________ test_bad_numbers_give_one_line[args0-0] ____________________
tests/unit/test_ccsession_tiers.py:5229: in test_bad_numbers_give_one_line
    assert "Traceback" not in done.stderr
E   assert 'Traceback' not in "Traceback (...oat: 'abc'\n"
E     
E     'Traceback' is contained here:
E       Traceback (most recent call last):
E     ? +++++++++
E         File "/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/ccsession-tag/models.py", line 1257, in <module>
E           sys.exit(main(sys.argv))
E                    ^^^^^^^^^^^^^^...
E     
E     ...Full output truncated, use '-vv' to show
___________________ test_bad_numbers_give_one_line[args1-0] ____________________
tests/unit/test_ccsession_tiers.py:5229: in test_bad_numbers_give_one_line
    assert "Traceback" not in done.stderr
E   assert 'Traceback' not in 'Traceback (... a number)\n'
E     
E     'Traceback' is contained here:
E       Traceback (most recent call last):
E     ? +++++++++
E         File "/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/ccsession-tag/models.py", line 1257, in <module>
E           sys.exit(main(sys.argv))
E                    ^^^^^^^^^^^^^^...
E     
E     ...Full output truncated, use '-vv' to show
--------------------------- Captured stderr teardown ---------------------------
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 48260)
___________________ test_bad_numbers_give_one_line[args2-0] ____________________
tests/unit/test_ccsession_tiers.py:5229: in test_bad_numbers_give_one_line
    assert "Traceback" not in done.stderr
E   assert 'Traceback' not in 'Traceback (...orm time_t\n'
E     
E     'Traceback' is contained here:
E       Traceback (most recent call last):
E     ? +++++++++
E         File "/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/ccsession-tag/models.py", line 1257, in <module>
E           sys.exit(main(sys.argv))
E                    ^^^^^^^^^^^^^^...
E     
E     ...Full output truncated, use '-vv' to show
----------------------------- Captured stderr call -----------------------------
Traceback (most recent call last):
  File "/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/socketserver.py", line 691, in process_request_thread
    self.finish_request(request, client_address)
  File "/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/socketserver.py", line 361, in finish_request
    self.RequestHandlerClass(request, client_address, self)
  File "/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/socketserver.py", line 755, in __init__
    self.handle()
  File "/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/http/server.py", line 440, in handle
    self.handle_one_request()
  File "/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/http/server.py", line 428, in handle_one_request
    method()
  File "/home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/unit/test_ccsession_tiers.py", line 5203, in do_GET
    self.wfile.write(body)
  File "/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/socketserver.py", line 834, in write
    self._sock.sendall(b)
BrokenPipeError: [Errno 32] Broken pipe
----------------------------------------
___________________ test_bad_numbers_give_one_line[args3-0] ____________________
tests/unit/test_ccsession_tiers.py:5231: in test_bad_numbers_give_one_line
    (line,) = done.stderr.splitlines()
    ^^^^^^^
E   ValueError: not enough values to unpack (expected 1, got 0)
___________________ test_bad_numbers_give_one_line[args4-0] ____________________
tests/unit/test_ccsession_tiers.py:5229: in test_bad_numbers_give_one_line
    assert "Traceback" not in done.stderr
E   assert 'Traceback' not in 'Traceback (...orm time_t\n'
E     
E     'Traceback' is contained here:
E       Traceback (most recent call last):
E     ? +++++++++
E         File "/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/ccsession-tag/models.py", line 1257, in <module>
E           sys.exit(main(sys.argv))
E                    ^^^^^^^^^^^^^^...
E     
E     ...Full output truncated, use '-vv' to show
--------------------------- Captured stderr teardown ---------------------------
----------------------------------------
Exception occurred during processing of request from ('127.0.0.1', 48566)
___________________ test_bad_numbers_give_one_line[args5-2] ____________________
tests/unit/test_ccsession_tiers.py:5229: in test_bad_numbers_give_one_line
    assert "Traceback" not in done.stderr
E   assert 'Traceback' not in "Traceback (... 10: 'abc'\n"
E     
E     'Traceback' is contained here:
E       Traceback (most recent call last):
E     ? +++++++++
E         File "/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/ccsession-tag/models.py", line 1257, in <module>
E           sys.exit(main(sys.argv))
E                    ^^^^^^^^^^^^^^...
E     
E     ...Full output truncated, use '-vv' to show
___________________ test_bad_numbers_give_one_line[args6-2] ____________________
tests/unit/test_ccsession_tiers.py:5229: in test_bad_numbers_give_one_line
    assert "Traceback" not in done.stderr
E   assert 'Traceback' not in "Traceback (... 10: 'abc'\n"
E     
E     'Traceback' is contained here:
E       Traceback (most recent call last):
E     ? +++++++++
E         File "/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/ccsession-tag/models.py", line 1257, in <module>
E           sys.exit(main(sys.argv))
E                    ^^^^^^^^^^^^^^...
E     
E     ...Full output truncated, use '-vv' to show
@@ raw 133-141 sha256=9e81af4a1cbd7f7a5e0ccd8d4c040cc960158e6ca0d03e04e3c2eaa6ff8bd875
=========================== short test summary info ============================
FAILED tests/unit/test_ccsession_tiers.py::test_bad_numbers_give_one_line[args0-0]
FAILED tests/unit/test_ccsession_tiers.py::test_bad_numbers_give_one_line[args1-0]
FAILED tests/unit/test_ccsession_tiers.py::test_bad_numbers_give_one_line[args2-0]
FAILED tests/unit/test_ccsession_tiers.py::test_bad_numbers_give_one_line[args3-0]
FAILED tests/unit/test_ccsession_tiers.py::test_bad_numbers_give_one_line[args4-0]
FAILED tests/unit/test_ccsession_tiers.py::test_bad_numbers_give_one_line[args5-2]
FAILED tests/unit/test_ccsession_tiers.py::test_bad_numbers_give_one_line[args6-2]
7 failed, 2 passed, 336 deselected, 1 warning in 6.74s

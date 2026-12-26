argv: uv run pytest tests/unit/test_ccsession_tiers.py -p no:cacheprovider -q -k test_port_in_use_is_reported
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=17 of=24 truncated=no
raw: .dev/evidence/TASK-WF-plan05GatewayHel-20261226-051104/t7-failing-run-20261226T055145Z-c54e6da5.log sha256=c54e6da578602f3b5ba541d56503956ca46d3d3b817a666aabccde063dcfb1fb bytes=1646 lines=24 redactions=0
@@ raw 2-15 sha256=5eaa578704312542748990d45debdd036eaeb5c16df242aa104e41ead982b55c
=================================== FAILURES ===================================
_________________________ test_port_in_use_is_reported _________________________
tests/unit/test_ccsession_tiers.py:5446: in test_port_in_use_is_reported
    assert "Traceback" not in done.stderr
E   assert 'Traceback' not in 'Traceback (...ady in use\n'
E     
E     'Traceback' is contained here:
E       Traceback (most recent call last):
E     ? +++++++++
E         File "/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py", line 1199, in <module>
E           srv = ThreadingServer(LISTEN, Handler)
E                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^...
E     
E     ...Full output truncated, use '-vv' to show
@@ raw 22-24 sha256=f3e769a81ccecefe4f7a8c7c892c412fcbc6b1fc5027846837957b1ce87c5772
=========================== short test summary info ============================
FAILED tests/unit/test_ccsession_tiers.py::test_port_in_use_is_reported - ass...
1 failed, 357 deselected, 1 warning in 184.94s (0:03:04)

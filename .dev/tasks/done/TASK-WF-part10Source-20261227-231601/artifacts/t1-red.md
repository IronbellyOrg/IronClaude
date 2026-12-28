argv: uv run pytest tests/unit/test_cli_install.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=9 of=17 truncated=no
raw: .dev/evidence/TASK-WF-part10Source-20261227-231227/t1-red-20261227T232001Z-1b913082.log sha256=1b913082b7fee0c3ac85ab476b27ecf2bfad2ace671a6d3ec290e97e2b8de5ff bytes=1723 lines=17 redactions=0
@@ raw 3-8 sha256=9423ede5b907f4dbdddd885b2927d7907d5a262605b5768c78d1eaabb49f9b08
=================================== FAILURES ===================================
___________ test_session_init_installs_from_the_hooks_scripts_folder ___________
tests/unit/test_cli_install.py:828: in test_session_init_installs_from_the_hooks_scripts_folder
    assert "session-init.sh" in hooks_mod._FRESHNESS_SCRIPTS
E   AssertionError: assert 'session-init.sh' in ['freshness-session-start.sh', 'freshness-user-prompt.sh', 'freshness-pre-edit.sh', 'freshness-post-read.sh', 'freshness-subagent-start.sh', 'freshness-subagent-stop.sh', ...]
E    +  where ['freshness-session-start.sh', 'freshness-user-prompt.sh', 'freshness-pre-edit.sh', 'freshness-post-read.sh', 'freshness-subagent-start.sh', 'freshness-subagent-stop.sh', ...] = hooks_mod._FRESHNESS_SCRIPTS
@@ raw 15-17 sha256=736a220a613a00906ae20500ce587eb22d6235bcb5b791092b70de8db7039b70
=========================== short test summary info ============================
FAILED tests/unit/test_cli_install.py::test_session_init_installs_from_the_hooks_scripts_folder
1 failed, 88 passed, 1 warning in 2.32s

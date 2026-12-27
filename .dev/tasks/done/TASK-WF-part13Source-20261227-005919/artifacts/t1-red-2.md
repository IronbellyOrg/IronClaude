argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.EVKrwbA0Xg PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_install_user_setup.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=28 of=36 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t1-red-2-20261227T010848Z-091f7840.log sha256=091f784050b59ebbfc002b5c3ae5a36cc504cafa9ba5875db8062d1fb799db1b bytes=3027 lines=36 redactions=0
@@ raw 3-25 sha256=052431415d6b52a59a68dd916de92b1e788c8369ff1cb4f1d6a524a61ad42c9c
=================================== FAILURES ===================================
__________ test_plugins_install_a_catalog_plugin_the_user_switched_on __________
tests/cli/test_install_user_setup.py:441: in test_plugins_install_a_catalog_plugin_the_user_switched_on
    assert calls.index(add) < calls.index(install)
           ^^^^^^^^^^^^^^^^
E   ValueError: ['plugin', 'marketplace', 'add', '/tmp/pytest-of-coder/pytest-3384/test_plugins_install_a_catalog0/on/.claude/ironclaude-marketplace'] is not in list
_______________ test_plugins_move_understand_anything_to_its_pin _______________
tests/cli/test_install_user_setup.py:946: in test_plugins_move_understand_anything_to_its_pin
    assert calls == [
E   AssertionError: assert [] == [['plugin', '...ope', 'user']]
E     
E     Right contains 2 more items, first extra item: ['plugin', 'marketplace', 'update', 'ironclaude']
E     Use -v to get more diff
__________ test_both_copies_on_prints_how_to_remove_the_unpinned_one ___________
tests/cli/test_install_user_setup.py:999: in test_both_copies_on_prints_how_to_remove_the_unpinned_one
    assert ok and "remove understand-anything" not in message, message
E   AssertionError: ✅ Plugins: already installed
E     understand-anything@understand-anything (not pinned) is still on beside the pinned copy. To keep only the pinned one: claude plugin marketplace remove understand-anything (this also uninstalls the unpinned copy and, where it can, deletes the options and data Claude Code saved for it)
E   assert (True and 'remove understand-anything' not in '✅ Plugins: ...aved for it)'
E     
E     'remove understand-anything' is contained here:
E       rketplace remove understand-anything (this also uninstalls the unpinned copy and, where it can, deletes the options and data Claude Code saved for it)
E     ?           ++++++++++++++++++++++++++)
@@ raw 32-36 sha256=19d4300e46fac5754501943d4e1b90e4b4d6e0bb8ba236333f00b22066649613
=========================== short test summary info ============================
FAILED tests/cli/test_install_user_setup.py::test_plugins_install_a_catalog_plugin_the_user_switched_on
FAILED tests/cli/test_install_user_setup.py::test_plugins_move_understand_anything_to_its_pin
FAILED tests/cli/test_install_user_setup.py::test_both_copies_on_prints_how_to_remove_the_unpinned_one
3 failed, 80 passed, 1 warning in 1.20s

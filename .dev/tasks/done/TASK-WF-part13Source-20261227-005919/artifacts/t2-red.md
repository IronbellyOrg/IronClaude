argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.4Sr4GKWYcD PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_install_user_setup.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=9 of=17 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t2-red-20261227T011245Z-9bd85a3a.log sha256=9bd85a3a251417e6981e0b6d54db9124c48df1dece39603a25e363bc08f7691c bytes=1631 lines=17 redactions=0
@@ raw 3-8 sha256=e9e549d71afa917cbd1dd1a75812fcab8d8f487da23c6f2e0c2421a89a8db009
=================================== FAILURES ===================================
________________ test_defaults_ship_understand_anything_pinned _________________
tests/cli/test_install_user_setup.py:183: in test_defaults_ship_understand_anything_pinned
    assert "understand-anything@ironclaude" not in setup._RENAMED_PLUGINS
E   AssertionError: assert 'understand-anything@ironclaude' not in {'ponytail@ironclaude': 'ponytail@ponytail', 'understand-anything@ironclaude': 'understand-anything@understand-anything'}
E    +  where {'ponytail@ironclaude': 'ponytail@ponytail', 'understand-anything@ironclaude': 'understand-anything@understand-anything'} = setup._RENAMED_PLUGINS
@@ raw 15-17 sha256=28933236845bbfa6a35dd0a45c4b9e54b4a8d49707330f95fbb9bafa1b763663
=========================== short test summary info ============================
FAILED tests/cli/test_install_user_setup.py::test_defaults_ship_understand_anything_pinned
1 failed, 82 passed, 1 warning in 1.77s

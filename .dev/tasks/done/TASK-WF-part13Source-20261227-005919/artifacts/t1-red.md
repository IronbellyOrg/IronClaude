argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.ayTPEDHcCI PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_install_user_setup.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=49 of=57 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t1-red-20261227T010838Z-46be9b8f.log sha256=46be9b8f0fe2d5b90e28ac94c9e6325b05cd6d3e3716f5c4a62b66e169a52d0c bytes=4466 lines=57 redactions=0
@@ raw 3-43 sha256=434580b320fcdc7f80ceb9fae87d0449b4bbf8f71fd4fef029120ee1d590c5b2
=================================== FAILURES ===================================
________________ test_defaults_ship_understand_anything_pinned _________________
tests/cli/test_install_user_setup.py:182: in test_defaults_ship_understand_anything_pinned
    assert "understand-anything@ironclaude" not in defaults["enabledPlugins"]
E   AssertionError: assert 'understand-anything@ironclaude' not in {'frontend-design@claude-plugins-official': True, 'playwright@claude-plugins-official': False, 'notion@claude-plugins-official': True, 'dropbox@claude-plugins-official': True, ...}
_________ test_defaults_ship_exactly_these_plugins_and_catalog_entries _________
tests/cli/test_install_user_setup.py:216: in test_defaults_ship_exactly_these_plugins_and_catalog_entries
    assert set(defaults["enabledPlugins"]) == DEFAULT_PLUGIN_IDS
E   AssertionError: assert {'dropbox@cla...nclaude', ...} == {'dropbox@cla...nclaude', ...}
E     
E     Extra items in the left set:
E     'understand-anything@ironclaude'
E     Use -v to get more diff
_________________ test_fresh_home_gets_no_understand_anything __________________
tests/cli/test_install_user_setup.py:227: in test_fresh_home_gets_no_understand_anything
    assert set(_settings(tmp_path)["enabledPlugins"]) == DEFAULT_PLUGIN_IDS
E   AssertionError: assert {'dropbox@cla...nclaude', ...} == {'dropbox@cla...nclaude', ...}
E     
E     Extra items in the left set:
E     'understand-anything@ironclaude'
E     Use -v to get more diff
______________ test_settings_defaults_carry_old_ponytail_opt_out _______________
tests/cli/test_install_user_setup.py:391: in test_settings_defaults_carry_old_ponytail_opt_out
    assert not (opted_out / setup._CATALOG_DIR).exists()
E   AssertionError: assert not True
E    +  where True = exists()
E    +    where exists = (PosixPath('/tmp/pytest-of-coder/pytest-3383/test_settings_defaults_carry_o0/0') / PosixPath('.claude/ironclaude-marketplace')).exists
E    +      where PosixPath('.claude/ironclaude-marketplace') = setup._CATALOG_DIR
________ test_understand_anything_entries_are_left_as_the_user_has_them ________
tests/cli/test_install_user_setup.py:415: in test_understand_anything_entries_are_left_as_the_user_has_them
    assert {k: plugins[k] for k in (old, new) if k in plugins} == before, before
E   AssertionError: {}
E   assert {'understand-...claude': True} == {}
E     
E     Left contains 1 more item:
E     {'understand-anything@ironclaude': True}
E     Use -v to get more diff
________________ test_plugins_install_missing_enabled_defaults _________________
tests/cli/test_install_user_setup.py:843: in test_plugins_install_missing_enabled_defaults
    assert "understand-anything@ironclaude" not in installs
E   AssertionError: assert 'understand-anything@ironclaude' not in ['frontend-design@claude-plugins-official', 'playwright@claude-plugins-official', 'dropbox@claude-plugins-official', '...cloud-storage@claude-plugins-official', 'skill-creator@claude-plugins-official', 'understand-anything@ironclaude', ...]
@@ raw 50-57 sha256=78f87011dafcf8dc1dfcfacadcd85a17575376b4f6736228e2e0181956a64383
=========================== short test summary info ============================
FAILED tests/cli/test_install_user_setup.py::test_defaults_ship_understand_anything_pinned
FAILED tests/cli/test_install_user_setup.py::test_defaults_ship_exactly_these_plugins_and_catalog_entries
FAILED tests/cli/test_install_user_setup.py::test_fresh_home_gets_no_understand_anything
FAILED tests/cli/test_install_user_setup.py::test_settings_defaults_carry_old_ponytail_opt_out
FAILED tests/cli/test_install_user_setup.py::test_understand_anything_entries_are_left_as_the_user_has_them
FAILED tests/cli/test_install_user_setup.py::test_plugins_install_missing_enabled_defaults
6 failed, 77 passed, 1 warning in 1.74s

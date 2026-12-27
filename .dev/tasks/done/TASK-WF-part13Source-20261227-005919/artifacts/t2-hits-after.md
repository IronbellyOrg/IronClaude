argv: git grep -n -i -F understand-anything -- src tests
exit code: 0
result: pass
complete: yes
summary: kind=command kept=29 of=29 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t2-hits-after-20261227T011311Z-03c0789a.log sha256=03c0789a5e8395c0eb714939587ac1fd54b1fcb0fca4da12aa974bd21cfd9203 bytes=3098 lines=29 redactions=0
@@ raw 1-29 sha256=03c0789a5e8395c0eb714939587ac1fd54b1fcb0fca4da12aa974bd21cfd9203
src/superclaude/cli/install_user_setup.py:489:    # The unpinned Understand-Anything copy is the user's to remove, and this
src/superclaude/cli/install_user_setup.py:492:    pinned_ua = "understand-anything@ironclaude"
src/superclaude/cli/install_user_setup.py:493:    old_ua = "understand-anything@understand-anything"
src/superclaude/cli/user_settings_defaults.json:80:        "name": "understand-anything",
src/superclaude/cli/user_settings_defaults.json:81:        "description": "Understand-Anything v2.10.6, pinned by IronClaude",
src/superclaude/cli/user_settings_defaults.json:84:          "url": "https://github.com/Lum1104/Understand-Anything.git",
src/superclaude/cli/user_settings_defaults.json:85:          "path": "understand-anything-plugin",
tests/cli/test_install_user_setup.py:159:    # Understand-Anything has url and path instead of repo.
tests/cli/test_install_user_setup.py:182:    assert "understand-anything@ironclaude" not in defaults["enabledPlugins"]
tests/cli/test_install_user_setup.py:183:    assert "understand-anything@ironclaude" not in setup._RENAMED_PLUGINS
tests/cli/test_install_user_setup.py:184:    assert "understand-anything@understand-anything" not in defaults["enabledPlugins"]
tests/cli/test_install_user_setup.py:185:    assert "understand-anything" not in defaults["extraKnownMarketplaces"]
tests/cli/test_install_user_setup.py:186:    entries = [e for e in catalog["plugins"] if e["name"] == "understand-anything"]
tests/cli/test_install_user_setup.py:192:        ("url", "https://github.com/Lum1104/Understand-Anything.git"),
tests/cli/test_install_user_setup.py:193:        ("path", "understand-anything-plugin"),
tests/cli/test_install_user_setup.py:219:    assert sorted(names) == ["ponytail", "typesafe", "understand-anything"]
tests/cli/test_install_user_setup.py:236:    assert not any("understand-anything" in " ".join(c) for c in calls)
tests/cli/test_install_user_setup.py:399:    old = "understand-anything@understand-anything"
tests/cli/test_install_user_setup.py:400:    new = "understand-anything@ironclaude"
tests/cli/test_install_user_setup.py:434:    new = "understand-anything@ironclaude"
tests/cli/test_install_user_setup.py:844:    assert "understand-anything@ironclaude" not in installs
tests/cli/test_install_user_setup.py:930:    plugin = "understand-anything@ironclaude"
tests/cli/test_install_user_setup.py:965:    old = "understand-anything@understand-anything"
tests/cli/test_install_user_setup.py:966:    new = "understand-anything@ironclaude"
tests/cli/test_install_user_setup.py:968:        "understand-anything@understand-anything (not pinned) is still on beside "
tests/cli/test_install_user_setup.py:970:        "remove understand-anything (this also uninstalls the unpinned copy and, "
tests/cli/test_install_user_setup.py:980:    assert ok and "remove understand-anything" not in message, message
tests/cli/test_install_user_setup.py:1000:    assert ok and "remove understand-anything" not in message, message
tests/cli/test_install_user_setup.py:1009:    assert "remove understand-anything" not in message, message

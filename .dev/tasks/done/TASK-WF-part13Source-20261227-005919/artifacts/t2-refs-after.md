argv: bash -c 'for n in _RENAMED_PLUGINS pinned_ua old_ua both_on; do echo "## $n"; git grep -n -F "$n" -- . '"'"':!.dev'"'"' '"'"':!.claude-audit'"'"'; done'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=21 of=21 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t2-refs-after-20261227T011307Z-7393cf83.log sha256=7393cf83031b5496d0eb1a30c70d3d111c206b703b8190a5b56334a001a72b3a bytes=1681 lines=21 redactions=0
@@ raw 1-21 sha256=7393cf83031b5496d0eb1a30c70d3d111c206b703b8190a5b56334a001a72b3a
## _RENAMED_PLUGINS
src/superclaude/cli/install_user_setup.py:52:_RENAMED_PLUGINS = {
src/superclaude/cli/install_user_setup.py:274:                        _RENAMED_PLUGINS.get(name) if key == "enabledPlugins" else None
tests/cli/test_install_user_setup.py:168:    assert "typesafe@ironclaude" not in setup._RENAMED_PLUGINS
tests/cli/test_install_user_setup.py:183:    assert "understand-anything@ironclaude" not in setup._RENAMED_PLUGINS
## pinned_ua
src/superclaude/cli/install_user_setup.py:492:    pinned_ua = "understand-anything@ironclaude"
src/superclaude/cli/install_user_setup.py:496:        enabled.get(pinned_ua) is True
src/superclaude/cli/install_user_setup.py:498:        and pinned_ua in installed
src/superclaude/cli/install_user_setup.py:499:        and pinned_ua not in stale
## old_ua
src/superclaude/cli/install_user_setup.py:493:    old_ua = "understand-anything@understand-anything"
src/superclaude/cli/install_user_setup.py:497:        and enabled.get(old_ua) is True
src/superclaude/cli/install_user_setup.py:502:            f"\n{old_ua} (not pinned) is still on beside the pinned copy. To keep "
src/superclaude/cli/install_user_setup.py:504:            + old_ua.split("@", 1)[1]
## both_on
src/superclaude/cli/install_user_setup.py:494:    both_on = ""
src/superclaude/cli/install_user_setup.py:501:        both_on = (
src/superclaude/cli/install_user_setup.py:558:        return True, "✅ Plugins: already installed" + both_on
src/superclaude/cli/install_user_setup.py:594:            "rerun `superclaude install` to retry" + both_on
src/superclaude/cli/install_user_setup.py:596:    return True, f"✅ Plugins: installed {', '.join(wanted)}" + both_on

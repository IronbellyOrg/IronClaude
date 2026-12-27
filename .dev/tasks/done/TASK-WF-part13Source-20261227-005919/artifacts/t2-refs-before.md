argv: bash -c 'for n in _RENAMED_PLUGINS pinned_ua old_ua both_on; do echo "## $n"; git grep -n -F "$n" -- . '"'"':!.dev'"'"' '"'"':!.claude-audit'"'"'; done'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=22 of=22 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t2-refs-before-20261227T011232Z-c898d75b.log sha256=c898d75bb7263bbdc7b34bd90c1648081bf016488cba73f74d6c64158292a6d9 bytes=1726 lines=22 redactions=0
@@ raw 1-22 sha256=c898d75bb7263bbdc7b34bd90c1648081bf016488cba73f74d6c64158292a6d9
## _RENAMED_PLUGINS
src/superclaude/cli/install_user_setup.py:51:_RENAMED_PLUGINS = {
src/superclaude/cli/install_user_setup.py:274:                        _RENAMED_PLUGINS.get(name) if key == "enabledPlugins" else None
src/superclaude/cli/install_user_setup.py:493:    old_ua = _RENAMED_PLUGINS[pinned_ua]
tests/cli/test_install_user_setup.py:168:    assert "typesafe@ironclaude" not in setup._RENAMED_PLUGINS
## pinned_ua
src/superclaude/cli/install_user_setup.py:492:    pinned_ua = "understand-anything@ironclaude"
src/superclaude/cli/install_user_setup.py:493:    old_ua = _RENAMED_PLUGINS[pinned_ua]
src/superclaude/cli/install_user_setup.py:496:        enabled.get(pinned_ua) is True
src/superclaude/cli/install_user_setup.py:498:        and pinned_ua in installed
src/superclaude/cli/install_user_setup.py:499:        and pinned_ua not in stale
## old_ua
src/superclaude/cli/install_user_setup.py:493:    old_ua = _RENAMED_PLUGINS[pinned_ua]
src/superclaude/cli/install_user_setup.py:497:        and enabled.get(old_ua) is True
src/superclaude/cli/install_user_setup.py:502:            f"\n{old_ua} (not pinned) is still on beside the pinned copy. To keep "
src/superclaude/cli/install_user_setup.py:504:            + old_ua.split("@", 1)[1]
## both_on
src/superclaude/cli/install_user_setup.py:494:    both_on = ""
src/superclaude/cli/install_user_setup.py:501:        both_on = (
src/superclaude/cli/install_user_setup.py:558:        return True, "✅ Plugins: already installed" + both_on
src/superclaude/cli/install_user_setup.py:594:            "rerun `superclaude install` to retry" + both_on
src/superclaude/cli/install_user_setup.py:596:    return True, f"✅ Plugins: installed {', '.join(wanted)}" + both_on

argv: bash -c 'git grep -n -i -F understand-anything -- . '"'"':!.dev'"'"' '"'"':!.claude-audit'"'"' | cut -c1-160; echo; echo '"'"'## hits per file'"'"'; git grep -c -i -F understand-anything -- . '"'"':!.dev'"'"' '"'"':!.claude-audit'"'"'; echo; cat .dev/tasks/to-do/TASK-WF-part13Source-20261227-005919/artifacts/t4-refs-groups.md'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=60 of=132 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t4-refs-after-20261227T012552Z-d1f79199.log sha256=d1f79199b43e7693126fdfb70a5f243528b5b42be3c89c787ccc4e5e25ca1375 bytes=16752 lines=132 redactions=0
@@ raw 1-20 sha256=57e516ecbb22329c31029b5c695f1cd9ea8095e4fcff87722747a02efda8721f
CHANGELOG.md:7:### Changed: Understand-Anything is no longer installed by default (issue 1766, part 13)
CHANGELOG.md:9:- The settings defaults no longer switch the Understand-Anything plugin on, so a fresh install neither writes its `enabledPlugins` entry nor inst
CHANGELOG.md:10:- Its pinned entry `understand-anything@ironclaude` (v2.10.6 at a fixed commit) stays in IronClaude's catalog. You can switch it on by hand: set
CHANGELOG.md:11:- An entry already in your settings, `true` or `false`, is left as it is. A switched-on `understand-anything@ironclaude` is still moved to its p
CHANGELOG.md:12:- The installer no longer adds the pinned copy beside an unpinned `understand-anything@understand-anything`. It never removes or switches off a 
docs/getting-started/installation.md:451:**Understand-Anything is no longer installed by default.** IronClaude no longer
docs/getting-started/installation.md:453:`understand-anything@ironclaude` (Understand-Anything v2.10.6 from
docs/getting-started/installation.md:454:`Lum1104/Understand-Anything` at commit
docs/getting-started/installation.md:457:hand: set `"understand-anything@ironclaude": true` under `enabledPlugins` in
docs/getting-started/installation.md:462:`.understand-anything/config.json` (or `.ua/config.json`) has `autoUpdate` set to
docs/getting-started/installation.md:466:`~/.understand-anything/update-check.json`, and does nothing when
docs/getting-started/installation.md:471:**Removing a copy of Understand-Anything.** Versions of IronClaude before this
docs/getting-started/installation.md:472:one installed the unpinned `understand-anything@understand-anything` from the
docs/getting-started/installation.md:473:`Lum1104/Understand-Anything` marketplace. The installer leaves that copy as it
docs/getting-started/installation.md:475:pinned `understand-anything@ironclaude` beside it. While both copies are on and
docs/getting-started/installation.md:481:claude plugin marketplace remove understand-anything
docs/getting-started/installation.md:484:This removes the `understand-anything` marketplace, uninstalls
docs/getting-started/installation.md:485:`understand-anything@understand-anything`, removes its `enabledPlugins` entry and
docs/getting-started/installation.md:488:`~/.understand-anything/update-check.json`, and any `.understand-anything` folder
docs/getting-started/installation.md:497:claude plugin uninstall understand-anything@ironclaude
@@ raw 93-132 sha256=e2abfa850b0886a151e804e481eb1a9aa53954c5f3c14935df21daf234532c5b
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

## hits per file
CHANGELOG.md:5
docs/getting-started/installation.md:17
docs/testing/master-51f0c9a1/c-e2e-transcript.txt:10
docs/testing/master-51f0c9a1/user/D01-install-upgrade-doctor.md:1
docs/testing/v5.0.0/c-e2e-transcript.txt:2
docs/testing/v6.0.0/c-e2e-transcript.txt:7
docs/testing/v6.4.0/c-e2e-transcript.txt:10
docs/testing/v6.4.0/user/D01-install-upgrade-doctor.md:1
docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt:13
docs/testing/v6.4.1/c-e2e-transcript.txt:13
src/superclaude/cli/install_user_setup.py:3
src/superclaude/cli/user_settings_defaults.json:4
tests/cli/test_install_user_setup.py:22

Groups of the hits above, one line each with the reason it stays (108 hits in 13 files):

- src/superclaude/cli/user_settings_defaults.json (4 hits, lines 80, 81, 84, 85): the pinned catalog entry, kept byte for byte by point 1 of the amendment. No hit is under `enabledPlugins` (lines 34 to 43 hold 8 ids, none of them this plugin).
- src/superclaude/cli/install_user_setup.py (3 hits, lines 489, 492, 493): the advice block for a user who has both copies on; a line of ./artifacts/t2-kept.md.
- tests/cli/test_install_user_setup.py (22 hits): each is a line of ./artifacts/t2-kept.md.
- CHANGELOG.md (5 hits, lines 7, 9, 10, 11, 12): the new part 13 entry under `## [Unreleased]`. No released changelog line names the plugin, so that allowed group is empty.
- docs/getting-started/installation.md (17 hits): the two guide paragraphs (lines 451 to 502) and the sentence under the table (line 706); see ./artifacts/t3-search.md.
- docs/testing/master-51f0c9a1/, docs/testing/v5.0.0/, docs/testing/v6.0.0/, docs/testing/v6.4.0/, docs/testing/v6.4.1/ (57 hits in 8 files): release test records of past releases; they record what those releases did and are not changed.

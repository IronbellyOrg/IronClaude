c3b151cdc42e0ccf9a1adc2a0cbcd5a79358304c
family kept-folder-reason
defect form: a refusal reason for a symlinked kept FOLDER differs from the reason the task text fixes ("outside root")
command: grep -n -F -e '_KeptRefused("symlink")' -e '"outside root"' -- src/superclaude/cli/sweep/probes.py tests/sweep/test_probes_allowlist.py
before:
src/superclaude/cli/sweep/probes.py:688:        raise ReadFailed("outside root")
src/superclaude/cli/sweep/probes.py:772:                    f"package folder {folder}", "unscanned", None, "outside root"
src/superclaude/cli/sweep/probes.py:795:                        f"package {folder / name}", "unscanned", None, "outside root"
src/superclaude/cli/sweep/probes.py:1021:            problem = "outside root"
src/superclaude/cli/sweep/probes.py:2032:    return "outside root"
src/superclaude/cli/sweep/probes.py:2057:        raise _KeptRefused("symlink")
src/superclaude/cli/sweep/probes.py:2101:        raise _KeptRefused("symlink")
src/superclaude/cli/sweep/probes.py:2103:        raise _KeptRefused("outside root")
tests/sweep/test_probes_allowlist.py:2613:        ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2648:        ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2747:    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2766:    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2785:    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2803:    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:3773:    # A second candidate path outside the root would add an "outside root" row of its own.
coupled sites: the symlinked-folder case of test_a_symlinked_copy_a_symlinked_receipt_and_a_symlinked_folder_are_refused expects the reason text; _kept_file also raises "symlink" for a symlinked FILE, which the task text keeps as "symlink"

family invalid-dispatch-order
defect form: a dispatch id that fails DISPATCH_ID_RE yields a refusal row where the task text says a row with no kept folder behaves as before
command: grep -n -F -e 'DISPATCH_ID_RE' -e 'dispatch id is not valid' -- src/superclaude/cli/sweep/probes.py tests/sweep/test_probes_allowlist.py
before:
src/superclaude/cli/sweep/probes.py:59:DISPATCH_ID_RE = r"ctx_[0-9a-f]{12}"
src/superclaude/cli/sweep/probes.py:134:    "<dispatch>": DISPATCH_ID_RE,
src/superclaude/cli/sweep/probes.py:1601:        if isinstance(dispatch, str) and re.fullmatch(DISPATCH_ID_RE, dispatch):
src/superclaude/cli/sweep/probes.py:1623:        if not isinstance(dispatch, str) or not re.fullmatch(DISPATCH_ID_RE, dispatch):
src/superclaude/cli/sweep/probes.py:1700:            and re.fullmatch(DISPATCH_ID_RE, dispatch)
src/superclaude/cli/sweep/probes.py:2201:    if re.fullmatch(DISPATCH_ID_RE, obs.dispatch) is None:
src/superclaude/cli/sweep/probes.py:2203:            name, "unscanned", None, KEPT_REFUSED + "dispatch id is not valid"
tests/sweep/test_probes_allowlist.py:455:    assert probes.DISPATCH_ID_RE == r"ctx_[0-9a-f]{12}"
coupled sites: _kept_outcome builds the path only after the id check; the tests that cover a gone worktree without a kept folder

after: family kept-folder-reason
src/superclaude/cli/sweep/probes.py:688:        raise ReadFailed("outside root")
src/superclaude/cli/sweep/probes.py:772:                    f"package folder {folder}", "unscanned", None, "outside root"
src/superclaude/cli/sweep/probes.py:795:                        f"package {folder / name}", "unscanned", None, "outside root"
src/superclaude/cli/sweep/probes.py:1021:            problem = "outside root"
src/superclaude/cli/sweep/probes.py:2032:    return "outside root"
src/superclaude/cli/sweep/probes.py:2057:        raise _KeptRefused("symlink")
src/superclaude/cli/sweep/probes.py:2101:        raise _KeptRefused("outside root")
tests/sweep/test_probes_allowlist.py:2613:        ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2648:        ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2747:    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2766:    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2785:    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2803:    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:3793:    # A second candidate path outside the root would add an "outside root" row of its own.
after: family invalid-dispatch-order
src/superclaude/cli/sweep/probes.py:59:DISPATCH_ID_RE = r"ctx_[0-9a-f]{12}"
src/superclaude/cli/sweep/probes.py:134:    "<dispatch>": DISPATCH_ID_RE,
src/superclaude/cli/sweep/probes.py:1601:        if isinstance(dispatch, str) and re.fullmatch(DISPATCH_ID_RE, dispatch):
src/superclaude/cli/sweep/probes.py:1623:        if not isinstance(dispatch, str) or not re.fullmatch(DISPATCH_ID_RE, dispatch):
src/superclaude/cli/sweep/probes.py:1700:            and re.fullmatch(DISPATCH_ID_RE, dispatch)
src/superclaude/cli/sweep/probes.py:2199:    if re.fullmatch(DISPATCH_ID_RE, obs.dispatch) is None:
tests/sweep/test_probes_allowlist.py:455:    assert probes.DISPATCH_ID_RE == r"ctx_[0-9a-f]{12}"

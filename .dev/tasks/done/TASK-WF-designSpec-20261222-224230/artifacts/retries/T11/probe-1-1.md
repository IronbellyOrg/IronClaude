b7b6728c00cfe563925b1236e8a3341f5473f9fd
family usable-gate
defect form: a usable test reads only kept-files, so a precedent that keeps only tests is treated as unusable
command: grep -n -E '_usable|kept-files|kept-tests' src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
before-output (1be25565ed7b88275f05aa7bf53f391135d1792c):
124:    "kept-files",
125:    "kept-tests",
1226:        "kept-files": _tagged([i for i in kept if not i["is_test"]]),
1227:        "kept-tests": _tagged([i for i in kept if i["is_test"]]),
1369:        and _KEPT.fullmatch(values["kept-files"])
1370:        and _KEPT.fullmatch(values["kept-tests"])
1419:def _usable(values: dict[str, str] | None) -> bool:
1423:        and values["kept-files"] != "none"
1449:    if not _usable(values):
1502:    placed = place_block(text, summary_block(values) if _usable(values) else None)
1509:    status = "appended" if _usable(values) else "none"
coupled sites: _usable, precedent_lines, cmd_render, cmd_append, decide_flags (it reads mode and area, not the lists)
after-output (working tree):
124:    "kept-files",
125:    "kept-tests",
1226:        "kept-files": _tagged([i for i in kept if not i["is_test"]]),
1227:        "kept-tests": _tagged([i for i in kept if i["is_test"]]),
1369:        and _KEPT.fullmatch(values["kept-files"])
1370:        and _KEPT.fullmatch(values["kept-tests"])
1419:def _usable(values: dict[str, str] | None) -> bool:
1423:        and (values["kept-files"] != "none" or values["kept-tests"] != "none")
1451:    if not _usable(values):
1504:    placed = place_block(text, summary_block(values) if _usable(values) else None)
1511:    status = "appended" if _usable(values) else "none"
after: _usable is the only reader of the two lists for the gate; render and append call it; precedent_lines prints both lists as they are; decide_flags reads mode and area only
family block-order-test
defect form: a block-order test that uses a fake criteria block and only one placement
command: grep -n -E 'issue_criteria|body_sha256|BLOCK_OPEN' tests/skills/test_issue_precedent.py
before-output (1be25565ed7b88275f05aa7bf53f391135d1792c):
5:``test_issue_criteria.py`` does, and pins the entry rules, the safe-path rule, the
1748:<!-- sc:issue:criteria v1 issue=9 body_sha256=aa items=0 items_sha256=bb -->
coupled sites: SUMMARY fixture, test_append_adds_one_block_with_the_surviving_files_and_tests, test_a_second_append_leaves_one_block_and_a_truncated_list_is_partial
after-output (working tree):
5:``test_issue_criteria.py`` does, and pins the entry rules, the safe-path rule, the
2081:def _criteria(*argv):
2085:            str(SKILL_DIR / "scripts" / "issue_criteria.py"),
2097:    """Real issue_criteria.py extract/append/verify against the summary shape, both orders."""
2102:        _criteria(
2116:            lambda: _criteria("append", "--criteria", block, "--to", target),
2128:        assert _criteria("verify", "--document", target).returncode == 0
2139:        assert _criteria("append", "--criteria", block, "--to", target).returncode == 0
2147:        assert _criteria("verify", "--document", target).returncode == 0
after: the new test runs the real issue_criteria.py extract, append and verify in both orders, twice

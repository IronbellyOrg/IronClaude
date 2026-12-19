67ee2e2117a893878538d0e8745a4002880eb9f2
family: stale-test-pins-removed-text
defect form: a test or ref still pins wording that Task 1 removed from fan-out-pattern.md
command: git grep -n -E -e 'scanned inline|shadowed by a project agent|do not spawn|before the installed one|any entry|read its definition before use|do not substitute an unrestricted agent|no file is opened' -- tests/skills tests/commands tests/docs src/superclaude/skills/sc-post-release-protocol
before-output:
tests/skills/test_post_release_contract.py:461:    assert "read its definition before use" in text
tests/skills/test_post_release_contract.py:462:    assert "do not substitute an unrestricted agent" in text
tests/skills/test_post_release_contract.py:463:    assert "scanner profile unavailable, scanned inline" in text
tests/skills/test_post_release_contract.py:465:    # before the installed one, so naming the installed file does not bind the spawned scanner to
tests/skills/test_post_release_contract.py:467:    assert "before the installed one" in text and "no file is opened" in text
tests/skills/test_post_release_contract.py:468:    assert "do not spawn" in text
tests/skills/test_post_release_contract.py:469:    assert "scanner profile shadowed by a project agent, scanned inline" in text
tests/skills/test_post_release_contract.py:473:    # check that holds without parsing frontmatter is to fail closed on any entry at all.
tests/skills/test_post_release_contract.py:474:    assert "any entry" in text and "any `.claude/agents` folder" in text
coupled sites: the asserts at tests/skills/test_post_release_contract.py lines 461-475 (all in the one test function)
after:

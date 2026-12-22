fa07588ca34f5391ce4510dc023bf04b737528d4

## family: orca-reference-only-test

defect form: a source kind named in an acceptance criterion (here the Orca reference) with no test that makes it the only source of an open issue.

search command: grep -n -F -e "Orca reference" -- scripts/worktree_cleanup.py tests/worktree_cleanup/test_rules.py tests/worktree_cleanup/test_facts.py

before:
scripts/worktree_cleanup.py:2158:                wanted.append((IssueRef(repo, number), "Orca reference", True))
tests/worktree_cleanup/test_facts.py:1194:    assert got[(SLUG, 687)][1] == ("folder name", "Orca reference")

coupled sites (lines that state or depend on which sources count):
- scripts/worktree_cleanup.py:2056 COUNTED_SOURCES = ("closing reference", "branch name", "folder name")
- scripts/worktree_cleanup.py:2070 IssueFacts.open_issues keeps only issues with a source in COUNTED_SOURCES
- scripts/worktree_cleanup.py:2178 lookup_failed treats a failed lookup as a note when no source is in COUNTED_SOURCES
- scripts/worktree_cleanup.py:2139 and 2142 (Orca card comment and Orca linked issue sources)
- tests/worktree_cleanup/test_rules.py:839 test_an_open_issue_named_only_by_a_mention_does_not_keep_the_worktree (title, body, card comment, linked issue; no Orca reference case)
- tests/worktree_cleanup/test_facts.py:1195 and 1196 (card comment and linked issue source assertions)

after:
after: scripts/worktree_cleanup.py:2158:                wanted.append((IssueRef(repo, number), "Orca reference", True))
after: tests/worktree_cleanup/test_rules.py:932:        (38, "OPEN", ("Orca reference",))
after: tests/worktree_cleanup/test_facts.py:1194:    assert got[(SLUG, 687)][1] == ("folder name", "Orca reference")

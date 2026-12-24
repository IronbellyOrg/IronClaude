13d72f5b5ebffa0dae2655b0bf78420dbff51441

family: named-test-not-updated
form: a test the criterion names still uses an owner outside the two
command: grep -n -e 'octo/' tests/issue_watch/test_cycle.py
before:
1190:        repo="octo/repo",
1196:    assert policy.repo == "octo/repo"
coupled: tests/issue_watch/test_cycle.py:1196
after:

family: skip-reason-source
form: the foreign_owner text names only the repository list as its source
command: grep -n -E 'foreign_owner' src/superclaude/cli/issue_watch/dispatch.py
before:
95:    "foreign_owner": "the repo's owner is not IronbellyOrg or IronbellyGroup: ... (from the repo list)",
428:            skipped.append(Skipped(repo.name, "foreign_owner"))
coupled: src/superclaude/cli/issue_watch/dispatch.py:428 (the second source of the skip)
after:
1190:        repo="IronbellyGroup/repo",
1196:    assert policy.repo == "IronbellyGroup/repo"
after (skip-reason-source):
95:    "foreign_owner": "the repo's owner is not IronbellyOrg or IronbellyGroup: a personal repository, another organization or a fork held outside them is refused, and this computer's allowed_owners setting may leave one of the two out (the owner comes from the repo list or from the repo named in t
428:            skipped.append(Skipped(repo.name, "foreign_owner"))

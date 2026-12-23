51fd6cf24c6a22143a5ddb7e5ed9c6eda4bbffb6 4e720c73244dbe7c0c364ac5c6f580a87f653f54
T4.AC1 met tests/skills/test_issue_research_runner.py:625, .dev/issues/1104/research/run.py:857
T4.AC2 met tests/skills/test_issue_research_runner.py:656, .dev/issues/1104/research/run.py:816
T4.AC3 met tests/skills/test_issue_research_runner.py:672, .dev/issues/1104/research/run.py:885
T4.AC4 met tests/skills/test_issue_research_runner.py:687, .dev/issues/1104/research/run.py:810
T4.AC5 met tests/skills/test_issue_research_runner.py:698, .dev/issues/1104/research/run.py:805
T4.AC6 met .dev/issues/1104/research/run.py:873
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:756 anchor="It refuses when a listed file is missing" chk=n,n,n,y family=case-file-list fix=build the expected case-file names from the manifest pairs and holdout pairs, and test that a removed pair folder stops freeze first=A1 origin=new: a missing pair folder is silently not hashed.
F1.2 sev=note trigger=none ac=scope at=.dev/issues/1104/research/run.py:822 anchor=none chk=n,n,n,n family=commit-id fix=stop freeze when the commit id cannot be read first=A1 origin=new: a failed call saves an empty commit id.
F1.3 sev=note trigger=none ac=scope at=.dev/issues/1104/research/run.py:901 anchor=none chk=n,n,n,n family=parallel-calls fix=make the arms run parallel_calls calls at once first=A1 origin=new: each record says 8 calls but no arm exists yet.
F1.1 resolved

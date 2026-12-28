038828e66b67e5597ab3d2757d90fba1f27d0ce8 3b2a3c64977df375c4916a330b067ed6c09080a8
T4.AC1 met tests/evidence/test_dev_repository.py:22
T4.AC2 met tests/evidence/test_dev_repository.py:49
T4.AC3 met .dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t4-test-1.md:8
T4.AC4 met tests/evidence/test_dev_repository.py:71
T4.AC5 met tests/evidence/test_dev_repository.py:81
T4.AC6 met docs/developer-guide/dev-repository/evidence-guard.yml:51
T4.AC7 met src/superclaude/cli/evidence/cli.py:444
F4.1 sev=blocking trigger=B2 ac=scope at=docs/developer-guide/dev-repository/pre-commit-config.yaml:2 anchor=.secrets.baseline:116 chk=n,y,n,n family=secret-hook-scope fix=Remove detect-secrets (and its baseline) from the templates and from the test's expected hook set first=A1 origin=new: The comment says these are the hooks the code repository runs on .dev files, but its baseline excludes every .dev/ path from detect-secrets; in the new repository records would be scanned for the first time and refused.
F4.2 sev=blocking trigger=B2 ac=scope at=docs/developer-guide/dev-repository/evidence-guard.yml:55 anchor=.github/workflows/test.yml:379 chk=n,y,n,n family=push-whole-tree fix=Compare a new or force-pushed branch with the default branch and test that case first=A1 origin=new: On a branch's first push or after a force push the template checks every tracked file, so old files the branch did not touch fail it, unlike the code repository's guard.

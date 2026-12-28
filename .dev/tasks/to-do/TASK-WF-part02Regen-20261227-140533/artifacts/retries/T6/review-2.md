eebe6e67a71c8f881ff3e2352ee869fa11c37e88 2b219cb72bf0589827860ad2f25ae799620b5f17
F1.1 resolved
F1.2 resolved
T6.AC1 met: src/superclaude/cli/dev_archive/core.py:193
T6.AC2 met: src/superclaude/cli/dev_archive/core.py:898
T6.AC3 met: src/superclaude/cli/dev_archive/core.py:653
T6.AC4 met: src/superclaude/cli/dev_archive/clean.py:450
T6.AC5 met: src/superclaude/cli/dev_archive/cli.py:41
T6.AC6 met: src/superclaude/cli/dev_archive/cli.py:45
T6.AC7 met: .dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t6-test-2.md:8
T6.AC8 met: docs/developer-guide/dev-archive.md:78
T6.AC9 met: src/superclaude/cli/dev_archive/cli.py:24
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/dev_archive/clean.py:688 anchor=src/superclaude/cli/dev_archive/clean.py:688 chk=n,y,n,n family=restore-recipe-submodule fix=When .dev is its own repository and the summary file has the plain-folder header, start the next numbered summary file, and add a test for it first=A2 origin=fix-induced: The new recovery command is written only into an empty summary file. If a folder was cleaned before .dev became a submodule, new rows go under the old git show header, and that command does not work for them.

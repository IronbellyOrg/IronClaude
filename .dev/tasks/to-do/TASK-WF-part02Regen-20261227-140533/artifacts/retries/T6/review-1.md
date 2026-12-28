eebe6e67a71c8f881ff3e2352ee869fa11c37e88 e2109f8fe64add4a635018e24159ac0d758e7cd9
T6.AC1 met: src/superclaude/cli/dev_archive/core.py:143
T6.AC2 met: src/superclaude/cli/dev_archive/core.py:898
T6.AC3 met: src/superclaude/cli/dev_archive/core.py:653
T6.AC4 met: src/superclaude/cli/dev_archive/clean.py:445
T6.AC5 met: src/superclaude/cli/dev_archive/cli.py:41
T6.AC6 met: src/superclaude/cli/dev_archive/cli.py:45
T6.AC7 met: src/superclaude/cli/dev_archive/core.py:904
T6.AC8 unmet (F1.1): docs/developer-guide/dev-archive.md:106
T6.AC9 met: src/superclaude/cli/dev_archive/cli.py:24
F1.1 sev=blocking trigger=B2 ac=T6.AC8 at=docs/developer-guide/dev-archive.md:106 anchor="\"gives the file back\" commands in the usage page name the `.dev` repository" chk=n,y,n,y family=restore-recipe-submodule fix=Add the .dev submodule form in "Getting a deleted log file back" first=A1 origin=new: The section a reader uses to recover a file still shows only the plain-folder command, which fails with a submodule.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/dev_archive/clean.py:58 anchor=src/superclaude/cli/dev_archive/clean.py:58 chk=n,y,n,n family=restore-recipe-submodule fix=When .dev is its own repository write a summary header that runs git show there without the .dev/ prefix first=A1 origin=new: The summary header's recovery command fails in both repositories with a submodule.

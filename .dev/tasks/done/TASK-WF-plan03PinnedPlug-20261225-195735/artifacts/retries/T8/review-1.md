609cd49bf4bf605d0b34b79539ba7011197c0afa tree=21beba1ff6bd7ee9e19f4f544475413e0e0cb291
F1.1 resolved (re-review r2-1 of the fix pass, tree 889c4f6012d35f75244c253ee71a55502ab3e75a)
T8.AC1 met CHANGELOG.md:7-13
T8.AC2 unmet CHANGELOG.md:11 findings=F1.1
F1.1 sev=blocking trigger=B2 ac=T8.AC2 at=CHANGELOG.md:11 anchor=src/superclaude/cli/install_user_setup.py:466 chk=n,y,n,n family=still-on-line-condition fix=Reword to "If the old, unpinned copy is on, the pinned one is added beside it, and while both are on, every run that finds the `claude` program prints a line that names `claude plugin marketplace remove understand-anything`." and keep the last sentence covers="The entry makes no claim beyond what Tasks 3 to 7 changed" first=A1 origin=new: The bullet promises the line on every such run whenever the old copy is on, but the code prints it only when the old and pinned copies are both on.

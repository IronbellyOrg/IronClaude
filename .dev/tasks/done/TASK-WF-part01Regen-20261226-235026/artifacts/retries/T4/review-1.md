start=73756aec39428a5009945e482febdd8adc3d22ca tree=d1301825f379d53bde40f83b69d7300e19a37136 review=r1-1
T4.AC1 met .gitignore:152 (run here: the archive path exits 1, `some/other/file.zip` exits 0)
T4.AC2 unmet tests/dev_archive/test_ignore_rules.py:84 F1.1
T4.AC3 met tests/dev_archive/test_ignore_rules.py:135 (classifier limits at src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:191)
T4.AC4 met .dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t4-hook-run.md:14
T4.AC5 met .dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t4-result.md:12
T4.AC6 met .pre-commit-config.yaml:30

F1.1 sev=blocking trigger=B1 ac=T4.AC2 at=tests/dev_archive/test_ignore_rules.py:84 anchor="If the hook cannot run in the test environment the test is skipped with that reason" anchor=tests/dev_archive/test_ignore_rules.py:81 chk=y,y,n,n family=hook-skip-hides-failure fix=skip only when the output has no "check for added large files" result line; otherwise assert exit 1 and "exceeds 1000 KB" covers="the hook accepts the staged archive in the archive folder and refuses the equally large staged file outside it" first=A1 origin=new: the test treats any output without "exceeds 1000 KB" as "the hook did not run". On temporary copies, raising the limit to `--maxkb=5000`, or widening the exclusion to `'.*'`, gave SKIPPED "the check-added-large-files hook did not run here (exit 0)" instead of a failure. The hook had run and refused nothing, so a broken configuration goes unnoticed and the skip reason is false.

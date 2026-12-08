49d1ba2cccf85df33a5a8abed6adfc6885bf4992 2973e587ebfaaa93a0ee8d65683a23198a350a13
T1.AC1 met tests/estimate/test_gh_calls.py:139
T1.AC2 met .dev/estimation/tools/survey.py:14
T1.AC3 met tests/estimate/test_gh_calls.py:139-153
T1.AC4 unmet .dev/estimation/.gitignore:2 findings F1.1
T1.AC5 met tests/estimate/test_raw_manifest.py:45-57
T1.AC6 met t1-ruff.log (make lint passed)
F1.1 sev=blocking trigger=B1 ac=T1.AC4 at=.dev/estimation/.gitignore:2 anchor="`git check-ignore -v` names `.dev/estimation/.gitignore` for `.dev/estimation/local`, `.dev/estimation/shadow`" chk=amiss:y,false:n,harm:n,constraint:n family=ignore-shadow-dir fix=make the path exist as a directory (mkdir .dev/estimation/shadow) so the directory rule matches first=start origin=new: the shadow/ rule matches only a directory and .dev/estimation/shadow does not exist, so the literal check-ignore command returns rc=1.

86697b72d3fd5c728a5312b8081b590629e8b87c tree=f03d32f2540b602af6c365309f8ce342ffe33356
F1.1 resolved
F1.2 resolved
T1.AC1 met: tests/skills/test_allowed_files_eval.py:1315; src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:933
T1.AC2 met: tests/skills/test_allowed_files_eval.py:1327
T1.AC3 met: tests/skills/test_allowed_files_eval.py:1367; tests/skills/test_allowed_files_eval.py:1374; tests/skills/test_allowed_files_eval.py:1384
T1.AC4 met: tests/skills/test_allowed_files_eval.py:1260
T1.AC5 met: src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:1524

F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:1069 anchor=src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:898 chk=n,y,n,n family=mask-claim-too-wide fix=say that only the user part of `http://` and `https://` addresses is masked, and drop "so nothing the caller saves holds a gateway password" first=A1 origin=late: The docstring of `attributed_call` says "every address's user part" is masked, so nothing saved holds a gateway password. The pattern only matches addresses that start with `http://` or `https://`.
F1.1 resolved
F1.2 resolved
F2.1 resolved

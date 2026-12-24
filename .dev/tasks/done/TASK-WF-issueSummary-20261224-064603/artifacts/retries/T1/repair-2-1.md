86697b72d3fd5c728a5312b8081b590629e8b87c
reviewed=f03d32f2540b602af6c365309f8ce342ffe33356 ref=r2-1
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:1069 anchor=src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:898 chk=n,y,n,n family=mask-claim-too-wide fix=say that only the user part of `http://` and `https://` addresses is masked, and drop "so nothing the caller saves holds a gateway password" first=A1 origin=late: The docstring of `attributed_call` says "every address's user part" is masked, so nothing saved holds a gateway password. The pattern only matches addresses that start with `http://` or `https://`.
applied tree=f5afaca0f8a7bc14e2bb77e2020a13bd26911a51

6aa74226d56bc85cf00c94759b094bcdf218dab8 e0c1eb5c318e085c882a1459608c8f5ad668f1de
T1.AC1 met tests/pr_submit/test_static_grep.py:1375
T1.AC2 met src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:29
T1.AC3 met tests/pr_submit/test_pr_open_check.py:73
T1.AC4 met tests/pr_submit/test_conflict_sync_protocol.py:775
T1.AC5 met src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:31
F1.1 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_static_grep.py:1312 anchor="commit id placeholders such as `<base_sha>`, database ids and lines starting `/sc:` apart" chk=n,n,n,y family=scan-sc-exception fix=skip fenced /sc: lines and add one accepted case first=A1 origin=new: fenced /sc: lines are refused by the scan.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:198 anchor=src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:194 chk=n,y,n,n family=stale-read-reference fix=name the ls-remote read first=A1 origin=late: "the second read" is no longer the branch listing.

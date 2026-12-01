e76dd9b83444b9ae50b5894615abcab9ee6359a2 tree=18f8af82fe9f60c229960a37f62fd211c203f59a
T3.AC1 met src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:484-510
T3.AC2 met src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:309-324,578-591 (edge case behind F1.1)
T3.AC3 met src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:41-49
F1.1 sev=blocking trigger=B1 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:580-585 anchor="On any failure it removes an earlier `--out` file so no stale criteria survive" chk=y,n,n,n family=stale-out fix=Move the --number and --repo/--body-file checks into cmd_extract so they run inside the try that unlinks --out; catch OSError on the unlink first=A1 origin=new: argument checks in main() return before the unlink, so an old --out file survives --number 0; an --out that is a directory gives a traceback and exit 1.
F1.2 sev=minor trigger=none ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:583-585 anchor="--body-file <path> replaces the fetch in tests" chk=n,n,n,n family=body-file-precedence first=A1 origin=new: --repo together with --body-file is rejected with exit 2 instead of the body file replacing the fetch.
F1.1 resolved

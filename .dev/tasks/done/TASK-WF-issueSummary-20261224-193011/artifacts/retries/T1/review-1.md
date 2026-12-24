a6c2842ae6b94d4cc47caf71d542b0f83618fb07 0e214235e0913746004029d76d093635e8c6e790
T1.AC1 met tests/vcs/test_evidence_policy.py:63
T1.AC2 met tests/vcs/test_evidence_policy.py:76
T1.AC3 met tests/evidence/test_check.py:44
T1.AC4 met .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t1-tracked-files.md:7
T1.AC5 met plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:96
T1.AC6 met src/superclaude/cli/evidence/cli.py:547

F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:115 anchor="a file with any line outside a code fence that starts with `raw: .dev/evidence/`, `summary: kind=` or `@@ raw `" chk=n,n,n,y family=fence-detection fix=In both copies, do not treat a backtick run as opening a fence when the rest of that line contains another backtick, and add a refused row to the H1 table in tests/vcs/test_evidence_policy.py covers="otherwise: a file with any line outside a code fence that starts with" first=A1 origin=new: A line that begins with inline code written in three backticks (for example ```` ```x``` done ````) is read as the start of a code block, although Markdown does not treat it as one. Every later line is then skipped, so a damaged summary header after it is allowed. I confirmed this by loading this checkout's rule: an artifacts file holding that line followed by `@@ raw 1-2` returns Allow.

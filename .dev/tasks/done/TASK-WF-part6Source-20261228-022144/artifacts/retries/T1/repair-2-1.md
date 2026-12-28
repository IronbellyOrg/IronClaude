6aa74226d56bc85cf00c94759b094bcdf218dab8
reviewed=f1e97155aaac2d61dcad1d438fee8943461613f5 ref=r2-1
F2.1 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_static_grep.py:1322 anchor="on a flag-table row, a span that is exactly one flag and its placeholder, such as `--base <branch>`, passes; nothing wider" chk=n,n,n,y family=scan-exception-width fix=require the row to start with a flag cell first=A1 origin=late: the exception applies to any table row.
F2.2 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_static_grep.py:1294 anchor="The scan refuses a placeholder whose text has `branch`, `base`, `head` or `ref`" chk=n,n,n,y family=scan-loose-exemption fix=match sha, merge_base and database as whole parts first=A1 origin=late: any placeholder holding the letters sha is excused.
F2.3 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_static_grep.py:1349 anchor="without assigning it there" chk=n,n,n,y family=scan-loose-exemption fix=accept read only where it starts a command first=A1 origin=late: the word read anywhere counts as setting the name.
applied tree=66e17e8a68befc8871b512e5619cb0ac60c98060

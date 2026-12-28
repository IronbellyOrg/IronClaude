b997f462511a8f339ad1d8a5b049d134bc6a9129 tree=bceb76005e62b13e26ac779d49814e19cb3ac9d4
AC marks (fourth review): T2.AC3 unmet (F4.1), the others met. F1.1, F2.1, F2.2, F3.1, F3.2 resolved.

F4.1 sev=blocking trigger=B1 ac=T2.AC3 at=tests/pr_submit/test_static_grep.py:1298 anchor="A newly pasted placeholder, a quoted body placeholder, or a body-file command without the file check in any of those documents makes a test fail." chk=y,n,n,n family=scan-blind-spot fix=Add jq to the program names the placeholder check reads. first=A1 origin=late: an inline command that uses only jq is not read by the placeholder check; no document holds one today.

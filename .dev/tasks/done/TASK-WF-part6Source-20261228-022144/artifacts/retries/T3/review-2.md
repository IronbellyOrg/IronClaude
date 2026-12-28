65b0b62517164331ad305d3eeb5f9c5a134800f1 b4c0ed008d838e737d9298f4826d209ffef81da1
F2.1 resolved
F3.1 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_static_grep.py:1666 anchor="a `REPO=` assignment, inline or fenced, that is not both Repository lines (F1)" chk=n,n,n,y family=repo-assignment-suffix fix=remove the two lines only when a space, backtick or end of text follows, and add a refused case first=A1 origin=late: a default value typed after the lines is not seen.

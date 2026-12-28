991f9d0a1d64602fb0814f94d79793be2ce06932 4512c4e213bd79a9e3e7b9365f1187888fa2bec2
T1.AC1 met tests/pr_submit/test_ci_classify.py:402
T1.AC2 met tests/pr_submit/test_ci_classify.py:414
T1.AC3 met tests/pr_submit/test_ci_classify.py:438
T1.AC4 met ./artifacts/t1-test.md:3
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/pr_submit/ci.py:177 anchor=src/superclaude/pr_submit/ci.py:177 chk=n,y,n,y family=prefix-lost-after-bracket fix=scan only the text before the match for old-style lines first=A1 origin=new: a bracket followed by a slash inside the matched path makes a relative line look absolute, so its folder prefix is lost.

b490ea02a660361953d8a03d7f28da7daf158d3a
reviewed=6964c3939dc2368ccf16b80fba27bd0c9deee808 ref=r2-1
F2.1 sev=blocking trigger=B2 ac=T13.AC2 at=tests/review/grader_eval/comparison.md:111 anchor=src/superclaude/cli/review/panel.py:557 chk=n,y,n,n family=qwen-seat fix=say that no template returns qwen4-max from a plain panel resolve, which shipping a template requires; panel grader with a GLM judge can still seat it first=A1 origin=late: The report says "no panel template can seat it". The code takes the first model left after removing the judge's model family, so a tier3 seat returns qwen4-max for a GLM judge.
applied tree=fc2c3bd618efb7ee9b31f5c832374e7e52e55b79

start=9fd4423368648183cf58d774b8b93a65ee40f814 tree=0ca3f537de00458762400c6369ac25a1ec47425c
T7.AC1 met tests/review/test_grader_evaluation.py:714,727,740,764,783,801,819,829
T7.AC2 met tests/review/test_grader_evaluation.py:843
T7.AC3 met src/superclaude/cli/review/__init__.py:32
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/grader_eval/runner.py:446 anchor=src/superclaude/cli/review/decide/eval/runner_supervisor.py:457 chk=n,y,n,n family=preflight-cache fix=put the effort in the preflight call folder and unit key so a changed effort makes a new call first=A1 origin=new: preflight is described as one tiny unscored call per model with its frozen effort, but its call folder and unit key hold only the model, so a finished call is returned again when the effort changed and a retry at another effort never launches

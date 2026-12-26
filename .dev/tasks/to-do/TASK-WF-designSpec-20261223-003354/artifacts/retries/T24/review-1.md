2f84f29fafb7873e43b9ef0fa8d17af32c28e5f2 tree=8f65e266a86bbcff7e50aed5853c3563e38eb5af
T24.AC1 met src/superclaude/cli/review/handoff/eval/probes.py:226-250 (also probes.py:196 and :246, stagep.py:119-121 and :209-211, cli.py:204-206)
T24.AC2 met src/superclaude/cli/review/handoff_cmd.py:1831-1847
T24.AC3 met src/superclaude/cli/review/__init__.py:19
F24.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/handoff/eval/cli.py:449-465 anchor="The scorer-validation probes (gold, null, adversarial documents; 38 of 40 paraphrase agreements for the two judges) are run before any scored call." chk=n,n,n,y family=judge-validation-order fix=validate the judges in Stage 0 and refuse later stages until they passed covers="are run before any scored call" first=A1 origin=new: the judge check runs only inside eval score, after the scored runs exist.
F24.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/handoff/eval/runner.py:475-487 anchor="the Stage A winner's chunk summaries, frozen per (case, repeat) and reused" chk=n,n,n,y family=stage-replay fix=reuse the settled summaries and chunk states of the source run first=A1 origin=new: Stage B replays raw replies, so it can accept a summary Stage A rejected, or abort on a chunk settled without a call.
F24.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/handoff/eval/stagep.py:4 anchor=src/superclaude/cli/review/handoff/eval/freeze.py:60 chk=n,y,n,n family=frozen-scorer fix=move the Stage A scoring and the no-document rule into score.py first=A1 origin=new: the Stage A scoring lives in stagep.py, which the freeze never compares, while the docstring says the frozen scorer fills the score.
F24.1 resolved
F24.2 resolved
F24.3 resolved

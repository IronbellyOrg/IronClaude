70089a032dd4b883f315095e23770390dfebf336
A1 r1-1 F23.1 minor src/superclaude/cli/review/handoff/eval/runner.py:376 ac=scope n,n,n,n each reviewer gets the whole reduced log; medium and large cases probably exceed some models' limits. Settle before the live runs.
A1 r1-1 F23.2 minor src/superclaude/cli/review/handoff_cmd.py:1161 ac=scope n,n,n,n in eval mode the 120 s reply limit counts waiting for a free slot, so a fast call can be recorded timed_out.
A1 r1-1 F23.3 minor src/superclaude/cli/review/handoff/eval/runner.py:445 ac=scope n,n,n,n a launch that raises leaves its call row running and blocking.
A1 r1-1 F23.4 note tests/review/test_review_handoff_eval_runner.py:528 ac=T23.AC3 n,n,n,n the switch-string scan reads *.md only.
A1 r1-1 F23.5 note src/superclaude/cli/review/handoff_cmd.py:149 ac=scope n,n,n,n the context object's docstring still says test-only.
A1 r1-1 F23.6 note src/superclaude/cli/review/handoff/eval/runner.py:1 ac=scope n,n,n,n single-role stages A and B, score filling and the judge are not in the runner; an unscored or degraded run is left out of its arm's average.

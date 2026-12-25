2040a46a321d560ec2275f195223a6bce2ab9717
A1 r1-1 F19.1 minor src/superclaude/cli/review/handoff/eval/score.py:112 ac=scope n,n,n,n a command result is credited when a line also states the opposite ("passed, 0 failed" counts as failed); fix before the scorer is frozen if it is to be fixed.
A1 r1-1 F19.2 minor src/superclaude/cli/review/handoff/eval/score.py:198 ac=scope n,n,n,n any appearance of a distractor counts, even a line warning against it; stricter than MR 7.3.
A1 r1-1 F19.3 note tests/review/test_review_handoff_eval_score.py:126 ac=T19.AC1 n,n,n,n two adversarial documents assert gates only, not KFR.
A1 r1-1 F19.4 note tests/review/test_review_handoff_eval_score.py:196 ac=T19.AC3 n,n,n,n the key-read spy watches Path.read_text only.
A1 r1-1 F19.5 note src/superclaude/cli/review/handoff/eval/score.py:20 ac=scope n,n,n,n for Tasks 23-24: the runner must record real model ids as requested_model, or I3 voids the call; the collector applies the production-route exemption and passes one round's seats to independence.

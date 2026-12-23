b4ee47a1b659844602736e6a9277070fa945a141 tree=5ef98809b45e33d5adb2f18f1f96891f9eb10771
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F2.1 resolved
T8.AC1 met: src/superclaude/cli/review/decide/pipeline/quick.py:245, src/superclaude/cli/review/decide/pipeline/quick.py:613, tests/review/decide/test_quick_pipeline.py:132, tests/review/decide/test_quick_pipeline.py:146
T8.AC2 met: src/superclaude/cli/review/decide/contract.py:300, tests/review/decide/test_quick_pipeline.py:200
T8.AC3 met: src/superclaude/cli/review/decide/pipeline/quick.py:674, src/superclaude/cli/review/decide/contract.py:28, tests/review/decide/test_quick_pipeline.py:173, tests/review/decide/test_quick_pipeline.py:254
T8.AC4 met: tests/review/decide/test_quick_pipeline.py:269, tests/review/decide/test_quick_pipeline.py:291, src/superclaude/skills/sc-decide-protocol/refs/roles/decider.md:5
T8.AC5 met: src/superclaude/cli/review/decide/pipeline/quick.py:147, tests/review/decide/test_quick_pipeline.py:300
T8.AC6 met: src/superclaude/cli/review/decide/pipeline/quick.py:747, tests/review/decide/test_quick_pipeline.py:173
T8.AC7 met: src/superclaude/cli/review/decide/pipeline/quick.py:613, tests/review/decide/test_quick_pipeline.py:326, tests/review/decide/test_quick_pipeline.py:357
T8.AC8 met: src/superclaude/cli/review/decide/pipeline/quick.py:233, src/superclaude/cli/review/decide/pipeline/quick.py:463, tests/review/decide/test_quick_pipeline.py:370
T8.AC9 met: src/superclaude/cli/review/decide/pipeline/quick.py:463, tests/review/decide/test_quick_pipeline.py:386
F2.4 sev=blocking trigger=B4 ac=scope at=tests/review/decide/test_quick_pipeline.py:136 anchor="no task hard-codes a model version as an expected value" chk=n,n,n,y family=hardcoded-model fix=Get the quick, duo and trio seat names from the resolved panel (`rs.resolve_panel` plus `rs.seat_agent`) at lines 126, 136, 187 and 334, and get the model and picker id in the cost test (lines 435 to 444) from the resolved seat; the fixed direct-route seat names can stay covers="Model names are read, not written in" first=A1 origin=late: The new tests write model versions (GLM 5.4, Qwen 4 Max) in as expected values. The quick panel gets these seats from the tier file, so changing that file breaks the tests even though the code is right.
F2.5 sev=minor trigger=none ac=scope at=src/superclaude/cli/review/decide/pipeline/quick.py:720 anchor=src/superclaude/cli/review/decide/pipeline/quick.py:721 chk=n,n,n,n family=reason-substring fix=Match whole decision ids when correcting the reason text, or build the reason after the causes are corrected first=A2 origin=fix-induced: The summary reason can name the wrong cause when one decision id ends another.

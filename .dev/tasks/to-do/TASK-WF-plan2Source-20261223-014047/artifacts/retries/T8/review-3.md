b4ee47a1b659844602736e6a9277070fa945a141 tree=c3fe8b584ab5a42ddd7e3571540ca004b65ae8ef
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F2.1 resolved
F2.4 resolved
T8.AC1 met: src/superclaude/cli/review/decide/pipeline/quick.py:270, tests/review/decide/test_quick_pipeline.py:142, tests/review/decide/test_quick_pipeline.py:157
T8.AC2 met: src/superclaude/cli/review/decide/contract.py:301, tests/review/decide/test_quick_pipeline.py:210
T8.AC3 met: src/superclaude/cli/review/decide/pipeline/quick.py:696, tests/review/decide/test_quick_pipeline.py:183, tests/review/decide/test_quick_pipeline.py:265
T8.AC4 met: tests/review/decide/test_quick_pipeline.py:280, tests/review/decide/test_quick_pipeline.py:301, src/superclaude/skills/sc-decide-protocol/refs/roles/decider.md:5
T8.AC5 met: src/superclaude/cli/review/decide/pipeline/quick.py:149, tests/review/decide/test_quick_pipeline.py:310
T8.AC6 met: tests/review/decide/test_quick_pipeline.py:183
T8.AC7 met: tests/review/decide/test_quick_pipeline.py:342, tests/review/decide/test_quick_pipeline.py:373
T8.AC8 met: src/superclaude/cli/review/decide/pipeline/quick.py:233, tests/review/decide/test_quick_pipeline.py:386
T8.AC9 met: src/superclaude/cli/review/decide/pipeline/quick.py:468, tests/review/decide/test_quick_pipeline.py:402
F3.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/quick.py:13 anchor=src/superclaude/cli/review/decide/pipeline/quick.py:431 chk=n,y,n,n family=symlink-claim fix=Call `_refuse_links` on the stored reply copy and its folder before reading it, add a test, and reword lines 13-14 to say that other run files are replaced without following a link first=A3 origin=new: The file's opening note says a symbolic link at any name the command reads or writes in the run folder is refused. That is not true for files inside its subfolders. On a second `--finish`, the stored copy of a seat reply is read straight through a link. Links planted where a call brief or stored reply is about to be written are replaced, not refused.
F3.1 resolved

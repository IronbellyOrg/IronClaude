34c5f55125f5f0dfc80c35016ce5a1005b4e0fad 74924842ff0c1cb56708d213db58af2f1843d986
T5.AC1 met: .dev/issues/761/gap-coverage-761.draft.md:376, :657, :743, :842, :932, :1802
T5.AC2 met: .dev/issues/761/gap-coverage-761.draft.md:765
T5.AC3 met: .dev/issues/761/gap-coverage-761.draft.md:987, :2021
T5.AC4 met: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/draft-hashes.txt:20
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:743 anchor="every negative statement or search claim (\"no match\", \"finds none\", \"not found\", \"unchanged\") was re-run over its whole stated scope" chk=n,n,n,y family=defect-b-unchanged-no-command fix=give "launch.py is unchanged between pin 1 and pin 2" in gap 5 premise its own command: git diff --stat pin 1 pin 2 over src/superclaude/cli/issue_watch/launch.py, file-level, limit none, count 0, total 0, with a read time that S-265 holds covers="counts of searches state command, scope, limit, count, total and read time" first=A1 origin=new: the "unchanged" claim is backed only by two pin 2 searches that cannot show it
F1.2 sev=blocking trigger=B2 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:830 anchor=.dev/issues/761/gap-coverage-761.draft.md:743 chk=n,y,n,y family=defect-b-unchanged-no-command fix=in gap 5 re-check when point E1-ryan.md to the #790 cover-items row (:789) and launch.py to the diff stat of F1.1, not to premise first=A1 origin=new: the pointer "(premise)" names a field that holds no diff stat for E1-ryan.md
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:818 anchor="a bare file name that exists in two directories at the pin is written with its folder" chk=n,n,n,y family=defect-d-bare-name fix=write src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:54-60 in the added clause (the bare name has 11 tracked paths at pin 2) first=A1 origin=new: the added clause "launch-prompt.md:54-60 is :69 to :75" carries a bare name
F1.1 resolved
F1.2 resolved
F2.1 resolved

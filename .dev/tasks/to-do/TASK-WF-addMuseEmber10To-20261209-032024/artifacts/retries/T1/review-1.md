0feb1ec4e8ad4f49e48a9eafa950d269533e889d 2e1f10e197f932eb4b9385926245ac6721800300
T1.AC1 met (baseline-summary.txt:1-4, ls of artifacts)
T1.AC2 met (T1.AC2@compare_junit.py:126)
T1.AC3 met (T1.AC3@collect-before.txt:34822)
T1.AC4 met (T1.AC4@compare_junit.py:186-211)
T1.AC5 met (T1.AC5@.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/ (no src/ or tests/ path in the diff))
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/compare_junit.py:114 anchor="ids that failed or errored before and pass now (reported only)" chk=n,n,n,y family=compare-fixed-list-includes-skipped fix=change the filter at line 114 to st == "failed" first=A1 origin=new: line 114 uses st != "passed", which also lists tests that were skipped before and pass now.
F1.2 sev=minor trigger=none ac=scope at=.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/compare_junit.py:92 anchor="the longest leading run of dotted parts that, with dots turned into slashes and \".py\" added, is an existing file under the repo" chk=n,n,n,n family=compare-root-default-cwd fix=optional: default --root to the repo root first=A1 origin=new: --root defaults to the current directory.

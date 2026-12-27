start=035e839118a5c84199f94026f1b9fc0e315ee75c tree=a732202e512f7fdd27dabe1d33cd16333384af55
T5.AC1 unmet .dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:38 F2.1 F2.2
T5.AC2 met .dev/eval-workspaces/exp-find-then-disprove/README.md:14
T5.AC3 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_purity.py:149
T5.AC4 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_purity.py:156
T5.AC5 met .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-all-tests.md:8
T5.AC6 met .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-make-lint.md:2 .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-make-verify-sync.md:2 .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-ruff-folder.md:2
T5.AC7 met .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-make-test.md:7
T5.AC8 met .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-counts.md:25
T5.AC9 met .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-counts.md:45
F2.1 sev=blocking trigger=B2 ac=T5.AC1 at=.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:38 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:26 chk=n,y,n,n family=false-reader-statement fix=say that such a line is read as a mark only when it holds met or unmet after the criterion id, and that otherwise it is dropped without an error and the finding on it is lost first=A2 origin=fix-induced: The new sentence "Such a line that starts with a criterion id is read as a mark" is false. In a run, a reply of "AC1: met a.py:1" followed by "AC2: F1.1 chk=y,n,n,n a.py:1" gave no error, one mark (AC1 only) and no findings. "AC2 see F1.1 chk=y,n,n,n a.py:1" and "AC2: partly met F1.1 chk=y,n,n,n a.py:1" did the same. A finding written that way vanishes and the review reads as clean, while the list says the line is read.
F2.2 sev=blocking trigger=B4 ac=T5.AC1 at=.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:26 anchor="lists, one line per rule, each live rule that the rebuilt review leaves out or reduces" chk=n,n,n,y family=omitted-rule fix=add one reduced-rule line saying that the live file (line 350) makes any citation into a retry folder or .dev/troubleshoot/ give cannot-verify, and that the grading function gives blocks instead when any finding is blocking (SPEC.md FR-13) first=A1 origin=late: This reduced live rule has no line. Live line 350, which is inside the copied prompt, says "A citation into either makes the verdict `cannot-verify`" with no condition. ftd/grade.py:71-73 returns blocks first and looks at forbidden citations only when nothing blocks. The list never cites line 350. Line 26 names the spec requirement (FR-13) but does not say that a forbidden citation is then ignored, and line 19 says only which citation can give cannot-verify.
F2.3 sev=note trigger=none ac=T5.AC2 at=.dev/eval-workspaces/exp-find-then-disprove/README.md:3 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/grade.py:1 chk=n,y,n,n family=stale-part-label fix=say that the files are issue 1671, parts 01 and 02 first=start origin=inherited: README line 3 still says "these files are issue 1671, part 01", but the list under it now holds the part 02 files. The sentence is unchanged from the start snapshot.
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved

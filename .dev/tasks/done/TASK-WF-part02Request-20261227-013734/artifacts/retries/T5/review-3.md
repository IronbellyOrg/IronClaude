start=035e839118a5c84199f94026f1b9fc0e315ee75c tree=b1ac4fd05bebca7ff8e5e7a31ee330f5b6ca83ba
T5.AC1 unmet .dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:51 F3.1
T5.AC2 met .dev/eval-workspaces/exp-find-then-disprove/README.md:12-24
T5.AC3 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_purity.py:41-45
T5.AC4 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_purity.py:49-52
T5.AC5 met .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-all-tests.md:1-8
T5.AC6 met .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-make-lint.md:1-3 .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-make-verify-sync.md:1-3 .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-ruff-folder.md:1-3
T5.AC7 met .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-make-test.md:3-7 .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-counts.md:3
T5.AC8 met .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-counts.md:25
T5.AC9 met .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t5-counts.md:29-50
F3.1 sev=blocking trigger=B2 ac=T5.AC1 at=.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:51 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:217 chk=n,y,n,n family=false-reader-statement fix=say that the reply is finding-no-answers when such a line holds a chk= key, and that without one the line is dropped without an error first=A1 origin=late: Line 51 says a finding line behind a list mark followed by two or more spaces makes the reply `finding-no-answers`. That holds only when the line has a `chk=` key. In a run, `AC1: met a.py:1` followed by `-  F1.1 ac=T1.AC1 at=a.py:1` gave no error and no findings, so the finding is lost silently. The plan counts any line with one known key as a finding line. The case is narrow (it needs two form errors at once), and line 59 ("no `chk=` and no leading id is lost") only partly covers it.
F3.2 sev=note trigger=none ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/README.md:3 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:1 chk=n,y,n,n family=stale-part-label fix=say the files are issue 1671, parts 01 and 02 first=start origin=inherited: The README still says "these files are issue 1671, part 01", while it now lists part 02 files. The sentence was already there at the start sha, and no acceptance criterion or constraint covers it, so I give no `covers=`.
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F2.1 resolved
F2.2 resolved
F3.1 resolved

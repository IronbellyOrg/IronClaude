start=07771d21496cdfb1ec9c9fbec086ba1329543795 tree=d9badc429332b09756411eaeab812ccdbc9c36ad
ids: the reviewer wrote F3.2 and F3.3; the parent renumbered them F2.1 and F2.2, because review r1-1 already used F3.2
F3.1 resolved
T3.AC1 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py:129-138
T3.AC2 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py:83-126, .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py:141-146
T3.AC3 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py:151-152
T3.AC4 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py:153
T3.AC5 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py:154
T3.AC6 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py:175-185
T3.AC7 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py:197-223
T3.AC8 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py:226-227
T3.AC9 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py:230-233
T3.AC10 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py:236-240
T3.AC11 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py:243-247
T3.AC12 met .dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/t3-red.txt:1-18, .dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/t3-green.txt:1-8
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py:94 anchor="every rule is a function that takes loaded data and returns refusals" chk=n,n,n,y family=rule-returns-no-refusal fix=Add criterion_rule(task) and secret_rule(name, text) that return (code, sentence) lists and call them from check_case, keeping has_criterion and secret_lines as helpers (a few lines) first=A1 origin=late: Two rules have no function that returns refusals. The criterion rule is has_criterion, which returns True or False (.dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py:94-105). The secret rule is secret_lines, which returns line numbers (.dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py:142-145). check_case builds both refusals itself (.dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py:167-168, .dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py:172-173), although the module docstring (.dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py:3-4) says every rule returns its refusals. Returned codes and testing without files are not affected.
F2.2 sev=minor trigger=none ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py:57 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py:57 chk=n,n,n,n family=untested-branch fix=Assert that casecheck.size_rule(b"x\n" * 129 + b"x", b"", "{}") returns over-lines first=A1 origin=late: No test uses a file without a final newline, so the plan's "plus one" for that last line is unchecked. With that part removed in memory, all 45 tests in .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py still pass.
F2.1 resolved (re-review r2-2 after repair-2-1)

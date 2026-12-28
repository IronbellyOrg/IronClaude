argv: uv run python .dev/tasks/to-do/TASK-WF-part04Score-20261227-130854/artifacts/doc_checks.py
exit code: 0
result: fail
complete: yes
summary: kind=command kept=68 of=74 truncated=no
raw: .dev/evidence/TASK-WF-part04Score-20261227-130854/t5-doc-checks-20261227T133614Z-65c67da5.log sha256=65c67da531fce0760877593c82d244daf83a1ae94da733d24c54eb889d7e63d8 bytes=3870 lines=74 redactions=0
@@ raw 1-22 sha256=1d44b23b45cd821617d4bf42ef63c35b041229a24f4af7ccf7ff55caa3a60c28
bad input: /tmp/tmpcp3uq655/freeze.json: needs an object with study, root_hash
no verdict: a missing catch label: s1 F1
bad input: /tmp/tmpompxi5ec/rows.jsonl: line 1: Expecting value: line 1 column 1 (char 0)
bad input: a check record of another study
bad input: /tmp/tmpylbbi0lq/markers/no: no such folder
bad input: ZeroDivisionError
bad input: /tmp/tmpjifrwsy3/cases.jsonl: the output would replace a saved record
bad input: /tmp/tmpjifrwsy3/markers/one.json: the output would replace a saved record
bad input: /tmp/tmpjifrwsy3/results/s0/result.md: the output would replace a saved record
bad input: /tmp/tmpjifrwsy3/results/to-rows: the output would replace a saved record
bad input: /tmp/tmpjifrwsy3/results/s1/other.md: the output would replace a saved record
bad input: /tmp/tmp09yk19kx/rule.json: needs exactly the pass-rule keys, each a whole number
bad input: /tmp/tmpyv8mjakl/freeze.json: needs an object with study, root_hash
bad input: /tmp/tmp7notm8pq/freeze.json: needs an object with study, root_hash
bad input: /tmp/tmp_47l_9rb/rule.json: needs exactly the pass-rule keys, each a whole number
bad input: /tmp/tmpok_05don/markers/one.json: needs an object with study
ok   P1 extra freeze keys are ignored
ok   P1 study must be a text
ok   P2 only .json marker files are read
ok   P2 last line PASS or FAIL, else no result
ok   P2 the scored study takes this verdict, not the old file
ok   P3 find-only catches by place, whatever the label says
@@ raw 25-30 sha256=d4ac68b56613ec8e528c8a6b3e7a6320d6fe2e476593089efe66ee8a32d78fde
ok   P5 in is input plus both cache counters, out is output, one decimal
ok   P5 an unknown counter or time shows unknown
ok   P6 B-today uses counted cases, 2 of 3 and failed values
ok   P6 find-only uses counted cases, 2 of 3 and failed values
ok   P6 place-only does too
ok   P7 unprotected, accepted place, planted security, any repeat, left-out cases too
@@ raw 35-74 sha256=a91d82a32aa2222298539e5af9d85d50112ee4181f021c555ea29cf696168647
ok   P10 the line before last is the reason
ok   P10 a ratio is cut
ok   P11 exit 1 is no verdict
ok   P11 bad input exits 2
ok   P11 contradicting records exit 2
ok   P11 a missing folder exits 2
ok   P11 any other error exits 2
ok   P11 --out as an input file is refused
ok   P11 --out as a marker file is refused
ok   P11 --out as another study's result is refused
ok   P11 --out as a link inside the results folder is refused
ok   P11 --out as another name in the study's folder is refused
ok   P12 the used numbers are printed
ok   P12 true is not a number
ok   P13 own failure: blocked, not caught, marked
ok   P13 own failure on a clean case is blocked
ok   P13 a valid run of a left-out case shows its values
ok   P13 totals cover counted cases
ok   P14 valid arm A without review: stops
ok   P14 own arm A without review: stops
ok   P14 valid arm B without find: stops
ok   P14 own arm B without find: stops
ok   P14 valid arm B without disprove: stops
ok   P14 own arm B without disprove: is counted
ok   P14 only protected findings ask for no disprove call
ok   limit: 15+15 cases warn=False and still give a verdict
ok   limit: 14+14 cases warn=True and still give a verdict
ok   P1 a freeze file that is no object exits 2
ok   P1 root_hash must be a text
ok   P12 false is not a number
ok   P2 a marker without study is refused
ok   P11 the scored study's own result.md is written
ok   P3 a finding not graded blocking is not counted by find-only
ok   P4 with yes B-today catches
ok   P7 a protected finding is no escape
ok   P9 only scored rows are summed
ok   P13 totals include stand-ins
ok   P14 a run lost to an outside fault needs no call
ok   limit: a changed pass rule warns and still gives a verdict
all statements checked

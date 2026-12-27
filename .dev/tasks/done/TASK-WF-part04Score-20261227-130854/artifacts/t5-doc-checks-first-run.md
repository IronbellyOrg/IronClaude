argv: uv run python .dev/tasks/to-do/TASK-WF-part04Score-20261227-130854/artifacts/doc_checks.py
exit code: 0
result: fail
complete: yes
summary: kind=command kept=58 of=58 truncated=no
raw: .dev/evidence/TASK-WF-part04Score-20261227-130854/t5-doc-checks-20261227T133334Z-8d83d92c.log sha256=8d83d92cfddfb9254b9b1cbc687d1b7c7deeb491126e66c51384a3765a8d2ad6 bytes=3011 lines=58 redactions=0
@@ raw 1-58 sha256=8d83d92cfddfb9254b9b1cbc687d1b7c7deeb491126e66c51384a3765a8d2ad6
bad input: /tmp/tmpv4fpckii/freeze.json: needs an object with study, root_hash
no verdict: a missing catch label: s1 F1
bad input: /tmp/tmp9clf0z6m/rows.jsonl: line 1: Expecting value: line 1 column 1 (char 0)
bad input: a check record of another study
bad input: /tmp/tmpx3wazfa1/markers/no: no such folder
bad input: ZeroDivisionError
bad input: /tmp/tmpmq6gdavu/cases.jsonl: the output would replace a saved record
bad input: /tmp/tmpmq6gdavu/markers/one.json: the output would replace a saved record
bad input: /tmp/tmpmq6gdavu/results/s0/result.md: the output would replace a saved record
bad input: /tmp/tmpmq6gdavu/results/to-rows: the output would replace a saved record
bad input: /tmp/tmpmq6gdavu/results/s1/other.md: the output would replace a saved record
bad input: /tmp/tmp91t6phcv/rule.json: needs exactly the pass-rule keys, each a whole number
ok   P1 extra freeze keys are ignored
ok   P1 study must be a text
ok   P2 only .json marker files are read
ok   P2 last line PASS or FAIL, else no result
ok   P2 the scored study takes this verdict, not the old file
ok   P3 find-only catches by place, whatever the label says
ok   P4 a B-today catch needs yes
ok   P4 a B-today block on a clean case needs no label
ok   P5 in is input plus both cache counters, out is output, one decimal
ok   P5 an unknown counter or time shows unknown
ok   P6 B-today uses counted cases, 2 of 3 and failed values
ok   P6 find-only uses counted cases, 2 of 3 and failed values
ok   P6 place-only does too
ok   P7 unprotected, accepted place, planted security, any repeat, left-out cases too
ok   P8 broken case, row, label and rule files are never opened
ok   P9 summed per arm and added to both totals
ok   P9 an unknown count gives cannot be computed
ok   P9 a first total of 0 gives cannot be computed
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
all statements checked

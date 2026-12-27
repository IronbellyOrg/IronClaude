argv: uv run python .dev/tasks/to-do/TASK-WF-part04Score-20261227-130854/artifacts/doc_checks.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=58 of=58 truncated=no
raw: .dev/evidence/TASK-WF-part04Score-20261227-130854/t5-doc-checks-20261227T133641Z-793887a2.log sha256=793887a210c5719136478a9fe87c2221dfb990f5f958a15a021c0ffd46d5fd26 bytes=2709 lines=58 redactions=0
@@ raw 1-58 sha256=793887a210c5719136478a9fe87c2221dfb990f5f958a15a021c0ffd46d5fd26
ok   P1 extra freeze keys are ignored
ok   P1 study must be a text
ok   P2 only .json marker files are read
ok   P2 a verdict word on the last line is the outcome, else no result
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

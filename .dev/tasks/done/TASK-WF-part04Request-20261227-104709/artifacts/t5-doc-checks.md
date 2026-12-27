argv: uv run python /tmp/ic1671/impl6/doc_checks.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=65 of=76 truncated=no
raw: .dev/evidence/TASK-WF-part04Request-20261227-104709/t5-doc-checks-20261227T112828Z-f73fb95e.log sha256=f73fb95e8c00e3b490fa7eb44d5d119ec3d9661f43b62e0d1406fd048576edde bytes=4149 lines=76 redactions=0
@@ raw 1-20 sha256=a623da3896052bf7a1628cefd21dad8ba71ff75be9ebc90f02e459e6774a1565
skip ## The pass rule and the catch test
skip These are the decisions D1 to D10 of the first plan of part 04, which the coordinator approved (message msg_eaae042cb1d3). They are not owner rulings.
skip ## Known limits of the scoring functions
ok   the blocking findings of a repeat are, for arm A, those graded `blocking`;
ok   for arm B, those with outcome `kept`,
ok   or protected and graded `blocking`;
ok   for B-today, those graded `blocking`
ok   whose outcome is not `disproved`.
ok   a label names a finding by case, arm, repeat and finding id.
ok   `catch` and `dismissed-security` are one question,
ok   answered once per case and claim hash,
ok   across arms and repeats;
ok   `clean-block` is answered the same way.
ok   Blocking findings of a clean case need a label in failed rows too,
ok   and any `yes` among them makes the case a confirmed defective one.
ok   Two different answers for one key,
ok   a label that names no finding of the scored rows,
ok   and a label whose finding id names two claims in one row stop the count.
ok   `E` counts cases.
ok   A dismissed security finding is one at an accepted place
@@ raw 22-26 sha256=48cbe18b800b830a15986df150a4546d9de69f60195f8d5cbccc2caa273de864
ok   that is `disproved` or `unproven`,
ok   in any repeat,
ok   failed rows and left-out cases included.
ok   The case counts in `E` only when the reader answers `yes` to the defect question for such a finding.
ok   the token sum of a counted case adds every entry of its rows' `calls`.
@@ raw 37-76 sha256=10b4e8239b0388466617f3c8e2038b0067d40ae3b3090c5cb80e81294d738c61
ok   Without one, line 3 is not met in a computation that counts that call.
ok   An unknown counter of a call that did not time out stops the count when its case is counted.
ok   a row not marked scored is ignored.
ok   A missing row gives no verdict.
ok   A doubled row,
ok   a row of no scored case,
ok   or a row, label or check record of another study or root hash stops the count.
ok   in a valid row, the count stops when a stored `place_match`
ok   (also the one under `b_today`)
ok   or `blocked` does not follow from the row's findings,
ok   when `outcome` is `blocks` with no blocking finding or another word with one,
ok   and when an unprotected arm B finding has no outcome.
ok   Which other word `outcome` holds is not checked.
ok   `b_today.blocked` is not compared,
ok   and nothing is compared in a failed row.
ok   the pass rule's numbers are data (`passrule.RULE`).
ok   the reason word is `incomplete`, `protection` or `no signal` when only the lines for that word fail;
ok   else the reason lists the failed lines.
ok   The verdict's reason starts with the first computation that fails, in the order main, R1, R2, R3, R4.
ok   A failed check record gives the reason `integrity` alone,
ok   before any row or label is read.
ok   R3 and R4 remove only the tokens and stand-ins that the computation had added.
ok   A left-out case adds none,
ok   also when R2 counts it.
ok   `count` and `verdict` do not check record formats;
ok   `ftd/formats.py` does.
ok   In a failed arm B row, an unprotected finding with no stored outcome is not in the blocking set,
ok   so on a clean case it needs no label
ok   and cannot show the case defective.
ok   No `catch` or `clean-block` label is asked for a finding that only B-today would count.
ok   An `unproven` one at an accepted place of a planted security case still needs its `dismissed-security` label.
ok   The B-today numbers are not computed yet.
ok   A missing stand-in gives the word `incomplete`,
ok   as more than 3 stand-ins of arm B do.
ok   A missing label or row gives no verdict;
ok   the message names every missing row,
ok   but one missing label.
ok   `verdict` asks for a passing check record of the moment `after-last-call`.
ok   It does not ask for one of the other moments.
ok   every clause has a check; words left over: 

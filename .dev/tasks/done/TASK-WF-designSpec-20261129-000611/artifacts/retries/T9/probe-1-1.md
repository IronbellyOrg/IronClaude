d23eb66d87a124f5a21b91f86b521366b1e288d5
family: ledger-field8-reason (the reason in field 8 of a decision record does not cite field 7, or states a claim the record does not support)
command: grep -n -E -e '^8\. \*\*Outcome and reason' .dev/research/spec-panel-variants-877/findings.md
coupled sites: field 8 of every other decision record (the Stoprule record carries the same defect form: after its first fix it no longer cites field 7).
before:
59:8. **Outcome and reason**: keep-and-commit (the owner's d
152:8. **Outcome and reason**: retire, resting on P-2 (retir
family: ledger-field4-contracts (field 4 points to the cross-variant table instead of giving the per-contract comparison with today's spec-panel that the task asks for)
command: grep -n -F -e "Contracts that today's command already carries" .dev/research/spec-panel-variants-877/findings.md
coupled sites: the same pointer sentence in the Stoprule record field 4 (its task did not ask for the per-contract list; the cross-variant table of Task 13 will carry it).
before:
25:4. **Comparison with today's spec-panel**: The full diff 
131:4. **Comparison with today's spec-panel**: The full diff
after:
family ledger-field8-reason: 59:8.  152:8.  (both fields now cite field 7: Stoprule field 8 ends 'field 7 grades the quotes VERIFIED ...'; Ledger field 8 ends 'field 7 claims no win ...')
family ledger-field4-contracts: 25:4.   (the Ledger record now holds the per-contract comparison; the Stoprule pointer sentence stays: its task did not ask for the list and the Task 13 table carries it)

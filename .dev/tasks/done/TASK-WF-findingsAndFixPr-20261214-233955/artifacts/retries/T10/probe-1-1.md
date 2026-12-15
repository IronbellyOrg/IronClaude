835fc46985a98e88e6a9e1eda4e58c02099796b7
family=ledger-cutoff-note
defect form: a sentence in sweep-engine.md that says a tick without an Orca identity takes the Run ledger, with no 7-day note and no citation of run-ledger.md
command: grep -n -F -e "Run ledger" -- docs/developer-guide/sweep-engine.md
before: 27 68 123 
coupled sites: docs/developer-guide/sweep-engine.md:27 (the schedule text) and the cutover step 1 paragraph (already updated)
after: 27 68 123  (line 27 now has the 7-day note and the citation)

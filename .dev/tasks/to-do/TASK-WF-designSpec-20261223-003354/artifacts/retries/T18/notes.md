19a6f07866f7f043a50cc3b346c7257fa7caf1db
A1 r1-1 F18.1 minor tests/review/test_review_handoff_no_secret_files.py:37 ac=T18.AC2 n,n,n,n the guard skips a match that holds ${ anywhere, so a literal password next to a ${X} reference is missed; no scanned file has that shape today.
A1 r1-1 F18.2 minor tests/review/test_review_handoff_no_secret_files.py:26 ac=T18.AC2 n,n,n,n a private key split over adjacent string literals, or with a header line, is missed by the guard; no scanned file has one today.
A1 r1-1 F18.3 minor src/superclaude/cli/review/handoff/eval/cases.py:89 ac=scope n,n,n,n every record keeps gitBranch main after the planted checkout, so facts.json never lists the planted branch as a branch; the scorer task must not expect it there.
A1 r1-1 F18.4 note src/superclaude/cli/review/handoff/eval/cases.py:304 ac=scope n,n,n,n queued user text can appear after the goal prompt in the reduced view.
A1 r1-1 F18.5 note src/superclaude/cli/review/handoff/eval/cases.py:1 ac=scope n,n,n,n sizes give 4, 12 and 34-36 chunks where the design speaks of 3, 10 and 30; large cases shorten to 17.

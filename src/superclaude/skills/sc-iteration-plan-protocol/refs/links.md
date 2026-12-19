# Wave 4: Cross-issue analysis

Workers judge candidate pairs of issues, one worker for each slice of at most the slice size. The worker loop is the section `The worker loop` of `refs/cards.md`.

1. `pairs`: finds the candidate pairs, makes a report stub and a prompt for each slice. With no candidate pair there is no report to check and wave 4 ends at once.
   A pair whose two issues (their input files and cards) and signals are the same as in the last judged build keeps its judgment: the stub is written with it already filled, and a slice with nothing left to fill needs no worker (`reused=` counts those pairs).
2. Start the workers `pairs` printed.
3. `check links`: judges each report once; when all pass, each first line becomes `Status: complete`.
4. `apply links`: turns the judged reports into the link plan files and ends wave 4. `apply links --dry-run` changes nothing.

The links have no separate review: the plan review of wave 9 (`refs/review.md`) reads what they led to.

A link adjustment never decides a gate: a gate is only ever lifted by a ruling.

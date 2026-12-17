# Wave 4: Cross-issue analysis

Workers judge candidate pairs of issues, one worker for each slice of at most the slice size. A review of the result follows on the shared review engine. The worker loop is the section `The worker loop` of `refs/cards.md`, with wave number 4.

1. `pairs --root <checkout>`: finds the candidate pairs, makes a report stub and a prompt for each slice and registers the workers. With no candidate pair it records `no-pairs` and the wave needs no worker, no review and no ledger.
2. Start the workers, then `worker --wave 4 --end-check --root <checkout>`.
3. `check links`: judges each report. A report that is still changing waits out its quiet time: the call exits 1 and prints `waiting` with a `why`: call it again later when `why=changing` or a worker flipped the status itself, and replace the worker when `why=deadline` (it wrote nothing).
4. `apply links`: turns the judged reports into the link plan files.
5. The review: `prepare qa --target links --root <checkout>` and the loop of `refs/review.md`, with worker wave number 4.

A link adjustment never decides a gate: a gate is only ever lifted by a ruling.

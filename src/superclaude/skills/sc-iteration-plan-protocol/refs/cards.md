# Wave 2: Cards

One worker writes the judgment cards of one batch of issues. The driver does all the counting and all the checking. The worker loop below is the same in waves 2, 3, 4 and 9, so the refs of waves 3, 4 and 9 point to it.

1. `prepare --root <checkout>`: makes the batches, a stub and a prompt for each, and registers one worker for each batch.
2. Run the worker loop below with wave number 2.
3. `check cards`: judges every batch file. A file that is still changing waits out its quiet time: the call exits 1 and prints `waiting` with a `why`: call it again later when `why=changing` or a worker flipped the status itself, and replace the worker when `why=deadline` (it wrote nothing).

Repair a failed check by `prepare --rebuild` and start the new workers with the worker loop. After a lost session, `worker --take-over` also abandons every worker still started and puts its stub back to what the driver wrote; it starts nothing: restart those jobs with the replacement command of step 3 of the loop. Never edit a stub.

## The worker loop

`<n>` is the wave number: 2 for cards, 3 for the merge worker, 4 for the links slices, and 4 or 9 for a reviewer (4 for the `links` target, 9 for the `plan` target). The driver has registered the workers.

1. Start the registered workers, all of the wave together.
2. When every worker has returned: `worker --wave <n> --end-check --root <checkout>`. A job that fails the check is rejected.
3. A job the end check rejects gets one replacement: copy its prompt to a new file name under `prompts/`, run `worker --wave <n> --id <new id> --prompt <new prompt> --stub <stub> --root <checkout>` with one `--input <file>` for every input file of that stub, and start one worker on it. The id must be new in the run, and the prompt file name new for that stub. A second failure of the same stub ends the call with `E-ITER-WORKER-STALLED`.

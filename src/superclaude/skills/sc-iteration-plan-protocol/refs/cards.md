# Wave 2: Cards

One worker writes the judgment cards of one batch of issues. The driver does all the counting and all the checking. The worker loop below is the same in waves 2, 3, 4 and 9, so the refs of waves 3, 4 and 9 point to it.

1. `prepare --root <checkout>`: needs the wave 1 snapshot. It reads the comments of every open in-scope issue, writes the input files, one stub `cards/batch-NN.md` and one prompt for each batch, and registers one worker for each batch. With no open in-scope issue it writes nothing.
2. Run the worker loop below with wave number 2.
3. `check cards`: judges every batch file. It flips a file to `Status: complete` only when every file passes and that file has stayed unchanged for the quiet time; while a file waits it exits 1 and prints `waiting`. A failed check prints the number of problems and the first one; every problem is in the `errors` list of the call's receipt.

Repair a failed check by `prepare --rebuild` and start the new workers with the worker loop, or after a lost session by `worker --take-over`, which starts nothing: restart those jobs with the replacement command of step 3 of the loop. Never edit a stub.

## The worker loop

`<n>` is the wave number: 2 for cards, 3 for the merge worker, 4 for the links slices, and 4 or 9 for a reviewer (4 for the `links` target, 9 for the `plan` target). The driver has registered the workers.

1. Start the registered workers, all of the wave together.
2. When every worker has returned: `worker --wave <n> --end-check --root <checkout>`. A job that fails the check is rejected.
3. A job the end check rejects gets one replacement: copy its prompt to a new file name under `prompts/`, run `worker --wave <n> --id <new id> --prompt <new prompt> --stub <stub> --root <checkout>` with one `--input <file>` for every input file of that stub, and start one worker on it. The id must be new in the run, and the prompt file name new for that stub. A second failure of the same stub ends the call with `E-ITER-WORKER-STALLED`; the review rounds stall one step earlier (`refs/review.md`).

The stops of this wave are in the error table of `SKILL.md`.

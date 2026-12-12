# Wave 2: Cards

One worker writes the judgment cards of one batch of issues. The driver does all the counting and all the checking. The worker loop below is the same in waves 3, 4 and 9, so those refs point here.

1. `prepare --root <checkout>`: reads every open in-scope issue and its comments, then writes `inputs/<key>.md`, one stub `cards/batch-NN.md` per batch, one prompt `prompts/card-NN.md` per batch and `manifest.tsv`. It runs the guard preflight first and registers one worker per batch. A failed preflight starts no worker and stops with `E-ITER-WORKER-STALLED` (exit 4), naming its cause: the guard script absent or not executable, `jq` absent, an agent copy that differs or has the wrong tools or no hook.
2. For each registered worker, start the `Task` tool with `subagent_type: iterplan-worker`, no `model` parameter and this prompt: `Read <run dir>/prompts/<worker id>.md`. Start the workers of a wave together. Never fill a stub yourself and never use a worker's reply as its result.
3. When every worker has returned: `worker --wave 2 --end-check --root <checkout>`. It compares each stub with what the driver wrote (a marker left, or text outside the markers changed, fails the job; a worker with no line in its guard log fails too) and removes the worker pointers. A driver file that changed outside the stubs is restored and stops the run with `E-ITER-OVERWRITE-REFUSED`.
4. A job the end check rejects gets one replacement: copy its prompt to a new file name under `prompts/`, run `worker --wave 2 --id <new id> --prompt <new prompt> --stub <stub> --input <input file>` and start one worker on it. A second failure of the same stub stops the run with `E-ITER-WORKER-STALLED`.
5. `check cards`: judges every batch file against the card fields and the closed lists of `data/vocabulary.json`. When every file passes and has been unchanged for the quiet time (`quiet`, 90 seconds), the checker flips its first line to `Status: complete`. The worker never does.

A failed check prints its problems. Repair by `prepare --rebuild` (it backs up what a worker started and starts new workers) or by `worker --take-over` after a lost session, never by editing a stub.

## Ends when

`check cards` exits 0 and every `cards/batch-*.md` reads `Status: complete` (gate G2, cards).

## Stops

`E-ITER-WORKER-STALLED`, `E-ITER-OVERWRITE-REFUSED` (a run file changed outside its one writer, a filled stub changed outside its fill markers, or an installed skill, agent, guard or config file changed during the wave), `E-ITER-RUN-LOCKED`.

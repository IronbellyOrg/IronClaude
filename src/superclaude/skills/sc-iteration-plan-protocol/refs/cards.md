# Wave 2: Cards

One worker writes the judgment cards of one batch of issues. The driver does all the counting and all the checking. The worker loop below is the same in waves 2, 3 and 4, so the refs of waves 3 and 4 point to it.

1. `prepare`: writes the input file of every open in-scope issue and gives each a card key (a hash of the input file text, the areas, the capability tags and the vocabulary). An issue whose key matches a finished card of this run or of the newest other run folder gets that card copied whole into `cards/reused.md`, with no worker. The other issues go into batches, a stub and a prompt for each. It clears every card file of an earlier build first, so a leftover file cannot stand in for a fresh card.
2. Run the worker loop below. A run whose cards were all reused starts no worker.
3. `check cards`: judges every card file once (`cards/*.md`, the reused file too). When all pass, each first line becomes `Status: complete` and wave 2 ends.

Repair a failed check by starting a new worker on the same prompt, or by running `prepare` again (which makes every later wave unfinished). Never edit a stub yourself. After a refresh (`refs/refresh.md`) the same `prepare` judges only the new and the changed issues.

## The worker loop

1. Start one `iterplan-worker` on each prompt the verb wrote under `prompts/`, all of the wave together, with the one-line prompt `Read <run dir>/prompts/<name>.md`.
2. When every worker has returned, run the checker verb of the wave. It reads only the stub files, never a worker's reply.

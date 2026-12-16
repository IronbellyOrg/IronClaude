# Wave 3: Themes and dependencies

One worker groups all the issues into themes, places each theme in a feature and writes the dependency lines. The worker loop is the section `The worker loop` of `refs/cards.md`, with wave number 3. The form of a dependency line is in the worker prompt, `templates/prompts/prompt-merge.md`.

1. `prepare merge --root <checkout>`: makes the stub `plan/buckets.md` and the prompt and registers one worker. Start it, then `worker --wave 3 --end-check --root <checkout>`.
2. `check buckets`: judges the filled file (themes, features and dependency lines). A file that is still changing waits out its quiet time: the call exits 1 and prints `waiting`, so call it again later.

Repair a failed check by `prepare merge --rebuild`, never by editing the stub. A feature decision the config cannot make is the approver's `feature` ruling (`ruling add --kind feature`).

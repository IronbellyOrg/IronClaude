# Wave 3: Themes and dependencies

One worker groups all the issues into themes, places each theme in a feature and writes the dependency lines. The worker loop is the section `The worker loop` of `refs/cards.md`, with wave number 3. The form of a dependency line is in the worker prompt, `templates/prompts/prompt-merge.md`.

1. `prepare merge --root <checkout>`: refuses until wave 2 has ended. It writes the stub `plan/buckets.md` and the prompt and registers one worker. Start it, then `worker --wave 3 --end-check --root <checkout>`.
2. `check buckets`: judges the filled file (themes, features and dependency lines). It flips `plan/buckets.md` to `Status: complete` only when the file passes and has stayed unchanged for the quiet time. A failed check prints the number of problems and the first one; every problem is in the `errors` list of the call's receipt.

Repair a failed check by `prepare merge --rebuild`, never by editing the stub. A theme larger than the slice size is `E-ITER-THEME-TOO-LARGE`: split it and rebuild. A cycle among the dependency lines that the cycle check follows is `E-ITER-CYCLE`. A feature decision the config cannot make is the approver's `feature` ruling (`ruling add --kind feature`).

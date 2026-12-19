# Wave 3: Themes and dependencies

One worker groups all the issues into themes, places each theme in a feature and writes the dependency lines. The worker loop is the section `The worker loop` of `refs/cards.md`. The form of a dependency line is in the worker prompt, `templates/prompts/prompt-merge.md`.

1. `prepare merge`: makes the stub `plan/buckets.md` and the prompt. Start the worker.
2. `check buckets`: judges the filled file once (themes, features and dependency lines). When it passes, the first line becomes `Status: complete` and wave 3 ends.

Repair a failed check by a new worker on the same prompt or by `prepare merge` again, never by editing the stub. A feature decision the config cannot make is the approver's `feature` ruling (`ruling add --kind feature`).

## After a refresh: `prepare place`

When themes already exist (an earlier `check buckets` passed) and the issues changed, run `prepare place` instead of `prepare merge`. It keeps the earlier theme and dependency lines as they are: a theme loses the rows of issues that closed, and a dependency line on an issue the run no longer knows is dropped. Each theme ends with a fill marker for the rows of new issues, and there is one marker for new themes and one for new dependency lines. The stub names the new issues; the worker (mode `place` of the same prompt) puts each in an existing or a new theme and cannot change an earlier line, because `check buckets` compares the file with the stub outside the markers. With no new issue the stub holds no marker, needs no worker and passes `check buckets` as it is. The earlier file is kept as `plan/buckets-base.md`, so `prepare place` can be run again.

# S1: read

Read when `read` is next. `read --run <run folder>`. It writes `live/github-<n>.json` and `live/clickup-<n>.json`.

## The search scope

The target list, then every list that a mapping under the state root names (for an iteration whose mapping is not rebuilt yet, the lists of its journal events). It comes from the records and is not typed.

## The listing

- Pages are read from the first, with subtasks, markdown descriptions and closed tasks. A listing ends at a page whose `last_page` flag is true or, for a page with no flag, at an empty page. A short page with no flag is not the end. A task listed twice counts once.
- Reaching the team file's `max_pages` first is `E-CLK-PAGE-CAP`: no `live/` file is written, and nothing may be planned from a listing that did not end. Raise `max_pages` in the team file and start a new `--plan-run`: a resume needs the team file the run started with.

## When a task counts as closed

Its `status.type` is `closed` or `done`, or its `date_closed` is set. The status word does not decide, and neither does the listing a task came in.

## Direct reads

Each ClickUp id that a mapping or journal under the state root holds and the listing did not show is read by id. Not found is recorded as `missing`, refused as `inaccessible`. Neither stops the verb.

A row keeps the SHA-256 of a task's description and the GitHub issue links found in it, not the description text.

## GitHub

Every story of the new plan and of the previous iteration that has a repository (`Owner/Repo#N`) is read once, through the GitHub read helper (`lib/gh_read.py`; three tries, one and two seconds apart). A story that is a bare number with no repository is not read. A failed read is recorded as `failed` for that story and is not a stop: `derive` then gives the story the outcome `unknown`.

## Files and generations

`live/github-<n>.json` and then `live/clickup-<n>.json` are written whole, `<n>` being the next free number. An earlier generation stays. `derive` reads the highest generation that has both files, so a half-written one is passed over. When S0 has finished, `resume --refresh` marks S1 and the later steps unfinished, so `read` runs again and writes a new generation.

## Stops

- `E-CLK-AUTH`: ClickUp refused the token.
- `E-CLK-RATE-LIMITED`: ClickUp answered 429 and the helper did not get past it: the wait that the answer asked for was over the maximum wait, or the one retry after a shorter wait was answered 429 too. The line carries `retry_after`. Relay the block's `next` to the person.
- `E-CLK-READ`: another failed ClickUp read (a network failure, an HTTP error or an answer that is not JSON). Relay the block's `next` to the person.
- `E-CLK-STATE-INVALID`: a run file or the state root that `read` needs is missing or unreadable.

When a read stops the verb, no `live/` file is written.

`ITERCLICK read ok generation=<n> tasks=<listed> direct=<n> missing=<n> inaccessible=<n> stories=<n> github_failed=<n>`

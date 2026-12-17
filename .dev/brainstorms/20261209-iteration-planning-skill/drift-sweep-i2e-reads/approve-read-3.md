sha256 of the file the reader was given: c5fe7cbd6634955e7a8cf25fd8ca8ba1caf72a639d929fd17b3d15c957f86144
reader prompt: ./artifacts/reader-prompts/approve-read-3.md

I found no wrong statement (A). I found two omissions (O) and four wording notes (N) in `refs/approve.md`. The evidence is below; the code paths are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`.

## Disagreements

**O1. `brief` has a refusal the text does not list (exit 4, with a code).**
- Text (step 4): "When its own check finds a missing part, `brief` exits 1 and writes no brief; it also exits 1 with no brief, a message and no error code, when the map loader or the rendering of a text refuses."
- This reads as the full list of how `brief` fails outside the stale and review checks. It is not COMPLETE-CLAIMING by its words, but a reader would take it as complete.
- Code: `iterplan.py:2166` calls `brief.Read(...)`, and only `workmap.MapError` and `render.RenderError` are caught (`iterplan.py:2177`).
- `brief.Read.__init__` calls `models_text` (`brief.py:99`), which calls `workers.preflight(root)` (`brief.py:114`).
- `preflight` calls `home_dir()` when no home is passed (`workers.py:144`). `home_dir()` raises `E-ITER-WORKER-STALLED` with exit 4 when `HOME` is unset (`workers.py:51-57`).
- `models_text` catches only `OSError` (`brief.py:123`), so the error reaches `_main`'s `KNOWN_ERRORS` and `brief` exits 4 with that code and no brief.
- `data/error-codes.json` says the same: wave "10 (`brief`)", "when `brief` reads the model list".

**O2. The shared run opening is not in the text, including inside the ordered `ruling approve` list.**
- Text (approval line section): "`ruling approve` runs its checks in this order: the approver, the relay name and `--relayed-by`, ..., and last the plan code of `approval-brief.md`."
- This reads as the whole ordered list (COMPLETE-CLAIMING). The same gap applies to every verb in "Order, each verb with `--run <run dir>`".
- Code: before any verb body runs, `_main` calls `state.open_run` and `state.hold` (`iterplan.py:393-399`).
  - `open_run` raises `E-ITER-RUN-NOT-FOUND` with exit 2 when the run folder or `state.json` is missing (`state.py:109-112`).
  - `hold` raises `E-ITER-RUN-LOCKED` with exit 4 when there is no lock or another session holds it (`state.py:179-191`).
  - `hold` also calls `refuse_if_stopped`, which raises the stop code with exit 4 (`state.py:716-723`).
- `ruling approve` then calls `ctx.config()` before the approver check (`iterplan.py:2235`). That raises `E-ITER-RUN-NOT-FOUND` with exit 2 on a missing or unreadable `config.lock.json`.

## Notes (wording only)

**N1. "the stories that still need the label and fall past the limit".**
- The code counts and defers a story only when its base route is watcher, its issue is open, its approved value is empty, and it lacks the label (`writeplan.py:531-542`).
- The words "still need the label" cover the label part. The text never names the open and not-approved conditions, though an approved issue gets no label row anyway.

**N2. "an `--at` that is not an ISO 8601 time".**
- The code does `datetime.fromisoformat(a.at.replace("Z", "+00:00"))` (`iterplan.py:2262`).
- It therefore accepts a bare date such as `2026-12-16`, which is not a time. On the 3.10 interpreter the `.pyc` files show, it refuses basic-format ISO 8601 such as `20261216T100000Z`.
- The usual extended form works either way.

**N3. "A story that has none of these gets the approved row last, after every other row of the story."**
- Read alone, this omits three other conditions: the route must be watcher, the issue must not already be approved, and the `approved` write kind must be on (`writeplan.py:357-366`, `466`).
- Earlier bullets in the same section state all three.

**N4. "the removal of a ruled assignee is always a write".**
- A removal row exists only for a ruled login that is currently assigned (`writeplan.py:295-296`).
- When it exists, it is always classified as a write (`writeplan.py:193-197`).

## What I compared and found equal

**`live` (step 1)**
- Refusal order and codes: the exit 1 refusal until the plan is built. `keys.tsv` is checked first and gives `E-ITER-SNAPSHOT-COUNT` (`iterplan.py:1731`, `656-665`). The four files in `PLAN_FILES` (manifest, selection, assignment, themes) come next, and a missing one has no code (`live.py:149-158`, `iterplan.py:1733-1742`).
- The compared values: nine drift columns, matching the text's list exactly (`live.py:19-32`, `139`).
- `planned_keys` is the map, else the selection rows marked in, plus open issues assigned to a person with status `left`, plus keys an effective `move` ruling sends to another iteration (`live.py:39-58`).
- Baseline: the first `live` uses `snapshot_projection`, later ones use the previous projection. `live.write` replaces only the keys it covers, so a key that left the plan keeps its last row. The projection is rewritten only on a byte change (`live.py:358-394`, `iterplan.py:1758-1765`).
- Both extra drift kinds match: "not in the earlier read" (skipped for a `move` key) and "opened since the snapshot" against `keys.tsv`, in-scope only, listed on every run (`live.py:125-145`, `255-263`).
- Read failures: the two reads recorded as `unknown` are the blocked-by list and the trigger-label time, and these are the only two (`snapshot.py:125-134`, `live.py:188-205`). Other read failures stop `live` before `live.write`. The pull's `SnapshotError` for a second count that still differs after one re-pull is `E-ITER-SNAPSHOT-COUNT` (`snapshot.py:229-256`), and `GhError` after three tries is `E-ITER-GH-READ` (`gh.py:288-315`).
- Outputs: a drift result still writes the full read and the projection, exits 1 with `code`, `drift` and `first`, and puts the full list in `errors` (the receipt) and in `live/<stamp>.json` (`iterplan.py:1765-1779`, `live.py:365-381`).
- `--require-fresh` reads nothing, exits 4 with `E-ITER-LIVE-STALE`, and compares the SHA of `map.json` and of `rulings.tsv` as a whole, `config-change` rows included (`live.py:349-355`, `416-428`).

**`plan-writes` (step 2)**
- Refusals and order: no map (exit 1), then `E-ITER-LIVE-STALE` (exit 4), then a planned story missing from the newest read (exit 1) (`iterplan.py:1789-1819`).
- The `apply-plan.tsv` rewrite is skipped when bytes are unchanged (`tables.py:101-108`). The file is in the plan hash (`state.py:261`).
- The result fields are rows, writes, re_read, left_alone, approved_rows, start_left, deferred and changed (`iterplan.py:1826-1835`).

**`brief` (step 4)**
- The order of refusals: no map (exit 1); `live.stale_reason` or `qa.plan_stale` (exit 4); `refuse_while_blocking` (exit 5); the plan-review state (`E-ITER-REVIEW-STALE`, exit 4); the fresh-plan comparison (exit 4); then `check_brief` (exit 1, nothing written) (`iterplan.py:2127-2191`).
- The list of stale causes: no live read; map or rulings changed after the last read; no `ok` `plan-writes` receipt or no file; a changed input; a newer live read; an edited `apply-plan.tsv` (`live.py:416-428`, `qa.py:62-81`).
- `refuse_while_blocking` covers both `links` and `plan`, with the categories safety, data-loss, missing-requirement and unreadable, in any status but `resolved`. Its exit is 5 and it says such a row can never be accepted at the cap (`review.py:19-23`, `271-320`, `390-411`).
- The loop key covers the config slice plus `live/plan-facts.tsv` and `keys.tsv` for the plan, and for links the config slice plus `keys.tsv`, `issues.tsv`, `parents.tsv` and `blocked-by.tsv` (`qa.py:89-99`).
- Plan-review acceptance is pass, accepted-at-cap, or escalate with at least one open Decision row (`iterplan.py:2148-2151`).
- A built brief exits 5 with one `DECISION NEEDED:` line carrying the exact approval line (`iterplan.py:2192-2205`).
- Brief content (the paragraph after the order list): the first line carries the plan code, the models and the reviewer-model line (`brief.py:129-130`). The "What yes writes" opening sentence is identical (`brief.py:33-36`). The write counts by kind, the restricted rows, the launch route of each story with "claim it by hand" for manual, the `move` note, and the watcher paragraph with one Pipeline line per watcher story all match (`brief.py:232-254`). The "Left alone" section appears only when a row is left alone (`brief.py:284-305`). The data-not-instructions notice is in `templates/build/approval-brief.md`, line 7.

**`ruling approve` (step 5 and "The approval line")**
- Arguments: `--message`, `--at` and `--by` are required, and `--channel` takes only `chat` or `relay` (`iterplan.py:2211-2230`).
- Check order, exactly as the text says (`iterplan.py:2242-2319`): the approver, the relay name, `--relayed-by` on chat, the `--at` time, the form of the line, the run, the plan code, `LIVE-STALE`, the accept tokens, `refuse_while_blocking`, the plan-review state, and the `approval-brief.md` plan code.
- Line grammar: `without` kinds, then `no-publish`, then `accept-findings`, with tokens of the form `(links|plan):L<n>`. Any other word or order is refused. A relayed line may be quoted (`brief.py:448-520`).
- The kinds a `without` may name are the `write_kinds` of `vocabulary.json` (`config.py:31`, `brief.py:488`).
- Exit codes: the codes the text names exit 4, except `E-ITER-REVIEW-CAP`, which exits 5.
- The recorded row: id, time, approver, plan code, plan hash, line, channel, `relayed_by`, `without`, `no_publish` and `accept_findings` (`iterplan.py:2324-2339`).
- Plan code: it comes from the plan hash, which covers the config slice up to wave 10, `rulings.tsv` without `config-change` rows, `keys.tsv`, everything under `plan/` (so `map.json`) and `cards/`, and `apply-plan.tsv` (`state.py:261`, `317-376`).
- Because the plan-code check runs before the stale check, an old code gets `E-ITER-APPROVAL-STALE` first. A `config-change` ruling changes only the `LIVE-STALE` digest, not the plan code.
- Accept-findings rules: a token must name an open or regressed, blocking, non-strict row of a loop at escalate (`review.py:365-386`). The plan review must be pass or accepted-at-cap, or escalate with every open Decision row named (`iterplan.py:2295-2308`).

**The write plan**
- Row order: ORDER plus SEQUENCE give board-add, iteration, assignee-remove, assignee-add, trigger-label, pipeline, status, approved (`writeplan.py:28-40`, `559-565`).
- No `blocked-by` rows are planned. The config refuses to switch those two kinds on (`config.py:477-483`).
- Switched-off kinds are not planned, and with `iteration` off a moved story gets no row (`writeplan.py:224-250`, `488-490`). A switched-off Pipeline or Status still blocks `approved` when a different value is set, as does a switched-off assignee add when the remaining assignees are not the owner alone (`writeplan.py:414-446`).
- Write, re-read and left-alone follow `piece` and `classify`. Status may be written over when empty or `Backlog`. An Iteration left alone has `blocks approved` set to `no` and is raised as a Decision only for reasons `carried-over` and `owner-added` (`writeplan.py:193-217`, `247-272`).
- Assignee logic and move rows: the assignee logic matches (`writeplan.py:274-355`). A closed issue gets no row. A story whose latest include, exclude or move ruling is a `move` to a non-person title gets only its board-add and Iteration rows on the `manual` route (`selection.py:80-89`, `writeplan.py:483-522`, `547-558`).
- Route, deferral and the already-approved case: the route rules match (`writeplan.py:87-96`), and `trigger_label_warn_per_login` is 80 (`thresholds.json:8`). The cap is applied in plan order, and moved stories are counted too (`writeplan.py:525-544`). An already-approved issue, or one whose approval cannot be read, gets none of the four pieces and a start-left line (`writeplan.py:357-366`).
- Pipeline table: all five rows match in order, including `Worktree` on missing kind or size or an unknown Complexity before the bug rule (`writeplan.py:104-129`). `Full Submit` is rulable, `None` is refused (`rulings.py:125-131`, `vocabulary.json:412-416`).
- Status table: the six words match (`release-pieces.json:2-9`).
- Start-left list: the conditions that keep `approved` out match (`writeplan.py:418-465`). The approved row is appended last when none apply and the kind is on.

## What I did not read or verify

- `apply --approved` (wave 11), meaning the line 3 "writes them with `apply --approved` (wave 11)" and "without it nothing is written to any board". I did not read `apply.py`.
- The gate names "G11 live check and G12 approval" in "Ends when". A search of `scripts/` and `data/` for G11 and G12 found nothing. `approval_current` does match the plan-hash half of the "Ends when" sentence (`brief.py:523-530`).
- The content of `refs/review.md`, which step 3 only points at.
- `config.py` beyond the write-kind refusal, `keys.py`, `ledger.py` and `selection.py` beyond `iteration_moves`, `latest` and `gate_kind`. These were not needed for any sentence beyond what I cited.
- The remaining body of `rulings.py` below line 250 and the rest of `review.py` above line 225 (the findings-block parser).
- The structure of the `approval-brief.md` template beyond the data notice line.

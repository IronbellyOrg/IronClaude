sha256 of the file the reader was given: 45a705bed3997a1862308cc7f0017dccf3b7653ecd4c2ee9880042cdc4a34093
reader prompt: ./artifacts/reader-prompts/approve-read-2.md

I read approve.md against the whole of every function it names. I found three disagreements (all O) and three wording notes (N). Everything else held. I ran nothing and edited nothing.

## Disagreements

**1. [O, COMPLETE-CLAIMING] Text, step 1: "A read of GitHub that fails stops `live` before any file is written, with the error of that read (for example `E-ITER-GH-READ`, or `E-ITER-SNAPSHOT-COUNT` ...)".**
- Not every failed read stops `live`. Two are swallowed:
  - The blocked-by read: `snapshot.py:125-134` returns None on `GhError`. `snapshot.py:301-304` turns that into a `blocker_state: unknown` row, which `live.projection` (`live.py:67-69`) shows as `blocker_read=unknown`.
  - The trigger-label time read: `live.py:188-198` catches `GhError` and returns `"unknown"`.
- `data/error-codes.json:111` lists both as "recorded as `unknown` instead and do not stop the run".
- The text mentions "whether the blockers could be read" only as a compared value. The sentence about stopping reads as the whole rule.

**2. [O] Text, "The approved row is planned only when nothing keeps it out" and "Rows" paragraph: "a switched-off assignee add keeps it out when the issue is not assigned to its owner alone" and "an assignee write that is switched off while the issue is not assigned to its owner alone".**
- Code, `writeplan.py:441-445`: the blocker is `not on("assignee-add") and [a.lower() for a in remaining] != [owner login]`.
- `remaining` is the assignees left after this plan's own ruled removals (`writeplan.py:301-304`), not the assignees on the issue now.
- Example: an issue assigned to the owner and X, with an `assignee-remove` ruling for X, add switched off and remove on. `remaining` is `[owner]`, so nothing keeps `approved` out. The text predicts it is kept out, because the issue is not assigned to its owner alone.
- The second phrase says "an assignee write". Only a switched-off `assignee-add` triggers this blocker line. A switched-off `assignee-remove` with add on keeps `approved` out through the left-alone add row (`writeplan.py:341-354`, blocks `yes`). Its cause line is different.

**3. [O] Text, brief paragraph: "each story's launch route (for a manual story: claim it by hand)".**
- `brief.story_routes` (`brief.py:150-151`) is built from `r.rows`, the plan's rows.
- A closed issue gets no row (`writeplan.py:552-555`). A story with every write kind switched off also gets none.
- Those stories do not appear in the launch-route list, so "each story" is wider than the code.

## Notes (N)

- **N1.** Step 1: "keeps its last row ... (selected out or moved)". `planned_keys` adds every effective `move` key to the read (`live.py:42`). So a key sent by a `move` ruling is never a key "this read no longer covers" because of that ruling. The code comment at `live.py:384` carries the same "moved" wording. No condition a reader would act on changes.
- **N2.** Step 1: "It refuses (exit 1) until the plan is built". `_live` calls `ctx.config()` and `_facts(ctx)` first (`iterplan.py:1730`). A run with no `config.lock.json` or `facts.json` refuses with `E-ITER-RUN-NOT-FOUND` and exit 2 (`iterplan.py:190-204`, `647-653`), before the `keys.tsv` check. That is a pre-intake state, not a plan-not-built state.
- **N3.** Step 1: "stops `live` before any file is written". `live.write` is not reached, so nothing in `live/` is written. But `_finish` (`iterplan.py:281-306`) still writes a record line and a receipt for every call that holds the lock. This is a wording issue only.

## What held (compared and found equal)

**Step 1, `live` (`iterplan.py:1708-1783`, `live.py`):**
- The missing-file refusals: exit 1, `keys.tsv` giving `E-ITER-SNAPSHOT-COUNT` with exit 1 (`iterplan.py:656-665`, `error-codes.json:123-128`), and a missing plan file having no code and being named from `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv`, `plan/themes.tsv` (`live.py:149-158`).
- `E-ITER-SNAPSHOT-COUNT` after one re-pull (`snapshot.py:230-256`).
- `E-ITER-GH-READ` surfacing from a failed read (`GhError` is in `KNOWN_ERRORS`).
- The files kept: `plan-facts.tsv` rewritten only on changed bytes (`tables.write` returns False and touches nothing), and `live/<stamp>.json` and `.tsv` kept even when drift is found (`iterplan.py:1765-1780`).
- Drift:
  - `E-ITER-LIVE-DRIFT`, exit 1, with `drift` and `first` in the printed line.
  - The full list in the receipt `errors` and in the JSON `drift` field.
  - The compared columns exactly: state, assignees, board value, milestone, open blockers, blocker read, pull requests, carry, picked-up (`DRIFT_COLUMNS[1:]`).
  - The board value's three forms: the Iteration, `(no iteration)`, `(not on the board)`.
- The planned-key set: the map, else selection rows with `in`; open issues whose assignees include a `left` person; effective `move` keys.
- Baseline and projection rules:
  - The first `live` compares with the snapshot projection, later ones with `plan-facts.tsv`.
  - "A planned key the earlier read lacks" applies only against a kept projection.
  - A key in `moves` is exempt (`ok_new`).
  - Keys no longer covered keep their last row (`live.write`).
  - An issue opened since the snapshot is an open in-scope issue not in `keys.tsv`, listed on every `live`.
- `--require-fresh`: reads nothing, `E-ITER-LIVE-STALE` exit 4 when there is no read or the map or `rulings.tsv` digest changed. The rulings digest is the whole file, so `config-change` rows count.

**Step 2, `plan-writes` (`iterplan.py:1786-1850`):**
- Refusal order and exits: no map exit 1; stale gives `E-ITER-LIVE-STALE` exit 4; a missing planned story exit 1.
- The result fields: rows, writes, re_read, left_alone, approved_rows, start_left, deferred, changed.
- `apply-plan.tsv` rewritten only on changed bytes, and in the plan hash (`state.PLAN_FILES`).
- The write, re-read and left-alone classification (`classify`, `piece`).
- Writable values: empty, and Backlog for the Status.
- The removal of a ruled assignee is always a write.
- A set Iteration is left alone with `blocks approved` `no` and does not keep `approved` out.
- The carried-over and owner-added Decision escalation.

**Step 4, `brief` (`iterplan.py:2123-2205`, `brief.py`):**
- Check order: map missing exit 1; `live.stale_reason` or `qa.plan_stale` exit 4 `E-ITER-LIVE-STALE`; `refuse_while_blocking` exit 5; plan review state `E-ITER-REVIEW-STALE` exit 4; `apply-plan.tsv` bytes versus a fresh plan `E-ITER-LIVE-STALE` exit 4; `check_brief` exit 1 with no brief; `MapError` or `RenderError` exit 1 with no code.
- The stale list in `plan_stale` (`qa.py:62-81`).
- The unresolved-row rule (`review.is_strict`, status not `resolved`, current loop only, both targets), and the loop hash inputs (`qa.loop_hash`).
- The accepted plan-review states: `pass`, `accepted-at-cap`, or `escalate` with an open Decision row.
- The wait: exit 5 with one `DECISION NEEDED:` line carrying the exact approval line.
- The brief's contents:
  - The first line holds the plan code, the models and the reviewer-model choice.
  - `OPENING` matches the quoted sentence word for word.
  - The Left alone section appears only when a left-alone row exists.
  - The watcher paragraph appears only with a watcher story, with a Pipeline line per watcher story.
  - The restricted rows, decisions, findings at the cap, features and tasks, answer line, the titles-are-data notice (template line 7) and the `move` note are all present.

**Step 5 and "The approval line" (`_approve`, `brief.parse_line`):**
- The line grammar and the exact refusal conditions: form, order of parts, run, `without` kinds checked against `config.WRITE_KINDS` (which is `vocabulary.json` `write_kinds`), the token form `^(links|plan):L[0-9]+$`, the ISO time, and the relay name rules.
- A quoted line is accepted for relay only.
- `--channel` accepts only `chat` or `relay`.
- `E-ITER-NOT-APPROVER` for a `--by` that is not the approver's id.
- The "open Decision row of a review at its cap" test (`acceptance_problems`).
- Every refusal exits 4 except `E-ITER-REVIEW-CAP` at 5.
- The listed check order matches `iterplan.py:2243-2319` exactly. The plan-code check precedes the live check, so a changed map or a non-`config-change` ruling gives `E-ITER-APPROVAL-STALE` first (`state._rulings_bytes`, `plan_inputs`).
- The `approvals.tsv` row fields.
- The brief's first-line plan-code check.
- "Ends when": `ends_10` (`state.py:850-855`).

**"The write plan":**
- Row order: `ORDER` plus `SEQUENCE` from `release-pieces.json`, with removal before add.
- No `blocked-by` or `blocked-by-remove` row is ever built, and `config.py:480-486` also refuses those kinds being switched on.
- Switched-off kinds are not planned.
- A `move` ruling with `iteration` off gives no rows (`move_rows`).
- A switched-off Pipeline or Status still blocks `approved` through `unwritten`.
- Closed issues get no row.
- Move stories get only board-add and Iteration on the `manual` route.
- The assignee rows, including the re-read case when the owner alone remains.
- `base_route`: unwatched, not ready, or no `release` gives manual; otherwise the `launch` ruling; otherwise the owner's setting, defaulting to `watcher`.
- The label cap: counted in rank order, a `move` story counted and deferred, stories already approved not counted.
- Only watcher stories get the four pieces, and an approved or unreadable-approval story gets none and is listed as left to a person.
- The Pipeline table: the order of rules matches `pipeline_level`, and the level words are `Worktree` and `Full`. A `None` ruling is refused (`rulings.py:126-129`).
- The Status table matches `status_words`.
- The `approved` blocker list (left-alone assignee, Pipeline or Status; backlog; open blockers; unknown blocker read; open hard prerequisite; owner is the writer; approver rule not yes), and `approved` being last.

## Not verified

- The "gates G11 live check and G12 approval" labels: no `G11` or `G12` appears in the code files I read.
- `refs/review.md` (the step 3 pointer) was outside the code list.
- I did not check whether `workmap.load_inputs`, which `hard_edges` calls, matches anything the text says, because the text says nothing about it.

Files read:
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- Under `.../scripts/lib/`: `live.py`, `writeplan.py`, `brief.py`, `qa.py`, `review.py`, `state.py`, `snapshot.py`, `selection.py`, `tables.py`, `rulings.py`, `config.py`, `gh.py`
- Under `.../data/`: `error-codes.json`, `vocabulary.json`, `release-pieces.json`
- `.../templates/build/approval-brief.md`

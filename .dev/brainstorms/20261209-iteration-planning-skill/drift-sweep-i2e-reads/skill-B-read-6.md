sha256 of the file the reader was given: 6d6aa8164a26ca93b01267bacd38163b996ff889e7a057fefeae4eb42270e1a7 (SKILL.md); d43190ef026a37a292321580e926424779d9943f3e286924472f9124af4b9875 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-B-read-6.md

I found one omission (O) and two wording notes (N). No row states something the code contradicts, and the SKILL.md rows and the JSON entries for all 19 codes carry the same text in every cell.

Paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`.

## Disagreements

**O1. `E-ITER-LIVE-DRIFT`, "When" cell (SKILL.md line 156; JSON lines 193-198). Medium, consumer-unknown.**
- Text: "a planned key that is not in the earlier read (unless an effective `move` ruling names it...)". It reads as the whole rule for that condition.
- Code: `scripts/lib/live.py:39-58` (`planned_keys`) builds the key list that `drift()` compares (`live.py:125-145`). It holds three sources, not only the plan's keys:
  - every key of the plan (the map, else the selection);
  - every key an effective `move` ruling names;
  - **every open issue whose assignees include a person whose status is `left`** (`live.py:52-57`).
- `drift()` emits "`<key>: not in the earlier read`" for any key in that list that is absent from the baseline and not in the move-ruling set (`live.py:136-137`). `iterplan.py:1757-1764` passes only the move-ruling keys as the exception.
- So a newly left-assigned issue that was not in the earlier read gives `E-ITER-LIVE-DRIFT` (exit 1). The text names only "planned" keys and the `move` exception.

## Notes (N)

**N1. `E-ITER-LIVE-DRIFT`, "previous live read" (SKILL.md line 156).**
- `iterplan.py:1758-1760` compares against `live/plan-facts.tsv` (`live.previous_projection`), not against the last full `live/<stamp>` read.
- That file is merged. `live.py:384-388` keeps the last row of any key the newest read did not cover, so the baseline for a key can come from an older read.
- The "(the snapshot on the first read)" part is correct: the snapshot is used only when `plan-facts.tsv` does not exist.

**N2. `E-ITER-WORKER-STALLED`, HOME clause (SKILL.md line 148).**
- The text says no `HOME` stops it "when a worker is started, end-checked or taken over, or when `brief` reads the model list".
- `workers.preflight` calls `home_dir()` at `workers.py:144`, which raises at `workers.py:54`. Four verbs call `preflight` before they start any worker: `prepare`, `prepare merge`, `pairs` and `prepare qa` (`iterplan.py:938`, `1126`, `1275`, `1912`). They also stop here on an unset `HOME`.
- Those verbs are covered only loosely by "a worker is started". The wave and exit code (4) are right.

## What held (compared and equal)

**`E-ITER-WORKER-STALLED`**
- Exit 4 (`workers.py:47-48`).
- The conditions all match the code:
  - replaced row at end-check (`workers.py:589-596`, called from `iterplan.py:854`);
  - `check qa` with two or more worker ids on the round stub (`iterplan.py:2055-2060`);
  - a stub already replaced once (`workers.py:371-374`);
  - no start record at end-check (`workers.py:479-481`);
  - preflight refused (`workers.py:250-252`, `iterplan.py:940`, `1128`, `1277`, `1914`);
  - `HOME` unset at take-over (`workers.py:604`, `pointer_dir` then `home_dir`);
  - `HOME` unset when `brief` reads the model list (`brief.py:108-114`, `iterplan.py:2166`).
- "any wave number" at `--end-check` holds, because the only wave check is the snapshot lookup.
- The waves 2-4, 9 and 10 (`brief`) match the verbs that raise it.

**`E-ITER-CYCLE` and `E-ITER-THEME-TOO-LARGE`**
- Only `check buckets` raises them (`themes.py:224-227`, `300-304`), with exit 1 (`iterplan.py:1190-1199`).
- The order-bearing edge kinds are exactly `hard`, `partial`, `completion` and `planned-order` (`themes.py:34-39`, `find_cycle` at `174-201`). The theme limit is `link_slice_size`, 24 in `data/thresholds.json`, and each `### Theme:` block (including a `<name>/<n>` part) is counted on its own.

**`E-ITER-REVIEW-CAP`**
- Cap is 3 unless the ledger has its own `cap_reviews`, or the last decision is ESCALATE (`qa.py:120-140`, `cli/review/ledger.py:64`, `587`).
- Strict-row refusal is in `review.py:399-411`. Callers are `brief`, `ruling approve` and `apply --approved` (`iterplan.py:2144`, `2294`; `apply.py:85`). The "unreadable" category and exit 5 hold.
- The wave list 4, 9, 10, 11 matches. The effect sentence matches the two wait messages in `qa.py` and `review.py`.

**`E-ITER-NO-OWNER`**
- Raised only by `assign` when a story has no candidate (`iterplan.py:1549-1560`, `assignment.py:203-207`), wave 6, exit 1.

**`E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT`, `E-ITER-HAND-EDIT-UNVERIFIED`**
- No raise site exists anywhere under `src/superclaude` (Python, JSON or shell). "No code raises it in this version" is correct, and the waves and exits agree between SKILL.md and JSON.

**`E-ITER-LIVE-DRIFT` (the rest)**
- Exit 1 (`iterplan.py:1773-1779`).
- The `move`-ruling exception is `ok_new`. The "opened since the snapshot" condition matches `live.py:255-263`.

**`E-ITER-LIVE-STALE`**
- Exit 4 everywhere.
- Every condition in the cell is in the code:
  - no live read, or the map or rulings changed after it (`live.py:416-428`);
  - `apply-plan.tsv` missing, changed, or the last ok `plan-writes` receipt absent, its input hashes changed, or a newer live read not among its inputs (`qa.py:62-81`);
  - `brief` rebuilds rows that differ from the file (`iterplan.py:2167-2175`);
  - wave 11 newest live read not later than the approval (`apply.py:73-84`);
  - `apply` with no `apply-plan.tsv` exits 1 with no code, before any check (`iterplan.py:2372-2378`).
- It is also raised from `live --require-fresh`, `plan-writes`, `prepare qa --target plan` (wave 9) and `ruling approve` (`iterplan.py:1726`, `1801`, `1908`, `2286`).

**`E-ITER-REVIEW-STALE`**
- Wave 10, exit 4. States none, revise, stale and escalate-with-no-open-Decision-row all map to it (`iterplan.py:2147-2164`).
- `ruling approve` also refuses when the accept list does not cover every open Decision row (`iterplan.py:2295-2308`).

**`E-ITER-NOT-APPROVER`**
- `--by` is compared with the approver's person id (`iterplan.py:2244-2248`).

**`E-ITER-APPROVAL-REFUSED`**
- Every listed cause is raised at `brief.py:454-519` or `iterplan.py:2249-2293`:
  - bad `without` or `accept-findings` list;
  - extra words after the allowed parts;
  - the line names another run;
  - relay without a name, or `--relayed-by` on chat;
  - `--at` not ISO 8601;
  - an `accept-findings` token that is not an open Decision row at the cap (`review.py:365-386`).

**`E-ITER-APPROVAL-STALE`**
- Old plan code (`iterplan.py:2274-2280`).
- `approval-brief.md` missing or built for another code (`iterplan.py:2309-2319`).
- Plan hash mismatch at `apply --approved` (`apply.py:63-68`).
- Waves 10 and 11.

**`E-ITER-NOT-APPROVED`**
- `apply.py:45-57`.
- The guard gives the same code for a missing approval and for another plan hash (`gh.py:673-678`).
- `check_approved` has already refused both first, the second as `E-ITER-APPROVAL-STALE`, so the guard cannot give it inside a row.

**`E-ITER-KIND-NOT-APPROVED`**
- `apply.py:88-94` checks both blocked-by kinds.
- `writeplan.py` builds no row of those kinds.
- The guard drops-`approved` case is at `gh.py:679-682`. `filtered()` removes such rows first (`apply.py:103-114`), so no row reaches the guard.

**`E-ITER-WRITE-FAILED`**
- The verdict reads the last journal state of every action, with `failed` or `intent` or the count-rule problems giving this code (`apply.py:1037-1049`, `journal.last_states`).
- It wins over drift (`apply.py:1042-1056`).
- Each listed cause has a site:
  - gh wrapper refusals and read failures (`apply.py:395-402`);
  - missing label (`apply.py:762-763`);
  - not on the board (`apply.py:769-772`);
  - iteration not on the board (`apply.py:778-781`);
  - Project option missing (`apply.py:788-794`);
  - required row failed, drifted or not run (`apply.py:384-393`);
  - guard refusal (`apply.py:510-513`, `518-524`);
  - count rule (`apply.py:972-1034`).
- Exit 1.

**`E-ITER-WRITE-DRIFT`**
- Drift rows at `apply.py:418-420`, `434-466`, `477-499`, `540-558` and `843`, with the "nothing failed, count rule holds" condition at `apply.py:1050-1055`.
- A drifted iteration row ends as `E-ITER-WRITE-FAILED` unless the rule does not count the story (`count_rule`).

**`E-ITER-WATCH-NOT-READY`**
- `readycheck.judge` returns the watcher skip words and the skill's own `blocked` word for an open blocker or an unreadable blocker list (`readycheck.py:146-194`).
- The story must have a `verified` `approved` row (`readycheck.py:344-363`). Exit 1 (`iterplan.py:2431-2442`). `closeout.outcome_of` gives "partial".

## Not verified
- The content of `refs/apply.md` ("also lists the drift cases of a repeat run and of a watcher piece"). The file exists, but I did not read it.
- The claim that a test compares SKILL.md and the JSON "in both directions". I did not open `tests/`. I compared the two texts by eye and found no difference.
- That a "stop" effect does not mark the run stopped. Only `E-ITER-OVERWRITE-REFUSED` sets `stopped` (`state.py:696`), and that is not one of my rows.
- The SKILL.md header sentence about exit codes and the rows outside lines 148-166. They were outside the assigned region.
- Whether `keys.tsv` is rewritten by any verb after `pull`, which would change what "opened since the snapshot" means. I read only `live.read` and `snapshot.pull`.

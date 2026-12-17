sha256 of the file the reader was given: 2af400f4e235a15c190ea539f21b1145367919e0731a4942d5fe560d8049f6e3 (SKILL.md); c06c5ee31690ad9cf7a573e83ae9b1a0080b94adf603840cc61878122e3e82c3 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-B-read-9.md

I found no A (wrong) or O (omitted) disagreements in the 19 rows and their JSON entries. I found three wording-only differences (N), and the list of what held is below.

## Disagreements (A and O)

None. Every condition, value, wave, exit code and file named in the 19 rows matched the code. A condition the text names but the code does not enforce would have been an A. I found none. A condition the code enforces but the text leaves out would have been an O. I found none.

Each SKILL.md row has the same code, wave, `when`, effect and exit as its entry in `error-codes.json`, so the two files agree with each other.

## Notes (N, wording only)

1. **E-ITER-WORKER-STALLED**, "or no `HOME` is set when a worker is started, end-checked or taken over, or when `brief` reads the model list". The HOME stop also fires earlier in `prepare`, `prepare merge`, `pairs` and `prepare qa`. They call `workers.preflight`, which calls `home_dir()`, before they register any worker (`iterplan.py:938,1126,1275,1912`; `workers.py:51-57,144`). The phrase "a worker is started" covers these verbs loosely. No reader would act differently.
2. **E-ITER-NO-OWNER**, "a story has no candidate". The code only checks the selected stories (`assignment.py:200-207`). The refusal message says "rerun from wave 5" (`iterplan.py:1557`), while the text says "rerun". Neither changes what a reader does.
3. **E-ITER-THEME-TOO-LARGE**, "holds more issues". The count is the number of well-formed `- KEY | rank | note` rows in each `### Theme:` block, with `>` as the test (`themes.py:117-127,224`). It is not the number of distinct issues, and each part of a split theme is counted on its own. This matches "(or a part of one)".

## What I compared and found equal

**E-ITER-WORKER-STALLED**
- The exit is 4 (`workers.py:48`).
- A replacement worker that also failed: `failed_jobs_stall` looks for a `replaced` row on the failed stub (`workers.py:589-596`; `iterplan.py:853-854`).
- `check qa` stalls when `worker_ids_for(...) >= 2`, and only when the report has problems (`iterplan.py:2054-2060`).
- Starting a worker on a stub that already has a `replaced` row stalls (`workers.py:371-374`).
- `end_check` stalls when its wave has no start record. It checks no wave number (`workers.py:478-481`).
- A refused preflight stalls (`workers.py:251-252`, and the four prepare-type verbs).
- The HOME stop is in `home_dir`. It is reached by take-over through `abandon_started` (`workers.py:604`), by end-check through `pointer_dir`, and by `brief` through `models_text` and `preflight` (`brief.py:108-125`).
- The take-over, end-check and brief wave scopes match.

**E-ITER-CYCLE**
- Exit 1, via `check buckets` (`iterplan.py:1190-1199`).
- The followed kinds are exactly the four in `ORDER_KINDS`, and conditional and after-state edges are skipped (`themes.py:34-39,174-201,300-304`).

**E-ITER-THEME-TOO-LARGE**
- The limit is `link_slice_size`, which is 24 in `thresholds.json`.
- The test is `>` per theme block (`themes.py:26,224-227`).

**E-ITER-REVIEW-CAP**
- The test is `len(rounds) >= cap or last decision == "ESCALATE"`. The cap is `cap_reviews` with a default of 3 (`qa.py:27,120-140`; `ledger.py:63,119-122`). It is used by `prepare qa` only (`iterplan.py:1901`).
- The unresolved-row stop is `refuse_while_blocking`. The strict categories are safety, data-loss, missing-requirement and unreadable, and any status other than `resolved` counts (`review.py:24-30,259-267,294-320,399-411`).
- It is called from `brief` (`iterplan.py:2144`), `ruling approve` (`iterplan.py:2294`) and `apply --approved` (`apply.py:85`).
- Both raise sites exit 5 as a wait.

**E-ITER-NO-OWNER**
- Wave 6, exit 1 (`iterplan.py:1537-1560`).

**E-ITER-ROUTE-MISSING, E-ITER-HAND-EDIT, E-ITER-HAND-EDIT-UNVERIFIED**
- No raise site exists anywhere under `src/superclaude` outside the JSON file, so "no code raises it in this version" is true.

**E-ITER-LIVE-DRIFT**
- The baseline is the previous `plan-facts.tsv`, else the snapshot projection (`iterplan.py:1758-1764`).
- The compared columns are state, assignees, board_value, milestone, open_blockers, blocker_read, pull_requests, carry and picked_up (`live.py:19-32,139-143`).
- A key missing from the earlier read is drift unless a `move` ruling names it (`live.py:134-137`).
- The planned-key set is the `move` keys, plus the map stories or selection "in" rows, plus open issues assigned to a person marked `left` (`live.py:39-58`).
- An in-scope key that is not in `keys.tsv` counts as "opened since the snapshot" (`live.py:255-263`).
- The result is `failed` with exit 1 (`iterplan.py:1772-1779`).

**E-ITER-LIVE-STALE**
- "No live read" and "map or rulings changed after the newest read" are the two checks in `stale_reason` (`live.py:416-428`).
- `plan_stale` returns stale when:
  - there is no ok `plan-writes` receipt or no `apply-plan.tsv`;
  - an input hash differs;
  - the newest read is not among the receipt inputs;
  - the output hash differs (`qa.py:62-81`).
- `prepare qa` runs this check for the plan target only (`iterplan.py:1902-1910`).
- `brief` raises it when its rebuilt rows differ from the file (`iterplan.py:2167-2175`).
- At wave 11, the newest read must be strictly later than the approval time (`apply.py:73-84`).
- `apply` with no `apply-plan.tsv` returns exit 1 with no code, before anything else (`iterplan.py:2372-2378`).
- The exit is 4 everywhere.

**E-ITER-REVIEW-STALE**
- The reasons are none, revise, escalate with no Decision row, and stale (`iterplan.py:2147-2164`).
- `ruling approve` also requires `open_decisions <= named` (`iterplan.py:2295-2308`).
- Exit 4.

**E-ITER-NOT-APPROVER**
- `a.by != approver["id"]` (`iterplan.py:2244-2248`).

**E-ITER-APPROVAL-REFUSED**
- The raise sites are `iterplan.py:2249-2293` and `brief.py:454-520`. They cover:
  - an inexact line;
  - a `without` or `accept-findings` part with a missing list, an unknown kind or a bad token;
  - extra words after the allowed parts;
  - another run;
  - a relay with no name, or `--relayed-by` on the chat channel;
  - a bad `--at`;
  - an `accept-findings` token that is not an open Decision row at its cap (`review.py:365-386`).
- Exit 4.

**E-ITER-APPROVAL-STALE**
- Three raise sites: an old plan code (`iterplan.py:2274-2280`), `approval-brief.md` missing or built for another code (`iterplan.py:2309-2319`), and a plan-hash mismatch in `apply` (`apply.py:63-68`).

**E-ITER-NOT-APPROVED**
- The `apply --approved` check order is: approval row (NOT-APPROVED), plan hash (APPROVAL-STALE), stale checks, review rows, writer, blocked-by kinds (`apply.py:60-95`).
- The guard gives the same refusal for a missing approval and for another plan hash (`gh.py:673-678`).
- Both are caught earlier, so the guard cannot give this code inside an apply row.

**E-ITER-KIND-NOT-APPROVED**
- `apply.py:88-94` checks `blocked-by` and `blocked-by-remove`.
- `writeplan.py` builds only the eight kinds in `write_order_per_story` (`make_row` call sites at 235-515, and `piece` at 200-217).
- The guard drops `approved` at `gh.py:679-682`, and `filtered` removes dropped kinds before any row runs (`apply.py:103-114,1065`).

**E-ITER-WRITE-FAILED**
- The verdict reads the last journal state of every action. Any `failed`, `intent` or count-rule problem gives WRITE-FAILED, and it wins over drift (`apply.py:1037-1056`).
- `journal.last_states` covers all actions of the run (`journal.py:46-68`).
- The failure causes the text lists are all real: a refused wrapper call, a failed read, and a missing label, board item, iteration or Project option (`apply.py:398-402,739-798`). So are a required row that failed, drifted or never ran (`apply.py:384-393`), and an unsettled `intent`. The guard refusal is journaled `failed` (`apply.py:509-513`).
- Exit 1.

**E-ITER-WRITE-DRIFT**
- The text matches `decide`, `_approve`, `approved_since_planning`, the repeat-run and `approved_here` branches, and `_landed` (`apply.py:208-216,404-467,473-499,702-719,844-851`).
- Drift rows left by an earlier call or by a dropped kind still count.

**E-ITER-WATCH-NOT-READY**
- Wave 11, exit 1 (`iterplan.py:2416-2445`).
- The skip words plus the own word `blocked` (open blocker, or blocker read `unknown`) are the cause (`readycheck.py:146-194`).
- The check covers only stories whose `approved` action the journal holds as `verified` (`readycheck.py:344-364`).

## Not verified

- `refs/apply.md`, which the WRITE-DRIFT row points to. I did not open it, so I did not check its list of drift cases.
- The exit values 4 and 3 for HAND-EDIT and HAND-EDIT-UNVERIFIED, and the waves 7 and 8 for the unbuilt codes. No code raises them, so the numbers cannot be checked.
- "Outcome partial" for WRITE-FAILED in one edge case. If the count rule alone fails, with every journal row `verified` or `already-correct`, `closeout.write_items` may produce no item, so the outcome would read `complete` (`closeout.py:155-219,260-261`). I could not reach that case from the code, so I did not call it a disagreement.
- The ledger engine's `begin` cap flag in `ledger.py`. I read only `new_ledger`, `_decision` and the stop-rule import.
- Wave 11 and wave 13 error-handling rows outside the 19 named.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude`:
- `skills/sc-iteration-plan-protocol/SKILL.md` (lines 145-166)
- `skills/sc-iteration-plan-protocol/data/error-codes.json`
- `skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/`: `workers.py`, `themes.py`, `qa.py`, `review.py`, `live.py`, `apply.py`, `gh.py` (lines 600-775), `brief.py`, `readycheck.py`, `journal.py`, `closeout.py`, `assignment.py`, `snapshot.py`, `writeplan.py`
- `skills/sc-iteration-plan-protocol/data/vocabulary.json`
- `cli/review/ledger.py`

sha256 of the file the reader was given: 0235e067d92e3f1a884c69babb1af259c5c47a8ab3230cef57d11fd714dfd33f (SKILL.md); 02b2ea09580b68b302c0a2b91f562ff5f5abeba024d537e7ee867275fd31897a (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-B-read-7.md

I found no disagreement of type A (the text states something wrong) or O (the text omits a condition) in these 19 rows or their JSON entries. The three notes below are wording only. Rows 20 to 38 are in the SKILL.md table at lines 148 to 166. I grepped every error code under `scripts/`, and the grep for `ROUTE-MISSING` and `HAND-EDIT` covered all of `src/superclaude`. I did not open `.dev/`, `tests/` or any design document. I did glob that `refs/apply.md` exists, which one row cites.

## A and O: disagreements

None.

## N: wording only

1. **`E-ITER-CYCLE` and `E-ITER-THEME-TOO-LARGE`.**
   - When both conditions hold, `check buckets` prints only the first code. `iterplan.py:1195-1198` takes `codes[0]` for `kv["code"]`, and the too-large message is appended before the cycle message (`themes.py:224-227` before `themes.py:300-304`). Both messages stay in `errors`.
   - The rows do not say this, but they state nothing false.

2. **`E-ITER-LIVE-STALE`, "(also in `prepare qa --target plan`, wave 9)".**
   - The parenthesis sits after only the "newer live read" clause. In `prepare qa` the whole `qa.plan_stale` check runs (`iterplan.py:1902-1910`, `qa.py:62-81`). That covers a missing receipt, a missing `apply-plan.tsv`, changed receipt inputs, a newer live read and a hand edit.
   - `live.stale_reason` does not run there (`qa.py:62-81`, `iterplan.py:1902-1910`). That is the check for "the map or the rulings changed after the newest live read".
   - Every condition the row lists is real somewhere, so a reader is not misled.

3. **`E-ITER-LIVE-DRIFT`, "the previous live read (the snapshot on the first read)" and "a key ... not in the earlier read".**
   - The baseline is `live/plan-facts.tsv`. It merges rows across reads (`live.py:383-391`) and is rewritten even when drift is found (`iterplan.py:1765`).
   - On the first read the snapshot baseline is built from the same keys as the new read (`iterplan.py:1759-1764`, `live.py:100-122`). A "not in the earlier read" line therefore cannot fire on a first read. A key missing from the snapshot shows up as a changed `state` value instead.
   - The text does not claim otherwise.

## What held

**`E-ITER-WORKER-STALLED`**
- Exit 4 and the code come from `workers.stalled` (`workers.py:47-48`).
- Wave column:
  - The worker waves are (2, 3, 4, 9) (`workers.py:23`).
  - Wave 10 comes from `brief`, which calls `workers.preflight` through `models_text` (`brief.py:108-125`).
  - `--end-check` takes any wave number and `--take-over` takes none.
- Conditions, all present at these sites:
  - A `replaced` row for a failed stub (`workers.py:589-596`).
  - `check qa` finding two or more worker ids on a failing report (`iterplan.py:2054-2060`).
  - A stub already replaced once (`workers.py:371-374`).
  - No start record for the wave at end-check (`workers.py:479-481`).
  - A refused preflight (`workers.py:250-252`, plus `iterplan.py:940`, `1128`, `1277`, `1914`).
  - `HOME` unset (`workers.py:51-57`). That covers started, end-checked (`workers.py:508`, `530`, `585`), taken over (`workers.py:604`) and `brief` (via `preflight`).
- The `register_worker` no-start-record raise (`workers.py:330`) cannot be reached from the verb, because `start_wave` runs first.

**`E-ITER-CYCLE`**
- `ORDER_KINDS` is hard, partial, completion and planned-order (`themes.py:34-39`).
- `find_cycle` follows only those kinds (`themes.py:177`).
- Wave 3, exit 1.

**`E-ITER-THEME-TOO-LARGE`**
- The check is `len(rows) > link_slice_size` per theme block, parts included (`themes.py:224`).
- `link_slice_size` is in `thresholds.json:5`.

**`E-ITER-REVIEW-CAP`**
- The cap is 3 by default and is read from `cap_reviews` (`qa.py:123`, `ledger.py:63-64`).
- ESCALATE is checked on the last round (`qa.py:125`).
- `refuse_while_blocking` is called from `brief` (`iterplan.py:2144`), `ruling approve` (`iterplan.py:2294`) and `apply --approved` (`apply.py:85`). The dry run does not call it.
- "Unresolved" is `status != resolved` and includes deferred rows (`review.py:305-309`).
- "Unreadable" is the strict category `UNREADABLE` (`review.py:23`, `24-30`).
- Exit 5 is a wait, via `_refusal` (`iterplan.py:2109-2120`).
- The effect text matches the two wait messages (`qa.py:136-138`, `review.py:410`).

**`E-ITER-NO-OWNER`**
- Raised only at `iterplan.py:1554`. It fires when no candidate exists for a selected story (`assignment.py:205`).
- Wave 6, exit 1.

**`E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT`, `E-ITER-HAND-EDIT-UNVERIFIED`**
- No raise site in `src/superclaude` outside the error table and `refs/map.md`. "No code raises it in this version" holds.

**`E-ITER-LIVE-DRIFT`**
- The compared columns are state, assignees, board value, milestone, open blockers, blocker read, pull requests, carry and picked up (`live.py:32`, `139-143`).
- `planned_keys` is the map stories (else the selection), the `move` keys and open issues with a `left` assignee (`live.py:39-58`).
- `ok_new` exempts `move` keys (`live.py:136`).
- "Opened since the snapshot" is `new_issues` against `keys.tsv` (`live.py:250-263`, `144`).
- `live` exits 1 (`iterplan.py:1776`).
- Inside apply, drift is a `drift` row (`apply.py:459-466`).

**`E-ITER-LIVE-STALE`**
- Each condition in the row has a matching site:
  - No live read (`live.py:418-420`).
  - Map or rulings changed after the read (`live.py:349-355`, `421-428`).
  - Missing `apply-plan.tsv`, no ok `plan-writes` receipt, changed inputs, a live read not among the receipt inputs, or a hand edit (`qa.py:62-81`).
  - `brief` rebuilding different rows (`iterplan.py:2167-2175`).
  - Wave 11: newest read not later than the approval (`apply.py:73-84`).
  - `apply` with no `apply-plan.tsv` gives exit 1 and no code (`iterplan.py:2372-2378`).
- Exit 4 everywhere.

**`E-ITER-REVIEW-STALE`**
- Two raise sites, `brief` (`iterplan.py:2147-2164`) and `ruling approve` (`iterplan.py:2300-2308`).
- The states none, revise, stale and escalate-without-Decision-rows match the text. The `blocked` state is unreachable because `refuse_while_blocking` runs first.
- "Does not name every open Decision row" matches `iterplan.py:2302`.

**`E-ITER-NOT-APPROVER`**
- Raised only when `--by` differs from the approver's id (`iterplan.py:2245-2248`).

**`E-ITER-APPROVAL-REFUSED`**
- Every raise site is in the row:
  - Not the exact line, a bad `without` list, a bad `accept-findings` list, and extra words (`brief.py:466`, `485`, `491`, `502`, `509`, `516`).
  - A relay without a name, and `--relayed-by` on the chat channel (`iterplan.py:2249-2260`).
  - `--at` not ISO 8601 (`iterplan.py:2261-2266`).
  - Another run (`iterplan.py:2268-2273`).
  - A bad `accept-findings` token (`review.py:365-386`, `iterplan.py:2287-2293`).

**`E-ITER-APPROVAL-STALE`**
- Three sites: the plan hash (`apply.py:63-68`), the plan code (`iterplan.py:2274-2280`), and `approval-brief.md` missing or for another code (`iterplan.py:2309-2319`).

**`E-ITER-NOT-APPROVED`**
- Raised at `apply.py:53-57`.
- The guard's two refusals (`gh.py:673-678`) are unreachable inside a row. `check_approved` has already refused a missing approval, and a mismatched plan hash as APPROVAL-STALE.

**`E-ITER-KIND-NOT-APPROVED`**
- The check is `apply.py:88-94`.
- `writeplan.py` makes no `blocked-by` row (`PROJECT_KINDS` and `ORDER` at `writeplan.py:28-41`, and no `blocked-by` string in it).
- The guard's `without approved` refusal (`gh.py:679-682`) is unreachable because `filtered` drops the rows first (`apply.py:103-114`, `1065`).

**`E-ITER-WRITE-FAILED`**
- Every listed cause maps to a `failed` journal state or a `count_rule` problem:
  - The guard refusal (`apply.py:509-513`, `519-524`).
  - A missing label, board item, iteration or Project option (`apply.py:762-763`, `769-771`, `778-781`, `788-794`).
  - A row it requires failed, drifted or never ran (`apply.py:384-393`).
  - A read or gh refusal inside a row (`apply.py:398-402`).
  - An unsettled `intent` row (`apply.py:1040`).
  - The count rule (`apply.py:972-1034`).
- It wins over drift (`apply.py:1042-1056`).
- The verdict reads the last state of every journal action (`journal.py:66-68`).

**`E-ITER-WRITE-DRIFT`**
- Drift causes:
  - A third value (`apply.py:208-216`).
  - Already approved, or approval unreadable (`apply.py:489-499`, `702-719`).
  - Read-back neither planned nor old (`apply.py:844-851`, `552-558`).
  - The repeat-run and watcher-piece cases (`apply.py:434-458`, `477-488`).
- A drifted `iteration` row leaves the story out of the target, and `count_rule` counts it unless one of its exclusions applies (`apply.py:1009-1016`).

**`E-ITER-WATCH-NOT-READY`**
- Raised only at `iterplan.py:2437`.
- `judge` returns a watcher skip word, or `blocked` for an open blocker or an unreadable blocker list (`readycheck.py:146-194`).
- Only stories whose `approved` row is `verified` are judged (`readycheck.py:344-363`).

**Waves and exits**
- Every wave and exit value in the 19 table cells matches the registered verb waves and the code raise sites.

**JSON against SKILL.md**
- I compared the `wave`, `when`, `effect` and `exit` text of all 19 entries against the table cells. They are identical.

## Not verified

- The content of `refs/apply.md` (the WRITE-DRIFT row cites it). I only confirmed it exists.
- `state.receipts` ordering, which the "last ok `plan-writes` receipt" claim relies on.
- `tables.write` returning False and leaving the file untouched for identical bytes (inferred from its use at `iterplan.py:1821` and `live.py:389`).
- How `datetime.fromisoformat` treats formats on the Python version the skill runs on.
- `config.WRITE_KINDS` contents. I read the `write_kinds` list in `vocabulary.json`, not the loader.
- Behaviour of `status --stop` for these codes (`closeout.py` and `iterplan.py:2499` onward), beyond the code lookups noted above.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`:
- `SKILL.md`
- `data/error-codes.json`
- `scripts/iterplan.py`
- `scripts/lib/workers.py`, `themes.py`, `qa.py`, `review.py`, `live.py`, `apply.py`, `gh.py` (lines 560-775), `readycheck.py`, `journal.py`, `assignment.py` (lines 95-224)
- `scripts/lib/brief.py` (lines 85-134 and 435-531)
- `scripts/lib/closeout.py` (lines 1-80)
- `scripts/lib/state.py` (lines 1-80, plus grep)
- `scripts/lib/writeplan.py` (lines 20-79, plus grep)

I did not read most of the other modules named in the brief (`cards`, `links`, `snapshot`, `config`, `intake` and the rest). Where they matter, I searched them for the error codes by grep.

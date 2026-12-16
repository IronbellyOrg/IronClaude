sha256 of the file the reader was given: 282fbdbc395802d1c82bf7ab4da6ff0d2ff8acd15f888bf58fd228dc89f7a12b (SKILL.md); 26c81b2c38c8350dbcb109024bece7136ce592c548652de2e4120ab40db178f6 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-B-read-2.md

I found no A (text states something wrong) or O (text omits a condition) disagreements in the 19 rows or in their `error-codes.json` entries. I found four wording-only notes (N) and one possible code defect that no sentence of the text mentions. Paths below are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`, shortened to `scripts/` and `data/`.

## A and O disagreements

None found. I grepped every code name across `scripts/**/*.py` and `src/superclaude/cli/review/ledger.py`, and read each raise site and the whole function around it. Every condition in every cell traced to code, and I found no condition the code enforces that a cell leaves out while reading as the whole rule.

## Notes (N)

1. **E-ITER-WORKER-STALLED:** the text says "`check qa` finds two worker ids that ever held the round stub". The code tests `len(workers.worker_ids_for(...)) >= 2` (`scripts/iterplan.py:2056`). At most two can exist, because `register_worker` refuses a third (`scripts/lib/workers.py:371`). The wording is exact in practice.
2. **E-ITER-WORKER-STALLED:** "no `HOME` is set" is tested as `if not home` (`scripts/lib/workers.py:52-54`), so an empty `HOME` also counts as unset.
3. **E-ITER-APPROVAL-REFUSED:** "an `--at` that is not ISO 8601" is tested with Python `datetime.fromisoformat` after replacing a trailing `Z` (`scripts/iterplan.py:2262`). It accepts whatever Python accepts, including times with no time zone.
4. **E-ITER-LIVE-DRIFT:** "a planned key that is not in the earlier read" can only fire against `live/plan-facts.tsv`. On the first read the baseline is built from the same key list as the fresh rows (`scripts/iterplan.py:1760`, `scripts/lib/live.py:100-122`), so no key is missing there. The sentence does not claim the first read, so it changes nothing a reader would act on.

## Not verified (a code doubt, not a text disagreement)

`apply --approved` compares the newest live read time (always UTC, ending in `Z`) with the approval's stored `--at` using `>` (`scripts/lib/apply.py:74-79`). The stored `--at` is the user's own string, parsed with `fromisoformat`, which accepts a time with no zone. From my knowledge of Python, comparing a naive and an aware datetime with `>` raises `TypeError`. `TypeError` is not in `KNOWN_ERRORS` (`scripts/iterplan.py:61-71`), so `apply` would crash instead of giving E-ITER-LIVE-STALE. I did not run it and I did not check `state.iso`'s exact format. No sentence in the region claims otherwise.

## What held (compared and found equal)

- **E-ITER-WORKER-STALLED:**
  - Every condition in the text has a raise site. The raise sites are `scripts/lib/workers.py:47-57` (HOME), `:252` (preflight refusal), `:372` (stub already replaced once), `:481` (end-check, no start record), `:594` (replacement also failed), `:508`, `:585`, `:604` and `:630` (HOME for end-check and take-over), plus `scripts/iterplan.py:940`, `:1128`, `:1277` and `:1914` (the preflight in the verbs that start a worker), `:2058` (`check qa`) and `brief.py:114` (the model list).
  - The waves hold: prepare is wave 2, prepare merge 3, pairs 4, prepare qa 4 and 9, `brief` 10.
  - Exit 4 holds.
- **E-ITER-CYCLE:**
  - `scripts/lib/themes.py:34-39,174-201,300-304` follows only the hard, partial, completion and planned-order edge kinds.
  - Conditional and after-state edges are skipped, because after-state has no `to`.
  - Only `check buckets` raises it, with exit 1 and wave 3.
- **E-ITER-THEME-TOO-LARGE:**
  - `themes.py:224` compares a theme's valid row count with `link_slice_size`, which is 24 in `data/thresholds.json:5`.
  - A part counts as its own theme.
- **E-ITER-REVIEW-CAP:**
  - `scripts/lib/qa.py:120-140` fires on the cap or an ESCALATE decision. The default cap is 3, and `cap_reviews` is read from the ledger (`src/superclaude/cli/review/ledger.py:64,122,587`).
  - `scripts/lib/review.py:399-411` fires on an unresolved safety, data-loss, missing-requirement or unreadable row. It is called from `brief` (`scripts/iterplan.py:2144`), `ruling approve` (`:2294`) and `apply --approved` (`scripts/lib/apply.py:85`).
  - It exits 5 as a wait.
- **E-ITER-NO-OWNER:** `scripts/iterplan.py:1549-1560` fires when a selected story has no candidate. It is a failed check with exit 1 and wave 6.
- **E-ITER-ROUTE-MISSING, E-ITER-HAND-EDIT and E-ITER-HAND-EDIT-UNVERIFIED:** the three codes appear nowhere in any `.py` file under `src/superclaude`, only in the JSON. "No code raises it in this version" is true. The JSON and table agree on waves and exits (1, 4, 3).
- **E-ITER-LIVE-DRIFT:**
  - `scripts/lib/live.py:125-145` and `scripts/iterplan.py:1757-1779` produce the three conditions, with the snapshot as baseline on a first read.
  - Keys named by an effective `move` ruling are exempted (`selection.iteration_moves`, `selection.py:80-89`).
  - Only open in-scope issues absent from `keys.tsv` count as new issues.
  - `live` exits 1, and the drift row in apply is E-ITER-WRITE-DRIFT.
- **E-ITER-LIVE-STALE:**
  - Every listed condition holds: `live.stale_reason` (`live.py:416-428`), `qa.plan_stale` (`qa.py:62-81`), the `brief` row comparison (`scripts/iterplan.py:2167-2175`), and the "newest read not later than approval" check (`apply.py:73-84`).
  - `prepare qa --target plan` uses it (`scripts/iterplan.py:1902-1910`).
  - A missing `apply-plan.tsv` in `apply` returns exit 1 with no `code` key (`scripts/iterplan.py:2372-2378`).
  - Exit 4 holds.
- **E-ITER-REVIEW-STALE:** `scripts/iterplan.py:2147-2164` for `brief` and `:2294-2308` for `ruling approve`. It refuses on stale, none, revise, or escalate with no open Decision row. The extra `ruling approve` refusal when not every open Decision row is named holds (`:2302`).
- **E-ITER-NOT-APPROVER:** `scripts/iterplan.py:2245-2248`, exit 4.
- **E-ITER-APPROVAL-REFUSED:**
  - Every condition in the text is enforced: the bad `without` or `accept-findings` list or extra words, another run, a relay without a name, `--relayed-by` on chat, a bad `--at`, and a token that is not an open Decision row at its cap (`scripts/lib/brief.py:454-520`, `scripts/iterplan.py:2249-2293`, `review.py:365-386`).
  - Exit 4 holds.
- **E-ITER-APPROVAL-STALE:** `apply.py:63-68` (plan hash), `scripts/iterplan.py:2275-2280` (old plan code) and `:2309-2319` (`approval-brief.md` missing or built for another code). Waves 10 and 11 and exit 4 hold.
- **E-ITER-NOT-APPROVED:**
  - `apply.py:45-57` raises it when no row has the id.
  - The guard's two NOT-APPROVED refusals (`scripts/lib/gh.py:673-678`) cannot occur inside an apply row. `apply.py:62-68` already refused both beforehand, the second as E-ITER-APPROVAL-STALE. The guard's `approval` is that same checked row (`apply.py:613`), so a mid-run mismatch has no source.
- **E-ITER-KIND-NOT-APPROVED:**
  - `apply.py:88-94` checks `blocked-by` and `blocked-by-remove`.
  - `scripts/lib/writeplan.py` builds no row of either kind: neither kind appears in `ORDER`, and the only kinds it builds are those eight.
  - The guard's refusal when the approval drops `approved` is real (`gh.py:679-682`). `filtered()` removes dropped-kind rows first (`apply.py:103-114,1065`).
- **E-ITER-WRITE-FAILED:**
  - `apply.py:1037-1056` gives failed when any last state is `failed` or `intent`, or when the count rule has a problem. It beats drift.
  - Each listed cause has a site: label missing (`:762`), not on the board (`:768-772`), iteration not on the board (`:778-781`), no Project option (`:788-794`), read failure (`:398-402`), required row failed, drifted or never run (`:384-393`), and the guard refusal (`:510-513`).
  - The count rule is at `:972-1034`.
  - Exit 1 holds, and `closeout.outcome_of` gives partial.
- **E-ITER-WRITE-DRIFT:** `apply.py:208-216,418-420,459-466,489-499,552-558,839-843` and `verdict` (`:1050-1055`) match the text, including "nothing failed or unsettled and the count rule holds".
- **E-ITER-WATCH-NOT-READY:** `scripts/lib/readycheck.py:146-194,343-365` and `scripts/iterplan.py:2431-2442`. It covers stories whose `approved` action this run verified, the skip words and the own word `blocked` (open blocker, or `blocker_read != ok`). It exits 1.
- **JSON versus table:** all 19 rows match the 19 JSON entries in wave, when, effect and exit.

## Not read

- I did not read `scripts/lib/cards.py`, `links.py`, `assignment.py` (grep only), `selection.py` (only `iteration_moves` and its call sites), `workmap.py`, `mapcheck.py`, `render.py`, `tables.py`, `keys.py`, `branches.py`, `config.py` (only the `WRITE_KINDS` lines), `intake.py`, `rulings.py` (only `_approver`), `planrecord.py`, `journal.py` or `brief.py` (outside lines 55-135 and 440-530).
- The grep of every code name across `scripts/**/*.py` found no raise site in those files.
- I read `scripts/lib/state.py` only at `hold`, `take_over`, `plan_hash` and `plan_code`, and from grep for `stopped`.
- I read `scripts/lib/gh.py` only at the Approved guard (`:640-775`).
- I read `apply.py:1-140`, `:204-940` and `:940-1105`, but not `Reader` (`:118-203`) or `write_restricted`.
- I read `src/superclaude/cli/review/ledger.py` only through grep.
- I read `scripts/iterplan.py` at `1-430`, `780-1110`, `1115-1285`, `1490-1580`, `1700-2520`. I did not read `intake`, `pull`, `build map`, `check map`, `status` and the other verbs.

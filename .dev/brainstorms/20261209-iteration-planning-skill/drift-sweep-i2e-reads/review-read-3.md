sha256 of the file the reader was given: cd76401d937bf27e664b9fa59a27e64c9e2942bfc3d247647137e6d1825a957a
reader prompt: ./artifacts/reader-prompts/review-read-3.md

I found no text that states something the code contradicts (no A). I found three omissions (O) and four wording points (N).

## Disagreements

**A (text states something wrong): none.**

**O1. REVIEW-CAP takes precedence over REVIEW-STALE in every review state, but the text names only the `blocked` state.**
- Text: "a plan review that is blocked, with a strict row unresolved, never gets there: it gives the `E-ITER-REVIEW-CAP` above first." The same sentence also lists `E-ITER-REVIEW-STALE` for "has not run, has not passed, ended without a Decision row".
- Code:
  - `iterplan.py:2144` (`brief`) and `iterplan.py:2294` (`ruling approve`) call `review.refuse_while_blocking` before they look at the loop state.
  - `review.py:390-411`: `blocking_rows` runs `loop_state(...)["blocking"]` for both `links` and `plan`, in any state, and the check is `strictest` strict and status not `resolved`.
  - So a plan review in state `revise` or `escalate` with an unresolved strict row also gets `E-ITER-REVIEW-CAP` (exit 5), not `E-ITER-REVIEW-STALE` (exit 4). A strict row in the links review does the same to `brief` and `ruling approve`.
- The earlier unconditional sentence ("raise `E-ITER-REVIEW-CAP` when a ... row is unresolved") covers this. The "never gets there" sentence reads as if only the `blocked` state skips the STALE test, so it is COMPLETE-CLAIMING for that exception.

**O2. `worker --end-check` has other exit-4 stops besides `E-ITER-WORKER-STALLED`.**
- Text: "`worker --end-check` raises `E-ITER-WORKER-STALLED` (exit 4) for a stub that fails its end check only when `workers.tsv` already holds a `replaced` row for that stub; otherwise it exits 1."
- Code:
  - The `replaced`-row rule and the exit 1 are correct (`workers.py:589-596`, `iterplan.py:851-868`).
  - `workers.py:526-536` raises `E-ITER-OVERWRITE-REFUSED` (exit 4) when a driver-written file outside the stubs changed or a new file appeared. It first restores the changed files.
  - `workers.py:499-509` raises a `StateError` from `check_install` (exit code not checked) when an install-folder hash differs.
  - `workers.py:481` raises `E-ITER-WORKER-STALLED` when the wave has no start record.
- None of these is mentioned. The sentence is scoped to "a stub that fails", so a reader would take "otherwise exit 1" as the whole end-check failure story.

**O3. The refusal code for a bad `accept-findings` token is not stated.**
- Text: "a token is refused unless its row is open or regressed, blocking and counted as `other`, and the review of its target is at its cap, state `escalate`".
- Code: `iterplan.py:2287-2293` refuses with `E-ITER-APPROVAL-REFUSED` (exit 4), message "accept-findings refused: ...". This runs before `refuse_while_blocking`. A token naming a strict row therefore gets APPROVAL-REFUSED, not REVIEW-CAP.
- The conditions themselves match `review.py:365-386`. Only the code and exit are missing.

## Notes (N, wording only)

- N1. "a claim that is empty or longer than the claim length": `review.py:126-131` also refuses a claim that is not a string or is only whitespace.
- N2. "Once the ledger holds three rounds" and "At most three rounds run": the real limit is the ledger's `cap_reviews` (`qa.py:123`, `qa.py:125`). It is 3 only because `superclaude review merge` defaults `--cap` to 3 (`merge_cmd.py:64-69`).
- N3. "counts a row at the strictest category among its members' reports": if a row has no members, `strictest` falls back to the row's own category (`review.py:261-263`).
- N4. "the report file is missing": `review.py:246-252` also gives `unreadable` when the reviewer entry has no `report` path at all. The text lists this under a missing reviewer entry or report file, which is close enough.

## What held

- **Waves and targets.**
  - Wave 4 is `links` and wave 9 is `plan` (`qa.py:26`; `workers.py:23`).
  - The ledger is created only by the engine merge (`qa.py:5-6`; `iterplan.py:1873-1874`).
- **`E-ITER-LIVE-STALE` (exit 4), `qa.py:62-81` and `iterplan.py:1902-1910`.**
  - Every condition in the paragraph (starting "For the `plan` target") matches. That covers the last ok `plan-writes` receipt, the missing or hand-edited `apply-plan.tsv`, a changed input among map, rulings and live read, no live read, and the newest read not being the one `plan-writes` read.
  - The receipt inputs are exactly `plan/map.json`, `rulings.tsv` and `live/<newest>` (`iterplan.py:1836-1840`).
- **`prepare qa` order** (`iterplan.py:1896-1996`): cap check, then plan staleness, then `candidate_parts`, then preflight, then the overwrite check, then live reads, candidate, fix map, stub, prompt and worker registration.
  - Link candidate: `candidate_parts` needs link reports, every one with first line `Status: complete`, and `plan/link-dependencies.tsv`. Each failure exits 1 (`qa.py:156-180`).
  - Plan candidate: it needs `PLAN.md` and `apply-plan.tsv`, and a missing `PLAN.md` exits 1 (`qa.py:146-155`).
  - A failed preflight is `E-ITER-WORKER-STALLED`, exit 4.
  - The overwrite refusal fires only when a worker row for the stub is `started` or `filled` and `--rebuild` is absent (`state.py:640-659`).
  - The result line carries `ledger` and `round` (`iterplan.py:1983-1996`).
- **Fix map** (`iterplan.py:1921`; `qa.py:191-210`).
  - It is written only from round 2.
  - It has one `applied` line per `open` or `regressed` row whose `<target>:L<n>` appears in the `source` of a ruling in force.
  - The `revise` arguments match `ledger_cmd.py:36-61`.
- **Cap check** (`qa.py:120-140`).
  - It fires at three rounds or last decision ESCALATE, with `E-ITER-REVIEW-CAP`, exit 5 and a DECISION NEEDED line.
  - The line names the blocking rows with status `open`, `regressed` or `resolved_check`, or says none is open.
  - It runs before the staleness check.
  - `ledger.py:119-122` sets ESCALATE at the cap, and `ledger.py:336-374` produces `resolved_check`.
- **Replacement and stall.**
  - `reset_wave` abandons the first worker row and `register_worker` adds a new id (`workers.py:619-633`, `workers.py:304-431`).
  - A `replaced` row makes `register_worker` stop with `E-ITER-WORKER-STALLED`, after `prepare qa` has already rewritten the candidate, live files, stub and prompt (`workers.py:371-374`).
  - `check qa` stalls when `worker_ids_for` returns two or more ids, in any state, and ignores `replaced` rows (`iterplan.py:2055-2060`).
  - With one id it exits 1.
  - After `--take-over` (rows go to `abandoned`) and a restart, there are two ids, so the first failed `check qa` stalls.
  - On the cards path, `failed_jobs_stall` looks only for `replaced` rows, which a take-over restart does not create (`workers.py:389-393`, `workers.py:599-616`).
- **`check qa` early refusals** (`iterplan.py:2019-2044`): no round recorded, stub or candidate missing, loop hash changed. All three exit 1.
- **`check qa` report refusals** (`review.py:19-222`).
  - Every item in the list matches the code.
  - The ones I checked individually: fill marker, heading in any level and case, fenced `findings-v1` block and its closing, JSON and JSON-object lines, id charset and duplicate, severity, `blocking`, category, non-blocking strict category, `anchor`/`anchor2` rules, `prior` rules, candidate and plan hash, status first line.
  - Only a passing report is flipped (`iterplan.py:2073-2081`).
- **Merge and verdict.**
  - The `merge` options and `qa=<path>` reviewer id match `merge_cmd.py:21-70` and `merge_cmd.py:85-98`.
  - `ledger verdict` exits 0 for PASS (`ledger_cmd.py:13`).
- **Row strictness** (`review.py:24-30`, `review.py:233-264`).
  - The strictest member wins, using the order safety, data-loss, missing-requirement, `unreadable`, `other`.
  - Every `unreadable` cause listed in the text is real.
  - A row that is not `other` must be resolved and cannot be accepted (`review.py:267-268`, `review.py:365-386`).
- **Loop states** (`review.py:294-320`).
  - PASS with nothing strict unresolved and an unchanged candidate (plus plan hash for `plan`) gives `pass`, or `accepted-at-cap` if any row is deferred.
  - The staleness test runs only when the last verdict is PASS.
  - A strict row stays blocking even when deferred, because only `resolved` clears it.
- **Loop hash** (`qa.py:89-103`; `state.py:296-317`).
  - Links uses the config slice up to wave 4 plus `keys.tsv`, `issues.tsv`, `parents.tsv` and `blocked-by.tsv`.
  - Plan uses the config slice up to wave 10 (`PLAN_CONFIG_WAVE`) plus `live/plan-facts.tsv` and `keys.tsv`.
  - Rulings and rebuilt plan files are not in the hash, so a ruling keeps the ledger.
- **`brief` and `ruling approve`.**
  - The check order matches the text (`iterplan.py:2123-2164`, `iterplan.py:2242-2308`).
  - `refuse_while_blocking` names rows as `<target>:<lid> (<category>, <status>)` with `E-ITER-REVIEW-CAP`, exit 5 (`review.py:399-411`).
  - `brief` lists only open Decision rows of the plan review, in the form `accept-findings plan:<id>` (`brief.py:272-281`).
  - The token grammar accepts `links:` and `plan:` tokens (`brief.py:451`, `brief.py:499-513`).
  - The token conditions match `review.py:365-386`.
  - With the plan review in state `escalate`, `ruling approve` refuses `E-ITER-REVIEW-STALE` unless every open Decision row is named. States `pass` and `accepted-at-cap` need no token (`iterplan.py:2295-2308`).
  - `brief`'s state refusals (`iterplan.py:2147-2164`) match the text.
- **Defer and `apply --approved`.**
  - `ledger defer` has no category check (`ledger.py:385-395`).
  - `ruling approve` writes only `approvals.tsv` and defers nothing.
  - `apply --approved` reaches `refuse_while_blocking` through `check_approved` (`apply.py:85`; `iterplan.py:2390`).
- **Ends when** (`state.py:809-847`).
  - Wave 4 passes, or has no ledger when `slices.tsv` is absent. The no-pairs shortcut needs no slices file.
  - Wave 9 is `ledger_gate(plan)`, which is true for `pass` or `accepted-at-cap` (`review.py:323-326`).
  - The ledger check does not read approvals.
- `refs/cards.md` does have a section `## The worker loop` (`refs/cards.md:11`).

## Not read or not verified

- I did not open `tables.py`, `keys.py` or `rulings.py` in full. I read only the `rulings.read_effective` entry point, so I did not check what makes a ruling "in force". I read only the parts of `live.py` that `qa.py` and `plan_stale` call (`reads_in_order`, `stale_reason`).
- I did not read `refs/approve.md`, `refs/links.md` or the body of `refs/cards.md`, so the cross-references and the "other conditions in `refs/links.md`" are unchecked.
- I did not verify what "gates G5 and G10" mean beyond the `ledger_gate` docstring and the gate column in `SKILL.md`.
- Step 3 says "Start one `iterplan-worker` on the prompt". `prepare qa` has already registered the worker, so I assume this means launching the agent. If it meant running `worker --id ... --prompt ...`, that would register a replacement (`workers.py:383-393`). I could not tell which from the code.
- The `superclaude review` engine is outside the listed files. I read it only for `merge` options, `verdict` exit codes, `defer`, `revise` and the ESCALATE decision.

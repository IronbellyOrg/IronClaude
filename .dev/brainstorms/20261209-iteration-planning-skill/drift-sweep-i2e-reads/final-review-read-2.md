sha256 of the file the reader was given: 67a55391c985ba64437e6be557080afc1ec1a6665f3497e87e57807b34d35dce
reader prompt: ./artifacts/reader-prompts/final-review-read-2.md

**Read of `refs/review.md` against the code**

I read every sentence of the text against the whole function it names. I found no sentence that states a condition the code does not enforce. I found one omission (O), and no case where the text reads as the complete rule while omitting a condition. There are also three wording notes.

## Disagreements

**A (text states something wrong): none.**

**O1 (omission): `prepare qa` can also stop with `E-ITER-OVERWRITE-REFUSED` because an installed file changed. Not COMPLETE-CLAIMING.**
- Text, step 1: "…it runs the guard preflight (a failure is `E-ITER-WORKER-STALLED`, exit 4), then the overwrite check below… A round stub a worker started is refused with `E-ITER-OVERWRITE-REFUSED` unless `--rebuild` is given."
- Text, step 3: the installed-file cause of `E-ITER-OVERWRITE-REFUSED` is attached only to `worker --end-check`.
- Code: `iterplan.py:1963-1965` (`_qa_round`) calls `workers.reset_wave` and then `workers.start_wave` on every `prepare qa` where the wave already holds a worker row.
  - `reset_wave` drops the wave's start record (`workers.py:631-633`).
  - `start_wave` then runs `state.check_install` (`workers.py:256-259`) before it records the install again.
  - `check_install` (`state.py:687-705`) compares the installed skill, agent, guard and config hashes with the recorded baseline.
  - On a difference it writes `state["stopped"]`, appends a `STOP` line to `record.md`, and raises `E-ITER-OVERWRITE-REFUSED` (exit 4). After that, every later verb refuses (`refuse_if_stopped`, `state.py:716`).
- So a round 2 `prepare qa`, or a second `prepare qa` for the same round, can stop the whole run for this reason.
  - This happens after the live files, candidate, stub and prompt are already rewritten.
  - It is not in the text's ordered list of `prepare qa` refusals.

## Notes (wording only)

- **N1.** Step 1 says `prepare qa` "refuses… `E-ITER-OVERWRITE-REFUSED`" for a stub "a worker started". The code (`state.worker_started`, `state.py:640-647`) counts rows in state `started` or `filled`. That is correct, and the text's later "when a worker started the stub" is consistent.
- **N2.** Cap-wait paragraph: "`ruling approve` also refuses with `E-ITER-REVIEW-STALE` unless every open Decision row of the plan review is named."
  - The code (`iterplan.py:2300-2308`) also requires that at least one open Decision row exists. With none, it refuses with the same code.
  - The next sentence ("ended without a Decision row to accept") covers that case, so a reader acting on the whole paragraph is not misled.
- **N3.** Step 4, "a claim that is empty or longer than…": `review.py:126-131` also refuses a claim that is not a string or is only whitespace. The message says "one line", but no newline test exists for claims. No condition a reader would act on changes.

## What held (compared and equal)

**Opening, plan staleness, step 1 (`prepare qa`)**
- **Waves and rounds:** target-to-wave map is `links`=4 and `plan`=9 (`qa.py:26`). The cap is 3 rounds (`qa.py:27`, `merge_cmd.py:64-70`). The driver only reads the ledger (`qa.py:5-6`, `iterplan.py:1873-1874`).
- **Plan staleness (`qa.plan_stale`, `qa.py:62-81`):** it takes the last `plan-writes` receipt with status ok. It refuses on a missing receipt or a missing `apply-plan.tsv`.
  - It refuses when any hashed input changed. `plan_writes` records `plan/map.json`, `rulings.tsv` and `live/<newest>` as its inputs (`iterplan.py:1836-1840`).
  - It refuses when there is no live read, when the newest read is not the one `plan-writes` read, or when `apply-plan.tsv` differs from the recorded output hash.
  - It maps to `E-ITER-LIVE-STALE`, exit 4 (`iterplan.py:1902-1910`).
- **Order of checks in `_qa_round`:** loop hash, cap check, plan staleness, candidate parts, preflight (`stalled`, exit 4), `check_overwrite`, live reads, candidate, fix map from round 2, stub, prompt, then reset, start and register. That is the text's order and its "cap check runs before the plan staleness check".
- **Candidate parts:**
  - For `links` the code needs at least one `plan/links/links-*.md`. Every report must have `Status: complete` as its first line. `plan/link-dependencies.tsv` must exist. All three failures are exit 1 (`qa.py:156-180`).
  - For `plan` the code needs `PLAN.md` and `apply-plan.tsv`. A missing `PLAN.md` is exit 1 once staleness has passed.
- **Result line:** it carries `ledger=` and `round=` (`iterplan.py:1983-1995`, printed as `key=value` at line 270).
- **Fix map:** from round 2, one `applied` line for each ledger row that is open or regressed and whose `<target>:L<n>` appears in the `source` of an effective ruling (`qa.fix_lines`, `qa.py:191-210`).
- **Cap check:** `check_cap` (`qa.py:120-140`) refuses at three rounds or last decision `ESCALATE`, with `E-ITER-REVIEW-CAP`, exit 5, and one `DECISION NEEDED:` line naming the rows still open or "nothing blocking open". "Open" there means `open`, `regressed` or `resolved_check` (`qa.py:111-117`).

**Steps 2 and 5 (ledger verbs)**
- **`ledger revise`:** its options and the `--old` hash check against the last round's candidate hash match the text (`ledger_cmd.py:36-71`, `ledger.py:344-349`). The status it gives a fixed row is `resolved_check`.
- **`review merge` and `ledger verdict`:** the `--report <id>=<path>` form, the `--out` option and the exit codes 0/10/11 match (`merge_cmd.py:43-48`, `ledger_cmd.py:13`, `109`).
- **`ledger defer`:** it takes `--ledger --lid --reason`, and the ledger engine does not check the row's category (`ledger.py:385-395`).

**Step 3 (workers and replacements)**
- **Reset on every `prepare qa`:** it abandons every `started` or `filled` row of the wave when the wave has any worker row (`iterplan.py:1963-1964`, `workers.py:619-633`). That includes link slice workers, which are wave 4 (`iterplan.py:1353-1355`). It drops the start record, and `start_wave` records it again.
- **Replacement ids and the `replaced` stop:** the new worker id is `…-r<count of earlier ids>` (`iterplan.py:1942-1943`). A `replaced` row on the stub stops `register_worker` with `E-ITER-WORKER-STALLED` (`workers.py:371-374`), after the files are rewritten.
- **`worker --end-check`:** it stalls only when a `replaced` row exists for the failed stub (`workers.py:589-596`), otherwise exit 1 (`iterplan.py:853-868`). It stops with exit 4 for the whole-wave reasons (`workers.py:481-482`, `500-509`, `522-536`).
- **`check qa` stall rule:** it stalls whenever two or more worker ids have ever held the stub, in any state, and never looks for a `replaced` row (`iterplan.py:2055-2060`, `workers.worker_ids_for`).
- **Cards-path contrast:** after `--take-over`, rows become `abandoned`, not `replaced` (`workers.py:614`). A restart does not use up the one replacement, so the cards-path contrast holds.

**Step 4 (`check qa`)**
- **Exit 1 refusals:** exit 1 for no round, missing stub or candidate, and a changed loop hash (`iterplan.py:2019-2044`).
- **Report checks, all matched** (`review.py:105-142`, `152-197`, `209-222`, `iterplan.py:2051-2053`):
  - fill marker; heading at levels 1-6 in any case; fenced `findings-v1` block present and closed;
  - non-JSON line; non-object line; id format and length (the 16-character cap is in the code, which the text defers to); duplicate id;
  - severity set; `blocking` boolean; category set; non-blocking strict category;
  - claim length (300); anchor and anchor2 (one line, 12 to 200 characters, copied from the candidate, and anchor2 skipped when null);
  - `prior` line cases;
  - recorded candidate hash, and the plan hash for `plan`; status first line.
- **Flip:** only a passing report is flipped to `Status: complete`.

**Counting rows and the review gates**
- **Strictest category:** `member_category` and `strictest` (`review.py:233-264`) match every listed way a member becomes `unreadable`, and the ranking. A row with no members counts at its stored category.
- **Loop states:** `loop_state` (`review.py:294-320`) matches "PASS, nothing strict unresolved, candidate and plan hash unchanged", and "a deferred row means accepted at the cap, never shown as PASS" (`status_word`, `review.py:332-335`). Deferred strict rows still count as unresolved.
- **Wave 4 and wave 9 endings:** `ends_4` (`state.py:809-827`) and `ends_9` (`state.py:846-847`) match "Ends when". Without `slices.tsv`, wave 4 needs no ledger. The ledger check does not read the approval.
- **New ledger:** the loop hash (`qa.py:89-99`) is the config slice up to wave 4 for `links` or wave 10 for `plan` (`state.PLAN_CONFIG_WAVE`, `state.py:317`), plus the facts files. Rulings are not in it.

**Cap wait: `brief` and `ruling approve`**
- **Check order in `brief` and `ruling approve`:**
  - `brief`: map exists (exit 1), live and plan staleness (`E-ITER-LIVE-STALE`, 4), `refuse_while_blocking` (`E-ITER-REVIEW-CAP`, 5), then the review-state test (`E-ITER-REVIEW-STALE`, 4) (`iterplan.py:2127-2164`).
  - `ruling approve`: approver, relayed name, `--at`, line format, run, plan code, staleness, token checks (`E-ITER-APPROVAL-REFUSED`, 4), `refuse_while_blocking`, state test, brief plan code (`iterplan.py:2243-2319`).
- **Strict-row refusal wording:** `refuse_while_blocking` lists rows as `<target>:<lid> (<category>, <status>)`, exit 5 (`review.py:399-411`). Its rows come from both targets.
- **Token rules:** the token must name an existing row that is open or regressed, blocking and `other`, in a review whose state is `escalate` (`review.py:365-386`), which gives `E-ITER-APPROVAL-REFUSED`. The token format allows `links:` and `plan:` (`brief.py:451`), and `brief` lists only plan rows (`brief.py:272-281`).
- **Stale test and plan-code checks:** the stale test only applies when the last verdict is PASS (`review.py:312-319`). `ruling approve` compares the plan code of the line and of `approval-brief.md`, and `brief` has no such check.
- **`apply --approved`:** it calls `refuse_while_blocking` (`apply.py:85`). `publish-prep` does not call it, and the text correctly names only the three verbs.

## Not verified / not read

- **`refs/` pages:** I did not open `refs/cards.md`, `refs/approve.md` or `refs/links.md`. The text's pointers to them (the section named `The worker loop`, "other conditions in `refs/links.md`", gates G5 and G10) are not checked.
- **Reviewer prompt and stub templates:** I did not read `templates/qa-report.md`, `prompts/prompt-qa.md` or the qa-checks lists.
- **Helper functions:** I read `fnd.parse_fixmap` but did not read `fnd.annotate`, `fnd.cluster` or the other helpers in `cli/review/findings.py`. I did not read `panel.py` or `panel_cmd.py`, which the review verbs here do not call. The text's "the ledger file itself keeps the first member's category" rests on `ledger.py:222`, where the row takes `first["category"]`. I did not check how `annotate` sets that category.
- **Other `lib/` files:** `tables.py`, `keys.py` and `rulings.py` were read only where a text sentence touched them (`rulings.read_effective` only as far as its definition).
- **Dispatcher:** I did not read the part of `iterplan.py` that turns a raised `StateError` into the printed result line and exit code. I took `E-ITER-WORKER-STALLED`, exit 4, from the `StateError` constructor (`workers.py:47-48`).
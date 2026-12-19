sha256 of the file the reader was given: 074b138d46d303c7806a3a50420f9662c464f5b4907353d857fa4548a63be600
reader prompt: ./artifacts/reader-prompts/review-read-1.md

**Disagreements (A and O)**

I found no A defects and one O defect.

O1. Wave 4 end condition.
- Text, line 23: "Wave 4: the links ledger passes (state `pass` or `accepted-at-cap`, and the other conditions in `refs/links.md`)".
- Code: `state.py:812-816` ends wave 4 with no ledger at all. That happens when `no-pairs` is in the record and `plan/links/slices.tsv` is absent. `state.py:825` consults `ledger_gate(run, "links")` only if `slices.tsv` exists.
- So the ledger condition is itself conditional, not just one of several. The phrase "and the other conditions in `refs/links.md`" partly hedges this. The ledger clause still reads as unconditional, so I'm marking it COMPLETE-CLAIMING (minor, because of the hedge).

**Notes (N)**

N1. Line 10, "a claim that is empty or longer than the claim length".
- `review.py:126-131` also refuses a claim that is missing, not a string, or only whitespace.

N2. Line 13, "counts a row at the strictest category among its members' reports".
- `review.py:261-263` falls back to the row's own stored category when the row has no members.

N3. Line 23, "the plan is unchanged since that round".
- `review.py:276-291` (`subject_current`) compares the rebuilt candidate text (PLAN.md plus apply-plan.tsv) with the last round's `doc_sha256`. For the plan it also compares the stub's Plan hash with `state.plan_hash`.
- The root PLAN.md is not in `plan_hash` (`state.py:261, 340-367`), so the text check is a separate condition.
- Line 13 states this correctly ("the candidate is unchanged (for the plan, its plan hash too)"). Line 23 is the shorter form.

N4. Line 7, "for `plan` it needs `PLAN.md` and `apply-plan.tsv`".
- The "exit 1 otherwise" sits inside the links clause. For the plan, a missing PLAN.md also gives exit 1 (`qa.py:146-155`).
- A missing `apply-plan.tsv` never reaches that check. `iterplan.py:1902-1910` runs `plan_stale` first and exits 4 with `E-ITER-LIVE-STALE`. Line 5 already says this.

**What held**

I read the whole of each function the text names.

Line 3
- Wave 4 for links, wave 9 for plan, at most 3 rounds (`qa.py:26-27`).
- The driver only reads the ledger (`qa.py:106`).

Line 5, the plan-writes staleness refusal (`qa.py:62-81`, `iterplan.py:1902-1910`)
- It refuses with `E-ITER-LIVE-STALE` and exit 4.
- It refuses when there is no ok `plan-writes` receipt, or `apply-plan.tsv` is missing or was hand-edited, or a file the last ok `plan-writes` read has changed.
- It refuses when there is no live read, or the newest live read is not the one `plan-writes` read.
- `plan-writes` records the map, the rulings and the live read as its inputs (`iterplan.py:1836-1840`).

Line 7, `prepare qa` (`qa.py:144-180`, `iterplan.py:1896-1996`)
- The links preconditions match: reports must read `Status: complete`, `link-dependencies.tsv` must exist, no reports at all is refused, all with exit 1.
- The order of checks matches: cap, plan staleness, candidate parts, preflight (`E-ITER-WORKER-STALLED`, exit 4), overwrite check.
- The overwrite check refuses a stub a worker started with `E-ITER-OVERWRITE-REFUSED` unless `--rebuild` is given (`state.py:650-659`).
- Live reads go to `qa/live/<target>/`.
- The candidate, stub, prompt and one registered reviewer are written as stated. The result line carries `ledger` and `round`.
- The fix map is written from round 2. It holds one `applied` line per open or regressed row named as `<target>:L<n>` in the source of an effective ruling (`qa.py:191-210`, `rulings.py:82-101`).
- The cap refusal is exit 5 with `E-ITER-REVIEW-CAP`, on three rounds or a last decision of ESCALATE, and runs before the staleness check (`qa.py:120-140`).

Line 8 and line 11, the engine commands
- The `ledger revise` options `--ledger`, `--old`, `--new` and `--fixmap` exist (`ledger_cmd.py:36-56`).
- The `merge` options `--ledger`, `--doc`, `--round`, `--report` and `--out` exist, with a default cap of 3 (`merge_cmd.py:21-70`).
- `ledger verdict` exits 0 for PASS (`ledger_cmd.py:13, 102`).
- I read these outside the file list, only to confirm the option names and exit codes.

Line 9, the two stalled tests
- A replacement is a second worker id on the same stub (`workers.py:304-431`).
- `prepare qa --rebuild` abandons the earlier rows and registers a new id with a new prompt name (`iterplan.py:1942-1975`, `workers.py:619-633`).
- `worker --end-check` stalls only when a `replaced` row exists for the stub, otherwise exit 1 (`workers.py:589-596`, `iterplan.py:851-868`).
- `check qa` stalls whenever `worker_ids_for` returns 2 or more ids in any state (`iterplan.py:2055-2060`, `workers.py:636-642`). With one id it exits 1.
- After `--take-over` the rows are `abandoned`, not `replaced` (`workers.py:599-616`). So a restart does not use up the one replacement on the cards path.

Line 10, `check qa`
- The exit-1 refusals match: no round, stub or candidate missing, loop hash changed (`iterplan.py:2019-2044`).
- The report checks match, each in `review.py`:
  - fill marker (line 31);
  - heading at any level, any case (line 32);
  - fenced `findings-v1` block, closed (lines 38-98);
  - JSON line and JSON-object checks;
  - id pattern with the 16-character limit, and id used twice (lines 108-114);
  - severity, `blocking` boolean, category, and always-blocking categories (lines 116-125);
  - claim limit of 300 (lines 126-131);
  - anchor and `anchor2` (one line, 12 to 200 characters, copied from the candidate, `anchor2` only when not None) (lines 132-141);
  - prior line checks (lines 174-196);
  - candidate hash and plan hash (lines 209-222);
  - status line (`iterplan.py:2052`).
- Only a passing report is flipped to `Status: complete` (`iterplan.py:2073-2081`).

Line 13, row counting
- The `unreadable` cases match (`review.py:233-256`): missing round or reviewer entry, missing report, hash differs, finding no longer in the report, category not one of the four.
- Ranking: `unreadable` is 3, below safety, data-loss and missing-requirement (0, 1, 2) (`review.py:24-30`).
- Strict rows count as unresolved while their status is not `resolved`, deferred included (`review.py:305-309`).
- `pass` versus `accepted-at-cap`, with PASS never shown for an accepted-at-cap ledger (`review.py:312-335`).

Line 15, the loop hash
- Rulings and plan files are not in the loop hash (`qa.py:89-99`).
- It uses the config slice up to wave 4 for links and wave 10 for plan (`state.py:317`).
- The facts files are:
  - plan: `live/plan-facts.tsv` and `keys.tsv`;
  - links: `keys`, `issues`, `parents` and `blocked-by`.
- The ledger name comes from the hash (`qa.py:102`).

Line 19, the cap wait
- The wait line names the lids of blocking rows with status `open`, `regressed` or `resolved_check`, or says none is open (`qa.py:111-139`).
- `ledger revise` gives `resolved_check` after a fix (`ledger.py:363-371`).
- `brief` check order matches: map, live and plan staleness, `refuse_while_blocking` (`iterplan.py:2127-2146`).
- `ruling approve` check order matches: approver, relayed name, `--at`, line format, run, plan code, staleness, token problems, `refuse_while_blocking` (`iterplan.py:2244-2294`).
- `refuse_while_blocking` raises `E-ITER-REVIEW-CAP` with exit 5. It names each row as `<target>:<id> (<category>, <status>)` (`review.py:399-411`).
- `brief` lists only the open Decision rows of the plan review, as `accept-findings plan:<id>` (`brief.py:272-281`).
- The `TOKEN` pattern accepts `links:` and `plan:` (`brief.py:451`).
- Token acceptance rules match: row exists, status open or regressed, blocking, not strict, target in state `escalate` (`review.py:365-386`).
- The `E-ITER-REVIEW-STALE` conditions match, with exit 4: the state test, the "every open Decision row named" test, and `pass`/`accepted-at-cap` needing no token (`iterplan.py:2147-2164, 2295-2308`).
- The stale test applies only to a PASS verdict with no strict rows (`review.py:312-319`).
- A blocked plan review gives the CAP error first, because `refuse_while_blocking` runs before the state test in both verbs.
- `ledger defer` has `--ledger`, `--lid` and `--reason` and does not check the category (`ledger.py:385-395`).
- `apply --approved` refuses through `refuse_while_blocking` (`apply.py:85`).

Line 23
- Wave 9 ends on `ledger_gate`, which is state `pass` or `accepted-at-cap` (`state.py:846-847`, `review.py:323-326`).
- Nothing else ends it, so an answered wait alone does not.

**Not verified**

- I did not verify the tags "gates G5 and G10". The only code mention is the `ledger_gate` docstring (`review.py:324`), and I found no mapping from wave to gate.
- I did not open `refs/cards.md`, `refs/links.md` or `refs/approve.md`. The text only points to them, so I could not check that `The worker loop` section or the replacement start exists as described.
- I did not read the claim that `ledger revise` and `ledger defer` "keep the first member's category" beyond the engine lines above. The first-member rule is stated only in `review.py` docstrings, and I did not trace the engine's merge code for it.
- I did not read `tables.py`, `keys.py` or `brief.py` in full. The text makes no claim about them beyond the functions I read.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/`:
- `skills/sc-iteration-plan-protocol/refs/review.md`
- `skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/review.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/qa.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/workers.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/live.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/state.py` (partial)
- `skills/sc-iteration-plan-protocol/scripts/lib/brief.py` (partial)
- `skills/sc-iteration-plan-protocol/scripts/lib/rulings.py` (partial)
- `skills/sc-iteration-plan-protocol/scripts/lib/apply.py` (partial)
- `cli/review/ledger.py` (partial)
- `cli/review/ledger_cmd.py` (partial)
- `cli/review/merge_cmd.py` (partial)

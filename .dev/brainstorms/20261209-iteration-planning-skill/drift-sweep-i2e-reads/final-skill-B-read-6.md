sha256 of the file the reader was given: SKILL.md e1b47fe378106998365015a9e86a8714cff34e946a676a26c4e9cc120527c720; error-codes.json 871630055dc5b876a47a6834de146b5c50f8ca873b7f16b9de27559193e607cb
reader prompt: ./artifacts/reader-prompts/final-skill-B-read-6.md

READ RESULT, region B round 6 (rows 20 to 38 of the error table in SKILL.md, plus the 19 matching entries in data/error-codes.json). Read-only; I opened no .dev/, tests/ or design file.

DISAGREEMENTS (A and O): none found. Every sentence I could check against the code matched.

NOTES (N, wording only):

N1. E-ITER-CYCLE and E-ITER-THEME-TOO-LARGE, "`check buckets` finds a cycle ..." / "finds a theme ... that holds more issues".
- Code: scripts/iterplan.py:1195-1198 sets the ITERPLAN line's `code=` from the first problem that starts with E-ITER- only. In scripts/lib/themes.py:224-226 the too-large problem is added before the cycle problem (themes.py:300-304).
- A file with both defects prints `code=E-ITER-THEME-TOO-LARGE`. The cycle shows only in the errors list. Both rows still hold as written, because they say what the check finds, not what the line prints.

N2. E-ITER-LIVE-STALE, "(also in `prepare qa --target plan`, wave 9)".
- The clause sits right after "a newer live read is not among the files `plan-writes` read".
- scripts/iterplan.py:1903 calls only qa.plan_stale (lib/qa.py:62-81) in that verb, not live.stale_reason (lib/live.py:416-428).
- So in `prepare qa --target plan` only the plan-stale conditions apply: missing or edited apply-plan.tsv, or an input hash that changed, which includes the map and the rulings. "There is no live read" and "map or rulings changed after the newest live read" there come out only as qa.PLAN_STALE. The reading "this verb also raises the code for the conditions before the bracket" is slightly looser than the code, but it changes nothing a reader would act on.

WHAT HELD (compared, no disagreement):

E-ITER-WORKER-STALLED
- Wave column.
  - Prepare, prepare merge, pairs and prepare qa call workers.preflight at iterplan.py:938, 1126, 1275 and 1912. Their start_wave calls are for waves 2, 3, 4 and 4/9.
  - `check qa` raises it at iterplan.py:2056-2060 on `len(worker_ids_for) >= 2` when the report has problems.
  - `brief` reaches workers.preflight only through brief.models_text (brief.py:114). There only the no-HOME case raises: other preflight causes just return no agent, so "preflight refused" does not apply to brief, which the text does not claim.
  - `worker --end-check` raises with no start record at workers.py:480-481 for any wave number.
  - `--take-over` raises with no HOME via abandon_started -> pointer_dir -> home_dir.
- When column.
  - failed_jobs_stall (workers.py:589-596) matches a `replaced` row for the stub, and is called only from `worker --end-check` (iterplan.py:854).
  - A replaced stub raises at register_worker (workers.py:371-374).
  - The preflight refusals raise at workers.py:251-252.
  - No HOME raises at workers.py:51-57.
  - start_wave comes first in every start path, so register_worker's own "no start record" raise cannot be reached.
- Exit 4 (workers.py:48).

E-ITER-CYCLE
- Edge kinds are ORDER_KINDS = hard, partial, completion, planned-order (themes.py:34-39, 177); conditional and after-state edges are not followed.
- Wave 3, exit 1 (iterplan.py:1190-1199).

E-ITER-THEME-TOO-LARGE
- Per `### Theme:` block, strictly more than link_slice_size (themes.py:224). A part `<name>/<n>` is its own block.
- thresholds.json holds link_slice_size = 24.

E-ITER-REVIEW-CAP
- qa.check_cap (qa.py:120-140) raises on `len(rounds) >= cap_reviews` (default 3) or last decision ESCALATE. The cap is taken from the ledger (ledger.py:64, 587), and ESCALATE comes from ledger.py:122. Exit 5.
- review.refuse_while_blocking (review.py:399-411) raises while any row that counts at safety, data-loss, missing-requirement or unreadable has a status other than resolved. The three callers are `brief`, `ruling approve` and `apply --approved`, in that order (iterplan.py:2144, 2294; apply.py:85). Exit 5, wait.

E-ITER-NO-OWNER
- Raised at iterplan.py:1549-1560 when assignment.assign finds a selected story with no candidate (assignment.py:205-207). Wave 6, exit 1.

E-ITER-ROUTE-MISSING, E-ITER-HAND-EDIT, E-ITER-HAND-EDIT-UNVERIFIED
- Grep over all of src/superclaude finds these codes only in error-codes.json, SKILL.md and refs/map.md. No raise site, so "(no code raises it in this version)" holds.

E-ITER-LIVE-DRIFT
- live.drift (live.py:125-145) compares each key with plan-facts.tsv, or with the snapshot projection on the first read (iterplan.py:1758-1764).
- "Not in the earlier read" is skipped for keys in iteration_moves.
- "Opened since the snapshot" is the open in-scope keys not in keys.tsv (live.py:255-262).
- The key set is planned_keys (live.py:39-58): move-ruling keys, map or selection stories, and open issues with a `left` assignee.
- A key that left the plan keeps its last row (live.py:384-388).
- `live` exits 1.

E-ITER-LIVE-STALE
- Raise sites, all exit 4: `live --require-fresh` and `plan-writes` (stale_reason), `prepare qa --target plan`, `brief`, `ruling approve`, and `apply --approved`.
- "No live read" and "map or rulings changed after the newest read" come from live.py:416-428.
- Apply-plan conditions come from qa.py:62-81, and the plan-row comparison from iterplan.py:2167-2175.
- The wave 11 condition (newest read not later than the approval) is at apply.py:73-84.
- `apply` with no apply-plan.tsv returns exit 1 with no code before any check (iterplan.py:2372-2378). A plain `apply` runs only dry_run.

E-ITER-REVIEW-STALE
- The brief states (iterplan.py:2148-2164): none, revise, stale, escalate without a Decision row. `ruling approve` also requires the open Decision rows to be a subset of the named accept-findings tokens (iterplan.py:2300-2308).

E-ITER-NOT-APPROVER
- `a.by != approver["id"]` (iterplan.py:2245). Exit 4.

E-ITER-APPROVAL-REFUSED
- Not the exact line, a bad `without` or `accept-findings` list, and extra words (brief.py:454-520); another run (iterplan.py:2268-2273); relay without a name and `--relayed-by` on chat (2249-2260); `--at` not ISO 8601 (2261-2266).
- An accept token that is not an open Decision row at the cap: review.acceptance_problems (review.py:365-386).

E-ITER-APPROVAL-STALE
- Old plan code (iterplan.py:2274-2280); approval-brief.md missing or built for another code (2309-2319); approval plan_hash differs from the current hash (apply.py:63-68).

E-ITER-NOT-APPROVED
- No row under the id (apply.py:45-57). It is checked before the plan-hash check, so the guard's two NOT-APPROVED cases (gh.py:673-678) cannot occur inside an apply row. The parenthesis holds.

E-ITER-KIND-NOT-APPROVED
- apply.py:87-94 checks blocked-by and blocked-by-remove in apply-plan.tsv.
- writeplan.py builds only the 8 kinds in release-pieces.json write_order_per_story, and EXECUTED is those 8 (apply.py:292-294).
- The guard case (gh.py:679-682) cannot be reached, because filtered() (apply.py:103-114) removes dropped kinds first.

E-ITER-WRITE-FAILED
- verdict (apply.py:1037-1056) takes the last journal state of every action of the run (journal.last_states), counts failed or intent plus the count-rule problems, and returns FAILED before DRIFT.
- The failure notes in Applier: requires (a row that is failed, drift or not run) at apply.py:384-393; label missing 763; item not on board 770; iteration not on the board 780; option missing 789; read or wrapper refusal caught at 398-402; guard refusal 510-513 and 519-524; call failure and read-back 526-539, 873-895.
- The count rule is apply.py:972-1034.

E-ITER-WRITE-DRIFT
- apply.py:1050-1055, only when nothing failed, nothing is unsettled and the count rule holds.
- Already approved or unreadable: apply.py:489-499 and 702-719.
- Read-back neither planned nor old: apply.py:844-851.

E-ITER-WATCH-NOT-READY
- readycheck.check judges only stories whose approved row's last journal state is `verified` (readycheck.py:345-365); `already-correct` goes to the left list.
- Skip words come from judge(), and the blocker word is OWN_WORD for an open blocker or an unreadable blocker list (readycheck.py:192-193). The verb exits 1 (iterplan.py:2431-2442).

JSON against SKILL.md: all 19 entries match in wave, when, effect and exit. The exit values are 4 4 for WORKER-STALLED, 1 1 for CYCLE and THEME-TOO-LARGE, 5 for REVIEW-CAP, 1 for NO-OWNER and ROUTE-MISSING, 4 and 3 for HAND-EDIT and HAND-EDIT-UNVERIFIED, 1 for LIVE-DRIFT, 4 for the six stop codes LIVE-STALE through KIND-NOT-APPROVED, and 1 for WRITE-FAILED, WRITE-DRIFT and WATCH-NOT-READY.

NOT VERIFIED:
- Whether closeout.wait_line output for REVIEW-CAP (closeout.py:75-77, built from the JSON `when` and `effect`) reads as intended. I checked only how it is built.
- The "in-scope" qualifier on "an in-scope issue opened since the snapshot" beyond the code at live.py:255-262.

NOT READ:
- refs/*.md, templates, tests, and the .dev tree.
- Full bodies of intake.py, config.py, branches.py, keys.py, tables.py, render.py, planrecord.py, selection.py, mapcheck.py, cards.py, links.py, rulings.py beyond _approver, and most of writeplan.py. Also brief.py 160-255.
- review.py lines 60-250 (report parsing).
- state.py outside the lock, install and stop functions.
- ledger.py beyond the cap and decision lines.

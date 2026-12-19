sha256 of the file the reader was given: c0ea0401548c22f9c7b946a63dddcbf777a4891fc5603e7fa2df2c06cf19b72c
reader prompt: ./artifacts/reader-prompts/review-read-4.md

I found one place where the text states something the code does not do, and five wording-level notes. Nothing else disagrees.

## Disagreements (A and O)

**A-1 (low impact): plan-code check attributed to `brief`.**
- Text, line 19: "Both `brief` and `ruling approve` refuse with `E-ITER-REVIEW-STALE` (exit 4) when … went stale (… this test is made only for a review whose last verdict is PASS, so at the cap, in state `escalate`, a later change is caught only by the plan code and `plan-writes` staleness checks)".
- Code: `brief` (iterplan.py:2123-2205) has no plan-code check. It computes the current code itself (`state.plan_code(run)`, :2181 and :2198) and builds a fresh brief for it.
- What `brief` does check at that point is `live.stale_reason or qa.plan_stale` (:2134) and a re-render of `apply-plan.tsv` (:2167).
- The plan-code comparison exists only in `_approve` (:2274-2280, `E-ITER-APPROVAL-STALE`) and in `apply.check_approved` (apply.py:63).
- `qa.plan_stale` hashes only the map, the rulings, the newest live read and `apply-plan.tsv` (qa.py:62-81). A change to `PLAN.md` or a link file made after the last round, at `escalate`, is therefore not caught by `brief` at all.
- The "in both verbs" reading is wrong for `brief`.

I found no O finding that reads as the whole rule (no COMPLETE-CLAIMING omission).

## Notes (N)

- **N-1:** Lines 7 and 19 say "three rounds". The cap is `ledger.get("cap_reviews", CAP)` (qa.py:123). The code is `len(rounds) >= cap` with default 3, and the wait line prints the actual cap (qa.py:136). The text is correct for a ledger created with cap 3.
- **N-2:** Line 9 says `prepare qa --rebuild` "abandons the first reviewer's worker row". In `_qa_round` (iterplan.py:1963-1964), `workers.reset_wave` runs on every `prepare qa` once any row of that wave exists, rebuild or not. It sets every `started` or `filled` row of the whole wave to `abandoned` (workers.py:619-633). That includes earlier rounds' `filled` rows, so it is wider than "the first reviewer's row".
- **N-3:** Line 19 says "Rows of the other three categories are never deferred". `unreadable` is a fifth value that also counts as strict (review.py:23, :267). The "only for rows whose strictest category is `other`" half of the sentence already excludes it.
- **N-4:** Line 10 says "a candidate hash recorded in the stub that is missing or differs from the candidate now". The comparison is the stub's recorded hash against the hash of the file `qa/candidate-<target>-r<n>.md` on disk (review.py:214). It does not re-join the sources. A later change to a link report is caught by the loop-hash check, not by this one.
- **N-5:** Line 9 puts the `replaced`-row stall only on `prepare qa --rebuild`. `register_worker` (workers.py:371) raises it for any `prepare qa` that reaches registration with a `replaced` row on the stub. Without `--rebuild`, that happens when the stub has no `started` or `filled` row, so the overwrite check passes.
- **N-6:** The `review.py` docstrings (:6 and :400) say `publish-prep` calls `refuse_while_blocking`. In the code only `brief` (iterplan.py:2144), `ruling approve` (:2294) and `apply.check_approved` (apply.py:85) call it. The text on line 19 ("`brief`, `ruling approve` and `apply --approved`") matches the calls, so this is not a defect in the text.

## What held (compared and equal)

**Line 3**
- Worker wave 4 for `links`, 9 for `plan` (qa.py:26).
- The driver only reads the ledger.

**Line 5**
- `E-ITER-LIVE-STALE`, exit 4 (iterplan.py:1908).
- Every condition in `plan_stale` (qa.py:62-81):
  - no receipt with status ok, or `apply-plan.tsv` missing;
  - a changed file the last ok `plan-writes` read (map, rulings, live read, from `inputs` at iterplan.py:1836-1840);
  - no live read, or the newest live read not the one `plan-writes` read;
  - a hand-edited `apply-plan.tsv`, compared with `output_hashes`.

**Line 7**
- Candidate rules for `links`: no reports gives exit 1, any report not `Status: complete` gives exit 1, missing `plan/link-dependencies.tsv` gives exit 1 (qa.py:156-180).
- Candidate rules for `plan`: `PLAN.md` and `apply-plan.tsv` are the parts, and with `apply-plan.tsv` already passed by the stale check, a missing `PLAN.md` is exit 1.
- Order in `_qa_round`: cap, plan staleness, candidate parts, preflight (`E-ITER-WORKER-STALLED`, exit 4), overwrite check (iterplan.py:1901-1916).
- Overwrite refusal is `E-ITER-OVERWRITE-REFUSED` unless `--rebuild` (state.py:650-659).
- The outputs are the live files, the candidate, the stub, the prompt and one reviewer.
- The result carries `ledger` and `round`.
- The fix map is written from round 2 only, with one `applied` line per open or regressed row named as `<target>:L<n>` in the source of an effective ruling (qa.py:191-210).
- `E-ITER-REVIEW-CAP` fires when there are three rounds or the last decision is ESCALATE, exit 5, before the plan staleness check.

**Line 9**
- `end_check` raises the stall only through `failed_jobs_stall`, which needs a `replaced` row on that stub (workers.py:589-596). Otherwise `_worker` exits 1 (iterplan.py:853-868).
- The whole-wave exit-4 stops:
  - `check_install` raises `E-ITER-OVERWRITE-REFUSED` (state.py:687-705).
  - A changed or new driver-written file raises `E-ITER-OVERWRITE-REFUSED` (workers.py:511-536).
  - A missing start record raises `E-ITER-WORKER-STALLED` (workers.py:481).
- `check qa` stalls on `len(worker_ids_for) >= 2`, in any state, with no `replaced` lookup (iterplan.py:2055-2060). With one id it exits 1.
- A `--take-over` followed by a restart yields a new worker id (`abandon_started`, `register_worker`). It does not mark a row `replaced`, so the first failed `check qa` stalls, and the cards-path contrast holds.
- Stall on `--rebuild` with a `replaced` row happens at registration, after the candidate, live files, stub and prompt are rewritten.

**Line 10**
- The three exit-1 refusals.
- Every report refusal in `check_report`, `check_finding` and `stub_hash_problems`, including:
  - the fill marker, the heading at any level and any case, and the `findings-v1` fence and its closing;
  - the JSON line and JSON object checks, and the id pattern with its 16-character limit and duplicate rule;
  - the severity, `blocking`, category and always-blocking rules;
  - the claim limit of 300, and the anchor and `anchor2` rules (12 to 200 characters, one line, in the candidate);
  - the three `prior` conditions;
  - the candidate and plan hash checks, and the status line.
- Only a passing report is flipped.

**Lines 13 and 15**
- `strictest` takes the strictest member (min over `STRICTNESS`).
- The five `unreadable` causes (review.py:233-256), and its ranking below the three strict categories.
- `loop_state` and `subject_current` (candidate hash, plus plan hash for `plan`).
- Deferred rows count as unresolved; the ledger check never reads the approval.
- The loop hash:
  - `links`: config slice at wave 4 plus `keys.tsv`, `issues.tsv`, `parents.tsv` and `blocked-by.tsv`.
  - `plan`: config slice at wave 10 plus `live/plan-facts.tsv` and `keys.tsv`.
  - Rulings are not in the hash.

**Line 19**
- The wait line names the open blocking rows, with status in `open`, `regressed` or `resolved_check`, or says none is open.
- The pre-check order for `ruling approve`: approver, relay name, `--at`, line format, run, plan code, staleness, tokens, then the strict-row refusal.
- For `brief`: map exists, then staleness, then the strict-row refusal.
- The `<target>:<id> (<category>, <status>)` format.
- `brief` lists only open plan Decision rows (brief.py:272-281).
- `links:` tokens are accepted by `acceptance_problems` (review.py:365-386) and `brief.TOKEN`.
- Token rules and `E-ITER-APPROVAL-REFUSED` exit 4, raised before the strict-row check.
- The escalate rule (every open Decision row named) and the `pass` / `accepted-at-cap` no-token rule.
- The `E-ITER-REVIEW-STALE` states and messages.
- The strict-row check comes before the state check in both verbs.
- The driver counts deferred strict rows as unresolved.
- Only `brief`, `ruling approve` and `apply --approved` call `refuse_while_blocking`.

**Line 23**
- `ends_4`: `ledger_gate("links")` applies only when `slices.tsv` exists, and a run with no pairs needs no ledger (state.py:809-827).
- `ends_9` is `ledger_gate("plan")`.
- `pass` means PASS, nothing strict unresolved, nothing deferred and the subject current.
- `accepted-at-cap` is the same with at least one row deferred.

## Not verified

- **Shared review engine (`superclaude review`).** I did not read it, so I could not check these claims:
  - `merge`, `ledger verdict` and `ledger revise` argument forms, and "exit 0 is PASS";
  - that the ledger keeps the first member's category;
  - that `ledger revise` gives the status `resolved_check`;
  - that `ledger defer` does not check the category.
- **Receipt `input_hashes` / `output_hashes`.** I did not read the code that records them. I took the `inputs` and `outputs` that `plan-writes` declares (iterplan.py:1836-1841) as what `plan_stale` compares.
- **Templates and reads.** The stub and prompt templates and `data/qa-reads.json` contents.
- **Other refs.** The contents of `refs/cards.md`, `refs/approve.md` and `refs/links.md`. I checked only the code behaviour the text attributes to the cards path.
- **Other code.** `keys.py`, `tables.py` and `live.py` beyond `stale_reason` and `reads_in_order`. `rulings.py` beyond `read_effective` (its `effective()` filter, and the file's other functions, were not read).
- **Not run.** Nothing was run, as instructed.

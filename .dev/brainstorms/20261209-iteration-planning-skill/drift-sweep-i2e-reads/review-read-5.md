sha256 of the file the reader was given: 331cbd6e9c15e3b04817a3590911f47d025aca270693e29e586154c7b29bd2ae
reader prompt: ./artifacts/reader-prompts/review-read-5.md

**Disagreements (A and O)**

I found none that I could verify. Every checkable sentence in `refs/review.md` matched the code. The unchecked parts are listed at the end.

**Notes (N, wording only)**

1. Line 7 ("A round stub a worker started is refused with `E-ITER-OVERWRITE-REFUSED`"). `state.py:650-659` refuses only when the stub exists and `workers.tsv` has a `started` or `filled` row for it. The text says "started" and does not mention `filled`. This changes no action.
2. Line 9 ("after it has rewritten the candidate, the live files, the stub and the prompt"). `iterplan.py:1921-1929` also rewrites the fix map from round 2, and `iterplan.py:1960-1965` resets the wave before registration. A reader would act the same way.
3. Line 10 ("a claim that is empty or longer than the claim length"). `review.py:126-131` also refuses a non-string claim and a whitespace-only claim. The "one line" wording in the error message is not enforced (no newline test on the claim), and the text does not claim it.
4. Line 13 ("counts a row at the strictest category among its members' reports"). `review.py:261-264` falls back to the row's own category when the row has no members. The text omits this fallback.

**What held, compared and equal**

Opening and plan staleness (line 5; `qa.py:62-81`, `iterplan.py:1902-1910`):
- The plan round refuses with `E-ITER-LIVE-STALE`, exit 4.
- Each listed cause is a real test in `plan_stale`: no ok `plan-writes` receipt, missing `apply-plan.tsv`, a changed input hash, no live read or a newer one, and a hand-edited `apply-plan.tsv` (checked against the receipt's output hash).
- The inputs `plan-writes` records are `plan/map.json`, `rulings.tsv` and the newest live read (`iterplan.py:1836-1840`).

`prepare qa` (line 7; `iterplan.py:1896-1996`, `qa.py:120-187`):
- Candidate parts:
  - `links` needs link reports, all `Status: complete`, plus `plan/link-dependencies.tsv`, and refuses with exit 1 and no code when any is missing, including when there are no reports.
  - `plan` needs `PLAN.md` and `apply-plan.tsv`.
  - A missing `PLAN.md` is exit 1 once the staleness check has passed.
- Step order is cap check, plan staleness, candidate parts, preflight, then overwrite check. A preflight failure is `E-ITER-WORKER-STALLED`, exit 4.
- The `--rebuild` flag backs up the old stub.
- The result line carries `ledger` and `round`.
- Cap refusal is `E-ITER-REVIEW-CAP`, exit 5, and it runs before the plan staleness check. The cap is three rounds, or a last decision of `ESCALATE`.
- The fix map is written only from round 2. It gets one `applied` line per `open` or `regressed` row whose `<target>:L<n>` appears in the source of a ruling from `read_effective`.
- The `ledger revise` file names `qa/candidate-<target>-r<n>.md` and `qa/<target>-fixmap-<n>.md` match the code.

Worker stops (line 9; `iterplan.py:837-874`, `workers.py:304-431, 465-586, 589-642`, `iterplan.py:2055-2060`):
- A rerun of `prepare qa` resets the wave first. `reset_wave` abandons `started` and `filled` rows, then `register_worker` adds a new id.
- `register_worker` stalls when the stub already has a `replaced` row. That happens after the candidate, live files, stub and prompt are rewritten.
- `worker --end-check` stalls only when a `replaced` row exists for the failing stub. Otherwise it exits 1.
- The earlier whole-wave stops are real: `E-ITER-OVERWRITE-REFUSED` for an installed-file difference, and for a changed or new driver-written file. `E-ITER-WORKER-STALLED` fires when the wave has no start record.
- `check qa` stalls when two or more worker ids have held the stub, in any state, and never looks for a `replaced` row. One id gives exit 1.
- After `--take-over` or a rerun of `prepare qa`, a restart is a new id, so the first failed `check qa` stalls.
- `abandon_started` sets rows to `abandoned`, not `replaced`.

`check qa` (line 10; `iterplan.py:2010-2094`, `review.py:31-222`):
- Exit 1 when no round is prepared, when the stub or candidate is missing, and when the loop hash changed.
- Every refusal in the list is a real test:
  - a fill marker;
  - the heading, at levels 1-6 and in any case;
  - a missing or unclosed fenced `findings-v1` block;
  - a non-JSON or non-object line;
  - the id rule and duplicate ids;
  - severity, `blocking` as a bool, and category;
  - a non-blocking strict-category finding;
  - the claim (empty, or over 300 characters);
  - `anchor` (12-200 characters, one line, in the candidate), and `anchor2` only when present;
  - a prior line that names no row, has a bad status, or says `open`/`regressed` with no overlapping finding anchor;
  - a missing or differing candidate hash, and the plan hash for `plan`;
  - a first line that is not a status line.
- Only a passing report is flipped to `Status: complete`.

Category and state (line 13; `review.py:233-320`):
- A member counts as `unreadable` when its round or reviewer entry is missing, its report file is missing, its report hash differs, its finding is gone, or its category is not one of the four.
- `STRICTNESS` ranks `unreadable` just below the three strict categories.
- `other` rows are the only acceptable ones.
- A `PASS` with no strict row unresolved and a current subject gives `pass`, or `accepted-at-cap` when any row is `deferred`. `status_word` never prints `PASS` for `accepted-at-cap`.
- `subject_current` covers the candidate hash and, for the plan, the plan hash.

Loop hash (line 15; `qa.py:89-99`):
- The `plan` loop uses the config slice up to wave 10, `live/plan-facts.tsv` and `keys.tsv`.
- The `links` loop uses the slice up to wave 4, plus `keys.tsv`, `issues.tsv`, `parents.tsv` and `blocked-by.tsv`.
- Rulings are not in the hash.

The cap wait (line 19; `qa.py:111-139`, `review.py:365-411`, `iterplan.py:2123-2352`, `apply.py:60-95`, `brief.py:272-281, 454-520`):
- The wait line names rows that are blocking and `open`, `regressed` or `resolved_check`, or says none are open.
- The `brief` checks run in this order: a map exists, live/plan staleness, `refuse_while_blocking`, then the review-state check.
- The `ruling approve` checks run in this order: approver, `--relayed-by` rules, `--at`, line format, run, plan code (`E-ITER-APPROVAL-STALE`), live/plan staleness, token check, `refuse_while_blocking`, review state, then the `approval-brief.md` first-line plan code.
- Strict-row refusal is `E-ITER-REVIEW-CAP`, exit 5, with the `<target>:<id> (<category>, <status>)` format. It covers rows of both targets.
- A refused token is `E-ITER-APPROVAL-REFUSED`, exit 4, raised before the strict-row check. The token rules match: row exists, `open` or `regressed`, `blocking`, counts as `other`, and the target review is in state `escalate`.
- `brief` lists only open Decision rows of the plan review. `ruling approve` accepts a `links:` token.
- In state `escalate`, `ruling approve` needs every open plan Decision row named, or it gives `E-ITER-REVIEW-STALE`. States `pass` and `accepted-at-cap` need no token.
- The stale test applies only when the last verdict is `PASS` with no strict row, so `escalate` skips it.
- `brief` has no explicit plan-code check.
- `apply --approved` calls `refuse_while_blocking` (`apply.py:85`). Deferred strict rows still count as unresolved (`review.py:305-309`).

Ends when (line 23; `state.py:809-847`, `review.py:323-326`):
- Wave 4's no-pairs and no-`slices.tsv` case, and the `ledger_gate` condition when `slices.tsv` exists.
- Wave 9 `pass` versus `accepted-at-cap`, with the ledger check not reading approvals.

**What I did not verify**

- The shared review engine (`superclaude review merge`, `ledger revise`, `ledger verdict`, `ledger defer`). I did not read it. This covers:
  - that exit 0 means PASS;
  - that the `resolved_check` status comes from `revise`;
  - that the engine keeps the first member's category and does not check it on `defer`;
  - that `ESCALATE` is set at the cap, and so whether three rounds without a PASS always reach state `escalate`;
  - the `--rebuild`/`--out` argument spellings.
- The cards-path claim in line 9 (a restart after `--take-over` does not use up the one replacement). `cards.py` was not in scope. `iterplan.py` is consistent with it only through `abandoned` not being `replaced`.
- The mapping of the gate labels G5 and G10 to waves 4 and 9. Only the `ledger_gate` docstring names them.
- Whether `rulings.read_effective` matches "a ruling in force". I read only `effective()` (supersede handling).
- Which receipt writer fills `output_hashes` for `apply-plan.tsv`. The comparison itself is in `qa.py:77`.
- `keys.py`, `tables.py` and the rest of `live.py` beyond `reads_in_order`, `stale_reason` and `_digest`.
- The cross-references to `refs/links.md`, `refs/approve.md` and `refs/cards.md`.

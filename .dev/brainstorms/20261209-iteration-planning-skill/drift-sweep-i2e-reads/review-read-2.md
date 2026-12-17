sha256 of the file the reader was given: cac00203ec8734aa015409e68a3c1f2ddd90ded33501a1f690a8a1d83695f8fd
reader prompt: ./artifacts/reader-prompts/review-read-2.md

I found two disagreements (one A, one O) and four wording notes. Every other sentence I read matched the code.

## Disagreements

**1. [A] Wave 9 end condition names a rule the code does not enforce.**
- Text (line 23): "`accepted-at-cap` (every open Decision row was deferred after the approver named it)".
- Code: `ends_9` is just `ledger_gate(run, "plan")` (`state.py:846-847`). `ledger_gate` is true when `loop_state` returns `pass` or `accepted-at-cap` (`review.py:323-326`). `loop_state` returns `accepted-at-cap` when three things hold (`review.py:312-319`):
  - the last verdict is PASS;
  - no strict row is unresolved;
  - the subject is current, and any row has status `deferred`.
- Nothing there reads `approvals.tsv` or checks who named the row or when. The engine's `defer` takes only a ledger, a lid and a reason (`cli/review/ledger.py:385-395`). It sets the last verdict to PASS when no brief ids remain.
- The sentence reads as the condition, but the code gates only on the ledger status.

**2. [O] The "rebuild gives a replacement" sentence leaves out a third reviewer.**
- Text (line 9): a replacement reviewer is made "by `prepare qa --rebuild` for the same round, which abandons the first reviewer's worker row and registers a new id". The text does not say what happens once a `replaced` row exists. It does not claim completeness.
- Code:
  - `reset_wave` abandons only rows in state `started` or `filled` (`workers.py:626-627`). A `replaced` row stays as it is.
  - `register_worker` then sees a `replaced` row among the stub's earlier rows and raises `E-ITER-WORKER-STALLED` (exit 4), "already replaced once" (`workers.py:371-374`).
- So with a `replaced` row on the stub, `prepare qa --rebuild` does not register a new id. It stops with exit 4.
- By then `_qa_round` has already rewritten the candidate, the live files, the stub and the prompt. Its steps run in this order (`iterplan.py:1916-1965`): `check_overwrite`, `run_reads`, the candidate file, the fixmap, the stub, the prompt. Then `reset_wave` and `register_worker`.

## Notes (N, wording only)

- **Line 7, "exit 1 when `PLAN.md` is missing".** `plan_stale` runs before `candidate_parts` (`iterplan.py:1902-1911`). If the plan-writes receipt or `apply-plan.tsv` is stale and `PLAN.md` is also missing, the result is `E-ITER-LIVE-STALE` (exit 4), not exit 1. The same item gives the order, so a reader can work this out.
- **Line 7, "Once the ledger holds three rounds".** The cap is `ledger["cap_reviews"]`, defaulting to 3 (`qa.py:123-125`). The engine's `merge --cap` defaults to 3 (`cli/review/merge_cmd.py:64-70`).
- **Line 19, "relayed-name" check.** `_approve` runs two relay checks (`iterplan.py:2249-2260`). A relay needs `--relayed-by`, and a chat line must not carry `--relayed-by`. The text names only the first.
- **Line 23, `pass` parenthetical.** `pass` also needs no deferred row. With one, the state is `accepted-at-cap` (`review.py:319`). Both states pass the gate, and the text lists both.

## What held (compared and found equal)

**Overall shape and staleness**
- Wave numbers: `TARGET_WAVE` is links 4 and plan 9, and the cap is 3 (`qa.py:26-27`).
- The `plan_stale` conditions in line 5 (`qa.py:62-81`):
  - there is no ok `plan-writes` receipt;
  - `apply-plan.tsv` is missing;
  - a file the last ok `plan-writes` read has changed;
  - `plan-writes` read no live read at all;
  - the newest live read is not the one `plan-writes` read;
  - `apply-plan.tsv` was edited after `plan-writes` wrote it.
- The files `plan-writes` records as inputs are the map, `rulings.tsv` and the newest live read (`iterplan.py:1836-1840`).
- Exit codes (4 for `E-ITER-LIVE-STALE`).

**`prepare qa` (step 1)**
- The order of checks in `_qa_round` (`iterplan.py:1896-1916`): cap check, plan staleness, candidate parts, guard preflight (`E-ITER-WORKER-STALLED`, exit 4), then the overwrite check.
- The links candidate checks in `candidate_parts` (`qa.py:144-180`):
  - no reports gives exit 1;
  - a report whose first line is not `Status: complete` gives exit 1;
  - a missing `plan/link-dependencies.tsv` gives exit 1.
- The plan candidate is `PLAN.md` plus `apply-plan.tsv`, with a missing `PLAN.md` giving exit 1.
- `E-ITER-OVERWRITE-REFUSED` fires only when the stub exists and a worker `started` or `filled` it (`state.py:640-659`), and `--rebuild` backs it up first.
- The result line gives `ledger` and `round` (`iterplan.py:1983-1996`).
- The fixmap is written only from round 2.
- `fix_lines` takes rows with status `open` or `regressed` whose `<target>:L<n>` id appears in the source of a ruling in force (`qa.py:191-210`).
- The cap check raises `E-ITER-REVIEW-CAP`, exit 5, with a `DECISION NEEDED:` line. The line names the rows with status `open`, `regressed` or `resolved_check` that are blocking, or says none is open.

**Step 2 and worker stops (step 3)**
- Step 2's `ledger revise` flags `--ledger --old --new --fixmap` (`cli/review/ledger_cmd.py:36-60`).
- `worker --end-check` stalls only when a `replaced` row exists for the stub (`workers.py:589-596`); otherwise it exits 1.
- `check qa` stalls when a failed report's stub has two or more worker ids, in any state (`iterplan.py:2055-2060`, `workers.py:636-642`), and exits 1 with one id.
- `--take-over` marks `started` rows `abandoned`, not `replaced` (`workers.py:599-616`). A restart is therefore a new id with no `replaced` row, and the first failed `check qa` stalls.
- The same applies after `prepare qa --rebuild`.
- The cards-path contrast follows from `failed_jobs_stall` reading only `replaced` rows.

**`check qa` (step 4)**
- The three refusals before the report is read (exit 1): no round prepared, stub or candidate missing, loop hash changed (`iterplan.py:2019-2044`).
- Every report refusal in line 10 matches `check_report`, `parse_block`, `check_finding`, `stub_hash_problems` and the status-line check. That covers:
  - the fill-marker regex;
  - the heading at any level and in any case;
  - the unclosed fence;
  - bad JSON and non-object lines;
  - the id pattern and duplicate ids;
  - severity, blocking, category and the "always blocking" rule;
  - the claim and anchor length rules, with `anchor2` optional;
  - the three prior-line checks, including the anchoring test;
  - the candidate and plan hash checks, and the status line.
- Only a passing report is flipped to `Status: complete`.

**Step 5 and row counting**
- Step 5's `merge` flags (`--ledger --doc --round --report --out`) and `verdict` exit 0 for PASS.
- The strictest-member rule and the `unreadable` cases in line 13 (`review.py:233-264`):
  - a missing round or reviewer entry;
  - a missing report file;
  - a hash mismatch;
  - a finding gone from the report;
  - a category outside the four.
- The ranking `safety`, `data-loss`, `missing-requirement`, `unreadable`, `other` (`review.py:24-30`).
- A deferred strict row still counts as unresolved, because a row counts unless its status is `resolved` (`review.py:305-309`).
- The engine's `defer` does not check the category.

**Loop hash and the later verbs**
- The loop hash in line 15: config slice for wave 4 (links) or 10 (plan), plus the named facts files, with rulings left out (`qa.py:89-99`, `state.py:317`).
- `brief` check order (`iterplan.py:2123-2164`): map exists, live and plan staleness, `refuse_while_blocking`, then the review-state check.
- `_approve` check order (`iterplan.py:2242-2294`): approver, relay name, `--at`, line format, run, plan code, staleness, token checks, then `refuse_while_blocking`.
- `refuse_while_blocking` raises `E-ITER-REVIEW-CAP` naming each row as `<target>:<lid> (<category>, <status>)`, and `apply --approved` calls it (`apply.py:85`).
- `E-ITER-REVIEW-STALE` is exit 4, and its states and messages match the text.
- A `blocked` state never reaches that stop, because `refuse_while_blocking` runs first.
- The staleness test runs only on the PASS and not-blocked path.
- `acceptance_problems` matches the token rules (`review.py:365-386`).
- The escalate rule "every open Decision row named" matches (`iterplan.py:2297-2303`).
- `brief` lists only plan Decision rows (`brief.py:272-281`).
- Tokens are limited to `links` or `plan` plus `L<n>` (`brief.py:451`).

**Wave ends**
- `ends_4` matches the `slices.tsv` and no-pairs behaviour (`state.py:809-827`).
- The `defer` flags in line 19 (`--ledger --lid --reason`).

## Not verified

- The engine's rules that set the ESCALATE decision at round 3, and the `resolved_check` to `resolved` move at merge. I read only `ledger.py` around `defer`, `revise` and `verdict`, not `merge`.
- The contents of `data/qa-reads.json` and the prompt and check templates.
- `refs/links.md` ("the other conditions") and `refs/approve.md` (where `plan-writes` is described). I confirmed only that the `The worker loop` section exists in `refs/cards.md`.
- Whether the engine's default cap is always the 3 the text assumes. I saw only the `merge --cap` default.

Files read, under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/`:
- `skills/sc-iteration-plan-protocol/refs/review.md`
- `skills/sc-iteration-plan-protocol/scripts/iterplan.py` (the `prepare qa`, `check qa`, `brief`, `ruling approve`, `worker` and `live` / `plan-writes` verbs, and the run opening)
- `skills/sc-iteration-plan-protocol/scripts/lib/review.py`, `qa.py`, `workers.py`, `state.py`, `live.py`, `brief.py`, `rulings.py` (the `effective` and `_approver` parts only), `apply.py` (the `check_approved` part only)
- `cli/review/ledger_cmd.py`, `cli/review/ledger.py` (the `defer` and `verdict` parts), `cli/review/merge_cmd.py`

I did not open `keys.py` or `tables.py`, because no sentence of the text depends on them.

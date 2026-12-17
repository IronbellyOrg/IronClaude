sha256 of the file the reader was given: 66b430cc92da8a12fef2f67e8cbc7d152879755aaaaf29e6c4aec9fc669000f5
reader prompt: ./artifacts/reader-prompts/apply-read-15.md

**Disagreements (A and O)**

I found one disagreement that matters, and it is an O.

O1. Order step 6, "the newest `ready-check` is `ok` and its `ready-check.md` is newer than the journal".
- Code: `state.py:903-906` takes `latest(run, "ready-check", 11)`, the newest receipt whose wave is 11. `iterplan.py:291` gives a receipt a wave only when the call exited 0 or 1. A later `ready-check` call that ended in exit 2, 3 or 4 has wave `None` and is skipped (`state.py:536-541`). The earlier ok receipt still counts.
- What is wrong: the text reads as if the most recent `ready-check` call decides. In the code, only the newest call that exited 0 or 1 decides.
- Consumer: anyone judging whether wave 11 ended after a failed later `ready-check` call. The text says it did not end. The code says it can.
- The apply half of the same sentence is exact. "The newest `apply` receipt that records an approval id" only ever matches exit 0 or 1 receipts (`state.py:869-875`, `iterplan.py:2412`).
- Grade: Medium. No named decision rests on it, and the failed call writes no `ready-check.md`, so the older file stays.

I found no A.

**Notes (N)**

N1. Bullet 10, the quoted detail "an earlier run settled this row and the value has changed since". The code detail is that text plus "; it is not written again" (`apply.py:447`). The text quotes only the first part.

N2. Bullet 8, "an issue that closed or changed since is `skipped-closed` or `drift`". A value that changed to the planned value ends `already-correct` (`apply.py:432-433`), not `drift`.

N3. Order step 2, "`apply` with no flag is the dry run". `--approved ""` (an empty id) also runs the dry run, because the code tests `not ctx.args.approved` (`iterplan.py:2381`).

**What held (compared and equal)**

- **Bullet 7 (kinds):**
  - The eight kinds and their order match `EXECUTED` (`apply.py:284-294`).
  - A plan with a blocked-by kind is refused with `E-ITER-KIND-NOT-APPROVED`, even when the approval dropped the kind (`apply.py:88-94`).
- **Bullet 8 (live check):**
  - The `E-ITER-LIVE-STALE` rule matches `check_approved` (`apply.py:69-84`).
  - The dry run does not call `check_approved`.
  - A repeat run needs no new `live`, because `apply` changes none of the files the stale checks hash.
- **Bullet 9 (when a row is written):**
  - `decide()` matches (`apply.py:208-216`).
  - The observed-before values match `writeplan.py`: empty, `Backlog` only for Status (`writeplan.py:409`), and the login for `assignee-remove` (`writeplan.py:288-290`).
  - The two exceptions are real. A `move` ruling writes over a set Iteration (`writeplan.py:509-521`). An `assignee-remove` ruling writes over one login.
- **Bullet 10 (repeat runs), all of it:**
  - The settled-row `drift` and its detail (`apply.py:434-448`).
  - The `approved` row's read-again branch and its `already-correct` / `drift` outcomes (`apply.py:477-488`).
  - The watcher-piece exception, including the case where the story's `approved` row is dropped or switched off (`apply.py:356-358`, `693-700`, `702-719`).
  - The third-run `drift`, the exit 1 with `E-ITER-WRITE-DRIFT`, and wave 11 not ending.
  - The one `approved` row (earlier state `already-correct`) that can be written again (`apply.py:489-499` falling through to the guard).
- **Bullet 11 (the guarded `approved` write):**
  - Every guard condition matches `approved_refusals` (`gh.py:661-755`): the account, the approver role, the approval current and not dropping `approved`, rule (a) over the story's other rows, the whole-second rule (b), (c) through (g), and the first refusal journaled `failed`.
  - The wait of up to 6 tries of 0.5 seconds matches `_clock_after` (`apply.py:312-315`, `569-581`).
  - The pre-guard order matches `_approve`: closed issue, a prior-`verified` read, `drift` when the issue is approved or unreadable, inherited `restricted` or `skipped-closed` (any other required state gives `failed`), then `restricted` with no call.
- **Bullet 12 (text handling):**
  - Text from GitHub passes through `untrusted_title` in every listed file.
  - The machine columns are folded by `snapshot.cell` (`snapshot.py:57-59`).
- **Order 1 (what makes the plan stale):** the `E-ITER-LIVE-STALE` conditions match `live.stale_reason`, `live._digest` and `qa.plan_stale`. They are no live read, a changed `plan/map.json` or whole `rulings.tsv`, no ok `plan-writes`, a changed input, the newest live read not among the inputs, and a hand-edited plan. Exit 4.
- **Order 2 (how `apply` starts):**
  - The missing-plan stop: exit 1, status `failed`, no code.
  - The order of refusals: usage error, `RUN-NOT-FOUND`, lock, stopped run, overwrite (`state.py:109-192`, `650-659`). The four files `apply` writes match its `register` call.
  - `config.lock.json` is read before the missing-plan stop. A missing file or bad JSON gives `RUN-NOT-FOUND`. `ConfigError` is not a `ValueError`, so a rule failure gives `E-ITER-CONFIG-INVALID`, exit 2.
  - `facts.json` is read after `check_approved` and before `project_of`.
- **Order 3 (checks for `apply --approved`):**
  - The check order and the codes match.
  - The review rule matches `loop_state` and `refuse_while_blocking`: every status except `resolved` counts, and `other` never refuses.
  - `E-ITER-PROJECT-FIELD` is exit 2 and `E-ITER-GH-READ` is exit 3 with `TRIES = 3`.
  - A refusal writes no log, because `log()` is first called after `project_of`.
- **Order 4 (rows run in plan order):**
  - The dropped and switched-off rows are listed and not run.
  - The order of `requires` checks, the inherited states, and `failed` for anything else all match.
  - The two checks before it match (closed issue; approved since planning for a watcher piece and the `approved` row).
- **Order 5 (`ready-check`):** `blocked` is the last check (`readycheck.py:192-193`), and `own_skip_word` is `blocked`. The three left-to-a-person reasons match word for word (`readycheck.py:346-357`).
- **Order 6 (wave end):** every other condition matches `ends_11`, including the journal-file rule and the strict mtime comparison.
- **Journal states paragraph:**
  - The state list matches the schema.
  - The timeout list matches the `TIMEOUT` regex and exits 124 and 125.
  - `REFUSED` is 403 or 404.
  - The four before-call failures match `_build`.
  - The wrapper refusal ends the row `failed` before the transport is reached.
  - The read-back rules, both assignee kinds (`_landed`, `_set_rule`) and the interrupted-run handling (`resume`) all match.
- **Counts and exit codes:**
  - The count rule's target and its subtractions match `iteration_moves` and `count_rule`.
  - `verdict` matches the exit codes, including the rule that `E-ITER-WRITE-FAILED` wins.
  - The exit code covers every action ever journaled.
  - The `ready-check` exit 1 and its message match.
  - `restricted-writes.md` is written after the count rule, and the two uncaught board reads give exit 3.
  - A row-level board read is caught and the row ends `failed`.
- **Not built:** the list matches `NOT_BUILT_WAVE`, `pull --refresh` (exit 2), `pairs --new` and the `prepare qa` / `check qa` unbuilt targets (`vocabulary.json` `review_targets_unbuilt`).

**Not verified**

- The wave 12 label "publication and messages". The code only shows `publish-prep` as wave 12.
- Step 5's "the claim would refuse it" is behaviour outside these files.
- The dry run would raise `ValueError` on a blocked-by row (`apply.py:201`). `writeplan.py` never creates such rows, so I could not reach it. The text says nothing about it.
- A `facts.json` that is not valid JSON is not described in the text. It would crash rather than raise a coded error.
- I did not open `keys.py` beyond its use for ordering, and `planrecord.py` has no apply or ready-check content. I only grepped `cli/review/ledger.py` for status names (they match). I did not check `config.py` rule details, `workmap.load_inputs`, or the full text of `brief.py` and `intake.py`.
- Watcher behaviour that `readycheck.py` says it cannot reproduce.

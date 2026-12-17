sha256 of the file the reader was given: e3f7d11ae5c4d34027aeb6e021fc87e07b985a66c081dfd307d7ebbb9040ba4d
reader prompt: ./artifacts/reader-prompts/apply-read-10.md

**Result:** I found one omission (O) and no statement the code contradicts (A). Eight wording notes follow. Everything I could check against the code held, apart from the items under "not verified".

## Disagreements

**O1. A rule that reads complete but leaves out two cases.** Both are in the `approved` row's own handling (`apply.py:477-488`).
- Text line 19: "Two checks come before this one: a closed issue gives `skipped-closed`, and an issue approved since planning gives `drift` for a watcher piece and for the `approved` row". The parenthetical then gives the exception for watcher pieces only.
- Code: `_approve` (`apply.py:473-499`) runs a read-again branch first when the earlier state is `verified`. At the configured option the row is `already-correct`, not `drift` (`apply.py:480-481`). At any other value, including empty, it is `drift` with the detail "an earlier run approved this issue and the approval is not there now" (`apply.py:482-488`).
- Only after that does the generic `value != ""` drift check run (`apply.py:489-499`).
- So line 19 as written predicts `drift` for an already-approved `approved` row. The code gives `already-correct` on the first repeat.
- Line 10 states this exception correctly, but line 19 reads as the whole rule for that check.
- I would call this Medium: it is substance, not wording, and line 10 states the rule right.

**O2. "Settled" is narrower in the text than in the code, and the re-attempt of other rows is never stated.**
- Text line 10: "A row an earlier run settled is never written again." Also: "The one row that can still be written again is the `approved` row whose earlier state was `already-correct`".
- Code: only `verified` and `already-correct` block a rewrite (`apply.py:434-441`, `apply.py:477-488`). The journal docstring (`journal.py:3-4`) lists `skipped-closed`, `restricted`, `drift`, `failed` and `left-alone` as settling states too.
- A row an earlier run left `failed`, `restricted`, `skipped-closed`, or `drift` with the issue back at the plan-time value, is written again. `decide` returns `write` (`apply.py:208-216`) and `_write` runs (`apply.py:853`). Nothing in the text says this.
- The next sentence of line 10 narrows "settled" to `verified` and `already-correct`, and the "one row" sentence sits in the third-run context. Read in isolation, though, both sentences claim more than the code supports.
- I would call this Medium. It is consumer-unknown: I could not tell which reader or later step acts on it.

## Notes (N, wording only)

- **N1. Line 16, "`apply-plan.tsv` unchanged since that read".** The code checks that the file is unchanged since the last ok `plan-writes` wrote it, and that this `plan-writes` read the newest live read (`qa.py:62-81`). In the normal flow the plan file is written after the live read. The parenthetical that follows is exact.
- **N2. Line 11, "at least one whole second has passed since the trigger label was added".** The guard compares truncated whole-second counts (`gh.py:702`, `int(clock) - int(label_time) < 1`). A pass can come with under one real second elapsed. The code's own message uses the same words (`gh.py:706`).
- **N3. Line 19, "watcher piece".** The term is used without a definition in that line. `WATCHER_PIECES` is `trigger-label`, `pipeline` and `status` (`apply.py:287-291`), and line 10 names those three.
- **N4. Line 19, "read the value, journal `intent`, make one write, read it back, journal the result".** This describes only the write path. `intent` is journaled just before a call (`apply.py:514`, `apply.py:870`). Rows that settle with no call get one journal row.
- **N5. Line 25, "Each row ends in one state".** The state belongs to the action: the last journal row of each action id (`journal.py:66-68`).
- **N6. Line 12, "folded to one space".** `snapshot.cell` also strips leading and trailing whitespace (`snapshot.py:57-59`).
- **N7. Line 10, the quoted drift detail.** It is a prefix of the code's text, "...; it is not written again" (`apply.py:447`).
- **N8. Line 19, "Each other row runs in plan order".** `resume` runs first (`apply.py:1081`) and settles open `intent` rows out of order. Settled rows are then skipped (`apply.py:1083`). No write happens out of order.

## What held

- **Line 7**
  - The eight kinds equal `EXECUTED` (`apply.py:292-294`).
  - The blocked-by refusal is `E-ITER-KIND-NOT-APPROVED` (`apply.py:88-94`).
- **Line 8**
  - `apply` does not call `live`.
  - The dry run skips `check_approved` (`iterplan.py:2381-2390`).
  - The `E-ITER-LIVE-STALE` conditions are in `apply.py:69-84`.
  - A repeat needs no new `live`, because the newest read stays later than the approval.
- **Line 9**
  - `decide` writes only when the current value equals `observed before` (`apply.py:208-216`).
  - The Status `Backlog` and `assignee-remove` login cases match `writeplan.py:409` and `apply.py:187-189`.
  - The `move` ruling's `iteration` row is the other exception (`writeplan.py:509-521`).
- **Line 10, first-repeat behaviour**
  - Prior `verified` or `already-correct` gives `already-correct` at the planned value, and `drift` otherwise (`apply.py:432-467`).
  - The `approved` row's repeat read-back is `apply.py:477-488`.
  - The `approved_here` exception and its "among the rows this run runs" scope are `apply.py:356-358` and `apply.py:693-719`.
  - The third-run behaviour matches: pieces and `approved` row give `drift`, exit 1 `E-ITER-WRITE-DRIFT`, and `ends_11` fails on the failed receipt and drift rows. The `approved` row after `already-correct` has no read-only branch and can be written again.
- **Line 11, every guard condition**
  - Row states (a), the second and the label-time/clock pair (b), `approved` value (c), approver rule and owner not the writer (d), kind on (e), blocker/prereq/read (f), assignees (g), writer role, approval current and not dropping `approved` (`gh.py:661-755`).
  - The wait loop is `apply.py:569-581`.
  - The drift-before-guard rule and the first-refusal `failed` are `apply.py:489-513`.
  - The order of closed, required-row state and plan-marked `restricted` is `apply.py:407-415` and `apply.py:500-508`.
- **Line 12**
  - The `untrusted_title` routing is in `apply.py` (notes at `361-381`, `258-260`, `943`), `journal.py:39` and `readycheck.py:383`.
  - `_v` folds whitespace for the observed and desired columns (`apply.py:318-320`).
- **Line 16**
  - `live._digest` hashes the whole `rulings.tsv` and `map.json` (`live.py:349-355`, `416-428`).
  - Every `plan_stale` condition matches (`qa.py:62-81`).
- **Lines 17-18**
  - The dry-run reads and the missing-plan exit 1 with no code are in `apply.py:231-246` and `iterplan.py:2372-2378`.
  - The check order matches `apply.py:60-95` followed by `project_of` (`apply.py:948-959`).
  - `E-ITER-PROJECT-FIELD` exit 2 is `intake.py:147-192`.
  - Exit 3 for failed reads and exit 5 for the review cap are `gh.py:311-315` and `review.py:399-411`.
  - Nothing is logged or journaled before `project_of` passes (`apply.py:1066-1067`).
- **Line 19**
  - `requires` order and first-failure rule are `apply.py:384-393`.
  - Required-row states `restricted`/`skipped-closed` inherit; all else fails (`apply.py:295-296`).
  - The earlier-run-journaled-good rule holds because `states` is the whole journal (`apply.py:348`).
  - The two checks before it and the quoted "approval cannot be read" detail are `apply.py:702-719`.
- **Line 20**
  - The `judge` order and last check `blocked` are `readycheck.py:146-194` and `release-pieces.json:70`.
  - All left-to-a-person reasons are quoted exactly (`readycheck.py:344-357`).
  - Only a `verified` approved row is judged.
- **Line 21**
  - Every condition of `ends_11` matches (`state.py:858-913`). The "journal must exist unless no rows" clause is `state.py:907-910`.
  - `status --final` closes without requiring wave 11, and outcome `partial` comes from escalations (`closeout.py:222-261`, `478-490`).
- **Line 25 (journal states)**
  - The seven states match.
  - The timeout list is `apply.py:298-301` and `res.rc in (124,125)`.
  - The `403|404` rule is `apply.py:297`.
  - The four pre-call `failed` cases are `apply.py:762-795` and the label check at `732-737`.
  - A gh-wrapper refusal ends the row `failed` with the code in the detail (`apply.py:395-402`).
  - The post-call classification, `_landed`, `_response_logins`, the `assignee-add`/`assignee-remove` rules, `resume` and the `unknown`-settles-`drift` rule all match.
- **Lines 29-30**
  - The count rule matches `apply.py:972-1034` and `selection.py:80-89`, including the subtractions and their log lines.
  - The verdict and its message and precedence match `apply.py:1037-1056`.
  - `ready-check` exit 1 with the first story and its word is `iterplan.py:2431-2442`.
- **Line 31**
  - The two whole-board reads are at `apply.py:1079` and `apply.py:998`.
  - `write_restricted` runs after the count rule (`apply.py:1093`).
  - `SnapshotError` exit 3 for cut-off field values is `snapshot.py:185-192`.
  - A failed read inside a row is caught (`apply.py:395-402`).
- **Line 35**
  - `NOT_BUILT_WAVE` and `not_built` give exit 2 and the "belongs to no wave" text (`iterplan.py:110-116`, `320-338`).
  - `pull --refresh` and `pairs --new` exit 2 (`iterplan.py:672-675`, `1237-1243`).
  - The `handoffs` and `refresh` targets of `prepare qa` and `check qa` are `qa.py:55-59` and `vocabulary.json:373-376`.
  - `UNBUILT_WAVES` is `[8, 12]` (`vocabulary.json:299-302`).

## Not verified

- The claim that "the claim would refuse" a story with an open blocker, and the watcher's own behaviour. `readycheck.py` only asserts them in comments and in the `EXPLAIN` text.
- The label "publication and messages" for wave 12. The code gives only the number 12.
- `loop_state`'s exact definition of an unresolved blocking review row (`review.py`). I read only the docstrings of `blocking_rows` and `refuse_while_blocking`.
- `tables.py`'s refusal of tabs and line breaks. I relied on the `journal.py` docstring and on `_v` folding the values.
- `keys.py` and `planrecord.py`, which I did not open beyond the call sites.
- Beyond the lines I cited, I read only fragments of `state.py` (about 120 lines), `closeout.py`, `qa.py`, `intake.py`, `snapshot.py`, `rulings.py` and `selection.py`.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`: `refs/apply.md`, `scripts/iterplan.py`, `scripts/lib/apply.py`, `journal.py`, `readycheck.py`, `gh.py`, `live.py`, `writeplan.py`, and `data/error-codes.json`.

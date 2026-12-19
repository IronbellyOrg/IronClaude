sha256 of the file the reader was given: baa746186cab3061d3edc4af34e14f7f19ccd150e9054d60e3ad04aaf63b50e8
reader prompt: ./artifacts/reader-prompts/approve-read-1.md

**Disagreements (A and O)**

I found no A (text states something wrong) and no COMPLETE-CLAIMING omission. I found three O (omission) items, all small.

1. **O. Cap on trigger-labelled issues also counts moved stories.**
   - Text, line 29: "so the stories that still need the label and fall past the limit, in plan order, become `manual` for the run". Line 27 says a `move` story is "out of the plan" on the `manual` route.
   - Code: `writeplan.py:525-544` (`routes`) loops over every story in `inp.stories`. It has no `moves` exclusion. A story with a `move` ruling whose base route is `watcher`, which is open, not approved and lacks the label, still adds to the owner's `added` count.
   - Past the cap, that story is put into `deferred` (`:538-540`). `build()` calls `routes(inp)` for all stories (`:549`), and only afterwards skips moved stories when it builds rows (`:553`, `:556`).
   - So a moved story can use up one of an owner's label slots and appear in "Deferred by the label cap", although it never gets a label row. The text reads as if only stories that still need the label are counted.

2. **O. The projection `live` keeps is not only "the rows it read".**
   - Text, line 7: "each `live` keeps the rows it read as the new projection".
   - Code: `live.py:384-388` (`write`) merges the new rows with the previous projection's rows for keys this read does not cover ("A key that left the plan ... keeps its last row"). `previous_projection` then returns those kept rows as the next baseline (`iterplan.py:1758`).
   - The text omits that out-of-plan keys keep their last row.

3. **O. A left-alone Iteration row can create a decision in the brief.**
   - Text, line 23: "A set Iteration is also left alone and does not keep it out."
   - Code: `writeplan.py:266-271`. When the Iteration row is left alone and the selection reason is `carried-over` or `owner-added`, the plan adds an escalation: "move <key> to <iteration> on the board; otherwise the next plan selects it out as `other-iteration`".
   - `brief.py:257-269` (`decisions`) prints that as a "Yes: move it on the board by hand... No: the next plan selects it out" item. The text never says this.

**Notes (N, wording only)**

- Lines 36-41, the Pipeline reason column. The parentheticals "needs plan approval", "facts unreadable" and "complex or large feature" are the code reasons with spaces for hyphens (`needs-plan-approval`, `facts-unreadable`, `complex-or-large-feature`; `writeplan.py:115`, `:122`, `:128`). The parenthetical "bug" matches `bug` (`:126`) and "feature" matches `feature` (`:129`), so the table's reason labels are not the stored values.
- Line 56, "an `--at` that is not an ISO 8601 time". The code uses `datetime.fromisoformat` (`iterplan.py:2262`), which is not exactly the ISO 8601 set.
- Line 7, "a planned key the earlier read lacks ... it is not a difference when an effective `move` ruling added the key". The exemption in `live.drift` (`live.py:136`) covers every key with an effective `move` ruling, not only keys that were added. In practice the result is the same.

**What I compared and found equal**

- **`live`, opening and refusals** (`iterplan.py:1717-1780`; `live.py:149-158`)
  - `--require-fresh` is checked first, reads nothing, and returns `E-ITER-LIVE-STALE` exit 4 when no read exists or when `map.json` or `rulings.tsv` changed. The digest is whole-file, so `config-change` rows count (`live.py:349-355`, `:416-428`).
  - Without `keys.tsv` the code is `E-ITER-SNAPSHOT-COUNT`, exit 1.
  - A missing `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` or `plan/themes.tsv` gives exit 1 with a message and no code.
  - A failed read stops `live` before any file is written (`live.read` writes nothing).
  - `E-ITER-SNAPSHOT-COUNT` comes from a second count that still differs after one re-pull (`snapshot.py:222-256`). `E-ITER-GH-READ` is one of the read errors.
- **`live`, what it writes and compares**
  - `live/<stamp>.json` and `.tsv` and `plan-facts.tsv` are written, the last only when its bytes change, and they are also written when drift is found.
  - Drift is `E-ITER-LIVE-DRIFT`, exit 1, with `drift` and `first` in the printed line and the full list in `errors`.
  - The compared values are exactly state, assignees, board value, milestone, open blockers, `blocker_read`, pull requests, carry and picked-up (`DRIFT_COLUMNS`).
  - The board value is the Iteration, "(no iteration)" or "(not on the board)".
  - The planned keys are the map's stories (else selected-in stories), every open issue assigned to a `left` person, and every key with a `move` ruling.
  - The first `live` compares with the wave 1 snapshot and later ones with the kept projection.
  - A planned key missing from the earlier read is only possible against a kept projection.
  - An issue opened since the snapshot is an open issue of an in-scope repository whose key is not in `keys.tsv`, and it is listed on every `live`.
- **`plan-writes`** (`iterplan.py:1786-1850`)
  - It exits 1 for no map, then exit 4 `E-ITER-LIVE-STALE` for no live read or a changed map or rulings, then exit 1 when the newest read lacks a map story.
  - `apply-plan.tsv` is rewritten only when its bytes change, and it is in the plan hash (`state.py:261`).
  - The result fields are rows, writes, re-reads, left-alone, approved rows, start-left, deferred and `changed`.
- **`brief` refusal order and exit codes** (`iterplan.py:2123-2205`)
  - It exits 1 for no map.
  - It then checks stale live read or write plan (`E-ITER-LIVE-STALE`, exit 4, with the `qa.plan_stale` reasons).
  - It then checks unresolved safety, data-loss, missing-requirement or unreadable rows in both reviews (`E-ITER-REVIEW-CAP`, exit 5). Any status but `resolved` counts, only the current loop counts, and the loop hash is the config slice plus the facts files.
  - It then requires the plan review to be PASS, accepted at the cap, or at its cap with at least one open Decision row (`E-ITER-REVIEW-STALE`, exit 4).
  - It then refuses an `apply-plan.tsv` that differs from a fresh plan (`E-ITER-LIVE-STALE`, exit 4).
  - A failed `check_brief` or a map or render error exits 1 with no brief; a built brief exits 5 with a single `DECISION NEEDED:` line carrying the approval line.
- **Brief contents** (`brief.py`, `approval-brief.md` template)
  - It opens with the plan code, models and reviewer-model line.
  - `OPENING` matches the quoted sentence.
  - The brief lists counts by kind, restricted rows, launch routes, the `move` note, the watcher paragraph with a Pipeline line per watcher story, the decisions, findings at the cap, the "Left alone" section only when needed, features and tasks, and the answer line. The title-as-data notice is in the template.
- **`ruling approve`**
  - The channel choices are `chat` and `relay`.
  - The recorded `approvals.tsv` columns match the sentence.
  - The check order matches exactly: approver, relay name, `--relayed-by` on chat, `--at`, line form, run, plan code (`E-ITER-APPROVAL-STALE`), live and write plan (`E-ITER-LIVE-STALE`), accept tokens, blocking rows, plan review state, brief plan code.
  - `E-ITER-NOT-APPROVER`, `E-ITER-APPROVAL-REFUSED`, `E-ITER-APPROVAL-STALE`, `E-ITER-LIVE-STALE` and `E-ITER-REVIEW-STALE` all exit 4, and `E-ITER-REVIEW-CAP` exits 5.
  - `without` kinds are validated against `config.WRITE_KINDS`, which is `write_kinds` in `vocabulary.json`.
  - The token form is `(links|plan):L<n>`.
  - A relayed line may be quoted.
  - The plan-code change when the map or a non-`config-change` ruling changes follows from `state.plan_inputs` (`state.py:334-368`).
  - The acceptance rule matches: every open Decision row must be named, with at least one.
- **Write plan**
  - The row order matches (`ORDER`, `write_order_per_story`).
  - No `blocked-by` row is ever planned.
  - A switched-off kind is not planned, and `iteration` off removes all rows of a `move` story.
  - A switched-off Pipeline, Status or assignee-add still blocks `approved` as described.
  - The write, re-read and left-alone definitions match, including the `Backlog` allowance for Status, the always-write assignee removal, and the Iteration left-alone-without-blocking exception.
  - The `move` story gets a board-add row (a re-read if already on the board) and an Iteration row, on the `manual` route, with no `approved` row. Its Iteration is the one set value that gets written over.
  - The assignee rules and the route rules match.
  - The cap limit of 80 is in `thresholds.json` (`trigger_label_warn_per_login`).
  - The four watcher pieces and the already-approved or unreadable handling match.
  - The Pipeline rule order and the Status table match `release-pieces.json`.
  - The list of conditions that keep `approved` out matches the code, and the `approved` row comes last.

**Not read or not verified**

- `selection.latest` and `iteration_moves` were read and match. I did not read `keys.py`, `gh.py`, `tables.py` or `rulings.py` beyond `_approver` and the grep hits.
- I did not trace how `_finish` stores the receipt, so "the full list is in the receipt" rests only on `errors=` being passed in the `Result`.
- I did not check the "Ends when" gates G11 and G12. I only confirmed that `ends_10` (`state.py:850-855`) looks for an `approvals.tsv` row with the current plan hash.
- I did not read the `review.md` target-`plan` text (line 9), `error-codes.json` rows beyond the grep hits, or any `data` file beyond `release-pieces.json`, `vocabulary.json` and `thresholds.json`.

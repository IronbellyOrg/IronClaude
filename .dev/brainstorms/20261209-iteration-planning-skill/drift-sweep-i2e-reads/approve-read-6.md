sha256 of the file the reader was given: a3ca991b961041e9b08b4d27a398f66627b3ccbe52b2dde1646e65a702bf1318
reader prompt: ./artifacts/reader-prompts/approve-read-6.md

I found no disagreement of type A or O, and no COMPLETE-CLAIMING omission that changes a condition a reader would act on. Three items below are wording only (N). Several sentences I could not check in the files you listed.

## Disagreements (A and O)

None.

## Notes (N)

1. **Line 54** reads as the complete list: "The approved row is planned only when nothing keeps it out. These conditions keep it out…". The code has one more way the row is absent: `writeplan.py:466` plans it only under `elif on("approved")`, so a switched-off `approved` kind gives no row. A story already approved (`writeplan.py:359-366`) or on the manual route (`writeplan.py:357`) also gets none. Line 19 ("A kind switched off in the config is not planned") and line 32 cover these. Only the "these conditions" list is incomplete.
2. **Line 31** says "the stories that still need the label and fall past the limit". `writeplan.py:531-542` counts and defers a story only if its route is watcher, its issue is open, it has no approval value, and it lacks the label. The text's "still need the label" matches this in effect. The approved and closed exclusions are not spelled out.
3. **Line 29** says a `move` story "gets only a board-add row … and the Iteration row". `writeplan.py:506-508` drops the board-add row when `board-add` is switched off, and `writeplan.py:489-490` drops both rows when `iteration` is switched off. Line 19 covers the second case and not the first. This changes nothing a reader would act on.

## What I compared and found equal

**Line 7, `live`:**
- Refusal order (`iterplan.py:1730-1742`): keys.tsv first, with `E-ITER-SNAPSHOT-COUNT` exit 1 (`_no_snapshot`, `iterplan.py:656`), then the plan files. The four plan files (`live.py:149-154`) are manifest, selection, assignment and themes. A missing plan file gives exit 1 with no code.
- A failed GitHub read raises before `live.write` (`iterplan.py:1749-1765`, `live.py:236-346`), so nothing is written under `live/`.
- The two tolerated reads become `unknown`: blocked-by (`snapshot.py:125-134,300-304`) and the trigger-label time (`live.py:188-205`).
- The `E-ITER-GH-READ` and `E-ITER-SNAPSHOT-COUNT` examples hold (`snapshot.py:188-192,250-256`).
- `plan-facts.tsv` and the full `.tsv` and `.json` are written even when drift is found (`iterplan.py:1765-1780`). The projection is rewritten only when its bytes change (`tables.py:101-108`).
- Drift result (`iterplan.py:1776`): `E-ITER-LIVE-DRIFT`, exit 1, with the keys `drift` and `first`. The full list goes to the receipt `errors` and to `live/<stamp>.json` (`live.py:373`).
- Compared columns are exactly `DRIFT_COLUMNS[1:]` (`live.py:32,139`): state, assignees, board_value, milestone, open_blockers, blocker_read, pull_requests, carry, picked_up. The board value is an Iteration, "(no iteration)" or "(not on the board)" (`live.py:33-34`).
- Planned keys (`live.py:39-58`): map keys, else selection rows with `in`, plus open issues assigned to a login whose status is `left`, plus effective `move` keys.
- Baseline (`iterplan.py:1758-1764`): the first live read compares with the wave 1 snapshot, later ones with the kept projection. A key that left the plan keeps its last row (`live.py:384-391`).
- "Not in the earlier read" is exempt for a `move` key (`live.py:136`) and can only occur against a kept projection, because `snapshot_projection` builds a row for every key.
- An issue "opened since the snapshot" is an in-scope open issue whose key is not in keys.tsv (`live.py:250-263`). It is reported on every live read (`live.py:144`).
- `--require-fresh` reads nothing, exits 4 with `E-ITER-LIVE-STALE` when there is no read or the map or rulings changed (`iterplan.py:1720-1729`, `live.py:349-355,416-428`). The rulings digest is the whole file, config-change rows included.

**Line 8, `plan-writes`:**
- Refusals (`iterplan.py:1789-1819`): no map gives exit 1, stale gives `E-ITER-LIVE-STALE` exit 4, a map story missing from the newest read gives exit 1.
- The rewrite happens only when bytes change (`tables.py:101-108`). `apply-plan.tsv` is in the plan hash (`state.py:261,340-357`).
- All eight result items match the keys at `iterplan.py:1826-1835`.

**Line 10, `brief`:**
- Check order (`iterplan.py:2123-2205`): no map exits 1, then the stale checks, then blocking rows, then plan-review state, then apply-plan.tsv equals a fresh plan, then the build and `check_brief` (exit 1, no code, no brief). `MapError` and `RenderError` give exit 1 with a message and no code.
- The stale causes match `live.stale_reason` and `qa.plan_stale` (`qa.py:62-81`): no ok `plan-writes` receipt, missing apply-plan.tsv, a changed input, a newer live read, a hand edit.
- `E-ITER-REVIEW-CAP` exit 5 covers safety, data-loss, missing-requirement and unreadable rows in any status except `resolved`, over both `links` and `plan` (`review.py:19-34,259-264,390-411`).
- The rows counted are the current loop's only (`qa.py:89-99`).
- `E-ITER-REVIEW-STALE` exit 4 applies unless the state is `pass`, `accepted-at-cap`, or `escalate` with an open Decision row.
- Without `HOME`, `workers.home_dir` raises `E-ITER-WORKER-STALLED` exit 4 inside `brief.Read` (`brief.py:108-125`, `workers.py:51-57`). `StateError` is a known error, so nothing is written.
- The built brief returns exit 5 with the one `DECISION NEEDED:` line carrying the approval line (`iterplan.py:2203`).

**Line 11, `ruling approve`:**
- Arguments, channel choices and the optional `--relayed-by` match `iterplan.py:2211-2230`.
- The `approvals.tsv` columns match `iterplan.py:2326-2338`.
- The stale causes and the order "plan code first, then `E-ITER-LIVE-STALE`" match (`iterplan.py:2274-2286`). The plan hash covers `plan/`, apply-plan.tsv, and rulings without config-change rows (`state.py:320-376`).

**Line 13:**
- `open_run` gives `E-ITER-RUN-NOT-FOUND` exit 2 (`state.py:109-116`).
- `hold` gives `E-ITER-RUN-LOCKED` exit 4, then `refuse_if_stopped` with the stop's own code at exit 4 (`state.py:179-192,716-723`).
- `Ctx.config` and `_facts` raise `E-ITER-RUN-NOT-FOUND` exit 2 (`iterplan.py:190-204,647-653`).
- Which verbs read what:
  - `live --require-fresh` skips both reads.
  - `live` otherwise, `plan-writes` and `brief` read config and facts.
  - `ruling approve` reads config only.

**Line 15, brief contents:**
- First line (`brief.py:129-130`) and `OPENING` (`brief.py:33-36`).
- Counts of writes only (`brief.py:133-147`).
- The "Left alone" heading appears only when a left-alone row exists (`brief.py:284-305`).
- Per-story launch route, watcher paragraph and Pipeline lines (`brief.py:150-254`).
- The `move` note (`brief.py:250`) and the data notice (`approval-brief.md:7`).
- Template sections: Decisions, open findings, features and tasks, answer.

**Lines 19-54, the write plan:**
- Row order (`writeplan.py:28-40`, `release-pieces.json:71-80`, sort at `writeplan.py:559-566`).
- `blocked-by` and `blocked-by-remove` cannot be switched on (`config.py:32,478-486`, `vocabulary.json:59-74`).
- Switched-off kinds (`writeplan.py:224-226,232,247,298,306,382,397,411,414-417,441-446,466,489-490`).
- The three row classes (`writeplan.py:193-217`). Status may be written over when empty or `Backlog` (`writeplan.py:409`). The Iteration row uses `blocks_if_other="no"`, so it is left alone but not blocking (`writeplan.py:263`). The Decision escalation applies only for the reasons `carried-over` and `owner-added` (`writeplan.py:266-271`).
- The `move` rule (`selection.py:80-89`, `writeplan.py:483-522`, `547-558`): a latest `move` whose value is not a person id gives board-add and Iteration rows on the manual route, and never approved.
- Assignee rows (`writeplan.py:274-355`).
- Route rules (`writeplan.py:87-96`).
- The trigger-label cap uses `watcher.trigger_label_warn_per_login`, in rank order, including `move` stories still in the map (`writeplan.py:42,525-544`).
- Only watcher stories get the four rows; an approved or unreadable-approval issue gets none and is listed as left to a person (`writeplan.py:357-366`).
- The Pipeline table, rule by rule and in order (`writeplan.py:104-129`). `Full Submit` is reachable only by ruling and `None` is refused (`rulings.py:125-131`, `vocabulary.json:412-416`).
- The Status table (`release-pieces.json:2-9`). A `release-status` ruling overrides the config word (`writeplan.py:99-101`).
- The approved-row blockers (`writeplan.py:418-480`), apart from note 1.

**Line 58, approval line:**
- Grammar and order (`brief.py:448-520`). Relay quote stripping applies only to `relay` (`brief.py:457-463`).
- `without` kinds come from `config.WRITE_KINDS`, which is `vocabulary.json` `write_kinds`.
- `E-ITER-NOT-APPROVER` (`iterplan.py:2245-2248`) and the relay-name, chat `--relayed-by`, `--at` and run checks (`iterplan.py:2249-2273`).
- `E-ITER-APPROVAL-STALE` for an old plan code and for a missing or other-code brief (`iterplan.py:2275-2279,2309-2319`).
- Plan review gate for `ruling approve` (`iterplan.py:2294-2308`).
- `accept-findings` token rules (`review.py:365-386`).
- All refusals exit 4 except `E-ITER-REVIEW-CAP` at exit 5.
- The eleven-step check order matches `iterplan.py:2243-2319`.

**Line 62:** `ends_10` accepts any `approvals.tsv` row whose `plan_hash` equals the current one (`state.py:850-855`).

## Not verified

- The gate names "G11" and "G12": no code in the listed files carries them.
- That `apply` "reads it again and writes nothing" for a re-read row: `apply.py` was outside the list.
- That `live` handles a `workmap.MapError` from `hard_edges` (`live.py:161-170`): `MapError` is not in `KNOWN_ERRORS` (`iterplan.py:61-71`), and the text does not claim anything about it.
- Which statements in line 58 are policy, such as "counts only from the approver's own chat message". The code checks only the flags `--by`, `--channel` and `--relayed-by`.
- `refs/review.md`, which line 9 only references.
- `keys.py`, `ledger.py`, `gh.py` details beyond error classes and exit codes, and `vocabulary.json` beyond the entries cited. I read them only where a sentence touched them.

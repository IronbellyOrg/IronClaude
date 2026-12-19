sha256 of the file the reader was given: 80d7f7d5c6b44346e2dcf5875e9abe54ab0ff2d74930477322e32719ee0cd236
reader prompt: ./artifacts/reader-prompts/approve-read-4.md

I found no disagreement in the facts, values, orders, exit codes or error codes. I found one omission, one end condition the code doesn't enforce, and some cosmetic wording points.

**Disagreements (A and O)**

1. O (not complete-claiming). Step 5, `ruling approve`: "A later live read or a changed map or ruling after the last live read gives `E-ITER-LIVE-STALE` (exit 4): run `live` and `plan-writes` again, then `brief`".
   - The code is `iterplan.py:2281-2286`. It runs `live.stale_reason(run) or qa.plan_stale(run)`.
   - `qa.plan_stale` (`qa.py:62-81`) also raises `E-ITER-LIVE-STALE` for four more causes:
     - there is no successful `plan-writes` receipt;
     - `apply-plan.tsv` is missing;
     - an input hash recorded in that receipt changed;
     - `apply-plan.tsv` was edited by hand.
   - Step 4 lists all of these for `brief`. Step 5 lists only the live-read, map and ruling causes.
   - The "approval line" section says only "the live read and the write plan (`E-ITER-LIVE-STALE`)".

2. A, low weight. "Ends when": "`approvals.tsv` holds a row whose plan hash is the current one, **or the changes the approver asked for are recorded as rulings and the waves they feed run again**".
   - `state.py:850-855` (`ends_10`) is the only end check for wave 10. It is true only when `approvals.tsv` exists and a row's `plan_hash` equals the current plan hash.
   - Recording rulings does not end the wave in code. It can only make an earlier approval stale.
   - The "or" clause may describe the loop-back route and not an end condition. As written, it is not enforced anywhere.

**Notes (N)**

- Step 2 lists the plan-writes result as "rows, writes, re-reads, left-alone, approved rows, deferred stories, ... `changed`, and the number of start-left lines". The code emits the keys in a different order: `rows`, `writes`, `re_read`, `left_alone`, `approved_rows`, `start_left`, `deferred`, `changed` (`iterplan.py:1826-1835`). The set matches, and nothing depends on the order.
- "an `--at` that is not an ISO 8601 time": the code accepts whatever `datetime.fromisoformat` takes after replacing `Z` with `+00:00` (`iterplan.py:2262`). That is narrower than ISO 8601 on Python 3.10, which the `.pyc` files suggest is in use. I did not test any specific input.
- Step 5's "relay name" refers to the `relayed_by` column. This is a naming match only.

**What I compared and found equal**

Step 1, `live`:
- The refusal order is `config.lock.json` and `facts.json` first, then `keys.tsv` (`E-ITER-SNAPSHOT-COUNT`, exit 1), then the four plan files (exit 1, no code). `PLAN_FILES` is manifest, selection, assignment and themes (`live.py:149-154`, `iterplan.py:1730-1742`).
- Only `SnapshotError`/`GhError` stop `live`, and before any `live/` file is written (`live.read` writes nothing). Exactly two reads degrade to `unknown`: the blocked-by list (`snapshot.py:125-134`, `blocker_read`) and the trigger-label time (`live.py:188-205`).
- `live/plan-facts.tsv` is rewritten only on a byte change (`tables.write` returns False). The full read `<stamp>.tsv` and `.json` is written before the drift return.
- The drift line carries `code`, `drift` and `first` at exit 1. The full list goes to the receipt `errors` and to `drift` in `live/<stamp>.json`.
- The nine compared columns match (`DRIFT_COLUMNS[1:]`). Board value is `(no iteration)` or `(not on the board)`.
- The planned-key set matches: map stories, else selection rows with `in_out = in`, plus open issues assigned to a `left` person, plus keys from effective `move` rulings (`live.py:39-58`).
- The first-live baseline is the wave 1 snapshot, and later reads use the kept projection. Keys that left the plan keep their last row. The "key the earlier read lacks" difference is exempt for effective `move` keys. The "opened since the snapshot" list is computed against `keys.tsv` for in-scope repositories.
- `live --require-fresh` reads no GitHub. It refuses with exit 4 when there is no read or the map or `rulings.tsv` hash differs. `rulings.tsv` is hashed as a whole, so `config-change` rows count.

Step 2, `plan-writes`:
- Exit 1 for no map, and for a map story missing from the live read. `E-ITER-LIVE-STALE` exit 4 for no read or a changed map or rulings. `apply-plan.tsv` is rewritten only when its bytes change, and it is in the plan hash (`state.py:261`).

Step 4, `brief`:
- The check order matches: no map, then stale live read or write plan, then blocking rows (`E-ITER-REVIEW-CAP`, exit 5), then plan review state (`E-ITER-REVIEW-STALE`, exit 4), then the fresh-plan comparison (`E-ITER-LIVE-STALE`, exit 4), then `check_brief` (exit 1, no brief).
- Map and render errors give exit 1 with a message and no code. No `HOME` gives `E-ITER-WORKER-STALLED` exit 4 from `workers.home_dir`, and a built brief is exit 5 with a `DECISION NEEDED:` line.
- The stale reasons listed match `plan_stale`.
- Blocking rows are any row in either review (links or plan) whose strictest category is not `other` (so `unreadable` counts) and whose status is not `resolved`. The current loop is keyed by the config slice plus the GitHub-derived files.
- The accepted plan review states are pass, accepted-at-cap, or escalate with at least one open Decision row.
- The brief parts match: first line, the exact opening sentence, the "Left alone" section (only when a left-alone row exists), launch routes, the watcher paragraph with a Pipeline line per watcher story, the restricted rows, the `move` note, and the GitHub-title data notice in the template.

Step 5, `ruling approve`:
- The check order matches `_approve`, and the `approvals.tsv` columns match the schema.
- Exit codes match: every refusal is exit 4 except `E-ITER-REVIEW-CAP` (exit 5). The `--channel` choices are `chat` and `relay`. Quote stripping applies to the relay channel only.
- The plan-code behavior matches. A changed map or non-`config-change` ruling changes the plan code and gives `E-ITER-APPROVAL-STALE`, which is checked before the live check. Live reads are not in the plan hash.
- `accept-findings` refusals match `acceptance_problems`.

The write plan:
- The row order matches `ORDER` and `write_order_per_story`, with the removal before the add.
- `blocked-by` and `blocked-by-remove` are default-off kinds that config refuses to switch on.
- Switched-off kinds behave as stated, including the `iteration`-off `move` case that gives no row.
- The write, re-read and left-alone rules match `piece`, `classify` and `make_row`. The Iteration row's `blocks approved` is `no`.
- The `move` story rows, the assignee rules, the route rules, the trigger-label cap, and the already-approved or unreadable-approval case all match. The cap key is `watcher.trigger_label_warn_per_login`.
- The Pipeline table matches `pipeline_level` in order. The Status table matches `release-pieces.json`. `None` is refused as a ruling value.
- Every approved-row blocker in the list exists in `story_rows`, and the approved row is last (order 8).

The shared run opening:
- Missing run folder or `state.json` gives `E-ITER-RUN-NOT-FOUND` exit 2. A missing or foreign lock gives `E-ITER-RUN-LOCKED` exit 4. A stopped run gives its stop code with exit 4. The `config.lock.json` and `facts.json` requirements match `Ctx.config` and `_facts`.

The wave numbers for the four verbs are all 10 (`register` calls).

**Not verified**

- "gates G11 live check and G12 approval": the names G11 and G12 appear only in `SKILL.md:100` and this text. I found no definition of what they check.
- "the plan review: `refs/review.md`, target `plan`": a pointer to another document, not compared to code.
- "(wave 11)" and "`apply --approved`" were compared only against `iterplan.py`, where `apply` is registered for wave 11 and, without `--approved`, is a dry run. I did not read `lib/apply.py`, so "nothing is written to any board" without approval is not checked beyond that.
- The text does not say that the session runs `superclaude review ledger defer` for accepted rows after `ruling approve` records the approval (`review.py:365-368`, `iterplan.py:2234`). That step is not enforced by the code, so I did not count it as an omission.
- `scripts/lib/ledger.py` does not exist at the stated path, so I did not read it.
- I read `workers.py`, `snapshot.py`, `config.py`, `selection.py` and `release-pieces.json` beyond your list, only to confirm what the text names.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`:
- `refs/approve.md`
- `scripts/iterplan.py`
- `scripts/lib/live.py`
- `scripts/lib/writeplan.py`
- `scripts/lib/brief.py`
- `scripts/lib/qa.py`
- `scripts/lib/review.py`
- `scripts/lib/state.py`
- `scripts/lib/snapshot.py`
- `scripts/lib/tables.py`
- `scripts/lib/keys.py`
- `scripts/lib/rulings.py`
- `scripts/lib/config.py`
- `scripts/lib/selection.py`
- `scripts/lib/workers.py`
- `templates/build/approval-brief.md`
- `data/vocabulary.json`
- `data/error-codes.json`
- `data/release-pieces.json`
- `data/thresholds.json`
- `data/tsv-schemas.json`

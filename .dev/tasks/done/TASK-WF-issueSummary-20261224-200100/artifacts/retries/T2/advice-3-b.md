model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

The blocking finding is supported. Attempt 2 stored two new keys per pending view, and the constraint allows one. The brief itself is feasible with one key.

P1 = `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/retries/T2`, spelled out in full in each citation.

| AC | why earlier attempts missed it, or how it stays met (path:line) | change |
|---|---|---|
| T2.AC1 | Met in attempt 2 (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/retries/T2/review-2.md:2`). The split that does it is at `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/retries/T2/attempt-2.diff:33-42`. | Rebuild that split in `_all_asks` unchanged: cut at `_ends_exchange`, skip a job notice. |
| T2.AC2 | Met in attempt 2 (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/retries/T2/review-2.md:3`). Note F2.1 there says a notice releases the pending view. The code says otherwise: the notice prefix is in the list (`src/superclaude/cli/asks/decision_match.py:32-38`) and is refused as automated text (`src/superclaude/cli/asks/decision_match.py:117-119`). The test at `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/retries/T2/attempt-2.diff:260-264` covers that split, and the run passed (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/retries/T2/extras-2.log:40`). | `_repeats_pending` drops a printed copy when a pending dispatch view has `hides_copy` true and the shared copy test matches. Keep the F2.1 split as a test; add no state for it. |
| T2.AC3 | Marked met, but it was built with two saved keys, `unparsed` (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/retries/T2/attempt-2.diff:47`) and `replied` (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/retries/T2/attempt-2.diff:113`). That is blocking finding F2.2 (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/retries/T2/review-2.md:9`). | One key, `hides_copy`, on dispatch views only. It starts false for an unreadable question and turns false once a person replies, including a reply ending in "?" (this keeps F1.1 fixed). |
| T2.AC4 | Met: 1844 passed (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/retries/T2/extras-2.log:40`). The review noted that its log did not name the command (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/retries/T2/review-2.md:5`). | The new key goes only into the view, never into `payload`, so hashes and ledger lines do not change. Write the command as the first line of `./artifacts/t2-after.log`. |
| T2.AC5 | Met: the reader is still started the same way (`src/superclaude/cli/asks/module.py:306-311`). | Do not touch `module.py` or the `ForwardReader` signature. |

differs-by: each pending dispatch view stores one positive permission, `hides_copy`, in place of two reasons (`unparsed`, `replied`), and it is switched off only on a copy of the view when the new cursor entry is built after a successful ledger write.

steps:
1. Start from the reverted tree. In `tests/asks/test_decision_cursor.py`, add the tests and helpers from `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/retries/T2/attempt-2.diff:191-264` as they stand.
2. Add a test for the single field, marked `stand_in`. After one read, take the pending view from `cursor_entry(...)["pending"]`.
   - Assert its keys are exactly `ask_id, kind, row_id, question, options, record_time, payload_hash, multi_select` plus `hides_copy`.
   - Use three cases: a readable ask then the notice gives True; a readable ask then "Why?" gives False; the unreadable `"Use A or B? $HOME"` ask then the notice gives False.
3. Add a test for a failed write (finding F2.4), marked `stand_in`.
   - Read 1: the shell ask and its receipt in the w1 transcript.
   - Append to w1: the printed copy "Use A or B?", then a person's "Why?", then a printed "Skip the test?". The last one is needed so there is an event whose write can fail.
   - Put any printed question in a w2 transcript (`tape_path(world, tmp_path, world.w2)`).
   - While holding `locked(world.w1_file, lock_name=LOCK_NAME)`, tick `[w1, w2]` with `lock_timeout=0.2`. Release the lock and tick w1 again.
   - Assert the w1 `asked` kinds are `["dispatch", "marker"]`.
4. Before any source edit, run `uv run pytest tests/asks/test_decision_cursor.py -q` and save the output to `./artifacts/t2-before.log`. These must fail: both cases of the notice test, the notice-read-with-the-ask test, and the tests from steps 2 and 3. The "stay two" tests may pass already.
5. In `src/superclaude/cli/sweep/asks.py`, add `_copy_test` and call it from `is_copy`, as in `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/artifacts/retries/T2/attempt-2.diff:125-180`. Leave `MACHINE_PREFIXES` and `_is_human_reply` alone.
6. In `src/superclaude/cli/asks/decision_ingest.py`, import `_copy_test` and `_ends_exchange`, and rebuild the `_all_asks` split. Limit its docstring claim to "a printed copy in a later read".
7. In `_build`, after the `view` dict, add only this. Do not add `unparsed` or `replied`.
   ```python
   if ask.kind == "dispatch":
       view["hides_copy"] = "unparsed" not in ask.quality
   ```
8. In `_repeats_pending`, use `_ends_exchange` for the in-batch reply check and keep the marker branch on `_marker_key`. Make the dispatch branch `elif v["kind"] == "dispatch" and v.get("hides_copy") and same(v["question"]): return True`. A view saved by the old version has no key, so it hides nothing, which is today's behaviour.
9. In `ForwardReader._one`, do not change `views` or `pending` before the write. After `_write` succeeds, compute the last reply and use it where the `pending` list of the new entry is built, keeping the existing filter:
   ```python
   last_reply = max((i for i, r in enumerate(usable) if _ends_exchange(r)), default=-1)
   ...
   {**v, "hides_copy": False}
   if v.get("hides_copy") and last_reply > _position(usable, v["ask_id"])
   else v
   ```
   An ask from an earlier read has position -1, so any reply in this read switches it off. Add a one-line comment: a reply ending in "?" keeps the ask pending, but a later printed copy is a new question.
10. Fix the `_repeats_pending` comment (finding F2.3). A dispatch view carries an earlier read's reply in `hides_copy`; only marker views still miss a "?" reply or a machine record from an earlier read. Leave `_settle` and `_settled_by` unchanged.
11. Run `uv run ruff check` and `uv run ruff format --check` on the three files. Then run `uv run pytest tests/asks tests/sweep/test_asks.py -q` and save it, command line first, to `./artifacts/t2-after.log`. Confirm that `grep -n '"unparsed":\|"replied"' src/superclaude/cli/asks/decision_ingest.py` finds nothing and that `git diff --stat` shows no change to `module.py`.

Skipped: a printed question read before its shell ask, and a question file split from its ask across two reads, still give two events, as today. I ran no tests, because I only have read tools; the F2.1 rebuttal rests on the cited code and the saved passing run.

persona: refactorer
model_class: opus
reviewer: 3

Overall: FAIL (2 Blocking). Line ranges the plan cites are real; Task 8 extraction keeps `_launch` behaviour.

F1 [Blocking (Missing)] Task 4's schema 2-to-3 migration has no rule for a damaged store file. Migrations run before content validation (record.py:399); load catches only ValueError and RecursionError (record.py:400), status read path the same (cycle.py:1505). A plain `_migrate_2_to_3` reading `doc["entries"]`, `state`, `updated_at` raises KeyError/TypeError/AttributeError on a damaged file. Existing tests expect `store_invalid`: tests/issue_watch/test_cycle.py:1690 (file `{"schema_version": 1}`, expectation at :1707) and tests/issue_watch/test_no_text.py:692 (`{"schema_version": 1, "entries": {SENT: {}}}`, expects exit 6 at :706). The 1-to-2 step (record.py:272-274) is safe only because it copies the dict. Following Task 4 as written turns a damaged store into exit 1 `cycle_crashed` and breaks Task 4's acceptance run. Fix: pass through unchanged any non-dict `entries`, and any entry that is not a dict or lacks `state` or `updated_at`, so later validation rejects it (or raise StoreError("store_invalid")); add one test.

F2 [Blocking (Decision)] Task 8 says the only reader of `_Cand.issue` that needs a value is `_approve` (cycle.py:954-974). Wrong: `_examine` also reads `c.issue.assignees` at cycle.py:1135 (readers at :962 and :1135; :821 reads an entry). The change is still safe (new pass never calls `_examine`; `_revalidate` reads `snap.assignees` at cycle.py:1211), but an implementer would fix :962 and miss :1135. Same claim at source.md:154. Fix: name both readers and guard both without behaviour change (e.g. `assert c.issue is not None`).

F3 [Medium] Task 4's test-edit list is incomplete: tests/issue_watch/test_record.py:453 (`V0_STEPS` has no step 2), :477 (`set(record.MIGRATIONS) == {1}`), :509, :420 and :2416-2417 (expect version 3 refused; 3 becomes current), :86-106 (`entry_raw` lacks the two new keys; exact key-set check at record.py:189), tests/issue_watch/test_cycle.py:5146 (migrations map has no step 2) and :3473-3493 (exact pending-entry dict). The acceptance run would expose them.

F4 [Note] test_record.py:484 still passes unchanged at real version 3; raising the number only keeps the patch meaningful.

F5 [Note] `PendingContext(...)` caller lines are slightly off: test_cycle.py:2030 is :2034, :2476 is :2477, test_dispatch.py:227 is :230. A defaulted field breaks none.

F6 [Note] Other loaders go through `migrate` and gain the step (F1 applies): cycle.py:1504, cli.py:278, dispatch.py:233 and :273, first_run.py:294, issue_pipeline/cli.py near :730. No edit needed beyond the F1 fix.

Checked and correct: Task 4 lines in record.py (31, 72, 110, 187, 277, 296, 472-475, 486, 501, 601), cycle.py:1295, 1321-1328, 781-782; Task 8 ranges (cycle.py:1261-1369, 1271-1287, 1302-1318, 1300-1301, 548, 954-974); `find_orca` returns `str | None` (launch.py:213-218); no test patches `_launch`, `_origin_ok` or `_Cand`; only `cycle.py:858` builds a `_Cand`. Not checked: CI type checker; Tasks 5, 9, 10 beyond touching symbols.

calibrated self-confidence: 0.85

# Round 2: Advocate 1 rebuttal (card 1; model alias opus). Complete text as returned, with absolute repo paths left as given in the reply.

- **A-001 (each task's acceptance checks are run literally when the task ends): ACCEPT.** Every acceptance check is a literal command, and Task 13 says "Every other edit task is done" (plan :238). So an executor that checks each task in turn stops at Task 11 (plan :219).
- **A-002 (the stale-table window reaches only Task 11): ACCEPT.** Of Tasks 7 to 12, only Task 11 runs a test that needs a matching shipped table: the record test at test_issue_estimate_record.py:486 passes IronbellyOrg/IronClaude with the shipped table (:493-495). The claim-wiring test at :635 passes REPO="Owner/Repo" (test_issue_estimate_apply.py:43), so it is refused at the repository check (estimate_lookup.py:971) before any hash check. Tasks 8 to 10 run no pytest, and Task 12's tests do not reference the shipped table. The apply tests at :593 and :739 run only in Task 3 (before Task 6) and Task 13.
- **A-003 (task line numbers are right): QUALIFY.** The lines I checked hold (record test :486, check_table :971-976), but Task 9's ":148" is wrong (R1-5), and the rest are unchecked.
- **A-004 (rebuilding the table right after Task 6 is safe): ACCEPT.** No task from 7 to 12 edits refs/estimate.md, the dataset snapshot or estimate_table.py, and Task 5 already ran before Task 6.

**Merged result:** Yes. Two Blocking findings (R1-1/QA-01, and QA-02) and one Medium (R1-2).
- My only dispute with card 2 is about form, not grade. QA-01 gives no mechanism: on the refusal, `thin` stays None, so the assertion at :501 compares True with None and fails.
- R1-2 stays Medium. If the file lands in the project-root `artifacts/` folder, Task 14's copy of the Task 13 file fails, so the mistake is caught.

**Repairs:**
- **R1-1/QA-01:** Move Task 13's table rebuild and its acceptance check to run directly after Task 6, and make Tasks 7 to 12 depend on it. This is safe under A-004. It removes the whole stale-table window, so the record-test file passes when Task 11 runs.
- **QA-02:** Change Task 3's acceptance (plan :109) to say:
  - These fail before the change: T-20 and the T-21 cases 5.079722, 6.736667, 4.285 and 2.005.
  - These pass both before and after, because they pin behaviour the change keeps: T-22 and the T-21 cases 6 and 4.5.

Not checked: whether the full claim-wiring test and test_brief files touch the table beyond the grep hits.

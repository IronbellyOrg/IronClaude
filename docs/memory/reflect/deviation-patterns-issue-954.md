# Reflect deviation patterns: issue-954

## pre-TASK-WF-issueSummary-20261204-053637-20261204054307 (UC-1, kept worker contract plan review)
- Verdict partial (tier 2, convergence 1.00 blocked by three HIGH invariants, calibrated 0.83): 6 Blocking, 14 Medium, 6 Note findings on a 10-task plan; nothing ran, so no Regression.
- Recurring plan-defect class: a plan edits one line of a rule document that a static test pins by exact phrase (`tests/skills/test_worker_contract.py` pins the "merges the child branch ... then removes the child" sentence); name the pinned phrase in the same task and update it there.
- Recurring plan-defect class: a new field or lookup key is added to a shared record, but the older fallback paths that attach the record to a row stay open to it (`_contract_for` in the sweep takes any contract under a worktree); list every existing path that reads the record and say which ones must exclude the new kind.
- Recurring plan-defect class: a value the source calls unmeasured (a time slack) is to be "derived from fixtures", but the fixtures hold a different event than the one the value must bound; name the required evidence source and make the task stop for an owner value when it is absent.
- Recurring plan-defect class: reusing a lenient parser as a trust check (`_contract_from_text` turns invalid YAML into an empty record), so a "refuse a malformed copy" criterion has no test that can fail.
- Reflect mechanics: an issue summary has no requirement ids, so Pass 1 finds none and the parse-density guard forces tier 2; the word-overlap matcher mis-attributes a short row to the wrong task (here the ignore-rule row), so read the task before calling a row unmapped.

## pre-TASK-WF-issueSummary-20261204-061559-20261204061920 (UC-1, review of the regenerated plan)
- Verdict partial (tier 2, convergence 0.90 blocked by one HIGH invariant, calibrated 0.84): 3 Blocking, 5 Medium, 17 Note findings; all six Blocking findings of the first review were fixed in the text.
- Recurring plan-defect class: a later task changes an exact string or label that an earlier task's acceptance check requires, and the earlier task's tests use a helper that hits the new branch (Task 6's skipped-window label against Task 5's `read (kept copy)`); say in the later task which earlier tests change.
- Recurring plan-defect class: a review finding's premise is copied into the next plan without being re-read in the code (the guard-refused corner: rule 1 `blocked_contract` runs before rule 7 `finished`, and a guard-refused row has no contract at all); verify a premise in the classify rule order before writing a test for it.
- Recurring plan-defect class: a live check that needs a new Orca Run meets the one-Run rule (WORKER-CONTRACT.md lines 95-99); list that owner decision with the others.
- Reflect mechanics: the second run on a regenerated package re-extracts the earlier rows plus one row per revision bullet; a read-only fault-finder cannot write its own file, so the orchestrator saves its reply.

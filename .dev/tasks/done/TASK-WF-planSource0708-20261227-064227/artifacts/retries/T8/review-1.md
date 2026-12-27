8d311b3c8c8924da8e7790d991d41b0ff46a3ce2 c61ac3d6983f5c085056ad029051bd2794d0a82e
Review of Task 8 (answer the other two trial packages, run both readers, fix faults in at most 2 rounds)

Earlier blocking findings: none (first review), so there are no status lines.

Checked against the live files and the session records (holds):
- All 9 calls named in trial.json match their session records on served model, tokens, seconds and status. The 7 final-round reply files are byte for byte the replies in the records.
- Every read or search by the 7 final-round helpers is its own packet or under /tmp/exp-1674-export. The leak check returns nothing for all 7.
- The sha256 values of packets, replies and helper definition files match the files on disk.
- 23 answer rows with no failed proof, 24 rating rows, no serious mark, counted total 2,101.
- The only difference in pass-rule.json against origin/integration is the second reader's model name.
- The two new tests were run and failed (07:23:47Z) before the prompts and PLAN.md were edited. This is in the session record only.

Acceptance criteria:
- T8.AC1 met: .dev/eval-workspaces/exp-finding-followups/trial.json:7 and :9; .dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t8-trial.md:15
- T8.AC2 unmet (F1.3): .dev/eval-workspaces/exp-finding-followups/trial.json:140; .dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t8-trial.md:51
- T8.AC3 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:598 and :604; .dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t8-trial.md:51
- T8.AC4 unmet (F1.1, F1.2, F1.4): .dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t8-trial.md:11, :32, :34
- T8.AC5 met: .dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t8-green.md:8; .dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t8-lint.md:8

Findings:








F1.1 sev=blocking trigger=B2 first=A1 origin=new ac=T8.AC4 at=.dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t8-trial.md:32 anchor=.dev/eval-workspaces/exp-finding-followups/readers.py:150 chk=n,y,n,n family=r6-serious-no fix=Treat a reader's serious "no" as "none", test first, as fix round 2 (void, rebuild, re-collect unchanged packets from the saved records); if it is left as it is, rewrite the line to say that two "no" answers get no check and fail pass line 5: The record says "no" or "n/a" in `serious` "would get a check" and "errs toward checking". That is true only when one reader writes it. When both readers answer "no", no check is made (readers.py:150 asks for exactly one marking reader; I ran it and got an empty list), and the scorer counts the draft as a serious mark that no check cleared (score.py:35 and :58), where the allowed number is 0. A reader that means "not serious" can turn the whole run into FAIL, and after the freeze this cannot be fixed without voiding the run.
F1.2 sev=blocking trigger=B2 first=A1 origin=new ac=T8.AC4 at=.dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t8-trial.md:34 anchor=.dev/eval-workspaces/exp-finding-followups/answer.py:206 chk=n,y,n,n family=r6-issue-number fix=Strip a leading "#" from issue_number in answer.py, test first, in the same fix round; otherwise say that only the reader replies are stripped and an answering reply "#12" loses its issue number. Also try a mask marker in a quote, or say it was not tried: The record says "a leading `#` is removed by the code". Only the reader parser does that (readers.py:130). The answering parser looks the text up unchanged (answer.py:206) and blanks both issue fields on a miss (answer.py:208). A put-off answer that names "#12" is silently treated as not recorded and gets a new draft.
F1.3 sev=blocking trigger=B1 first=A1 origin=new ac=T8.AC2 at=.dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t8-trial.md:51 anchor="shown by a diff of `pass-rule.json` in the evidence" chk=y,n,n,n family=passrule-diff fix=Put the captured output of git diff origin/integration on pass-rule.json into the artifacts folder: The evidence holds one sentence about the difference and no diff. No Task 7 or Task 8 artifact or captured log contains it. The sentence itself is correct (I ran the diff).
F1.4 sev=blocking trigger=B1 first=A1 origin=new ac=T8.AC4 at=.dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t8-trial.md:11 anchor="lists every call with role, status, served model, tokens and seconds" chk=y,n,n,n family=call-list fix=Add the voided first answering call (failed:leak tool SendMessage) and the lib search call to the table, marked as before the fix round: The table lists only the 7 calls "of the final round". trial.json records 9.
F1.5 sev=blocking trigger=B4 first=A1 origin=new ac=scope at=.dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t8-trial.md:43 anchor="record the sha256 of the three helper definition files before and after each batch" chk=n,n,n,y family=batch-hashes fix=State in the record that the lone Qwen call was its own batch and that no hash was taken between it (ended 07:31:02Z) and the batch of three (started 07:31:14Z); the hashes at 07:28:54Z and 07:35:48Z are equal: There were three batches, not two. PLAN.md counts calls started together as one batch and asks for the record after every batch and before the next one. The session record shows no hash run between 07:28:54Z and 07:35:45Z. The line "between the batches" hides the gap.
F1.6 ac=T8.AC3 at=.dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t8-trial.md:7 anchor="each fix has a test that failed before it" chk=n,n,n,n family=red-record fix=Note the failing run (07:23:47Z, 2 failed) in t8-trial.md: The test did fail first, but no file in the package shows it (other tasks have a t<n>-red.md).

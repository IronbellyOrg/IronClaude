d79cc5bbbd7c1bf29ee659755c8193497f1a29d4 tree=bcc1fc5b5c71539a19c8970f7b948cedaa3a1270
T9.AC1 unmet (F5.2): each of the four sections has all five fields (T9.AC1@.dev/estimation/evidence/source-survey.md:23, 67, 101, 141), but the monitor "46 files exist" statement is false (source-survey.md:103). The Orca point about worker_done (F5.1) is recorded as a note: its anchor is not AC text.
T9.AC2 unmet (F5.3): the `UNVERIFIED sources` heading is at T9.AC2@.dev/estimation/evidence/source-survey.md:158 and the snapshot identifier `4af79006e845` is named at source-survey.md:3. One stated reason in the section is false (source-survey.md:164).
F5.1 sev=note trigger=none ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:26 anchor="orca orchestration inbox --limit 100000 --json: 391 messages, 51 of type worker_done, created_at 2026-10-26T15:53:42Z to 2026-11-20T02:23:16Z; payload keys dispatchId, outcome, taskId, reportPath, filesModified" chk=y,n,n,n family=orca-worker-done fix=Add `orca orchestration inbox --limit 100000 --json` to the script and the Orca command block. State the worker_done count and time range, and say the payload has no issue field. The subjects name 651 655 661 665 668, so coverage stays 3 (651, 668, and 450 from the task text). Rerun the script and save the output. covers="Orca worker records (dispatch and `worker_done` times, found through the read-only `orca` commands listed by `orca orchestration --help`)" first=A5 origin=new: the brief names `worker_done` times as part of the Orca source, but the survey never mentions `worker_done` or `inbox`. It uses only `completedAt`. (parent: the anchor is a command output and the covers quote is not byte-present in the AC or the plan Constraints, so the yes fails its Read-back; AC1 does not name worker_done)
F5.2 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:103 anchor=/home/coder/workspaces/IronClaude/.dev/research/crash-recovery-cleanup-20260618/pr173/wf_3cd03e8d-30a-12/.dev/pr-monitor/pr-173-augment-remediation-2026-06-12/monitor-run-173.jsonl:1 chk=n,y,n,n family=pr-monitor-reachability fix=Either rerun with a deeper limit and pruning (`find /home/coder -maxdepth 16 ( -name node_modules -o -name .git ) -prune -o -name "monitor-run-*.jsonl" -print`) and count distinct files by checksum, or word line 103 as "46 files within 8 levels". Then add that 127 paths exist in total, which are the 46 plus 81 deeper copies (40 copies of 8 <non-public repository> logs, 41 copies of one tracked pr-173 research file from 2026-06-12 with no timestamp). covers="reachable ... how far back it goes" first=A5 origin=new: line 103 says "46 such files exist under `/home/coder`". A deeper find returns 127. The `-maxdepth 8` limit appears in the command but not as a limit in the claim.
F5.3 sev=blocking trigger=B2 ac=T9.AC2 at=.dev/estimation/evidence/source-survey.md:164 anchor="gh repo view IronbellyOrg/IronOrca --json visibility: PUBLIC; <non-public repository>: PRIVATE" chk=n,y,n,n family=orca-port-visibility fix=Reword line 164 to say the 5 files name 5 numbers in 2 repositories other than IronClaude, one of them public (IronOrca) and one private (<non-public repository>), and that the figures are given as counts only. covers="UNVERIFIED sources ... with the reason" first=A5 origin=new: line 164 says "counts only, because those repositories are not public". The second repository (IronOrca) is public by `gh`.
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F1.6 resolved
F1.7 resolved
F2.1 resolved
F2.2 resolved
F2.3 resolved
F2.4 resolved
F2.5 resolved
F2.6 resolved
F2.7 resolved
F3.1 resolved
F3.2 resolved
F3.3 resolved
F4.1 resolved
F4.2 resolved
F4.3 resolved
F4.4 resolved
F5.2 resolved
F5.3 resolved

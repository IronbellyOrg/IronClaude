04cc1f9432f1c4a6247abca0577efef78a6a8634
Review one task for spec compliance.

Task brief: ## Task 2: Read the moved paths and the new sources at pin 2 and write the evidence for the gap tasks
The full task text is in the plan file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/TASK-WF-revisionRequest2-20261201-080804.md, lines 47 to 60 (the heading above to the line before the next heading); read it there. Writes: `register`, `./artifacts/evidence-moved.md`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.
Its acceptance criteria, with their ids in source order:
T2.AC1: `./artifacts/evidence-moved.md` has a hunk list and a `git blame` map for every row of `moved-cited-paths.md`, a record for each source named above, #774's four answers quoted, and the gap-by-sub-claim table covering every line of the draft that cites a moved path, by its full path, by its bare file name or by its register ID (MC-03, N1).
T2.AC2: The register has a row for every new source (from `S-255`), none has two rows, every edited row's read-time column covers the read times the evidence states.
T2.AC3: Every section the gap-by-sub-claim table names for a changed row is either in the Writes of a task from 3 to 8, or is named in a `queue` record `unowned: <section>` for Task 10 (MC-01).
T2.AC4: Every section other than `register` is byte-equal to its `D1` hash.
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 32 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/TASK-WF-revisionRequest2-20261201-080804.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: 04cc1f9432f1c4a6247abca0577efef78a6a8634
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/review-inputs/T2-diff-4-5.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths; untracked files appear as new files). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761 The diff file holds the change since the task's start tree: the draft (the `register` section only is expected to differ), the feed's appended records, the hash file's `D2` line and the task's scripts and logs under `artifacts/`. Left out of the diff file because of their size: `/home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md` (about 3220 lines: read it directly; lines 1 to 2163 are Part 1 hunks/blame/new text per moved path and Part 2 GitHub reads, the gap-by-sub-claim table starts after line 2163), `/home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-base.md` (a copy of the previous attempt's evidence file, kept for comparison), `/home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/blame-credit.tsv` (path, line, commit, pull request for every line of the 25 paths at pin 2, built by the task's `blame-credit.py`) and the other copied or saved files. This is the fourth attempt of the task: the third attempt's work was reverted and rebuilt from a brief that adds a generated credit rule (every clause that credits a change to a pull request is built from a `git blame` table, one pull request per clause). The branch was at pin 2 (`6cc2e8291258e25d6fce531a72137ee8a7b0002e`, at the top of `artifacts/moved-cited-paths.md`) at the task start. The hash script is `artifacts/section-hashes.sh <draft>`; the hash lines are `artifacts/draft-hashes.txt` (`D1` is the line before `D2`). Read-only git, `gh api` GET calls (repository forms the plan's Constraints allow), `diff`, `cmp`, `grep`, `wc`, `uv run python` for reading or counting, and the hash script are fine for checking.
Delta diff from the previous reviewed tree (empty on the first review): the delta diff (the previous reviewed tree 31888edf9837a325fadb0664cc5472c8c007caa9 to the reviewed tree b25b025a016399b63271ad79b66b3833895c7544, produced by the operator's third fix, for the draft, change-feed.md, draft-hashes.txt and evidence-moved.md) is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/review-inputs/T2-delta-4-5.txt (line 1: the two trees). Read it.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2635 anchor=src/superclaude/core/WORKER-CONTRACT.md:323 (pin 2; git blame 26825b5a9 = PR #965) chk=n,y,n,n family=pr965-scope fix=say #965 changed the contract at :149 (S13 row) and :323 (sweep sentence), and the test at :223-235 plus 128 lines added after old :1250; correct rows :2635, :2639, :2644, :2658 and the S-248 note (draft :277); keep "not the L4 row or the Never line" first=A1 origin=new: rows say #965 changes the contract "only at :149" and tell Task 3 to write only the S13 row; the evidence's own blame map gives :323 to #965 (a sentence about stall proof)
F1.2 sev=blocking trigger=B1 ac=T2.AC2 at=.dev/issues/761/gap-coverage-761.draft.md:89 anchor="every edited row's read-time column covers the read times the evidence states" chk=y,n,n,n family=readtime-cover fix=add "2026-12-01T08:34:54Z to 08:34:58Z (closeout comment)" to the S-60 read-time column, as S-103, S-247 and S-248 already have first=A1 origin=new: the S-60 note quotes closeout comment 7304005301 read at 08:34:54Z to 08:34:58Z (evidence-moved.md:1993, :2108) but the column lacks that time
F1.3 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2174 anchor=.dev/issues/761/gap-coverage-761.draft.md:366 chk=n,y,n,n family=line-basis fix=state in the table head and in the queue records that line numbers are those of the D1 draft (sha256 687b1e91..., 2406 lines) and that every section after the register is 11 lines later in the current draft first=A1 origin=new: the table head and the queue records say the line numbers are "as it stands now: 2406 lines"; after the register rows S-255 to S-265 the draft has 2417 lines, so every number after the register is 11 too low
F2.1 sev=blocking trigger=B1 ac=T2.AC2 at=.dev/issues/761/gap-coverage-761.draft.md:154 anchor="every edited row's read-time column covers the read times the evidence states" chk=y,n,n,n family=readtime-cover fix=add "2026-12-01T09:01:25Z (grep of the two new comment bodies)" to the S-125 read-time column and name that read in its Task 2 note text first=A1 origin=late: Task 2 edited row S-125 (#816), but its read-time column stops at 08:48:21Z to 08:48:24Z; the evidence lists "grep of the #816 bodies 2026-12-01T09:01:25Z" in the read-time cell of its read list (evidence-moved.md:2845), and its gap-15 rows (:2898, :2924) tell Task 6 to cite that time for #816, which defect check (c) would then fail against S-125
F3.1 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2606 anchor=src/superclaude/core/WORKER-CONTRACT.md:348 (pin 2; git blame c19649a42 = PR #968; the evidence's own blame map at evidence-moved.md:595 agrees) chk=n,y,n,n family=runrule-348-credit fix=credit :348 (the Run rule bullet of the Handoff duty) to PR #968 only, and give :86-:95 and :97-:99 to #977 and :96 to #988 in separate clauses, in rows :2606 and :2399, the "Later task" text of :2291, the fact cell of :2312, and the context rows :2583 and :2631 first=A1 origin=late: Task 3 is told (gap-11 re-check when) that "PRs #977 and #988 added the Run rule (:86-:99, :348)"; Task 5 is told the same for gap-4 (:2291), gap-5 (:2312) and gap-7 (:2399); at pin 2 line :348 was added by #968, not by #977 or #988
F4.1 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2274 anchor=src/superclaude/core/WORKER-CONTRACT.md:333 (pin 2; git blame 071559177 = PR #966; the evidence's own blame map :588, its #966 row :2355 and register S-256 agree) chk=n,y,n,n family=runrule-348-credit fix=in the Later task of row :2274 write "add PR #968 (:330, :334 to :350) and PR #966 (:333)"; in its fact cell and in row :2313, stop calling :333 to :350 "18 lines of Handoff duty" (:333 is the Worker settings bullet) first=A1 origin=late: Task 4 is told to add "PR #968 (WORKER-CONTRACT.md:330, :333 to :350)" to the gap-3 re-check when; at pin 2 line :333 was added by PR #966, so the draft would credit a contract line to the wrong pull request
F4.2 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2299 anchor=src/superclaude/core/WORKER-CONTRACT.md:329 (pin 2; git blame 92337992f, older than pin 1) chk=n,y,n,n family=runrule-348-credit fix=end "all of it is PR #968" before the :329 item and the verb count; say that :329 is pin 1 text that #968 did not change, and that only handoff-create, handoff-show and handoff-mark of the 16 verbs are #968's first=A1 origin=late: the G5.c1 fact cell lists "level none still adopts from the claimed entry (WORKER-CONTRACT.md:329)" and "the CLI has 16 verbs", then says "all of it is PR #968"; line :329 predates pin 1 and 13 of the verbs existed at pin 1
F4.3 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2639 anchor="with one pull request per clause (no sentence credits two pull requests with one verb)" chk=n,n,n,y family=runrule-348-credit fix=at :2639 and :2936 give :86-:95 and :97-:99 to #977 and :96 to #988 in separate clauses; in the Later task of :2204 write PR #966 (claim.md :124, :127-:128) and PR #990 (claim.md :66, :67, :83, :168) apart; at :2531 replace "(PR #968/#967)" (issue.md:16 and SKILL.md:17 are both #968); make the Correct text of :2606 and :2757 one pull request per clause covers="one pull request per clause" first=A1 origin=late: several clauses still credit two or three pull requests jointly; :2639 is the gap-12 state fact and Task 3 may copy "#977 and #988 (:86-:99)"; :2936 has "PRs #977 and #988" for :86-99; :2204 is a Task 5 instruction with "PR #966 and PR #990 (claim.md)"; :2531 has "(PR #968/#967)"; :2606 and :2757 tell Task 3 to add "the pin 2 rewrites (PR #968, #977, #988)" to a sentence about the duties
F5.1 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2292 anchor=src/superclaude/core/WORKER-CONTRACT.md:348 (pin 2; git blame c19649a42 = PR #968, commit subject "...(issue 949)"; the PR #968 body has no 755; #755 closeouts 7304002857 and 7304004120 name only #988 and #977) chk=n,y,n,n family=runrule-348-credit fix=in :2292 (fact cell and Later task), the Later task of :2312, and :2583, :2604, :2631, give #755's contract text as PR #977 (WC:86-95, WC:97-99) and PR #988 (WC:96) only, and name PR #968 (WC:348) in its own clause as the Handoff duty's Run rule bullet of issue 949 first=A1 origin=new: these rows put PR #968 (WC:348) inside "the contract text of #755", "#755's contract change/part" and "the Run rule of #755"; Task 5 would then write #968 into the gap-4 state and the gap-5 #755 cover row as part of #755's built text
F5.2 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2606 anchor=src/superclaude/core/WORKER-CONTRACT.md:325 (pin 2 heading "### Issue pipeline duties", which runs to :360; "### Run rule" is :86 under "## 4. Coordinator rules") chk=n,y,n,n family=duties-scope fix=in :2606 (fact and Correct) and :2757, list as duty rewrites at pin 2 PR #968 (WC:330, WC:334-350) and PR #966 (WC:333), each in its own clause; drop PR #977 and PR #988, which do not touch the duties or line 23; add :330 and :333 to :2605 too first=A4 origin=new: the fact cell says "the duties have new lines: ... PR #977 (WC:86-95, WC:97-99) (the Run rule); PR #988 (WC:96)"; the Correct text tells Task 3 to add these to gap 11's "Fired after the baseline: the Issue pipeline duties were rewritten by PR #944" sentence, which would record false firings and leaves out PR #966's :333 and PR #968's :330, which sit inside the duties
F6.1 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2395 anchor=src/superclaude/core/WORKER-CONTRACT.md:337 (pin 2: "Level `full-submit` is refused here ... it stays refused until the owner approves amendment A5"; also :279) chk=n,y,n,n family=fullsubmit-start fix=in rows :2395 and :2404 and list line :2706, say the coordinator starts the work agent for worktree and full claims only, and that a full-submit handoff is refused at H3 (PR #968 (src/superclaude/core/WORKER-CONTRACT.md:337)) until amendment A5 first=A1 origin=late: the gap-7 Correct text tells Task 5 to write "the coordinator now starts the work agent for worktree, full and full-submit claims as well"; row 7d says the same (":334 lets the coordinator start the one work agent for worktree, full and full-submit"); at pin 2 H3 refuses every full-submit start, and the evidence's own gap-3 row :2263 records that; gap 7 of the draft would then contradict gap 3
F7.1 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2524 anchor=src/superclaude/core/WORKER-CONTRACT.md:337 (pin 2: "Level `full-submit` is refused here, before `adopt-create` ... it stays refused until the owner approves amendment A5"; also :279) chk=n,y,n,n family=fullsubmit-start fix=mark rows :2250 (draft 588) and :2524 (L1227) changed, and add to the Correct text of :2487 (L1177) that at pin 2 a full-submit claim writes a handoff that is refused at H3 until amendment A5 (PR #968 (src/superclaude/core/WORKER-CONTRACT.md:337); PR #968 (src/superclaude/core/WORKER-CONTRACT.md:279)), and that refs/claim.md:163 forbids --submit by hand; keep the pin 1 sentence as dated, have the later task re-judge gap-10's "story line is out of date", and add these rows to the changed-rows list and to the gap-3 and gap-10 queue records first=A1 origin=late: rows :2250 and :2524 keep unchanged for "a Full Submit claim at Spec or Plan runs on to /sc:implement [and then commits, pushes and runs /sc:pr-submit]" only because the refs/chains.md and launch-prompt.md lines did not change; the Correct text of :2487 only rewords "a Spec or Plan claim at level full or full submit runs on to it in the same agent" as the coordinator-started work agent; at pin 2 the claim starts no agent (refs/claim.md:131), H3 refuses every full-submit start, and the manual route forbids --submit, so no Full Submit chain runs; Task 4 would keep gap-10's verdict and gap-3's cover row, which then contradict gap-3's own row at :2263
F7.2 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2567 anchor=src/superclaude/core/WORKER-CONTRACT.md:347 (pin 2: the Handoff duty bullet ends at :346; :347 Closure clause, :348 Run rule, :349 Closeout and :350 Identity are separate bullets of the Issue pipeline duties) chk=n,y,n,n family=duties-scope fix=write "the Closeout bullet (:349), a bullet of the Issue pipeline duties after the Handoff duty (:334-:346)" first=A1 origin=late: the fact cell says "the Handoff duty (:334-:350) holds the Closeout bullet (:349)"; at pin 2 the Handoff duty (levels worktree, full and full-submit) runs only from :334 to :346; the Closeout bullet is a separate bullet and also names the adoption row that level none uses; Task 3 reads this row for gap-11's closeout premise and could limit the closeout rule to the governed levels
F8.1 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2235 anchor=src/superclaude/core/WORKER-CONTRACT.md:337 chk=n,y,n,n family=fullsubmit-start fix=mark row :2235 (D1 557 and 566) and rows :2254 (D1 595) and :2527 (D1 1232) changed, and re-judge D1 1205 (row :2513); Later task: keep the pin 1 sentence as dated and add that at pin 2 a full-submit start is refused at step H3 until amendment A5 (PR #968 (src/superclaude/core/WORKER-CONTRACT.md:337); PR #968 (src/superclaude/core/WORKER-CONTRACT.md:279)), so "Spec and Plan run on to implement in one agent" and "built for ... the chains of levels full and full submit" hold at pin 2 for level full only; add these rows to the changed-row lists, the gap-3 and gap-10 queue records and the counts first=A1 origin=late: the rows mark unchanged the G3.c1 premise "At the pin ... at levels full and full submit Spec and Plan run on to implement in one agent", its coverage-row built for "the chains of levels full and full submit", the gap-3 state (D1 595) and the gap-10 state (D1 1232); the only reason given is that refs/chains.md:36-37 keep their text; by the table's own rule (:2177) and its own rows :2250 and :2524 ("no Full Submit chain runs at pin 2") these statements are false at pin 2 for full submit; Task 4 would keep a built state and a run-on premise for full submit in gaps 3 and 10, contradicting the corrected #924 rows of the same entries and the contract at pin 2
Saved-probe re-check hit locations (may be empty): fullsubmit-start: 296:- h2
fullsubmit-start: 320:src/superclaude/cli/issue_pipeline/brief.py
fullsubmit-start: 327:src/superclaude/cli/issue_pipeline/brief.py
fullsubmit-start: 354:src/superclaude/cli/issue_pipeline/brief.py
fullsubmit-start: 448:src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
fullsubmit-start: 625:src/superclaude/core/WORKER-CONTRACT.md
fullsubmit-start: 641:src/superclaude/core/WORKER-CONTRACT.md
fullsubmit-start: 972:- h7
fullsubmit-start: 1048:src/superclaude/skills/sc-issue-protocol/refs/claim.md
fullsubmit-start: 1277:src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
fullsubmit-start: 1311:- h1
fullsubmit-start: 1325:tests/hooks/test_launch_level_guard_worker.py
fullsubmit-start: 1354:- h3
fullsubmit-start: 1382:tests/issue_pipeline/test_brief.py
fullsubmit-start: 2010:| #755 | Coordinator created multiple Orca Runs by default; find why, set a Run rule, compare one Run per project vs many | open; label issue-watch
fullsubmit-start: 2011:| #771 | [FEATURE] Wire `/sc
fullsubmit-start: 2098:| #771 (S-60) | body and 2 comments | 3 new comments by ironbelly
fullsubmit-start: 2100:| #772 (S-53) | 2 comments (7145753424, 7183243879) | no new comment (same two ids). Events by ironbelly
fullsubmit-start: 2101:| #818 (S-62) | body and 1 comment | 2 new comments by ironbelly
fullsubmit-start: 2104:| #755 (S-103) | body and 3 comments (7132516268, 7137286315, 7183238714) | 4 new comments by ironbelly
fullsubmit-start: 2106:Also moved without a register row
fullsubmit-start: 2159:Board fields of #774 (item `PVTI_lADODPJUp84Bo16jzhLjMCw` in the B8 read, 2026-12-01T08
fullsubmit-start: 2199:| 421 | simplification | "S-16 line 184
fullsubmit-start: 2201:| 423 | simplification | "which is what #818 would flag or refuse and what #722 calls unprovable" | a quotation of K-4; Part 2
fullsubmit-start: 2235:| 557, 566 | G3.c1 | "(`refs/chains.md
fullsubmit-start: 2239:| 547 | premise | "At the pin (S-253; PR #944, S-243)
fullsubmit-start: 2245:| 571 | decided cover | "761.md
fullsubmit-start: 2248:| 584 | cover items | "Iteration 3, Status Backlog, size M, assignee ironbelly, labels enhancement and issue-watch
fullsubmit-start: 2250:| 588 | cover items | "a Full Submit claim at Spec or Plan runs on to `/sc
fullsubmit-start: 2251:| 589 | cover items | ""Do not edit the "Status to command" bullet or the Full Submit push rule." (that bullet holds the false sentence, #772 owns it)" | a quotation of #918; for information, `git blame` at pin 2 gives both bullets to PR #968 (src/superclaude/core/WORKER-CONTRACT.md
fullsubmit-start: 2254:| 595 | state | "still none at the re-read of 2026-12-01T02
fullsubmit-start: 2255:| 598 | remaining | "Not in code
fullsubmit-start: 2263:| 613 | simplification | "S-04 line 246 already lets the Full Submit launched agent push its feature branch on a go that is given before the commits exist" | `src/superclaude/core/WORKER-CONTRACT.md
fullsubmit-start: 2264:| 614 | simplification | "At the pin that chain is in code at levels `full` and `full submit` (PR #944, S-243) and #891 is CLOSED `completed` (S-43); R37 and R38 are still silent on it" | the chain at levels full and full submit is `refs/chains.md
fullsubmit-start: 2267:| 618 | conflicts | "#772 question (a) is open ... while #772 (a) and (b) still have no answer (S-53)" and "At the pin that side is code
fullsubmit-start: 2270:| 625 | owner decision | "At the pin this is in code from Spec and Plan at levels `full` and `full submit`, inside one agent run with the coordinator's `advance` moves (`refs/chains.md
fullsubmit-start: 2291:| 685 | cover items | "#755 (S-103, Iteration 3, story file exists) asks for a Run rule in `WORKER-CONTRACT.md`
fullsubmit-start: 2299:| 748, 756 | G5.c1 | "no list verb among the 11 verbs, the sweep does not read `dispatch.json`). At the pin the same holds
fullsubmit-start: 2303:| 730 | premise | "At the pin (S-253, reads 2026-12-01T06
fullsubmit-start: 2307:| 752 | coverage | "Nothing is `built` for any sub-claim. #949 (S-247), filed after the baseline, is a second cover item for G5.c1 at the levels worktree and full only (see the claim table), so G5.c1 stays `partly`" | PR #968 (S-258) (merged 2026-12-01T07
fullsubmit-start: 2312:| 781 | cover items | the #755 row, role neighbour
fullsubmit-start: 2314:| 786 | state | "At the pin still none (S-253)
fullsubmit-start: 2350:| pull request | IronbellyOrg/IronClaude | #968 | closed, merged; `54c4440c3ca0e366cc80448e38c91cb04aae0d74`, 2026-12-01T07
fullsubmit-start: 2395:| L912 | premise | "...worker
fullsubmit-start: 2404:| L974 | simplification / 7d | "...7d, worker (the starting table says "to find")
fullsubmit-start: 2443:| L1097 | premise / G9.c1 | "...The module docstring, lines 4 and 5
fullsubmit-start: 2457:| L1122 | coverage / search record | "...#772 Backlog, Iteration 3, size M, assignee ironbelly, no Pipeline; #698 Status Spec, Iteration 3, size M, assignee ironbelly, Pipeline Worktree." | Part 2 (board 2026-12-01T08
fullsubmit-start: 2459:| L1129 | cover items / #891 (S-43) | "...The coordinator's documented plan-approval flow mirrors the label and Status after approval (`src/superclaude/core/WORKER-CONTRACT.md
fullsubmit-start: 2460:| L1130 | cover items / #772 (S-53) | "...Status Backlog, Iteration 3, size M, assignee ironbelly \| board 05
fullsubmit-start: 2465:| L1137 | state | "...at the pin the same holds, the brief, its builder and its test being unchanged (premise, S-253). #891 was `planned-unscheduled` at the read of 2026-11-29 (a partial claim run, no pull reques..." | pin 2
fullsubmit-start: 2468:| L1144 | remaining | "...If the chain of #891 or #772 (a) is built, the same answer is needed for a Spec worker that is followed by a Plan stage (the `volatile` plan names it; K-3 carries the stage-flow conflict). A..." | level-none rows (worker-brief.txt
fullsubmit-start: 2470:| L1154 | conflicts | "**conflicts**
fullsubmit-start: 2482:| L1177 | premise / G10.c1 | "...The stage command never builds
fullsubmit-start: 2483:| L1177 | premise / G10.c1 | "...S-04 line 297 (Grep now)
fullsubmit-start: 2484:| L1177 | premise / G10.c1 | "...At level `none` the worker brief has no implement row either
fullsubmit-start: 2487:| L1177 | premise / G10.c1 | "...At level `full` the launched agent runs `/sc
fullsubmit-start: 2488:| L1177 | premise / G10.c1 | "...in place of the sentence of S-81 line 81, `refs/claim.md
fullsubmit-start: 2513:| L1205 | coverage / decided cover | "...At the pin the Plan row's level `full` cell reads "as above, then continues with the implement step of the chain (section 14.4)" (`issue-watcher-status-pipelines.md
fullsubmit-start: 2517:| L1213 | coverage / search record | "...#772 Iteration 3, Backlog, size M, assignee ironbelly; #818 Iteration 3, Backlog, no size, assignee ironbelly; #825 Iteration 3, Backlog, size S, assignee ironbelly; #891 Iteration 3, Status..." | Part 2 (board 2026-12-01T08
fullsubmit-start: 2518:| L1219 | cover items / #772 (S-53; story S-29, `E1-ryan.md
fullsubmit-start: 2524:| L1227 | cover items / #924 (S-72) and Coder#554 (S-75) | "...a Full Submit claim at Spec or Plan runs on to `/sc
fullsubmit-start: 2525:| L1228 | cover items / #825 (S-147), #678 (S-148), Coder#544 (S-149), #818 (S-62),  | "...#818 Iteration 3, Backlog; #832 CLOSED \| bodies read 05
fullsubmit-start: 2527:| L1232 | state | "...`planned-scheduled` for the decision (#772
fullsubmit-start: 2555:| L1282 | claims / G11.c1 (sub-claim) | "- G11.c1
fullsubmit-start: 2562:| L1274 | premise | "...#771 (S-60), #799 (S-117), PR #683 (S-158) and PR #711 (S-159) have the state and revision their rows record (re-compared in this run)." | Part 2
fullsubmit-start: 2563:| L1275 | premise / G11.c1 | "...S-04 line 246 (read now)
fullsubmit-start: 2580:| L1302 | coverage / search record | "...#771 Iteration 3 (start 2026-11-23), Backlog, size M, assignee ironbelly, milestone rel-7.0.0, label issue-watch
fullsubmit-start: 2582:| L1309 | cover items / #771 (S-60; story S-28, `E1-ryan.md
fullsubmit-start: 2628:| L1394 | coverage / search record | "...#774 Iteration 3 (start 2026-11-23), Backlog, size M, assignee ironbelly, milestone rel-7.0.0, labels enhancement and issue-watch
fullsubmit-start: 2630:| L1401 | cover items / #774 part B (S-58; story S-30; `E1-ryan.md
fullsubmit-start: 2687:| L1495 | coverage / search record | "...#816 Iteration 3, Backlog, no size, assignee ironbelly, milestone rel-7.0.0; #774 Iteration 3, Backlog, size M, assignee ironbelly, milestone rel-7.0.0; #717 Backlog, no Iteration, size XL,..." | Part 2 (board 2026-12-01T08
fullsubmit-start: 2689:| L1504 | cover items / #774 item A.8 (S-58; story S-30; `E1-ryan.md
fullsubmit-start: 2706:- gap-7 L912 (premise)
fullsubmit-start: 2716:- gap-9 L1122 (coverage / search record)
fullsubmit-start: 2717:- gap-9 L1130 (cover items / #772 (S-53))
fullsubmit-start: 2718:- gap-9 L1137 (state)
fullsubmit-start: 2724:- gap-10 L1177 (premise / G10.c1)
fullsubmit-start: 2729:- gap-10 L1213 (coverage / search record)
fullsubmit-start: 2730:- gap-10 L1219 (cover items / #772 (S-53; story S-29, `E1-ryan.md
fullsubmit-start: 2731:- gap-10 L1225 (cover items / launch-level guard (S-139, S-140, S-141))
fullsubmit-start: 2732:- gap-10 L1228 (cover items / #825 (S-147), #678 (S-148), Coder#544 (S-149), #818 (S-62), )
fullsubmit-start: 2749:- gap-11 L1302 (coverage / search record)
fullsubmit-start: 2750:- gap-11 L1309 (cover items / #771 (S-60; story S-28, `E1-ryan.md
fullsubmit-start: 2764:- gap-12 L1394 (coverage / search record)
fullsubmit-start: 2765:- gap-12 L1401 (cover items / #774 part B (S-58; story S-30; `E1-ryan.md
fullsubmit-start: 2782:- gap-13 L1495 (coverage / search record)
fullsubmit-start: 2783:- gap-13 L1504 (cover items / #774 item A.8 (S-58; story S-30; `E1-ryan.md
fullsubmit-start: 2955:| 1851 | coverage (search block) | 3, size M, ironbelly; #818 Backlog, Iteration 3, no size, ironbelly; #839 Backlog, no Iteration, no size, no assignee; #900 Backlog, no Iteration, no size, ironbelly; #928 Backlog, no Iteration, no si | #818 board item at 2026-12-01T08
fullsubmit-start: 2962:| 1871 | cover items | \| #818 (S-62) \| neighbour (K-4 side A)
fullsubmit-start: 2984:| 1917 | premise, G18.c3 | the same words; `claim.md
fullsubmit-start: 2985:| 1918 | premise, G18.c4 | install and paid run". Against them
fullsubmit-start: 3002:| 1942 | coverage | - G18.c1, c2, c4, c5, c6
fullsubmit-start: 3003:| 1943 | coverage | - G18.c3 and c7
fullsubmit-start: 3014:| 1963 | cover items | \| #774 (S-58) \| owner of G18.c1, c2, c4, c5, c6 and (with #772) c3, c7 \| OPEN; board 2
fullsubmit-start: 3015:| 1964 | cover items | \| #772 (S-53) \| owner of G18.c3 and c7 (K-6); not named by the story for gap 18 \| OPEN; board 2
fullsubmit-start: 3033:| 1999 | re-check when | rows for #823 change. Fired after the baseline
fullsubmit-start: 3157:| 307 | summary, table row | \| 3 \| Issues don't move between stages. \| still applies \| `partly` \| `planned-scheduled` (#772, the decision); `planned-unscheduled` (#891, the build and chain work) \| #772 question (a); #891 \| owner | #772 board Status Spec, Iteration 3, Pipeline Full Submit, size M (Part 2); the row names no Status | unchanged
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2558
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2292
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2293
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2583
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2604
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2631
runrule-348-credit: .dev/issues/761/gap-coverage-761.draft.md:700
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2204
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2229
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2274
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2323
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2606
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2658
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2757
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:3033
duties-scope: .dev/issues/761/gap-coverage-761.draft.md:451
duties-scope: .dev/issues/761/gap-coverage-761.draft.md:548
duties-scope: .dev/issues/761/gap-coverage-761.draft.md:645
duties-scope: .dev/issues/761/gap-coverage-761.draft.md:828
duties-scope: .dev/issues/761/gap-coverage-761.draft.md:1097
duties-scope: .dev/issues/761/gap-coverage-761.draft.md:1178
duties-scope: .dev/issues/761/gap-coverage-761.draft.md:1276
duties-scope: .dev/issues/761/gap-coverage-761.draft.md:1368
duties-scope: .dev/issues/761/gap-coverage-761.draft.md:1462
duties-scope: .dev/issues/761/gap-coverage-761.draft.md:1916
duties-scope: .dev/issues/761/gap-coverage-761.draft.md:2010
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:361
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:418
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:456
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:490
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:507
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:539
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:544
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:584
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:648
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:667
duties-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:703
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:644
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2216
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2291
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2292
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2312
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2375
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2399
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2490
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2583
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2604
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2606
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2631
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2639
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2707
readtime-cover: draft line 89
readtime-cover: draft line 154
line-basis: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2088
line-basis: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2167
line-basis: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2174
line-basis: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2382
line-basis: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2832

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.

3da0bf943e03891a927792177851c5ba71fa9e19
Review one task for spec compliance.

Task brief: ## Task 3: Re-read the three script-only corrections and write the findings

Covers: REQ-1081002

Write `./artifacts/reread-corrections.md` (stub first). The three corrections were checked by script only: F2.1 of Task 6 (`open-findings-t6.md`: the sentence in the gap 8 cover-items row of #816, S-125, that ends the last hunk of the zero-context diff of `src/superclaude/cli/issue_watch/cycle.py` "at line 1361 of pin 1"); F2.1 of Task 7 (`open-findings-t7.md`: the read-time cell of register row S-125 and the S-27 remark of the same file); and F4.1 and F4.2 of Task 11 (`open-findings-t11.md`: the 15 rebuilt lines of the change-log block whose quoted words must be in their feed records, and the line L433 with the scan sentence). All three files are in `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/`. The 15 rebuilt lines are named only in `retries/T11/review-2.md` of that folder, line 9 (L343, L353, L381, L388, L409, L436, L446, L593, L665, L675, L693, L695, L696, L845, L1193) and L433 on its line 10; those L numbers and the draft line numbers there are numbers of the old draft, so find each line in the document by its text.

For the Task 6 correction, re-run `git diff -U0 44e877319 02076ed80ce47ac078d15bfacec47827b6722953 -- src/superclaude/cli/issue_watch/cycle.py`, count the `@@` headers and read the last one. For the Task 7 correction, read the cells of rows S-125 and S-27 in the `register` section against line 122 of `.dev/iterations/iteration-3/epics/E1-ryan.md` and the re-check times the notes of the two rows state. For the Task 11 correction, take each of the 15 rebuilt change-log lines and check that every phrase it quotes appears in the record of `artifacts/change-feed.md` it names, and read line L433 and the scan sentence against the feed. Write each result as `confirmed`, `wording fix` (exact before and after) or `held for owner`, with the command that produced it.

Acceptance criteria:
- `./artifacts/reread-corrections.md` has one section for each of the three corrections, each ending in one of the three outcomes with the command or read that supports it, and the Task 11 section lists all 15 lines (named from `retries/T11/review-2.md`) with a result each.
- The document is not changed by this task, and the file states that the check is by an agent and is not the confirmation of a person.

AC ids (one per acceptance bullet, in order):
T3.AC1: `./artifacts/reread-corrections.md` has one section for each of the three corrections, each ending in one of the three outcomes with the command or read that supports it, and the Task 11 section lists all 15 lines (named from `retries/T11/review-2.md`) with a result each.
T3.AC2: The document is not changed by this task, and the file states that the check is by an agent and is not the confirmation of a person.
Global constraints: ## Constraints

- The document is `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`, taken as it stands in this checkout. It already holds Clay's answers to all 18 slots (decision log P4, pull request 1106), so the issue text that calls the slots open is out of date.
- Frozen lines are defined at line level, and Task 2 saves them before any edit. In the 18 gap entries (headings `### Gap 1:` to `### Gap 18:`) a line is frozen when it starts with `**coverage**:`, `**state**:`, `**owner decision**:` or `decided cover:`, or when it is a claim-table row (it starts with `| G` followed by the gap number, `.c` and the claim number, for example `| G14.c1 |`). Also frozen: the header line that starts with `status:`, and the whole block from the heading `### P2: approval record` down to the line before the heading `### Change log` (the P2 approval, the P4 decision log and the P5 lines). A wording fix is never made in the same pull request as a change to a frozen line. A change that would alter a frozen line goes into `./artifacts/owner-hold.md` and not into the document.
- The confirmation by a person is the owner's. This plan prepares the evidence and applies wording fixes; no file written by it may say that a person has confirmed anything, and the `Owner confirmation:` field of `./artifacts/owner-hold.md` stays empty.
- Reads of GitHub use only the read-only commands `gh issue view` (it also reads a pull request by its number), `gh pr view` and `gh pr diff` (the session's launch guard blocks the raw `gh` endpoint form), on the IronbellyOrg repositories IronClaude, Coder, IronOrca and IronFlow, with `--repo IronbellyOrg/<repo>` on every call. The field `stateReason` exists only for `gh issue view --json`; `gh pr view --json` has no such field. Nothing is posted to an issue, a label, a Project field or a pull request, and no owner slot is answered.
- The scripts of the archived package are edited only by adding comment lines; they are never run, because they read a draft that was never committed.
- No product code under `src/` or `tests/` changes. The pins are the commits named in the document header: `44e877319` (baseline), `02076ed80ce47ac078d15bfacec47827b6722953` (pin 1), `6cc2e8291258e25d6fce531a72137ee8a7b0002e` (pin 2) and `0a1a8f8dece935a2d071914b24cad916824b8c7f` (the tip the post-pin counts are made at). All four exist in this checkout.
- Line numbers in the feed (`artifacts/change-feed.md`), the change log and the review records of the revision package are line numbers of the old draft, not of the document (offsets of 12 and 41 were found); every edit named by them is located in the document by its text.
- Reading is bounded by what each task names. An item that is not read is left listed with the reason, and that is an allowed outcome.
Start sha: 3da0bf943e03891a927792177851c5ba71fa9e19
Diff against the start snapshot: 
NEW FILE (untracked, not in the start snapshot): .dev/tasks/to-do/TASK-WF-issueSummary-20261211-031839/artifacts/reread-corrections.md
1	# Re-read of the three script-only corrections (Task 3)
2	
3	This check is by an agent. It is not the confirmation of a person: the `Owner confirmation:` field of `./artifacts/owner-hold.md` is the owner's and stays empty.
4	
5	Document: `/home/coder/workspaces/worktrees/IronClaude/issue-1081/.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md` (3567 lines, as it stands in this checkout; `git status --short` on it is empty, so this task changed nothing in it).
6	Records: `/home/coder/workspaces/worktrees/IronClaude/issue-1081/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/` (called `$A` below).
7	Allowed outcomes: `confirmed`, `wording fix`, `held for owner`. Read-only commands only (`git diff`, `git show`, `git log`, `grep`, `sed -n`, `wc`, and two small read-only Python scripts kept in `/tmp`, listed under correction C). No `gh` call was made.
8	
9	Sections A, B and C follow.
10	
11	## A. F2.1 of Task 6: the last hunk of the cycle.py diff, "line 1361 of pin 1"
12	
13	What it is: `$A/open-findings-t6.md` F2.1 says the sentence once read "line 1362 of pin 1" and was corrected, without a further independent review, to "the last following line 1199 of the baseline and ending at line 1361 of pin 1".
14	
15	Where in the document: heading `### Gap 8: Any comment after approval cancels it, silently.` (line 1049); the cover-items row `| #816 (S-125) | neighbour (does not cover) | ...` at line 1094 (not a frozen line: it does not start with `| G8.c`). The sentence reads: "... `git diff -U0 44e877319 02076ed80ce47ac078d15bfacec47827b6722953 -- src/superclaude/cli/issue_watch/cycle.py`, range-level, limit none, count 0 hunks reaching lines 1416 to 1418, total 19 hunks, the last following line 1199 of the baseline and ending at line 1361 of pin 1, S-265, 2026-12-01T23:06:38Z; S-253)". (The same sentence is restated at line 3555, the `Not fully re-read` list.)
16	
17	Commands and reads:
18	1. `git diff -U0 44e877319 02076ed80ce47ac078d15bfacec47827b6722953 -- src/superclaude/cli/issue_watch/cycle.py | grep -c '^@@'` printed 19.
19	2. The same diff piped to `grep '^@@' | awk '{print NR": "$2" "$3}'` lists hunks 1 to 19; the last is hunk 19: `-1199,0 +1359,3` (full header `@@ -1199,0 +1359,3 @@ class _Cycle:`), and hunk 18 is `-1189,0 +1348`. Largest old-side position 1199, largest new-side line 1361 (1359 + 3 - 1); no hunk reaches lines 1416 to 1418 on either side, so "count 0 hunks reaching lines 1416 to 1418" holds.
20	3. The tail of the diff shows the three added lines: `if item.status_name == "Implement":`, `# No child is known to run: keep the source Status for a reset retry.`, `self._set(record.restore_seen_status(self.doc, c.n, c.seen_prior))`.
21	4. `git show 02076ed80ce47ac078d15bfacec47827b6722953:src/superclaude/cli/issue_watch/cycle.py | sed -n '1357,1363p'` puts those three lines at 1359, 1360 and 1361, and line 1362 is `if outcome.kind == "unknown":` (so "1362" was the wrong end). `git show 44e877319:src/superclaude/cli/issue_watch/cycle.py | sed -n '1197,1201p'` shows baseline line 1199 is `return "launched", "launched"`, which the insertion follows.
22	5. Read the sentence in the document at line 1094 (`sed -n 1094p`).
23	
24	Result: header count 19 equals "total 19 hunks"; last header read; "following line 1199 of the baseline" and "ending at line 1361 of pin 1" both match it.
25	
26	Not read: the time stamps in the sentence (2026-12-01T23:06:38Z) and the S-265 and S-253 row references were not re-checked here; they are not what this correction is about.
27	
28	Outcome: `confirmed`
29	
30	## B. F2.1 of Task 7: read-time cell of register row S-125 and the S-27 remark
31	
32	What it is: `$A/open-findings-t7.md` F2.1 says the read-time cell of S-125 (#816) stopped at 04:50Z while its note says the decided text at `E1-ryan.md:122` (S-27) was re-read at 04:51Z; the cell was corrected to hold "2026-11-29T04:51Z (re-read of S-27, `E1-ryan.md:122`)". The remark: S-27's own read-time cell held only 2026-11-29T03:33Z.
33	
34	Where in the document: heading `## Source register` (line 24); row S-27 at line 56 and row S-125 at line 154 (both rows are in the `register` section, so they are not frozen lines; the column list is on line 28: ID, kind, repo, number or path, URL, state at read time, revision, read time (UTC), note).
35	
36	Commands and reads:
37	1. `sed -n '56p;154p'` of the document: the read-time cell of S-125 reads "2026-11-29T04:48Z to 04:50Z; 2026-11-29T04:51Z (re-read of S-27, `E1-ryan.md:122`); 2026-11-29T08:27Z to 08:29Z (Task 27); 2026-12-01T03:58:30Z ...". Its note says "board fields read 2026-11-29T04:50Z", "the decided text at `E1-ryan.md:122` (S-27) re-read 2026-11-29T04:51Z" and "Re-check (Task 27, 2026-11-29T08:27Z to 08:29Z): no change". Cell and note agree: 04:48Z to 04:50Z covers the board read, 04:51Z is the line 122 re-read, 08:27Z to 08:29Z is the Task 27 re-check.
38	2. The read-time cell of S-27 reads "2026-11-29T03:33Z; 2026-11-29T04:51Z (re-read of line 122 for #816, cited by S-125); 2026-11-29T08:27Z to 08:29Z (Task 27, as the note states)"; its note says "Re-check (Task 27, 2026-11-29T08:27Z to 08:29Z): no change." So the S-27 remark (cell held only 03:33Z) is now settled in the document: the 04:51Z re-read and the Task 27 re-check are both in the cell (the document's own line 3556 says Task 11 added them).
39	3. `tr -cd '|'` on lines 154 and 56 prints 10 pipes each: 9 columns, so the cell edit did not break the row shape.
40	4. Source: `git show 44e877319:.dev/iterations/iteration-3/epics/E1-ryan.md | wc -l` prints 436 (the S-27 row says 436 lines); `git log -1 --format='%h %cI' 44e877319 -- .dev/iterations/iteration-3/epics/E1-ryan.md` prints `9b2dd576e 2026-11-26T13:11:09Z` (the S-27 row: last change `9b2dd576e` 2026-11-26T13:11:09Z). Line 122 at the baseline (`git show 44e877319:<path> | sed -n '120,123p'`) and in this checkout (`sed -n '120,122p'`) is the same: "**Question:** Where does the alert after three bad watcher runs go; does the check cover skipped issues and the stop at 100? **Decided:** A ClickUp message (outside the workspace, so it works when the workspace is stopped); yes to both." It is under the `- **Decided for this work:**` bullet, and it is the text the document quotes at lines 909, 1537, 1630, 1722 and 1767. The file changed once after the baseline (`ccc5fffd7`, 2026-12-03), but lines 120 to 122 are unchanged and the file still has 436 lines.
41	
42	Result: the S-125 cell agrees with its note and with S-27's cell, both rows keep 10 pipes, and line 122 of the source is the text the notes point to.
43	
44	Not read: the real clock times of the 2026-11-29 reads (04:48Z to 04:51Z, 08:27Z to 08:29Z) cannot be re-measured now; only agreement between the cells, the notes and the source text was checked. Other rows that no task edited (S-01 to S-37 and later) that may omit the 08:27Z re-check time were not scanned (the document lists this at line 3556 as UNVERIFIED).
45	
46	Outcome: `confirmed`
47	
48	## C. F4.1 and F4.2 of Task 11: the 15 rebuilt change-log lines, line L433 and the scan sentence
49	
50	What it is: `$A/open-findings-t11.md` F4.1 (15 rebuilt log lines whose quoted words were not in their feed records) and F4.2 (line L433 carried no changed word; the scan sentence named no command or pattern). The 15 lines and L433 are named only in `$A/retries/T11/review-2.md`: line 9 (F4.1) lists L343, L353, L381, L388, L409, L436, L446, L593, L665, L675, L693, L695, L696, L845, L1193; line 10 (F4.2) holds L433 and the scan sentence. The `L<n>` label of a log line is the line number of its record in `$A/change-feed.md` (1442 lines); the draft line numbers inside review-2.md (2739, 2644, 2778) are old-draft numbers and were not used.
51	
52	Where in the document: `### Change log` (line 2665), the log lines from line 2686 on; the scan sentence is inside the paragraph at line 2685 ("Log lines, one per `change` or `fast-forward` record ... checked again in the correction pass of Task 11 by the read-only checker `chk3.py` ..."), and the one-to-one check is at line 3540. The change-log block is after `### Change log`, so none of these lines is frozen (the frozen block ends before it).
53	
54	Commands and reads:
55	1. `grep -n '^- L<n> '` over the document for each label: exactly one line per label (current line numbers in the table below).
56	2. `sed -n "<n>p"` of `$A/change-feed.md` for each label: every record is a `change` record and its task label equals the label on the log line (T7, T7, T8, T8, T8, T8, T9, T9, T12, T13, T13, T14, T14, T14, D3, D8).
57	3. A read-only script (`uv run python -I /tmp/ironclaude-t3-chk.py <document> <feed>`, written for this task; it reads two files and prints) took the what field (third ` | ` field) of each of the 16 lines, cut out its double-quoted stretches, split them at ` ...`, and tested each stretch as a contiguous substring of the record at that feed line. Result: for all 16 lines 0 stretches missing from the record. For L433 there are no double quotes (it uses single quotes); I read it by hand (see below). For L675 the quote marks in the line are an odd number (the text 'after "allowed Status"; also R22 and R23" added "(at ...' is copied from the record), so the script paired them wrongly; I compared that stretch by eye (below).
58	4. Each line read by eye against its record, for where the last quoted stretch starts. Rule used (the one the document states at line 2685): the quoted words are one unbroken stretch of the record that starts at the changed words, either right after a change marker (`added "`, `became "`, `gained "`) or after words that the record repeats from its before-text.
59	5. `grep -c -E '^(change|fast-forward) \| '` of the feed prints 851; `sed -n '/^### Change log/,$p' <document> | grep -c -E '^- (FF )?L[0-9]+ [TD][0-9]+ \| '` prints 851.
60	6. Feed lines 1440, 1441 and 1442 read in full (they are the D11 records of the correction pass).
61	
62	### The 15 lines of review-2.md line 9, with L433
63	
64	| L label | current document line | quoted words checked against feed record at that line | result |
65	|---|---|---|---|
66	| L343 | 2753 | before "On the board: yes (Iteration 3, Status Plan, Pipeline Full, read now)." and after "after the baseline CLOSED `completed`, project 2 Status Done (S-43)." both in the record; the after quote starts after the repeated words "...read now);" | confirmed |
67	| L353 | 2763 | "the chain is #891's." and "(CLOSED `completed`, S-43; in code in part at the pin, PR #944, S-243)." both in the record; starts after the repeated "the chain is #891's " | confirmed |
68	| L381 | 2780 | before "the gate opened while #442, #678 and #722 are all OPEN (S-137, S-148, S-42)" and after "were all OPEN (S-137, S-148, S-42); after the baseline #442 closed `completed` 2026-11-30T02:57:31Z with ..." both in the record; after quote starts after the repeated "the gate opened while #442, #678 and #722 " | confirmed |
69	| L388 | 2787 | cover "#891 Step 2 pulls the other way" and "(CLOSED `completed`, S-43; ..." (record: `became "#891 Step 2 pulls the other way (CLOSED `completed`, S-43; built in part by PR #944, S-243)"`); starts after the repeated before-text | confirmed |
70	| L409 | 2808 | "while all three issues are OPEN." and "were OPEN (after the baseline #442 closed `completed` 2026-11-30T02:57:31Z with no closing comment, S-137; ..." both in the record; starts after the repeated "while all three issues " | confirmed |
71	| L436 | 2821 | before "Plan-approval route (the pipeline, comments). `stage_predicates.py:130` to `:138` (S-12):" and after "At the baseline `stage_predicates.py:130` to `:138` (S-12):" both in the record; after quote starts after the repeated "Plan-approval route (the pipeline, comments). " | confirmed |
72	| L446 | 2831 | role "neighbours that wait for #722 or #698" and "(and, at the read of 2026-11-29, #698, which is now closed with its answers ..." both in the record; starts after the repeated "neighbours that wait for #722 " | confirmed |
73	| L593 | 2918 | before "(21 open labelled issues today against a stop at 100)" and after "(18 open labelled issues at the re-read of 2026-11-30T23:06:16Z, S-203, against a stop at 100)" both in the record in full | confirmed |
74	| L665 | 2958 | after "sweep start to read the file?" added "(At the pin the statements are `src/superclaude/core/WORKER-CONTRACT.md:319`, ... S-253.)" both in the record in full | confirmed |
75	| L675 | 2968 | after "allowed Status"; also R22 and R23" added "(at the pin the code's allow-list also holds Implement, `src/superclaude/cli/issue_watch/predicates.py:321`, PR #944, S-243, S-253; ..." compared by eye: the added text is the first part of the record's added "(at the pin ... S-253; R22's text still names four)" | confirmed |
76	| L693 | 2976 | "Live; true for a manual claim, false for a watcher stage claim." and "at the baseline. At the pin still live, narrowed: true also for a watcher ..." both in the record; starts after the repeated "...false for a watcher stage claim " | confirmed |
77	| L695 | 2978 | "yes (narrowed)" and "(narrowed; at the pin false only for a watcher claim at level `full` from Research or Debug, S-253)" both in the record; starts after the repeated "yes " | confirmed |
78	| L696 | 2979 | before "`fully` (if done as written; the requirements record waits for question 4)" and after "question 4 answered 2026-12-01: the requirements record is kept with a one-line note, S-58)" both in the record; starts after the repeated "`fully` (if done as written; " | confirmed |
79	| L845 | 3062 | after "- Options, from #771's own list" added "(the pin 2 choice of the design, S-266, is added to each; the design ..." both in the record (the record's added text has a leading space and then the same words) | confirmed |
80	| L1193 | 3347 | the text gained, line by line: "(answered in part on 2026-12-01, comment 7301654958; the budget and the wording of `WORKER-CONTRACT.md:359` ..." is the first gained fragment of the record, in the record in full up to the cut | confirmed |
81	| L433 (F4.2) | 2819 | what field is now: "repair of review findings F1.1 to F1.3: draft line 1169 (claim G10.c3) 'no test names the new paragraph' became 'checked by two other tests at the pin' with their lines; ..." Both single-quoted stretches are in the record at feed line 433 ("repair of review findings F1.1 to F1.3: draft line 1169 (claim G10.c3) 'no test names the new paragraph' became 'checked by two other tests at the pin' with their lines;"). The line now carries the changed words ('checked by two other tests at the pin'), which F4.2 said it lacked. | confirmed |
82	
83	Side remark on L433 (not part of F4.2, not changed): the source field of L433 reads "git grep over tests at the pin pin 1 (S-253, read ..." (the record says "at the pin 02076ed8..."; the commit hash was replaced by "pin 1" after the word "pin"). The same "pin pin 1" appears in L363 (line 2773) and L533 (line 2882). It is a typo in non-frozen log lines. If Task 4 is to fix wording, "at the pin pin 1" to "at pin 1" is a non-frozen fix; I do not make it here, and it does not change the outcome of this correction.
84	
85	### The scan sentence (F4.2), document line 2685
86	
87	The sentence says: the checker `chk3.py`, run as `uv run python -I chk3.py <draft file> <feed file>`, cuts each what field into runs of words at quote marks and ` ...`, requires each run of four or more words to be a substring of its record and the last quoted stretch to start right after a change marker or after repeated before-text; "line-level, substring, case-sensitive, limit none, count 851 lines checked, 851 lines whose quoted words are a substring of their record and start at the changed words, 0 lines flagged, total 851 lines, 2026-12-02T05:40:53Z; before the correction the same checker flagged 50 of 849 lines, and the 50 were rebuilt, L433 among them".
88	
89	Read against the feed:
90	- 851 records and 851 log lines: re-counted (reads 5 above): 851 and 851. Matches "851 records and 851 lines" in the same paragraph and the one-to-one check at line 3540.
91	- "50 ... were rebuilt, L433 among them": feed line 1441 lists 50 record numbers (343, 353, 381, 388, 409, 433, 435, 436, 437, 446, 476, 502, 543, 593, 602, 640, 644, 659, 662, 665, 675, 687, 691, 693, 695, 696, 721, 815, 845, 851, 873, 883, 947, 962, 1082, 1083, 1103, 1193, 1258, 1259, 1260, 1268, 1339, 1404, 1406, 1408, 1410, 1437, 1438, 1439; counted 50); all 16 labels of this section are in it.
92	- "849 lines" before: feed line 1440 says "845 records and 845 lines" became "849 records and 849 lines".
93	- "851 lines checked, 0 lines flagged": feed line 1442 says "851 lines checked, 0 lines flagged". For the 16 lines named here I got 0 of 16 flagged with my own script (read 3), which supports it for those lines.
94	- The sentence names the command, the pattern (runs of four or more words, substring), the scope (line-level), limit none and the counts, which is what F4.2 asked for.
95	
96	Not read: `chk3.py` is not in the revision package folder, not in the checkout, and not elsewhere on this host (`find / -name chk3.py` finds nothing), so the whole-log run (851 lines, 0 flagged) was not repeated. My whole-log attempt with a simplified script (double-quoted stretches only) flagged 23 lines, from quote handling only (for example L581 and L849 convert the record's inner double quotes to single quotes, and some lines use single quotes as the outer quote); it is not the checker of the document and no conclusion is drawn from it about lines outside this section. The time 2026-12-02T05:40:53Z, the "start at the changed words" rule and "flagged 50 of 849" are not in any feed record (feed lines 1441 and 1442 are stamped 2026-12-02T05:40:31Z; the sentence's time is the parent's later re-run, as `open-findings-t11.md` says), so they rest on `open-findings-t11.md` only.
97	
98	Outcome: `confirmed` (15 of 15 lines confirmed, L433 confirmed, scan sentence confirmed as far as the feed and the counts above reach; no wording fix, nothing held for owner). The two `not read:` items above stay as stated.
99	

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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

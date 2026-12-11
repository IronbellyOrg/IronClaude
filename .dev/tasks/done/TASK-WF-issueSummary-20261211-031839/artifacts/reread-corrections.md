# Re-read of the three script-only corrections (Task 3)

This check is by an agent. It is not the confirmation of a person: the `Owner confirmation:` field of `./artifacts/owner-hold.md` is the owner's and stays empty.

Document: `/home/coder/workspaces/worktrees/IronClaude/issue-1081/.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md` (3567 lines, as it stands in this checkout; `git status --short` on it is empty, so this task changed nothing in it).
Records: `/home/coder/workspaces/worktrees/IronClaude/issue-1081/.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/` (called `$A` below).
Allowed outcomes: `confirmed`, `wording fix`, `held for owner`. Read-only commands only (`git diff`, `git show`, `git log`, `grep`, `sed -n`, `wc`, and two small read-only Python scripts kept in `/tmp`, listed under correction C). No `gh` call was made.

Sections A, B and C follow.

## A. F2.1 of Task 6: the last hunk of the cycle.py diff, "line 1361 of pin 1"

What it is: `$A/open-findings-t6.md` F2.1 says the sentence once read "line 1362 of pin 1" and was corrected, without a further independent review, to "the last following line 1199 of the baseline and ending at line 1361 of pin 1".

Where in the document: heading `### Gap 8: Any comment after approval cancels it, silently.` (line 1049); the cover-items row `| #816 (S-125) | neighbour (does not cover) | ...` at line 1094 (not a frozen line: it does not start with `| G8.c`). The sentence reads: "... `git diff -U0 44e877319 02076ed80ce47ac078d15bfacec47827b6722953 -- src/superclaude/cli/issue_watch/cycle.py`, range-level, limit none, count 0 hunks reaching lines 1416 to 1418, total 19 hunks, the last following line 1199 of the baseline and ending at line 1361 of pin 1, S-265, 2026-12-01T23:06:38Z; S-253)". (The same sentence is restated at line 3555, the `Not fully re-read` list.)

Commands and reads:
1. `git diff -U0 44e877319 02076ed80ce47ac078d15bfacec47827b6722953 -- src/superclaude/cli/issue_watch/cycle.py | grep -c '^@@'` printed 19.
2. The same diff piped to `grep '^@@' | awk '{print NR": "$2" "$3}'` lists hunks 1 to 19; the last is hunk 19: `-1199,0 +1359,3` (full header `@@ -1199,0 +1359,3 @@ class _Cycle:`), and hunk 18 is `-1189,0 +1348`. Largest old-side position 1199, largest new-side line 1361 (1359 + 3 - 1); no hunk reaches lines 1416 to 1418 on either side, so "count 0 hunks reaching lines 1416 to 1418" holds.
3. The tail of the diff shows the three added lines: `if item.status_name == "Implement":`, `# No child is known to run: keep the source Status for a reset retry.`, `self._set(record.restore_seen_status(self.doc, c.n, c.seen_prior))`.
4. `git show 02076ed80ce47ac078d15bfacec47827b6722953:src/superclaude/cli/issue_watch/cycle.py | sed -n '1357,1363p'` puts those three lines at 1359, 1360 and 1361, and line 1362 is `if outcome.kind == "unknown":` (so "1362" was the wrong end). `git show 44e877319:src/superclaude/cli/issue_watch/cycle.py | sed -n '1197,1201p'` shows baseline line 1199 is `return "launched", "launched"`, which the insertion follows.
5. Read the sentence in the document at line 1094 (`sed -n 1094p`).

Result: header count 19 equals "total 19 hunks"; last header read; "following line 1199 of the baseline" and "ending at line 1361 of pin 1" both match it.

Not read: the time stamps in the sentence (2026-12-01T23:06:38Z) and the S-265 and S-253 row references were not re-checked here; they are not what this correction is about.

Outcome: `confirmed`

## B. F2.1 of Task 7: read-time cell of register row S-125 and the S-27 remark

What it is: `$A/open-findings-t7.md` F2.1 says the read-time cell of S-125 (#816) stopped at 04:50Z while its note says the decided text at `E1-ryan.md:122` (S-27) was re-read at 04:51Z; the cell was corrected to hold "2026-11-29T04:51Z (re-read of S-27, `E1-ryan.md:122`)". The remark: S-27's own read-time cell held only 2026-11-29T03:33Z.

Where in the document: heading `## Source register` (line 24); row S-27 at line 56 and row S-125 at line 154 (both rows are in the `register` section, so they are not frozen lines; the column list is on line 28: ID, kind, repo, number or path, URL, state at read time, revision, read time (UTC), note).

Commands and reads:
1. `sed -n '56p;154p'` of the document: the read-time cell of S-125 reads "2026-11-29T04:48Z to 04:50Z; 2026-11-29T04:51Z (re-read of S-27, `E1-ryan.md:122`); 2026-11-29T08:27Z to 08:29Z (Task 27); 2026-12-01T03:58:30Z ...". Its note says "board fields read 2026-11-29T04:50Z", "the decided text at `E1-ryan.md:122` (S-27) re-read 2026-11-29T04:51Z" and "Re-check (Task 27, 2026-11-29T08:27Z to 08:29Z): no change". Cell and note agree: 04:48Z to 04:50Z covers the board read, 04:51Z is the line 122 re-read, 08:27Z to 08:29Z is the Task 27 re-check.
2. The read-time cell of S-27 reads "2026-11-29T03:33Z; 2026-11-29T04:51Z (re-read of line 122 for #816, cited by S-125); 2026-11-29T08:27Z to 08:29Z (Task 27, as the note states)"; its note says "Re-check (Task 27, 2026-11-29T08:27Z to 08:29Z): no change." So the S-27 remark (cell held only 03:33Z) is now settled in the document: the 04:51Z re-read and the Task 27 re-check are both in the cell (the document's own line 3556 says Task 11 added them).
3. `tr -cd '|'` on lines 154 and 56 prints 10 pipes each: 9 columns, so the cell edit did not break the row shape.
4. Source: `git show 44e877319:.dev/iterations/iteration-3/epics/E1-ryan.md | wc -l` prints 436 (the S-27 row says 436 lines); `git log -1 --format='%h %cI' 44e877319 -- .dev/iterations/iteration-3/epics/E1-ryan.md` prints `9b2dd576e 2026-11-26T13:11:09Z` (the S-27 row: last change `9b2dd576e` 2026-11-26T13:11:09Z). Line 122 at the baseline (`git show 44e877319:<path> | sed -n '120,123p'`) and in this checkout (`sed -n '120,122p'`) is the same: "**Question:** Where does the alert after three bad watcher runs go; does the check cover skipped issues and the stop at 100? **Decided:** A ClickUp message (outside the workspace, so it works when the workspace is stopped); yes to both." It is under the `- **Decided for this work:**` bullet, and it is the text the document quotes at lines 909, 1537, 1630, 1722 and 1767. The file changed once after the baseline (`ccc5fffd7`, 2026-12-03), but lines 120 to 122 are unchanged and the file still has 436 lines.

Result: the S-125 cell agrees with its note and with S-27's cell, both rows keep 10 pipes, and line 122 of the source is the text the notes point to.

Not read: the real clock times of the 2026-11-29 reads (04:48Z to 04:51Z, 08:27Z to 08:29Z) cannot be re-measured now; only agreement between the cells, the notes and the source text was checked. Other rows that no task edited (S-01 to S-37 and later) that may omit the 08:27Z re-check time were not scanned (the document lists this at line 3556 as UNVERIFIED).

Outcome: `confirmed`

## C. F4.1 and F4.2 of Task 11: the 15 rebuilt change-log lines, line L433 and the scan sentence

What it is: `$A/open-findings-t11.md` F4.1 (15 rebuilt log lines whose quoted words were not in their feed records) and F4.2 (line L433 carried no changed word; the scan sentence named no command or pattern). The 15 lines and L433 are named only in `$A/retries/T11/review-2.md`: line 9 (F4.1) lists L343, L353, L381, L388, L409, L436, L446, L593, L665, L675, L693, L695, L696, L845, L1193; line 10 (F4.2) holds L433 and the scan sentence. The `L<n>` label of a log line is the line number of its record in `$A/change-feed.md` (1442 lines); the draft line numbers inside review-2.md (2739, 2644, 2778) are old-draft numbers and were not used.

Where in the document: `### Change log` (line 2665), the log lines from line 2686 on; the scan sentence is inside the paragraph at line 2685 ("Log lines, one per `change` or `fast-forward` record ... checked again in the correction pass of Task 11 by the read-only checker `chk3.py` ..."), and the one-to-one check is at line 3540. The change-log block is after `### Change log`, so none of these lines is frozen (the frozen block ends before it).

Commands and reads:
1. `grep -n '^- L<n> '` over the document for each label: exactly one line per label (current line numbers in the table below).
2. `sed -n "<n>p"` of `$A/change-feed.md` for each label: every record is a `change` record and its task label equals the label on the log line (T7, T7, T8, T8, T8, T8, T9, T9, T12, T13, T13, T14, T14, T14, D3, D8).
3. A read-only script (`uv run python -I /tmp/ironclaude-t3-chk.py <document> <feed>`, written for this task; it reads two files and prints) took the what field (third ` | ` field) of each of the 16 lines, cut out its double-quoted stretches, split them at ` ...`, and tested each stretch as a contiguous substring of the record at that feed line. Result: for all 16 lines 0 stretches missing from the record. For L433 there are no double quotes (it uses single quotes); I read it by hand (see below). For L675 the quote marks in the line are an odd number (the text 'after "allowed Status"; also R22 and R23" added "(at ...' is copied from the record), so the script paired them wrongly; I compared that stretch by eye (below).
4. Each line read by eye against its record, for where the last quoted stretch starts. Rule used (the one the document states at line 2685): the quoted words are one unbroken stretch of the record that starts at the changed words, either right after a change marker (`added "`, `became "`, `gained "`) or after words that the record repeats from its before-text.
5. `grep -c -E '^(change|fast-forward) \| '` of the feed prints 851; `sed -n '/^### Change log/,$p' <document> | grep -c -E '^- (FF )?L[0-9]+ [TD][0-9]+ \| '` prints 851.
6. Feed lines 1440, 1441 and 1442 read in full (they are the D11 records of the correction pass).

### The 15 lines of review-2.md line 9, with L433

| L label | current document line | quoted words checked against feed record at that line | result |
|---|---|---|---|
| L343 | 2753 | before "On the board: yes (Iteration 3, Status Plan, Pipeline Full, read now)." and after "after the baseline CLOSED `completed`, project 2 Status Done (S-43)." both in the record; the after quote starts after the repeated words "...read now);" | confirmed |
| L353 | 2763 | "the chain is #891's." and "(CLOSED `completed`, S-43; in code in part at the pin, PR #944, S-243)." both in the record; starts after the repeated "the chain is #891's " | confirmed |
| L381 | 2780 | before "the gate opened while #442, #678 and #722 are all OPEN (S-137, S-148, S-42)" and after "were all OPEN (S-137, S-148, S-42); after the baseline #442 closed `completed` 2026-11-30T02:57:31Z with ..." both in the record; after quote starts after the repeated "the gate opened while #442, #678 and #722 " | confirmed |
| L388 | 2787 | cover "#891 Step 2 pulls the other way" and "(CLOSED `completed`, S-43; ..." (record: `became "#891 Step 2 pulls the other way (CLOSED `completed`, S-43; built in part by PR #944, S-243)"`); starts after the repeated before-text | confirmed |
| L409 | 2808 | "while all three issues are OPEN." and "were OPEN (after the baseline #442 closed `completed` 2026-11-30T02:57:31Z with no closing comment, S-137; ..." both in the record; starts after the repeated "while all three issues " | confirmed |
| L436 | 2821 | before "Plan-approval route (the pipeline, comments). `stage_predicates.py:130` to `:138` (S-12):" and after "At the baseline `stage_predicates.py:130` to `:138` (S-12):" both in the record; after quote starts after the repeated "Plan-approval route (the pipeline, comments). " | confirmed |
| L446 | 2831 | role "neighbours that wait for #722 or #698" and "(and, at the read of 2026-11-29, #698, which is now closed with its answers ..." both in the record; starts after the repeated "neighbours that wait for #722 " | confirmed |
| L593 | 2918 | before "(21 open labelled issues today against a stop at 100)" and after "(18 open labelled issues at the re-read of 2026-11-30T23:06:16Z, S-203, against a stop at 100)" both in the record in full | confirmed |
| L665 | 2958 | after "sweep start to read the file?" added "(At the pin the statements are `src/superclaude/core/WORKER-CONTRACT.md:319`, ... S-253.)" both in the record in full | confirmed |
| L675 | 2968 | after "allowed Status"; also R22 and R23" added "(at the pin the code's allow-list also holds Implement, `src/superclaude/cli/issue_watch/predicates.py:321`, PR #944, S-243, S-253; ..." compared by eye: the added text is the first part of the record's added "(at the pin ... S-253; R22's text still names four)" | confirmed |
| L693 | 2976 | "Live; true for a manual claim, false for a watcher stage claim." and "at the baseline. At the pin still live, narrowed: true also for a watcher ..." both in the record; starts after the repeated "...false for a watcher stage claim " | confirmed |
| L695 | 2978 | "yes (narrowed)" and "(narrowed; at the pin false only for a watcher claim at level `full` from Research or Debug, S-253)" both in the record; starts after the repeated "yes " | confirmed |
| L696 | 2979 | before "`fully` (if done as written; the requirements record waits for question 4)" and after "question 4 answered 2026-12-01: the requirements record is kept with a one-line note, S-58)" both in the record; starts after the repeated "`fully` (if done as written; " | confirmed |
| L845 | 3062 | after "- Options, from #771's own list" added "(the pin 2 choice of the design, S-266, is added to each; the design ..." both in the record (the record's added text has a leading space and then the same words) | confirmed |
| L1193 | 3347 | the text gained, line by line: "(answered in part on 2026-12-01, comment 7301654958; the budget and the wording of `WORKER-CONTRACT.md:359` ..." is the first gained fragment of the record, in the record in full up to the cut | confirmed |
| L433 (F4.2) | 2819 | what field is now: "repair of review findings F1.1 to F1.3: draft line 1169 (claim G10.c3) 'no test names the new paragraph' became 'checked by two other tests at the pin' with their lines; ..." Both single-quoted stretches are in the record at feed line 433 ("repair of review findings F1.1 to F1.3: draft line 1169 (claim G10.c3) 'no test names the new paragraph' became 'checked by two other tests at the pin' with their lines;"). The line now carries the changed words ('checked by two other tests at the pin'), which F4.2 said it lacked. | confirmed |

Side remark on L433 (not part of F4.2, not changed): the source field of L433 reads "git grep over tests at the pin pin 1 (S-253, read ..." (the record says "at the pin 02076ed8..."; the commit hash was replaced by "pin 1" after the word "pin"). The same "pin pin 1" appears in L363 (line 2773) and L533 (line 2882). It is a typo in non-frozen log lines. If Task 4 is to fix wording, "at the pin pin 1" to "at pin 1" is a non-frozen fix; I do not make it here, and it does not change the outcome of this correction.

### The scan sentence (F4.2), document line 2685

The sentence says: the checker `chk3.py`, run as `uv run python -I chk3.py <draft file> <feed file>`, cuts each what field into runs of words at quote marks and ` ...`, requires each run of four or more words to be a substring of its record and the last quoted stretch to start right after a change marker or after repeated before-text; "line-level, substring, case-sensitive, limit none, count 851 lines checked, 851 lines whose quoted words are a substring of their record and start at the changed words, 0 lines flagged, total 851 lines, 2026-12-02T05:40:53Z; before the correction the same checker flagged 50 of 849 lines, and the 50 were rebuilt, L433 among them".

Read against the feed:
- 851 records and 851 log lines: re-counted (reads 5 above): 851 and 851. Matches "851 records and 851 lines" in the same paragraph and the one-to-one check at line 3540.
- "50 ... were rebuilt, L433 among them": feed line 1441 lists 50 record numbers (343, 353, 381, 388, 409, 433, 435, 436, 437, 446, 476, 502, 543, 593, 602, 640, 644, 659, 662, 665, 675, 687, 691, 693, 695, 696, 721, 815, 845, 851, 873, 883, 947, 962, 1082, 1083, 1103, 1193, 1258, 1259, 1260, 1268, 1339, 1404, 1406, 1408, 1410, 1437, 1438, 1439; counted 50); all 16 labels of this section are in it.
- "849 lines" before: feed line 1440 says "845 records and 845 lines" became "849 records and 849 lines".
- "851 lines checked, 0 lines flagged": feed line 1442 says "851 lines checked, 0 lines flagged". For the 16 lines named here I got 0 of 16 flagged with my own script (read 3), which supports it for those lines.
- The sentence names the command, the pattern (runs of four or more words, substring), the scope (line-level), limit none and the counts, which is what F4.2 asked for.

Not read: `chk3.py` is not in the revision package folder, not in the checkout, and not elsewhere on this host (`find / -name chk3.py` finds nothing), so the whole-log run (851 lines, 0 flagged) was not repeated. My whole-log attempt with a simplified script (double-quoted stretches only) flagged 23 lines, from quote handling only (for example L581 and L849 convert the record's inner double quotes to single quotes, and some lines use single quotes as the outer quote); it is not the checker of the document and no conclusion is drawn from it about lines outside this section. The time 2026-12-02T05:40:53Z, the "start at the changed words" rule and "flagged 50 of 849" are not in any feed record (feed lines 1441 and 1442 are stamped 2026-12-02T05:40:31Z; the sentence's time is the parent's later re-run, as `open-findings-t11.md` says), so they rest on `open-findings-t11.md` only.

Outcome: `confirmed` (15 of 15 lines confirmed, L433 confirmed, scan sentence confirmed as far as the feed and the counts above reach; no wording fix, nothing held for owner). The two `not read:` items above stay as stated.


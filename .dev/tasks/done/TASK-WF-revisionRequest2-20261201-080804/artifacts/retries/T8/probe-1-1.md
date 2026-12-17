53587a2488cc1f04f4889e196b7c5d6f518fd7c5
family board-cells: defect form: a board cell (Status, Pipeline, Iteration) of the K read-log states table written for a source outside IronClaude from a script that printed the iteration only for IronClaude rows, so "unset, none" and "not listed" were false for Coder#554, Coder#533 and IronOrca#13
command: gh project item-list 2 --owner IronbellyOrg --limit 1000 --format json (GET, read into a file), then a read-only script printing status, pipeline and iteration title for every (repo, number) named in the table; read at 2026-12-02T01:12:26Z to 01:12:35Z (limit 1000, count 404, total 404)
before: Coder#554 and #533 "Backlog, unset, none", IronOrca#13 "not listed"
coupled sites: the "not listed" definition (about line 2111) and one story-lines cell for Coder#554; the 23 IronClaude rows plus Coder#516, #531, #552, #533, #554 and IronOrca#13 were compared with the same read: no other cell contradicted
--- before-output (run at 2026-12-02T01:22:25Z from the fixer's report) ---
Coder#554 Backlog None none; Coder#533 Backlog None none; IronOrca#13 not listed
after: all three print Backlog None Iteration 4; "not listed" names only Coder#516, #531 and #552

family queue-relist: defect form: a feed queue record that names conflicts, story-lines or search-scope has neither an applying change record nor a no change answer (queue records at feed lines 1003 and 1069 ask for seven re-runs of Task 4 and Task 5 searches)
command: grep -n '^queue' ./artifacts/change-feed.md, then each record read whole (sed -n '1003p;1069p') and ticked against the D8 records
before: seven re-runs neither listed in P2-N1 to P2-N28 nor answered
coupled sites: the sentence at about line 2494 of the draft ("not re-run"); gap entries at lines 377, 609, 660, 744, 843 and 933 that state the searches with their fields
--- before-output: seven unanswered ---
after: 52 queue records in all, 42 applied by change records and 10 answered by no change records, 0 remaining; the sentence names the gap entries that state each search

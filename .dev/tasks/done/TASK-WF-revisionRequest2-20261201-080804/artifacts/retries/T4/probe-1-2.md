47b602cacb74eb7c95eb63dc1e5bed7f87d8b781
family register-pipe-escape: defect form: a register row (or any table row) of the draft quotes a regular expression or command with a bare pipe character, so the row has more cell pipes than its table header (the register header has 10); in a table cell the pipe must be written as backslash-pipe
command: grep -n -F -e 'A5|not-authorized|amendment' .dev/issues/761/gap-coverage-761.draft.md
before: attempt-2 draft (tree 3dfcd5d2ca876d6a3b26ddcdd89644ef4f325ce4) lines 294 (register row S-265, 12 cell pipes against 10), 560 (gap-3 bullet) and 1190 (gap-10 bullet); the two bullets are list lines, not table rows, so a bare pipe there is correct
coupled sites: every table row of the draft that quotes a pattern with -E and a bare pipe: command grep -n -E "^\|.*-E '[^']*[^\\\\']\|" over the draft finds register row S-253 (draft line 282, an older row that belongs to Task 7, plan line 126) and the gap-9 row of #698 and #722 (line 1145, same text as at the start of this task, 10 pipes against a 6-cell header, not a Task 4 change); register rows S-199 and S-207 are the other known off-count rows (Task 7)
--- before-output (run at 2026-12-01T20:02:51Z on the attempt-2 tree and on the current draft) ---
attempt-2 tree: 294 560 1190
current draft: 560 1190
after: row S-265 (draft line 294) now writes 'A5\|not-authorized\|amendment' and has 10 cell pipes by the awk count of step 1 of the brief (the count that removes backslash-pipe first); lines 560 and 1190 keep the bare pipes because they are bullets; no other register row differs from the start copy in cell count

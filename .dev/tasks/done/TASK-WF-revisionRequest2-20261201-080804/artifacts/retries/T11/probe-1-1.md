d968187913afd0f254eb6e41b53d8329604751ea
family log-what-field: defect form: a change-log line whose what field names an edit but quotes no changed words ("... became ...", "the text added ...", "added ..."), contrary to the block's own statement that the quoted words are the first words the edit changed in the record's after-text
command: a read-only scanner over the log block lines (grep -E '^- (FF )?L[0-9]+ ' of the draft, piped to the scanner) comparing each what field with its feed record
before: 108 flagged lines of 845 (the reviewer named about 40: L841, L845, L721, L1025, L1039, L1050 and the D8 lines L1195 to L1221)
coupled sites: the generator rule; the feed (4 new change records, lines 1437 to 1440); the one-to-one check
--- before-output (run at 2026-12-02T05:19:19Z from the fixer's report) ---
108 flagged
after: 0 flagged of 849; comm -3 of the number lists prints nothing; the unanchored grep -c 'slot: S' is 18

family pr-credit: defect form: a pull request credited to a path without a blame map in the not-fully-re-read list (heuristic per-path pull request credits)
command: grep -n -E 'pull request|PR #' over the cited-paths bullet
before: the bullet credited WORKER-CONTRACT.md to #1018, test_worker_contract.py to #1020, SKILL.md to #1028 and issue-watcher-setup.md to #1032, none of which changes the path
coupled sites: S-281 row (the commit list command and count); g2-summary.txt
--- before-output: per-path PR credits ---
after: each of the 40 paths reads path (N commits: hashes) with one statement of command, scope, kind, limit, count, total and read time; the pull requests behind the commits are stated as not mapped and UNVERIFIED

family header-commit-list and summary-count: defect form: a header commit list that stops at 40 of 100, and a stale count of cited paths that changed between the pins
command: git rev-list --reverse --abbrev-commit --abbrev=9 6cc2e8291258e25d6fce531a72137ee8a7b0002e..0a1a8f8dece935a2d071914b24cad916824b8c7f; the cited-path recount (paths.py)
before: 40 of 100 hashes; 25 changed cited paths
--- before-output: as in the review ---
after: all 100 hashes oldest first; 264 cited paths, 31 changed between the pins, 40 changed after pin 2

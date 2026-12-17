34c5f55125f5f0dfc80c35016ce5a1005b4e0fad
family defect-b-unchanged-no-command: defect form: a sentence that Task 5 added says a file or a text is "unchanged" (or "same text") between two pins without the diff command, scope, limit, count, total and read time in that sentence or a pointer to a row that holds them
command: grep -n -F -e 'unchanged between pin 1 and pin 2' -e 'unchanged between the baseline' .dev/issues/761/gap-coverage-761.draft.md
before: draft lines 453 (gap-1, complete.py "(premise)"), 743 (gap-5 premise, launch.py), 789 (E1-ryan.md:193, with its diff stat: complete), 830 (gap-5 re-check when, pointer "(premise)"), 840 (observer.md, with its diff stat: complete); the census of the fragments added since the start tree (312 rows) lists no other "unchanged between" sentence without fields; L911 "observer.md lines 154 to 156 are unchanged" points to premise L840, which holds the stat
coupled sites: S-265 read-time column (gains the read time of the two new stats); the feed records that quote lines 453, 743, 830
--- before-output (run at 2026-12-01T22:15:12Z on the reviewed tree r1-1): 453 743 789 830 840
after: lines 453 and 743 now carry the command with limit none, count 0, total 0 and the read time 2026-12-01T22:13:51Z (S-265); line 830 points to the #790 cover-items row (789) and to the stat of premise; the same grep prints the same five lines; the old forms are absent from the draft and the feed (0 and 0)

family defect-d-bare-name: defect form: a file name added by Task 5 without its folder where the name exists in two or more directories at pin 2 (two cli.py, three dispatch.py, eleven launch-prompt.md, seven cli.py)
command: grep -n -o -E '(^|[^A-Za-z0-9_./-])(launch-prompt|cli|dispatch|SKILL)\.(md|py)' .dev/issues/761/gap-coverage-761.draft.md (read over the added fragments of the census)
before: added fragments with a bare name: L818 (launch-prompt.md:54-60 is :69 to :75) and L744 (inside quoted contract text and the inherited sentence "Who writes the file: launch-prompt.md line 54 (S-14)", present in the start tree: not edited)
coupled sites: none outside L818
--- before-output (run at 2026-12-01T22:15:12Z): L818
after: L818 now reads src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:54-60; the census of the added fragments holds no other bare name from the list

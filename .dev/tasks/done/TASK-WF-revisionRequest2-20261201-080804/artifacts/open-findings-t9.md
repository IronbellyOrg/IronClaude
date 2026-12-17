# Open findings of Task 9 (accepted by ruling; written 2026-12-02T02:45:32Z)

Task 9 ended after attempt 2: its last fresh review (tree 965a51361d9a3b3e69333d5a51173d48c87dfe03) left the findings below open. They are routed to Task 11, which rebuilds the change-log block of the `end` section (plan Constraints, line 26) and corrects the `end` section after its final checks; Task 11 has its own independent review.

## F1.1 (blocking at the review, open)
- Where: the change-log block of the `end` section (draft lines about 2673 to 3300): 40 log lines whose what-field is only a draft line number and "... became/added/changed/kept ...", for example the lines for feed records 344, 345, 401, 437, 440, 441, 451, 481, 482, 497, 502, 543, 578, 581, 596, 645, 655, 819 to 883, 916, 929, 940, 947, 962, 963, 971, 977, 990, 1020 and 1048.
- What to do: when Task 11 rebuilds the block, put the first changed words of the feed record's quoted after-text in each such line (cut before any `built` wording and before a second pull request), so every line names the source, the change and the edited entries.

## F2.1 (blocking at the review, open)
- Where: the not-fully-re-read list, the line that states updated_at times and comment counts of #792 (2026-12-01T05:23:38Z), #590 (accuracy check out_of_date, 2026-12-01T05:19:47Z) and #721 (updated_at 2026-12-01T13:06:33Z, 5 comments), and the sentence about PR #987 (12 hour estimate) without S-262.
- What to do: remove those times and the comment count, or cite a register row that holds them (S-106 for #792, S-114 for #590, S-107 for #725; #721 has no issue row); put S-262 beside the PR #987 sentence.

## F2.2 (blocking at the review, open)
- Where: the bullet "Sources named in the draft that have no register row" of the not-fully-re-read list.
- What to do: it reads as complete but #822 (draft line 688), #899 (778), #923 (486), #915 and #932 (684) and #942 (1514) are also named with no register row; add them, or retitle the bullet to say it lists only its fourteen numbers and point to the "no change since read" bullet.

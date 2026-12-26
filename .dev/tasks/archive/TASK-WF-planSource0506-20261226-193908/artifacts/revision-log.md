# Revision 1 log

- old package: TASK-WF-planSource0506-20261226-182451
- new package: TASK-WF-planSource0506-20261226-193908
- old plan sha256: c5a728816035ba574272ed331f90f2a94c7a5568e6d6bec6cc1ffeb96a2189dc
- review report: .dev/reflect/pre-planSource0506-20261226183600/REPORT.md
- finding_counts: {"blocking": 6, "label_high": 2, "medium": 14, "note": 0}
- changed sections: Constraints, Task 2, Task 3, Task 5, Task 7, Task 8

## Fix map

| Status | Result |
|---|---|
| DONE | Edited the plan copy for all six blocking findings (the ones that fail the review). The frontmatter, headings, `Depends on:` lines and task numbering are unchanged. |
| NEXT | A re-review of the copy. I give no PASS of my own. |

The edited file is `/tmp/sc-workflow-revise.1at12hbb/TASK-WF-planSource0506-20261226-193908/TASK-WF-planSource0506-20261226-193908.md`.

**Size:** 63,370 bytes before and 65,385 bytes after. I measured these with a search that counts every byte, rerun after each finding. The split of each net change into added and deleted bytes is my own count.

| Finding | What it was about | Added | Deleted |
|---|---|---|---|
| Q1 | The guard on the reply folder let `x/local/../out` through | 252 | 14 |
| Q2 | A serious finding with no answer dropped out of the "incomplete" count | 300 | 6 |
| Q3 | The check prompt never said what `yes` and `no` answer | 239 | 0 |
| Q4 | A blank or `null` reason, quote or path was not said to be empty | 360 | 0 |
| Q5 | The result did not say what "findings per package" counts | 241 | 0 |
| Q6 | The share of answers sent for a decision was not printed | 643 | 0 |
| **Total** | | **2,035** | **20** |

- **Where the Q3 citation sits:** it is in the bullet's label, not after the new sentence, because a builder copies that sentence into the reader prompt word for word.
- **Q2 source check:** `.dev/eval-workspaces/exp-finding-followups/drafts.py:54-55` changes only `final_answer` and `reason`, so `answer` still reads `unanswered`, as the fix assumes.

I left the Medium findings alone and ran no tests or commands. I noticed one thing outside the six findings and did not change it: the plan's evidence command passes `--owner TASK-WF-planSource0506-20261226-182451`, while this copy's id ends in `193908`.

## Fix map

```fixmap-v1
{"id": "Q1", "action": "applied", "reason": "The guard in Task 2 (line 84) now tests `os.path.normpath(out_dir)`, its acceptance check (line 98) adds `x/local/../out`, and the safety constraint (line 28) states that the guard goes by folder name and what part 07 must pass."}
{"id": "Q2", "action": "applied", "reason": "In Task 7 the incomplete rule (line 224) now counts by `answer`, the baseline bullet (line 222) says how a raised unanswered row is treated by each count, and the acceptance check (line 235) tests such a row."}
{"id": "Q3", "action": "applied", "reason": "Task 3 gains a word-for-word sentence for the second prompt part saying when to answer `no`, `yes` or `cannot tell` (line 126), and the sentence test (line 133) now looks for two sentences in that part."}
{"id": "Q4", "action": "applied", "reason": "In Task 5 the rating-row bullet (line 169) and the check-row bullet (line 172) now say that `null`, `false` and missing values are empty text, and the check-row acceptance check (line 180) tests a blank or `null` reason and a `null` path."}
{"id": "Q5", "action": "applied", "reason": "In Task 8 the per-package block (line 259) now prints the sentence saying which findings are counted, and the acceptance check (line 268) asks for it."}
{"id": "Q6", "action": "applied", "reason": "In Task 8 the arms block (line 257) now prints the `needs a decision` share with both numbers and the count of never-answered rows inside it, and the acceptance check (line 268) tests the share, the empty case and that row."}
```

END-OF-REPLY-REVISER

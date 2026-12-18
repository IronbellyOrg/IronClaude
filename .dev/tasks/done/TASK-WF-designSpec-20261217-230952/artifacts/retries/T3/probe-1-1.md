9eb5f19679d88767c4fa32ed1e0e7b0e4b8589c8
Written after the A2 fix pass had already regenerated the settled files (orchestrator order slip: the fix came before this file). The before-output below is read from the pinned reviewed tree r1-1 (5725d8759aca818aee3c21e0f01e8278a9d6e66b) with git grep, so it is the state before the fix.

family unsettled-disagreement
defect form: a settled row that took one reader's value (or a union of the readers' missed lists) with origin "both" and no row in the disagreement table
command: grep -n -F -e "| both |" .dev/issues/1298/coverage/batch-2-settled.md .dev/issues/1298/coverage/batch-4-settled.md
before (r1-1, rows of the five asks named in F1.1 and F1.2): batch-2-settled.md:30 4cf288f2, :31 816c5f4d, :39 2ac12f79; batch-4-settled.md:45 d3c3f4d3, :51 e759963a; the batch-4 disagreement row for the missed sets named seven asks and left out 55d0604a
coupled sites: the "Disagreements and settlements" table of batch-2-settled.md and batch-4-settled.md; the missed-by-filter rows of the other batches (batch 1, 3 and 5), compared with cmp_missed.py (every a/b difference in notes, forms and answer ids listed, 12088da7, e0857008, d1a2d5c4, ebca600a and 804c17ea differ only in wording and carry the same answer ids)
after: the five rows now read "both-settled" (grep -n -F -e both-settled batch-2-settled.md batch-4-settled.md) and the disagreement tables hold a row for 2ac12f79, 4cf288f2, 816c5f4d, d3c3f4d3 and e759963a, and the batch-4 missed-sets row names 55d0604a

family state-not-recorded
defect form: a settled row whose state is "not-recorded" instead of answered or open-as-of-boundary
command: grep -c -F -e not-recorded .dev/issues/1298/coverage/batch-1-settled.md .dev/issues/1298/coverage/batch-2-settled.md .dev/issues/1298/coverage/batch-3-settled.md .dev/issues/1298/coverage/batch-4-settled.md .dev/issues/1298/coverage/batch-5-settled.md
before (r1-1): batch-1-settled.md:46, the other four files 0
coupled sites: the missed-by-filter tables of the five settled files; the two reader label files, which are inputs and stay as written
after: 0 in every file (46 rows now answered with the first person reply that is not a notice, or open as of the boundary)

9eb5f19679d88767c4fa32ed1e0e7b0e4b8589c8
Written for the failing review r2-1 (review-2.md) before the A3 fix; the before-output is read from the pinned reviewed tree r2-1 (a663d9d1c646cf066bdcc846bc0bfc3828c00655).

family open-state-unsearched
defect form: a settled row whose state is open because only the first person reply after the ask was read, or because the word "open" in a reader note was read as a state
command: grep -n -F -e "[reply: other topic]" .dev/issues/1298/coverage/batch-1-settled.md
before (r2-1): 13 rows of batch-1-settled.md ended with "[reply: other topic]"; the rows 83f8f2fc and 58e45b0a were answered inside the boundary by 661efdae and e3bf0229; 11 more rows in batch 1 (for example b65157f4, 3f57d368, 09af1787, d0f3c723, 9fde2bb5, 24ed6d93) were open only because a reader note held the word open
coupled sites: the open rows of batch-2, batch-3, batch-4 and batch-5 settled files (each re-checked against every person reply after it; the two reader-set open rows of batch 5, 513250a7 and f0bc55c4, were answered later); the settlement rows of every batch that name the state rule
after: 0 rows end with "[reply: other topic]"; 40 rows stay open and each names the number of person replies read and the last one, or says no person reply follows it inside the boundary

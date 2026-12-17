04cc1f9432f1c4a6247abca0577efef78a6a8634 506e9f1d29595297e3f185e6b7338fbcb060002c
F1.1 resolved
F1.2 resolved
F1.3 resolved
T2.AC1 met .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2165
T2.AC2 unmet .dev/issues/761/gap-coverage-761.draft.md:154 (F2.1)
T2.AC3 met .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:736
T2.AC4 met .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/draft-hashes.txt:17
F2.1 sev=blocking trigger=B1 ac=T2.AC2 at=.dev/issues/761/gap-coverage-761.draft.md:154 anchor="every edited row's read-time column covers the read times the evidence states" chk=y,n,n,n family=readtime-cover fix=add "2026-12-01T09:01:25Z (grep of the two new comment bodies)" to the S-125 read-time column and name that read in its Task 2 note text first=A1 origin=late: Task 2 edited row S-125 (#816), but its read-time column stops at 08:48:21Z to 08:48:24Z; the evidence lists "grep of the #816 bodies 2026-12-01T09:01:25Z" in the read-time cell of its read list (evidence-moved.md:2845), and its gap-15 rows (:2898, :2924) tell Task 6 to cite that time for #816, which defect check (c) would then fail against S-125
F2.2 sev=minor trigger=none ac=scope at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2126 anchor=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2088 chk=n,n,n,n family=line-basis fix=add one sentence to Part 2 saying its draft line numbers are those of the D1 draft (11 lines later after the register in the current draft) first=A1 origin=new: Part 2 gives draft lines 384, 474, 576 ("count 332") and 674 (#822) without naming the basis; they are correct for D1 but sit at 395, 485, 587 and 685 in the current 2417-line draft; no plan task or feed record uses these numbers

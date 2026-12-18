9eb5f19679d88767c4fa32ed1e0e7b0e4b8589c8 a663d9d1c646cf066bdcc846bc0bfc3828c00655
Status lines for earlier blocking findings (reviewer): F1.1 resolved; F1.2 resolved; F2.1 resolved
AC marks (reviewer, citations as the reviewer wrote them; line numbers are pointers only):
- T3.AC1 met. T3.AC1@.dev/issues/1298/coverage/batch-2-settled.md:47-49 and .dev/issues/1298/coverage/batch-4-settled.md:69-70
- T3.AC2 met. T3.AC2@.dev/issues/1298/coverage/batch-1-settled.md:1-125 (all 387 uuids found inside the frozen boundaries)
- T3.AC3 met. T3.AC3@.dev/issues/1298/coverage/batch-4-settled.md:45
- T3.AC4 met. T3.AC4@.dev/issues/1298/coverage/batch-1-settled.md:1-125
F3.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1298/coverage/batch-1-settled.md:86 anchor="an ask with no answer inside it is open as of the boundary" chk=n,n,n,y family=open-state-unsearched fix=for each of the 13 rows in batch-1-settled.md that end in "[reply: other topic]", search the whole log up to its boundary for a later person reply and set state answered with that uuid where one exists; remove "later answers not searched" from the settlement row covers="whether it is open or answered (from human-answer evidence in the log inside the boundary" first=A2 origin=fix-induced: the F2.1 repair gave 13 rows the state open after judging only the first person reply; 83f8f2fc (ask 2026-12-17T13:48:07Z) is followed at 13:49:29Z by person record 661efdae and 58e45b0a (ask 22:20:55Z) by person record e3bf0229 at 22:46:37Z, both inside the boundary.
F3.2 sev=note trigger=none ac=scope at=.dev/issues/1298/coverage/batch-1-settled.md:123 anchor=.dev/issues/1298/coverage/batch-1-labels-a.md:90-97 chk=n,y,n,n family=settlement-cites-missing-note fix=delete "(a's note says about 35 more exist)" from the settlement row first=start origin=late: the settled row cites a reader-a note that is not in reader a's file (the anchor lines 90-97 do not exist in that 58-line file, so the false-claim answer fails its Read-back and the finding is a note)
F1.1 resolved
F1.2 resolved
F2.1 resolved
F3.1 resolved

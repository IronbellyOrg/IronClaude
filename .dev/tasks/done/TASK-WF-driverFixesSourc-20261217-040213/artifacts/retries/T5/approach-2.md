(implementer claims)
Edited the two lines the task names on docs/designs/sc-iteration-plan.md: the R17 cell at line 833 and the coordinator line at 844.
Left lines 143 and 858 alone because they state other true facts and the task says "Change nothing else on the page" and AC2 says exactly two lines change.
I believe T5.AC2 is met (git diff shows exactly lines 833 and 844) and the "; command test" half of T5.AC1 is met.
The "paired negatives" search of T5.AC1 cannot be met together with AC2 and the task's own sentence: it still finds lines 143 and 858.
The fix pass found no edit that keeps AC2 true (probe-1-1.md).

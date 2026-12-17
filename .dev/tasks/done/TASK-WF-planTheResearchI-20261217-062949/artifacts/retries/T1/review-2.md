dd91ef4d48a6caa4f74ef851a9a25e8d677ea6fe 5f05be14f533c2623d8bed4f44b3d5052bb39d94
F1.1 resolved
F2.1 resolved

AC marks (reviewer, verbatim summary): T1.AC1 met (baseline.md:7, :8, :15-27, :29); T1.AC2 met (baseline.md:36-39; fsm.py:82,119,173; SKILL.md:323); T1.AC3 met (baseline.md:45-48); T1.AC4 met (baseline.md:62-69, :73-77).

F3.1 sev=blocking trigger=B4 ac=scope at=baseline.md:31 anchor="Each claim in them carries one tag" chk=n,n,n,y family=evidence-tagging fix=tag the first sentence of baseline.md:31 ("The template has no field for ...") on its own, as [SOURCE] citing template lines 1-72, or as [JUDGMENT] covers="Each claim in them carries one tag" first=A1 origin=late: The first sentence of line 31 has no tag. It claims the template has no one-line-change field, no scope-by-area list and no per-claim evidence column. The [SOURCE] tag at the end of the line belongs only to the second sentence.
F3.2 sev=minor trigger=none ac=scope at=baseline.md:3 anchor=baseline.md:3 chk=n,n,n,n family=evidence-tagging fix=add [JUDGMENT] (reviewer opinion) to the tag legend on line 3 first=A2 origin=new: The tag legend lists only [SOURCE], [MEASURED] and [NOT KNOWN]; the file now uses [JUDGMENT] at lines 48 and 51.
F3.3 sev=minor trigger=none ac=scope at=baseline.md:39 anchor=baseline.md:39 chk=n,n,n,n family=evidence-tagging fix=retag line 39 as [MEASURED] (this run's own actions) or [JUDGMENT], and split line 53 so that "is not implemented" carries its own tag citing section 3 first=A2 origin=new: Line 39 and the "is not implemented" clause at line 53 cite "the plan's Constraints" as their [SOURCE]; the constraints say what may not be done, not what this run did.

e90d324aadf9551a06982ba4a0b916a366804c51 tree=0505e0989ef25beec24f51a1c2d4c5f82043af0d
## Reviewer AC marks (summary of the returned text)
F1.1 resolved: every VERIFIED index row now cites lines (89 rows), and the five existence-only rows are graded presence only.
T18.AC1 met (.dev/research/spec-panel-variants-877/findings.md:5-716, records 202-491); T18.AC2 met (index rows 74, 75 and the 1-N ranges checked against line counts); T18.AC3 met; T18.AC4 met (work/verification.txt:79-81); T18.AC5 met (work/independent-review.md:1-26); T18.AC6 met (.dev/research/spec-panel-variants-877/findings.md:692, :714)
## Findings
F2.1 sev=blocking trigger=B2 ac=scope at=.dev/research/spec-panel-variants-877/findings.md:572 anchor=.dev/research/spec-panel-variants-877/findings.md:289-306 chk=n,y,n,n family=stale-count fix=change "ten-case proposed test matrix" to "fourteen-case" (the Stoprule matrix has 14 rows), then re-run the section 7 checks and re-save verification.txt first=A1 origin=late: the manifest text says the matrix is ten-case; the table has 14 cases (four rows were added by the independent-review fixes before A1)
F2.2 sev=blocking trigger=B2 ac=scope at=.dev/research/spec-panel-variants-877/findings.md:615 anchor=.dev/research/spec-panel-variants-877/findings.md:396-409 chk=n,y,n,n family=stale-count fix=change "The seven Diffgate cases of FR-17 below" (row E1, Tests to add) and "the seven rows of Diffgate proposed behaviour cases" (line 650) to ten, then re-run the checks and re-save verification.txt first=A1 origin=late: the Diffgate case table has 10 rows (three were added by the independent-review fixes before A1)
F1.1 resolved
F2.1 resolved
F2.2 resolved

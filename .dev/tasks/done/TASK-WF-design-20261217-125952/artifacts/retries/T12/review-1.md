Review r1-1 of Task 12 (first review). Earlier blocking findings: none.
Acceptance criteria T12.AC1 and T12.AC2 met.

F1.1 ac=scope at=docs/developer-guide/release-procedure.md:262 chk=n,y,n,n family=step6-anchor-reason Blocking (Decision): Step 6 said a repair run "keeps the anchor an earlier run stored in its manifest, so it looks at the changes since that anchor and not only since the previous tag". In the live code a repair run starts its comparison from the manifest of the release before this one (additive-diff.md, Diff base); it copies this version's stored anchor into its new manifest only so that the next release starts from it (resolve.py carry rule). The kept anchor does not change what the repair run itself looks at. Fix: say it is the carry rule and the next release's update.

F1.2 note release-procedure.md:23 the line lost the repair clause of the spec table; line 3 carries it.
F1.3 note release-pipeline.md:144 text the task did not list (a table row, new Stage 1 and 2 bullets, a sentence on line 5); every claim true.
F1.4 note release-pipeline.md:98 two new statements sit under citations that point at the v6.4.0 tag.

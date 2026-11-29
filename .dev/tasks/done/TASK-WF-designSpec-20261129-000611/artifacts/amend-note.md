# Amend of the findings commit (29 Nov 2026)

The managed FINAL review of the first archive attempt returned `issues` (ledger line `FINAL: issues`): field 2 of the Stoprule record had lost its evidence grade word, so Task 5's first acceptance criterion ("each with at least one evidence grade") was no longer met at the end state. The cause was the independent-review fix of Task 18 (row 7 of `.dev/research/spec-panel-variants-877/work/independent-review.md`), which removed the grade sentence from field 2 of all five records to keep the template's five-sentence limit.

Decision (the lead, from Clay's standing rule of 29 Nov 2026, recommended answer applied): restore "(VERIFIED at the lines given)" inside the last sentence of field 2 of all five records, amend the local commit, name the new hash in the Approval record, re-run the checks, run a fresh FINAL review and the archive step. Nothing is pushed and no pull request is opened.

- Old findings commit (replaced, never pushed): a12664fbb36cb7d2daac9302f99fbc6d0709f960
- New findings commit (the one the Approval record names): b8cffa55c843e0947958aafc8b84488fb940dd76
- The ledger line of Task 19 still cites the old hash in its `evidence=` field; the ledger is append-only, so this note is the correction.
- The commit still lists only paths under `.dev/research/spec-panel-variants-877/`, `.dev/brainstorms/20261128-212100-spec-panel-variants-877/` and `.dev/tasks/`.

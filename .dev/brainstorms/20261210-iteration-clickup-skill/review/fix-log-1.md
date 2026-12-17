# Fix log for review-1 (fix cycle 1 of 2)

Findings fixed (the three blocking ones, with the reviewer's minimal fix text):

- **B-1** (result block defined twice): section 3's block now carries `update` in `counts` and `iteration-key ruling` in the closed `waits` list, word for word as section 12.3.
- **B-2** (10.6 wrote an exact assignee set on a reassign): 10.6 now says `assignees.add` of the new person's id and `assignees.rem` of the previous person's id only, every other assignee left in place (DV-B3); `test_rollover_rules.py` gained the case of an item with a second assignee added by `/sc:issue --claim` that survives the reassign.
- **B-3** (DV-C3 contradicted by `gen` inside bound files): `gen` removed from `preview.json`, `changes.json` and `handmade.json` (it stays in `state.json` and in the journal action ids); the `--resume --refresh` row says a rebuild gets new codes for each bound file that differs and keeps its codes and approvals when the bound files are byte-identical; 10.5 says nothing that changes per generation is printed outside the approval-lines block or kept in a bound machine file.

Also done, as an assembly correction (not a reviewer finding): note N-1, an assembly instruction left in section 1, was replaced by the two useful paragraphs it contained ("How this design was made", "How to read it").

Not applied (recorded as follow-up candidates in review/review-1.md): M-1 to M-8 and notes N-2 to N-6.

Name check after the fixes: Result PASS.

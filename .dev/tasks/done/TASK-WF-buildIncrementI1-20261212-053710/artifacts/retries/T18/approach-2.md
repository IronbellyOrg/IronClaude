Implementer claims (A1 and A2, with one repair):
- workmap.py builds lanes per owner (connected pieces over hard, partial, planned-order and merge-scope edges), start lines, tasks, merges on a task-merge ruling, write intents and map.json; state.note_map_written counts the generation.
- planrecord.py fills the two class B templates; free text goes through say() (safe plus key to reference) and render.check_text runs before any write.
- The A2 repair put say() on every cell that already used safe(); it missed the raw theme name cells in section 6, which is the open blocker.
- AC1 and AC3 believed met by test_map.py; AC2 believed met except the theme cells.

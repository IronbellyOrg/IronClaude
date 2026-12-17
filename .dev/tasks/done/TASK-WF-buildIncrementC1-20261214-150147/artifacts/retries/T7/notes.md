dd41f4a674cc0a0823a6d0f61ebf13079ac2657e
F1.1 medium (follow-up candidate): src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py:357 the wave check reads only status ok (wave 9: a qa.plan entry); it does not check the wave against current input hashes because a real I-1 run writes no such flag (deviations.md). A wave input outside the plan hash changed after the wave ended goes undetected. UNVERIFIED until the planning side writes the flag.
F1.2 note: inputs.py:79 config.lock.json clickup_skill is flagged written but is absent from the replayed run unless the team file sets it; deviations.md explains it in prose only.
F1.3 note: inputs.py:52 the written_by_i1 flags are bare booleans explained by a comment, not a named field.

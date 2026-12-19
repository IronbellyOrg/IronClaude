# Refactor plan (inline, one agent)

1. Stage 0: measure baseline; add the invocability and no-hiding tests (B).
2. Stage 1: rewrite the 16 descriptions over 400 characters, trigger first (B); keep pinned text such as the closeout ending.
3. Stage 2: pilot, then set the cap (A) in project `.claude/settings.json`.
4. Stage 3: agents: `disallowedTools: Skill` for custom agents with zero observed calls (C), merged with rank 1 and rank 5 edits.
5. Stage 4 (owner only): BMad, user-level cap.
Rollback for each stage is in PROPOSAL.md.

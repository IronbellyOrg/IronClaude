---
adversarial_status: pass
convergence: 0.78
run_mode: inline, one agent (no agent ran)
---

# Merged requirements: skills-listing start-up cost

R1. No skill or command may become undiscoverable by name or uninvocable by the exact name a command file uses. No `disable-model-invocation`, `user-invocable: false`, or `skillOverrides` of `user-invocable-only` / `off` on our entries (a test enforces it).
R2. Before any change: add the invocability test and record the baseline listing size from the transcripts.
R3. Rewrite the 22 descriptions over 400 characters, trigger first; keep pinned text.
R4. Lower the listing cap only after a one-worktree pilot; project scope first. Rollback is deleting the key.
R5. Remove the Skill tool from custom agents only for a named list with zero observed Skill calls, in one edit with the rank 1 and rank 5 changes.
R6. Do not shorten protocol descriptions to pointer lines (trigger text lost; no listing saving while the cap binds).
R7. Owner decisions: cap scope, loss of auto-matching for rarely used skills, BMad, agent list.

Full reasoning, option table and rollout: `PROPOSAL.md`.

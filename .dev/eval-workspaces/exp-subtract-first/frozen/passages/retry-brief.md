Copied word for word from src/superclaude/skills/sc-implement-protocol/refs/retry.md, lines 131 to 137, on 2026-12-26.

6. **Procedure step 6, brief and record.** The parent writes `T<id>_brief-<n>.md` in `<retries>/` in one layout for every n:
   1. line 1, the pick line;
   2. the task's own heading or title line, verbatim;
   3. an `Acceptance criteria:` block that holds, byte for byte, the AC text AC QUALIFY produced for this task (`SKILL.md`) with its `Ti.ACk` ids;
   4. `Steps:` and the numbered steps (for n = 3, 4 the chosen answer's steps; for n = 5 the runner-up's steps as refactored, Escalation 3);
   5. for n = 5 only, the `lessons from A4:` block (Escalation 3);
   6. a last line `differs-by: <text>` (for n = 3, 4 copied from the chosen answer; for n = 5 written by the parent, Escalation 3).

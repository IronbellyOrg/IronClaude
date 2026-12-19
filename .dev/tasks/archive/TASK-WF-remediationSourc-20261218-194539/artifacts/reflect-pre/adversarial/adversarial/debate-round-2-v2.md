### Variant 2 Advocate (opus) — Round 2 rebuttal

Path note: repo prefixes dropped. `PLAN` and `SPEC` as in round 1.

#### Response to criticisms

- Do the plan's Constraints reach the executor for every task? Yes, conceded. The executor treats `## Constraints` as global constraints (~/.claude/skills/sc-implement-protocol/SKILL.md:111) and step Q0 reads "Ti text + AC ids + global constraints" before each task (SKILL.md:135). Variant 2's F1 claim that the 400-line split rule lives "only in Constraints" was too strong. One gap is real: the reviewer flags a broken constraint only when "The diff violates" it (refs/qa.md:52), each task is reviewed one at a time, so the 400-line total across all tasks is never one task's diff; the final review of a managed plan checks "every task's AC" (refs/managed-workspace.md:55), not the Constraints. Nothing adds up the total line count. Tasks run in source order (SKILL.md:115), so Task 5 lands before anyone measures.
- Do the executor's extra lint and test runs cover F2 (full check suite)? Partly. The executor prefers "the cheapest command scoped to this task's files" (SKILL.md:185) and extras never decide the verdict (SKILL.md:187). The launch instructions run the full test and lint commands before committing and block on failure (.dev/issues/1452/launch-prompt.md:24). `make verify-sync` compares skills, agents and commands only (Makefile:180, :212, :238), which this plan does not touch, and it already runs as a pre-commit hook (CLAUDE.md:31). The file-list rule (PLAN:21) can be quoted, so a breach is caught in each task's review (qa.md:52).
- Grades by consequence: F1 (no step counts the diff) Medium: the worst outcome is one pull request over the cap and a split done after the work is written; one checkpoint sentence fixes it. F2 (full checks only in the task that may be split off) Medium, leaning Note. F3 (pull request description duties) split: the settled-elsewhere proposal stays Blocking (SPEC:7; owner ruling "propose a rule in the PR description", rulings.md:12); the split notice is Medium since it applies only if the split happens; the seven-outside-files part is withdrawn (PLAN:21 covers it).
- Variant 1's F1 conceded, as in round 1.

#### Updated assessment

- Variant 1's F1 (Task 1 test that cannot pass): correct and Blocking. The fix keeps two asks in the decision-ledger reader and expects one open ask in the sweep. The spec contradicts itself here, so the label should be "spec contradiction inherited by the plan", not "Drift".
- Variant 1's F2 (missing settled-elsewhere proposal): correct and Blocking; the label should be "Missing", not "Drift".
- Variant 1's citation of launch-prompt.md:24 is sound; its narrower point is also right: the launch instructions do not prove the line count or the file list are checked.

#### New evidence

- refs/managed-workspace.md:55: the final review checks "every task's AC", so the Constraints-only rule at PLAN:22 is outside it.
- Makefile:180-238: verify-sync covers skills, agents and commands only.
- SPEC:40-41 puts the line cap and the full checks in the spec's acceptance criteria; the plan moved them into Constraints and Task 5, which is how they fell outside every per-task check.

#### Final positions

S-001 Variant 2. S-002 Variant 1 (its grades are more accurate; Variant 2's F1 and F2 drop to Medium). S-003 Variant 1. C-001 Variant 2 (proposal Blocking, split notice Medium). C-002 Variant 1, Blocking. C-003 Variant 2, Medium. C-004 Variant 2, Medium leaning Note. C-005 Variant 2, Medium. C-006 Variant 2, Medium. C-007 Variant 2, Note. C-008 Variant 2, Notes (F7 qualified, F9 out of scope). X-001 Variant 1. A-001 QUALIFY (Blocking where the owner ruling names the duty). A-002 REJECT as stated (Constraints are read each task, but a total across tasks is never checked). A-003 REJECT (the launch gate runs full test and lint, but not the line count).

Ran nothing and changed no files; runtime behavior unverified (advocate's own statement).

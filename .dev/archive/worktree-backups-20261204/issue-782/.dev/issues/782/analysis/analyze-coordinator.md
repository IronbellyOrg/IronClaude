# Analyze: coordinator skill layout (issue 782)

Depth: deep. Scope: `src/superclaude/skills/sc-closeout-protocol/`, `src/superclaude/skills/sc-issue-protocol/`, `src/superclaude/commands/closeout.md`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/`. Checked against `origin/integration` at 806810a3a. codegraph was not used; Grep, git grep and Read only.

## Findings

1. Nothing coordinator-specific is built. No `sc-coordinator-protocol` skill, no `commands/coordinator.md`, no coordinator skill test. Coordinator behaviour lives in `src/superclaude/core/WORKER-CONTRACT.md` (WC rules, post-merge finish duty at line 420), `src/superclaude/core/HOW-WE-WORK.md` (lines 371-377), and package code (`cli/issue_pipeline/`, `cli/asks/`, `cli/observe/`, `cli/issue_watch/`).
2. The issue's Activation premise is wrong. Zero `SKILL.md` files have an Activation heading; 25 command files do (for example `commands/closeout.md:85`). The section belongs in the new command file, and the test must read that file, not `SKILL.md`. (Decision D08 in the local `DECISIONS.md` agrees.)
3. Copy source exists: `sc-closeout-protocol` has "Files of this skill", "Waves", "Return contract", "Error handling", "Will Do" and "Will Not Do" sections, `refs/`, `templates/`, `scripts/`, and `tests/skills/test_closeout_protocol.py` and `tests/commands/test_closeout_command.py`. A file-table and wave-table test for the coordinator is a new test modelled on those; I did not verify which existing test checks the table in both directions (marked UNVERIFIED).
4. Coupled work: wave 0 (load Orca's orchestration guide) is #785 (C4); the per-step verb column is #787 (C6); #783 and #784 put blocks inside the same `SKILL.md`; ref text for waves comes from #786, #788-#795, #799-#801.
5. Scope additions from the #806 merge: every template file is named by a wave or step, and every writing step names a template.
6. Guard gaps C1 must close: add `/sc:coordinator` to the never-as-worker list (`WORKER-CONTRACT.md` and the tuple in `tests/skills/test_worker_contract.py`); add the new skill to `tests/skills/test_primitive_dual_surface_lookup.py`; add the command to `core/HOW-WE-WORK.md`, then copy it as the repo rule says.
7. Constraints: wave contents must follow the plan's rules (assignment is not the trigger, no standing merge, hand-back re-approval; see the section 04 analysis); the design text removed by PR #700 cannot be copied as is. Installed paths only in the skill text (repo rule). Edit `src/superclaude/`, then `make sync-dev`.

## Risks

- Stage S14 in SPEC.md holds the command and skill behind the verbs of S13; the #716 review says start the skeleton first. The owner has not said which wins (UNVERIFIED).
- Context-size saving of lazy refs is a design aim, not measured.

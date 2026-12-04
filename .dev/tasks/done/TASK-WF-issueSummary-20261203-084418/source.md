# Summary: #782 [FEATURE] Coordinator C1: Skill layout: Activation section, numbered waves with lazy refs, stub-first files, file-table test

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/782
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 14 hours
- spec-route: brainstorm — Complex, so it hands off to `/sc:design`; the wave contents are contested and the issue holds requirements only.

## What the issue asks for

Build the skeleton of the coordinator skill `sc-coordinator-protocol`: a `SKILL.md` with a file table and a wave table (numbered waves, each with a `refs/<name>.md` loaded only at that wave, its commands, a template or "none", and an ending check). Also a command-level Activation section, stub-first output files (entry, escalation, handoff), and tests: the file table matches the folder in both directions, every wave ref exists, every template is named by a wave or step and every writing step names a template (carried over from merged #806). Nothing is built yet. The accuracy check found the Activation premise wrong: Activation lives in command files, not in `SKILL.md`.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-closeout-protocol/` | Copy source: file table, Waves, refs, templates, Will Do and Will Not Do |
| `src/superclaude/commands/closeout.md` | Example of the Activation section (line 85) the new `commands/coordinator.md` must have |
| `tests/skills/test_closeout_protocol.py`, `tests/commands/test_closeout_command.py` | Test patterns to copy for the file-table and wave-table tests |
| `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` | `/sc:coordinator` must join the never-as-worker list |
| `src/superclaude/core/HOW-WE-WORK.md` | Coordinator rules (lines 371-377); the new command needs a row, then copy as the repo rule says |
| `tests/skills/test_primitive_dual_surface_lookup.py` | New skill must be in scope |
| `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`, `DECISIONS.md` | Local plan: stage S14 (lines 62, 178, 498), D08 names; no C1 section exists |
| `.dev/implement/reference-our-research-a-3463b8ef/sections/section-02.md`, `section-04.md` | Rows S02-F1, S04-F4/F5/F8/F10/F12 with status and evidence |
| #716 (review), #785 (C4), #787 (C6), #783, #784, #806 | Parent, neighbours and merged sub-issue |

## Analysis

- `.dev/issues/782/analysis/analyze-coordinator.md`
- `.dev/issues/782/accuracy-check.md`

## Plan sources

Plan sources: `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (stage S14 and FR-24), `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md` (D08, D15 G6) and `.dev/implement/reference-our-research-a-3463b8ef/sections/section-04.md` (rows S04-F4, F5, F8, F10, F12); the C1 text itself is only in the issue body. These are local files, not pushed, and SPEC.md has no C1 section.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261203-080938 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261203-080938/)
- Review report: .dev/reflect/pre-issueSummary-20261203081345/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

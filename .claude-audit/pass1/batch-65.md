# Batch 65 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `src/superclaude/skills/sc-coordinator-protocol/templates/handoff.md` — stub for handing back unfinished work, wave 8 (referenced by: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:36; tests/skills/test_coordinator_protocol.py:22)
- `src/superclaude/skills/sc-crash-recovery/SKILL.md` — stand-alone post-crash recovery skill, no command, picked by its description (skill-folder install convention; referenced by: docs/testing/release/G08-coordination.md:257; docs/developer-guide/session-memory.md:80)
- `src/superclaude/skills/sc-crash-recovery/refs/investigators.md` — briefs for the parallel investigator subagents (referenced by: src/superclaude/skills/sc-crash-recovery/SKILL.md:73)
- `src/superclaude/skills/sc-crash-recovery/refs/pipelines.md` — pipeline layouts and resume commands (referenced by: src/superclaude/skills/sc-crash-recovery/SKILL.md:111)
- `src/superclaude/skills/sc-crash-recovery/refs/report-template.md` — structure of the recovery report (referenced by: src/superclaude/skills/sc-crash-recovery/SKILL.md:83)
- `src/superclaude/skills/sc-decide-protocol/SKILL.md` — protocol behind /sc:decide (referenced by: src/superclaude/commands/decide.md:36)
- `src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md` — advocate seat brief of the Decide panel (referenced by: src/superclaude/cli/review/decide/pipeline/debate.py:112; refs/stages.md:12)
- `src/superclaude/skills/sc-decide-protocol/refs/roles/decider.md` — decider seat brief of a quick run (referenced by: src/superclaude/cli/review/decide/pipeline/quick.py:198)
- `src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md` — judge seat brief (referenced by: src/superclaude/cli/review/decide/pipeline/debate.py:279; src/superclaude/cli/review/decide/pipeline/sensitivity.py:33)
- `src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md` — claim verifier brief (referenced by: src/superclaude/cli/review/decide/pipeline/claims.py:237)
- `src/superclaude/skills/sc-decide-protocol/refs/rubric.md` — blind-read questions and grading (referenced by: src/superclaude/cli/review/decide/pipeline/cards.py:43; src/superclaude/skills/sc-decide-protocol/refs/stages.md:19)
- `src/superclaude/skills/sc-decide-protocol/refs/stages.md` — stage table of the full Decide pipeline (referenced by: src/superclaude/skills/sc-decide-protocol/SKILL.md:22; src/superclaude/cli/review/decide/pipeline/run.py:43)
- `src/superclaude/skills/sc-decide-protocol/refs/v0-prompt.md` — the only Decide prompt that runs today (referenced by: src/superclaude/skills/sc-decide-protocol/SKILL.md:19; src/superclaude/cli/review/decide/pipeline/quick.py:194)
- `src/superclaude/skills/sc-git-protocol/SKILL.md` — protocol behind /sc:git (referenced by: src/superclaude/commands/git.md:71)
- `src/superclaude/skills/sc-git-protocol/refs/branch.md` — branch create, switch and cleanup rules (referenced by: src/superclaude/skills/sc-git-protocol/SKILL.md:39)
- `src/superclaude/skills/sc-git-protocol/refs/commit.md` — staging and commit rules (referenced by: src/superclaude/skills/sc-git-protocol/SKILL.md:41)
- `src/superclaude/skills/sc-git-protocol/refs/safety.md` — safety lists for every git write (referenced by: src/superclaude/skills/sc-git-protocol/SKILL.md:64)
- `src/superclaude/skills/sc-git-protocol/refs/status.md` — status and branch-list report (referenced by: src/superclaude/skills/sc-git-protocol/SKILL.md:37)
- `src/superclaude/skills/sc-git-protocol/refs/submodule.md` — submodule operations (referenced by: src/superclaude/skills/sc-git-protocol/SKILL.md:40)
- `src/superclaude/skills/sc-graph-protocol/SKILL.md` — code-graph readiness report behind /sc:graph (referenced by: src/superclaude/commands/graph.md:44)
- `src/superclaude/skills/sc-impact-protocol/SKILL.md` — dependents report behind /sc:impact (referenced by: src/superclaude/commands/impact.md:46; src/superclaude/commands/reflect.md:165)
- `src/superclaude/skills/sc-implement-protocol/SKILL.md` — executor protocol behind /sc:implement (referenced by: src/superclaude/commands/implement.md:19)
- `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md` — per-task commit step (referenced by: src/superclaude/skills/sc-implement-protocol/SKILL.md:18)
- `src/superclaude/skills/sc-implement-protocol/refs/evidence.md` — evidence capture and check (referenced by: src/superclaude/skills/sc-implement-protocol/SKILL.md:17)
- `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` — ledger grammar and resume (referenced by: src/superclaude/skills/sc-implement-protocol/SKILL.md:17)
- `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` — rules for workflow task packages (referenced by: src/superclaude/skills/sc-implement-protocol/SKILL.md:22)
- `src/superclaude/skills/sc-implement-protocol/refs/qa.md` — spec-compliance review rubric (referenced by: src/superclaude/skills/sc-implement-protocol/SKILL.md:17)
- `src/superclaude/skills/sc-implement-protocol/refs/retry.md` — escalating retry ladder (referenced by: src/superclaude/skills/sc-implement-protocol/SKILL.md:17)
- `src/superclaude/skills/sc-implement-protocol/refs/unattended.md` — rules for --unattended runs (referenced by: src/superclaude/skills/sc-implement-protocol/SKILL.md:20)
- `src/superclaude/skills/sc-init-lite-protocol/SKILL.md` — protocol behind /sc:init-lite (referenced by: src/superclaude/commands/init-lite.md:53)
- `src/superclaude/skills/sc-issue-protocol/SKILL.md` — protocol behind /sc:issue (referenced by: src/superclaude/commands/issue.md:125)
- `src/superclaude/skills/sc-issue-protocol/refs/allowed-files.md` — job text of the allowed-files finder agent (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:35)
- `src/superclaude/skills/sc-issue-protocol/refs/chains.md` — default next-step chains (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:30)
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md` — claim mode waves (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:28)
- `src/superclaude/skills/sc-issue-protocol/refs/create.md` — create mode waves (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:29)
- `src/superclaude/skills/sc-issue-protocol/refs/estimate.md` — estimate definitions and constants (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:34)
- `src/superclaude/skills/sc-issue-protocol/refs/labels.md` — labels, issue type and fields (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:31)
- `src/superclaude/skills/sc-issue-protocol/refs/prepare.md` — --prepare step (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:33)
- `src/superclaude/skills/sc-issue-protocol/refs/tiers.md` — model tiers and worker pinning (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:32)
- `src/superclaude/skills/sc-issue-protocol/templates/accuracy-check-comment.md` — accuracy-check comment template (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:55)
- `src/superclaude/skills/sc-issue-protocol/templates/claim-comment.md` — claim comment template (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:59)
- `src/superclaude/skills/sc-issue-protocol/templates/create-review-comment.md` — flag-review comment template (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:68)
- `src/superclaude/skills/sc-issue-protocol/templates/description.md` — saved raw description template (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:61)
- `src/superclaude/skills/sc-issue-protocol/templates/draft-notes.md` — draft notes template (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:67)
- `src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md` — flags decision template (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:62)
- `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md` — complex bug issue body template (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:66)
- `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md` — simple bug issue body template (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:65)
- `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md` — complex feature issue body template (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:64)
- `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md` — simple feature issue body template (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:63)
- `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md` — issue summary template (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:56)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 20-25 lines of all 50 files were read. Greps were run over `src/`, `tests/`, `docs/`, `scripts/`, `plugins/` only (not `.dev/`). No Python file is in this batch, so the wiring check did not apply.

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0

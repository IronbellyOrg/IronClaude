# Batch 67 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md` — incremental (additive) run procedure for the post-release skill (referenced by: src/superclaude/skills/sc-post-release-protocol/SKILL.md:77)
- `src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md` — scanner, consolidator, writer team pattern (referenced by: src/superclaude/skills/sc-post-release-protocol/SKILL.md:75)
- `src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md` — evidence and honesty rules of the post-release skill (referenced by: src/superclaude/skills/sc-post-release-protocol/SKILL.md:61)
- `src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md` — per-workstream procedure (docs, technical docs, install) (referenced by: src/superclaude/skills/sc-post-release-protocol/SKILL.md:76)
- `src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md` — report template the run writes as a stub (referenced by: src/superclaude/skills/sc-post-release-protocol/SKILL.md:72)
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` — skill behind /sc:pr-submit, the mandatory way to open a pull request (referenced by: src/superclaude/commands/pr-submit.md:111)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md` — fallback when the Augment reviewer declines an oversized pull request (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:339)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md` — review polling contract for both reviewers (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:332)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/ci-poll.md` — CI checks polling contract (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:341)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md` — Tier 2 text-conflict resolution by stated intent (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:333)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md` — merge-conflict detection and merge cycle steps (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:329)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md` — shipped reviewer-bot identities and decline patterns (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:332)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/finding-verify.md` — verify each review finding against real code before fixing (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:335)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md` — round-counter rule and run-log schema (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:340)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` — hold the pull request as a draft until the final checkpoint (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:304)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/review-retrigger.md` — post-push re-review trigger comments (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:92)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md` — severity re-grading and routing of findings (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:334)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` — the single state machine behind all monitor levels (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:37)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md` — reply-then-resolve contract for review threads (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338)
- `src/superclaude/skills/sc-pr-submit-protocol/refs/troubleshoot-dispatch.md` — hand verified findings to /sc:troubleshoot (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:336)
- `src/superclaude/skills/sc-recommend/SKILL.md` — skill behind /sc:recommend, builds a paste-ready prompt (referenced by: src/superclaude/commands/recommend.md:60)
- `src/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md` — rubric for when delegation beats native tools (referenced by: src/superclaude/skills/sc-recommend/SKILL.md:190)
- `src/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md` — search targets for the --plugin mode (referenced by: src/superclaude/skills/sc-recommend/SKILL.md:285)
- `src/superclaude/skills/sc-recommend/refs/surface-enumeration.md` — how to list installed commands, skills and agents (referenced by: src/superclaude/skills/sc-recommend/SKILL.md:132)
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md` — skill behind /sc:reflect, the tiered review of plans and finished work (referenced by: src/superclaude/commands/reflect.md:150)
- `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md` — spec-to-tasklist coverage algorithm (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:278)
- `src/superclaude/skills/sc-reflect-protocol/refs/deviation-taxonomy.md` — the four deviation classes (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:566)
- `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md` — extra assertion types for the reflect eval grader (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:1334)
- `src/superclaude/skills/sc-reflect-protocol/refs/input-resolution.md` — flag list and mode resolution (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:100)
- `src/superclaude/skills/sc-reflect-protocol/refs/ops-integration.md` — build, sync and metrics notes, read at build time only (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:260)
- `src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md` — rules for moving a finished task or release folder (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:1509)
- `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md` — confidence score and calibrator model choice (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:426)
- `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md` — opt-in handoff to a corrective plan (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:384)
- `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md` — skeleton of the reflect report (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:380)
- `src/superclaude/skills/sc-reflect-protocol/refs/runtime-surface.md` — rules for tagging and checking runtime entry points (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:525)
- `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md` — skill behind /sc:release-pipeline (referenced by: src/superclaude/commands/release-pipeline.md:26)
- `src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md` — result block the pipeline prints (referenced by: src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:21)
- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` — skill behind /sc:release-prep (referenced by: src/superclaude/commands/release-prep.md:76)
- `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md` — release prep items and check repairs (referenced by: src/superclaude/skills/sc-release-prep-protocol/SKILL.md:23)
- `src/superclaude/skills/sc-release-protocol/SKILL.md` — skill behind /sc:release (referenced by: src/superclaude/commands/release.md:78)
- `src/superclaude/skills/sc-release-protocol/templates/result.md` — result block filled at the end of a release run (referenced by: src/superclaude/skills/sc-release-protocol/SKILL.md:54)
- `src/superclaude/skills/sc-release-split-protocol/SKILL.md` — skill behind /sc:release-split (referenced by: src/superclaude/commands/release-split.md:105)
- `src/superclaude/skills/sc-release-split-protocol/refs/adversarial-integration.md` — how the split analysis calls the adversarial skill (referenced by: src/superclaude/skills/sc-release-split-protocol/SKILL.md:195)
- `src/superclaude/skills/sc-release-split-protocol/refs/phase-templates.md` — output templates for the debate and execution parts (referenced by: src/superclaude/skills/sc-release-split-protocol/SKILL.md:195)
- `src/superclaude/skills/sc-release-split-protocol/refs/verification-protocol.md` — fidelity checklist for the split output (referenced by: src/superclaude/skills/sc-release-split-protocol/SKILL.md:332)
- `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md` — skill behind /sc:swarm-wizard (referenced by: src/superclaude/commands/swarm-wizard.md:68)
- `src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md` — swarm command flag facts, dated 2026-06-19 (referenced by: src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:36)
- `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md` — interview questions and goal-to-lens mapping (referenced by: src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:48)
- `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md` — run, monitor and error steps (referenced by: src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:123)
- `src/superclaude/skills/sc-swarm-wizard-protocol/templates/summary.md` — plain-language run summary template (referenced by: src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:157)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 20-25 lines of all 50 files were read. References were searched only in each skill's own `SKILL.md` and in `src/superclaude/commands/`; `tests/`, `docs/`, `plugins/` and the install component lists were not searched. No Python files in this batch, so no wiring check applied.

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0

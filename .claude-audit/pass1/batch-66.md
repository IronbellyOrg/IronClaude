# Batch 66 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` — block template for the launched agent's prompt (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:60; tests/skills/test_issue_protocol.py:307)
- `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` — template of the claim next-steps file (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:58; tests/issue_pipeline/test_stage_steps.py:329)
- `src/superclaude/skills/sc-issue-protocol/templates/precedent.md` — fixed-key result form of the precedent lookup (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:53; scripts/precedent_lookup.py:116 in the same skill)
- `src/superclaude/skills/sc-issue-protocol/templates/recommend-record.md` — template for the saved /sc:recommend output (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:57)
- `src/superclaude/skills/sc-issue-protocol/templates/related-comment.md` — template of the comment posted on an existing related issue (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:70; tests/skills/test_issue_find_comment.py:23)
- `src/superclaude/skills/sc-issue-protocol/templates/related-issues.md` — template of the judges' related-issue rulings (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:69; tests/skills/test_issue_post_guards.py:19)
- `src/superclaude/skills/sc-issue-protocol/templates/scout-report.md` — template of the scout report, both modes (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:54)
- `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` — skill behind /sc:iteration-clickup (referenced by: src/superclaude/commands/iteration-clickup.md:67; tests/commands/test_iteration_clickup_command.py:17)
- `src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md` — step S5 instructions, the ClickUp write (referenced by: src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:18)
- `src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md` — step S3 instructions, the item text (referenced by: src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:17)
- `src/superclaude/skills/sc-iteration-clickup-protocol/templates/close-comment.md` — comment template for old task items (referenced by: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:119)
- `src/superclaude/skills/sc-iteration-clickup-protocol/templates/item-parent.md` — feature item template (referenced by: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:117)
- `src/superclaude/skills/sc-iteration-clickup-protocol/templates/item-subtask.md` — per-person task item template (referenced by: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:118)
- `src/superclaude/skills/sc-iteration-clickup-protocol/templates/parent-close-comment.md` — comment template for old feature items (referenced by: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:120)
- `src/superclaude/skills/sc-iteration-clickup-protocol/templates/preview.md` — template of the approval preview (referenced by: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:719)
- `src/superclaude/skills/sc-iteration-clickup-protocol/templates/result.md` — template of the result block (referenced by: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:157)
- `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` — skill behind /sc:iteration-plan (referenced by: src/superclaude/commands/iteration-plan.md:76; tests/commands/test_iteration_plan_command.py:14)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md` — wave 11 instructions (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:45)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md` — wave 10 instructions (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:44)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md` — wave 6 instructions (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:40)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md` — wave 2 instructions and the worker loop (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:36)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md` — wave 8 instructions (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:42)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md` — wave 0 instructions (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:34)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/links.md` — wave 4 instructions (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:38)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md` — wave 7 instructions (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:41)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md` — refresh instructions for issues that change mid-run (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:25)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md` — wave 13 close and result block form (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:46)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md` — wave 9 plan review instructions (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:43)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md` — wave 5 instructions (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:39)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/snapshot.md` — wave 1 instructions (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:35)
- `src/superclaude/skills/sc-iteration-plan-protocol/refs/themes.md` — wave 3 instructions (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:37)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/buckets.md` — stub of the themes and dependencies file (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:824)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/build/approval-brief.md` — template of the approval brief (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:28)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/build/overview.md` — per-person overview template (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py:179)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/build/plan-record.md` — template of the plan record (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1283)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/build/result.md` — template of the nine-key result block (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:162)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/card-file.md` — stub of a card batch file (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:663)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/handoff/feature.md` — feature handoff file template (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py:208)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/handoff/owner.md` — owner handoff file template (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py:169)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/handoff/story.md` — story handoff file template (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py:114)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/links-report.md` — stub of a links report slice (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1032)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/prompts/prompt-card.md` — worker prompt for the card job (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:664)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/prompts/prompt-links.md` — worker prompt for the links job (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1033)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/prompts/prompt-merge.md` — worker prompt for the theme job (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:848)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/prompts/prompt-qa.md` — worker prompt for the plan review (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py:202)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/prompts/qa-checks/plan.txt` — the ten review checks put into the review prompt (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py:201)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/qa-report.md` — stub of the review report (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py:191)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/record.md` — stub of the run record (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py:374)
- `src/superclaude/skills/sc-pm-protocol/SKILL.md` — skill behind /sc:pm (referenced by: src/superclaude/commands/pm.md:52; tests/commands/test_help_text_fixes.py:89)
- `src/superclaude/skills/sc-post-release-protocol/SKILL.md` — skill behind /sc:post-release (referenced by: src/superclaude/commands/post-release.md:94; tests/commands/test_post_release_command.py:12)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none) Method note: the first 20 lines (or the whole file when shorter) of all 50 files were read; references were searched in `src/superclaude/skills/<skill>/`, `src/superclaude/commands/` and `tests/`. `.dev/`, `docs/` and `plugins/` were not searched, because each file already had an active reference.

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0

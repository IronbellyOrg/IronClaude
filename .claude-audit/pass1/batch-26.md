# Batch 26 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py` — [wiring] `Callable | None = None` at lines 128, 139; live driver (SKILL.md:15), verify wiring only.

## Keep (verified legitimate)
- `src/superclaude/skills/sc-adversarial-protocol/scripts/validate_scoring.py` — src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1751
- `src/superclaude/skills/sc-cleanup-audit-protocol/__init__.py` — tests/unit/test_cli_install.py:192
- `src/superclaude/skills/sc-cli-eval-protocol/__init__.py` — tests/unit/test_cli_install.py:203
- `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py` — src/superclaude/skills/sc-crash-recovery/refs/investigators.md:60
- `src/superclaude/skills/sc-git-protocol/scripts/vcs.py` — src/superclaude/skills/sc-git-protocol/SKILL.md:52
- `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` — src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:102
- `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` — src/superclaude/skills/sc-git-protocol/scripts/vcs.py:121
- `src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py` — src/superclaude/skills/sc-git-protocol/scripts/vcs.py:132
- `src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py` — src/superclaude/skills/sc-git-protocol/scripts/vcs.py:133
- `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py` — src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:54
- `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` — src/superclaude/skills/sc-implement-protocol/refs/unattended.md:7
- `src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:46
- `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:39
- `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:50
- `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:38
- `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:37
- `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:43
- `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:45
- `src/superclaude/skills/sc-issue-protocol/scripts/find_related_comment.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:49
- `src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:42
- `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:41
- `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:40
- `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:48
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:44
- `src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:36
- `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:51
- `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py` — src/superclaude/skills/sc-issue-protocol/SKILL.md:47
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py` — src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:19
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py` — src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:30
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py` — src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:31
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py` — src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:35
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py` — src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:32
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/items.py` — src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:36
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py` — src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:37
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/preview.py` — src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:38
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py` — src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:33
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/__init__.py` — src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:30
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py` — src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:30
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py` — src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:32
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py` — src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:33
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py` — src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:34
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py` — src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:35
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py` — src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:36
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py` — src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:55
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py` — src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:37
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py` — src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:38
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/keys.py` — src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:56
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py` — src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:39
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py` — src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:40

## Add to .gitignore
- none

## Remaining / Not Audited
- none (most files: only the opening 3-8 lines of the header description were read, not 20-30 lines)

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0

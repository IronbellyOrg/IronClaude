# Batch 27 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/scripts/clean_command_names.py` — one-time utility that strips `name:` from command frontmatter and looks for `plugin.json`; grep `clean_command_names` (whole tree except `.dev/`) finds no caller, only its own usage text, `src/superclaude/scripts/README.md:7` and the install file list at `tests/unit/test_cli_install.py:165`.
- [ ] `src/superclaude/skills/confidence-check/__init__.py` — empty package marker in a folder whose hyphenated name cannot be imported as a Python package; no importer found (grep `confidence-check/__init__` in src, tests, docs, plugins); only named in the install file list at `tests/unit/test_cli_install.py:176`.
- [ ] `src/superclaude/skills/sc-adversarial-protocol/__init__.py` — empty package marker in a hyphenated (not importable) skill folder; no importer found (grep `sc-adversarial-protocol/__init__`); only named in the install file list at `tests/unit/test_cli_install.py:178`.
- [ ] `src/superclaude/skills/sc-cleanup-audit-protocol/__init__.py` — one comment line, package marker in a hyphenated (not importable) skill folder; no importer found (grep `sc-cleanup-audit-protocol/__init__`); only named in the install file list at `tests/unit/test_cli_install.py:192`.
- [ ] `src/superclaude/skills/sc-cli-eval-protocol/__init__.py` — one comment line, package marker in a hyphenated (not importable) skill folder; no importer found (grep `sc-cli-eval-protocol/__init__`); only named in the install file list at `tests/unit/test_cli_install.py:203`.

## Keep (verified legitimate)

- `src/superclaude/pr_submit/fsm.py` — state machine of the pr-submit core; its injectable callables default to no-op functions, not None, so no wiring trigger (referenced by: src/superclaude/pr_submit/__init__.py:66, src/superclaude/pr_submit/conflicts.py:34)
- `src/superclaude/pr_submit/loop_guard.py` — round counter and halt rule (referenced by: src/superclaude/pr_submit/fsm.py:28)
- `src/superclaude/pr_submit/merge_guard.py` — draft-hold decision core (referenced by: src/superclaude/pr_submit/__init__.py:74, src/superclaude/pr_submit/run_log.py:24)
- `src/superclaude/pr_submit/models.py` — shared event enum and data classes (referenced by: src/superclaude/pr_submit/__init__.py:105, src/superclaude/pr_submit/fsm.py:29)
- `src/superclaude/pr_submit/recovery.py` — crash-window recovery decisions (referenced by: tests/pr_submit/test_crash_recovery.py:29, tests/pr_submit/test_merge_guard.py:10)
- `src/superclaude/pr_submit/reviewers.py` — Augment and Codex reviewer adapters (referenced by: src/superclaude/pr_submit/__init__.py:113)
- `src/superclaude/pr_submit/run_log.py` — write-ahead run log (referenced by: src/superclaude/pr_submit/recovery.py:37)
- `src/superclaude/pr_submit/severity_router.py` — severity re-grading and routing (referenced by: src/superclaude/pr_submit/__init__.py:134, src/superclaude/pr_submit/fsm.py:30)
- `src/superclaude/pytest_plugin.py` — pytest plugin entry point (referenced by: pyproject.toml:71, tests/integration/test_pytest_plugin.py:16)
- `src/superclaude/scripts/__init__.py` — empty package marker needed for the resource lookup of `superclaude.scripts` (referenced by: src/superclaude/cli/ic.py:13)
- `src/superclaude/skills/__init__.py` — empty package marker of the skills folder (referenced by: tests/skills/test_release_testing_e2e_install.py:71)
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` — local model-name proxy started by ccsession (referenced by: src/superclaude/skills/ccsession-tag/ccsession:161)
- `src/superclaude/skills/ccsession-tag/models.py` — model and tier data reader for ccsession (referenced by: src/superclaude/skills/ccsession-tag/ccsession:180)
- `src/superclaude/skills/ccsession-tag/retention.py` — sets the session retention period (referenced by: src/superclaude/skills/ccsession-tag/install.sh:175, src/superclaude/skills/ccsession-tag/ccsession:2180)
- `src/superclaude/skills/ccsession-tag/scan_sessions.py` — batch transcript lookup for the session list (referenced by: src/superclaude/skills/ccsession-tag/ccsession:1960)
- `src/superclaude/skills/ccsession-tag/session_keep.py` — classify and prune agent-saved sessions (referenced by: src/superclaude/skills/ccsession-tag/ccsession:991)
- `src/superclaude/skills/ccsession-tag/unseed-env.py` — installer cleanup of an old saved gateway address (referenced by: src/superclaude/skills/ccsession-tag/install.sh:85)
- `src/superclaude/skills/sc-adversarial-protocol/scripts/validate_scoring.py` — scoring record checker (referenced by: src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1751, refs/scoring-protocol.md:243)
- `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py` — session log summarizer (referenced by: src/superclaude/skills/sc-crash-recovery/refs/investigators.md:60)
- `src/superclaude/skills/sc-git-protocol/scripts/vcs.py` — read-only git helper entry point (referenced by: src/superclaude/skills/sc-git-protocol/SKILL.md:52, src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:7)
- `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` — evidence size limits and rules (referenced by: src/superclaude/cli/evidence/cli.py:29, src/superclaude/cli/evidence/summarize.py:41)
- `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` — git runner and planning logic (referenced by: src/superclaude/skills/sc-git-protocol/scripts/vcs.py:121)
- `src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py` — allow-list of git arguments (referenced by: src/superclaude/skills/sc-git-protocol/scripts/vcs.py:132, src/superclaude/skills/sc-git-protocol/refs/safety.md:3)
- `src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py` — submodule fact rows (referenced by: src/superclaude/skills/sc-git-protocol/scripts/vcs.py:133)
- `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py` — moves a finished task package to done (referenced by: src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:54)
- `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` — helper for unattended implement runs (referenced by: src/superclaude/skills/sc-implement-protocol/refs/unattended.md:7)
- `src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py` — checks screen replies, builds judge groups (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:46)
- `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` — assigns the ClickUp task of an issue (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:39, tests/skills/test_clickup_claim.py:26)
- `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` — secret scan before posting a comment (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:51)
- `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py` — builds the estimate facts file (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:38, refs/claim.md:89)
- `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` — checks and totals the estimate (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:37)
- `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py` — allowed-files eval scorer, not a claim step (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:43, tests/skills/test_allowed_files_eval.py:21)
- `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py` — reads all issues for the related-issue check (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:45)
- `src/superclaude/skills/sc-issue-protocol/scripts/find_related_comment.py` — finds our earlier related comment (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:50)
- `src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py` — checks and writes the allowed-files list (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:42)
- `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` — extracts acceptance criteria (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:41)
- `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` — sets up an issue for the watcher (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:40)
- `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` — recorded-only trial for issue 1728; its own header lists how to remove it later (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:49)
- `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py` — joins the judge replies (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:48)
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` — worktree and agent launch steps of a claim (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:44)
- `src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py` — resolves the origin repository (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:36)
- `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py` — looks up a solved issue as a starting point (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:52)
- `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py` — checks a judge reply (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:47)
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py` — the one driver of the skill (referenced by: src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:19)
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py` — empty package marker for the driver's `lib` imports (referenced by: scripts/iterclick.py:30, SKILL.md:20)

## Add to .gitignore

(none)

## Remaining / Not Audited

- None. Method note: the first 22 to 25 lines of every file were read. Wiring check: grep for `Optional[Callable`, `Callable ... | None` and module-level `*_REGISTRY|_DISPATCH|_HANDLERS|_ROUTER|_BUILDERS` found no hit in any file of this batch, and none sits in a provider folder. `.dev/` was not searched.

## Summary

- DELETE: 0 | REVIEW: 5 | KEEP: 45 | .gitignore: 0

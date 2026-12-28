argv: bash /tmp/sc1672/p09make.sh
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=513 of=2047 truncated=no
raw: .dev/evidence/TASK-WF-runCheckOne-20261228-093453/t1-make-20261228T101531Z-7f9ac23b.log sha256=7f9ac23b3700ca3378a1e76d873db48fea578090941d552165f817f6c79940fa bytes=152885 lines=2047 redactions=0
@@ raw 3-12 sha256=41c2f2e5676fe96ba622120b4f75358be136da6ab0d7cd4be66559bbee85fbc7
============================= test session starts ==============================
platform linux -- Python 3.12.13, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1672
configfile: pyproject.toml
testpaths: tests
plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0, xdist-3.9.0
created: 28/28 workers
28 workers [58357 items]
@@ raw 825-941 sha256=5b4ee1d638901ef9caa2fac9c319c10e551e4acfc83f4a53e6d7417a1e12dbaa
=================================== FAILURES ===================================
_______ TestAxisColumnSourceMirrorParity.test_header_line_number_matches _______
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1672/.venv/bin/python
tests/audit/test_axis_column_populated.py:138: in test_header_line_number_matches
    assert src_line == mirror_line and src_line != -1, (
E   AssertionError: axis-column header line drift: source=804, mirror=848
E   assert (804 == 848)
__________ TestAxisColumnSourceMirrorParity.test_files_byte_identical __________
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1672/.venv/bin/python
tests/audit/test_axis_column_populated.py:143: in test_files_byte_identical
    assert src_text == mirror_text, (
E   AssertionError: src/superclaude/agents/rf-qa-qualitative.md and .claude/agents/rf-qa-qualitative.md must be byte-identical (run `make sync-dev`)
E   assert '---\nname: r...nfallback).\n' == '---\nname: r...nfallback).\n'
E     
E     Skipping 554 identical leading characters in diff, use -v to show
E       horized."
E     - permissionMode: bypassPermissions
E       tools:
E         - Read
E         - Write...
E     
E     ...Full output truncated, use '-vv' to show
_______ TestDriftAnnotationSourceMirrorParity.test_files_byte_identical ________
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1672/.venv/bin/python
tests/audit/test_drift_axis_inactive_when_no_goal_baseline.py:86: in test_files_byte_identical
    assert src_text == mirror_text, (
E   AssertionError: src/superclaude/agents/rf-qa-qualitative.md and .claude/agents/rf-qa-qualitative.md must be byte-identical (run `make sync-dev`)
E   assert '---\nname: r...nfallback).\n' == '---\nname: r...nfallback).\n'
E     
E     Skipping 554 identical leading characters in diff, use -v to show
E       horized."
E     - permissionMode: bypassPermissions
E       tools:
E         - Read
E         - Write...
E     
E     ...Full output truncated, use '-vv' to show
___ TestCanonicalFileUntouched.test_mirror_rf_qa_byte_identical_post_fixture ___
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1672/.venv/bin/python
tests/audit/test_dynamic_enumeration_inv_010.py:404: in test_mirror_rf_qa_byte_identical_post_fixture
    assert src == mirror, (
E   AssertionError: rf-qa.md source/mirror diverged during fixture run — auto-richening test must operate via tempdir only
E   assert b'---\nname: ...eb access).\n' == b'---\nname: ... QA report.\n'
E     
E     At index 497 diff: b't' != b'p'
E     Use -v to get more diff
___________ TestFiveAxesSourceMirrorParity.test_byte_identical_files ___________
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1672/.venv/bin/python
tests/audit/test_five_axes_overlay.py:142: in test_byte_identical_files
    assert src_text == mirror_text, (
E   AssertionError: src/superclaude/agents/rf-qa-qualitative.md and .claude/agents/rf-qa-qualitative.md must be byte-identical (run `make sync-dev`)
E   assert '---\nname: r...nfallback).\n' == '---\nname: r...nfallback).\n'
E     
E     Skipping 554 identical leading characters in diff, use -v to show
E       horized."
E     - permissionMode: bypassPermissions
E       tools:
E         - Read
E         - Write...
E     
E     ...Full output truncated, use '-vv' to show
____ TestPassFailBulletsByteIdentical.test_source_and_mirror_byte_identical ____
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1672/.venv/bin/python
tests/audit/test_nfr_conv_9_zero_trust.py:202: in test_source_and_mirror_byte_identical
    assert rf_qa_src_text == rf_qa_mirror_text, (
E   AssertionError: rf-qa.md source and `.claude/` mirror diverged — run `make sync-dev`.
E   assert '---\nname: r...eb access).\n' == '---\nname: r... QA report.\n'
E     
E     Skipping 485 identical leading characters in diff, use -v to show
E       ication."
E     - permissionMode: bypassPermissions
E       tools:
E         - Read
E         - Write...
E     
E     ...Full output truncated, use '-vv' to show
_______ TestSelfAuditMirrorParity.test_source_and_mirror_byte_identical ________
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1672/.venv/bin/python
tests/audit/test_self_audit_inv_019.py:353: in test_source_and_mirror_byte_identical
    assert src_text == mirror_text, (
E   AssertionError: rf-qa-qualitative.md source and `.claude/` mirror diverged — run `make sync-dev`.
E   assert '---\nname: r...nfallback).\n' == '---\nname: r...nfallback).\n'
E     
E     Skipping 554 identical leading characters in diff, use -v to show
E       horized."
E     - permissionMode: bypassPermissions
E       tools:
E         - Read
E         - Write...
E     
E     ...Full output truncated, use '-vv' to show
___ TestCanonicalRfQaUntouched.test_mirror_rf_qa_byte_identical_post_fixture ___
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1672/.venv/bin/python
tests/audit/test_sequencing_PR06_before_PR04.py:477: in test_mirror_rf_qa_byte_identical_post_fixture
    assert src == mirror, (
E   AssertionError: rf-qa.md source/mirror diverged during fixture run — the sequencing-inversion test must operate via tempdir only
E   assert b'---\nname: ...eb access).\n' == b'---\nname: ... QA report.\n'
E     
E     At index 497 diff: b't' != b'p'
E     Use -v to get more diff
_ test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message _
[gw23] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1672/.venv/bin/python
tests/skills/test_api_error_recovery_run.py:495: in test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
    assert any(sim.is_api_error(e) for e in transcript()), (
E   AssertionError: no terminal error record; screen tail:
E     [Screen Reader Mode: on via flag]
E     Permission Required: Trust this folder?
E     > /tmp/pytest-of-coder/pytest-5808/popen-gw23/test_real_cli_halts_on_a_scrip0/wo
E     > rk
E     Files here can run code without asking.
E     Learn more: https://code.claude.com/docs/en/permissions
E     y. Yes, I trust this folder
E     n. No, exit
E     Enter y/n:
E     enter to confirm · esc to cancel
E   assert False
E    +  where False = any(<generator object test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message.<locals>.<genexpr> at 0x7deb0e8ab510>)
@@ raw 1086-1104 sha256=ac3810bb821876076c775a12513a7eabb84753245e94bdbf8294bdd98c9d69a0
=========================== short test summary info ============================
FAILED tests/audit/test_axis_column_populated.py::TestAxisColumnSourceMirrorParity::test_header_line_number_matches
FAILED tests/audit/test_axis_column_populated.py::TestAxisColumnSourceMirrorParity::test_files_byte_identical
FAILED tests/audit/test_drift_axis_inactive_when_no_goal_baseline.py::TestDriftAnnotationSourceMirrorParity::test_files_byte_identical
FAILED tests/audit/test_dynamic_enumeration_inv_010.py::TestCanonicalFileUntouched::test_mirror_rf_qa_byte_identical_post_fixture
FAILED tests/audit/test_five_axes_overlay.py::TestFiveAxesSourceMirrorParity::test_byte_identical_files
FAILED tests/audit/test_nfr_conv_9_zero_trust.py::TestPassFailBulletsByteIdentical::test_source_and_mirror_byte_identical
FAILED tests/audit/test_self_audit_inv_019.py::TestSelfAuditMirrorParity::test_source_and_mirror_byte_identical
FAILED tests/audit/test_sequencing_PR06_before_PR04.py::TestCanonicalRfQaUntouched::test_mirror_rf_qa_byte_identical_post_fixture
FAILED tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
= 9 failed, 58256 passed, 83 skipped, 10 xfailed, 179 warnings in 414.88s (0:06:54) =
============================= test session starts ==============================
platform linux -- Python 3.12.13, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1672
configfile: pyproject.toml
plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0, xdist-3.9.0
collected 114 items
@@ raw 1116-1479 sha256=0eb4e6e3db50a5394cacf6dbedef6fc8df27ed8f798aac165a6906894034faa0
=================================== FAILURES ===================================
________________________ test_V1_clean_tree_exits_zero _________________________
tests/cli/test_verify_sync_hooks.py:158: in test_V1_clean_tree_exits_zero
    assert result.returncode == 0, result.stdout + result.stderr
E   AssertionError: make[1]: Entering directory '/home/coder/workspaces/worktrees/IronClaude/issue-1672'
E     🔍 Verifying src/superclaude/ ↔ .claude/ sync...
E     
E     === Skills ===
E       ✅ ccsession-tag
E       ✅ confidence-check
E       ✅ sc-adversarial-protocol
E       ⚠️  DIFFERS: sc-auggie-review-protocol
E           Files src/superclaude/skills/sc-auggie-review-protocol/SKILL.md and .claude/skills/sc-auggie-review-protocol/SKILL.md differ
E           Files src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md and .claude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md differ
E       ✅ sc-bare-review
E       ✅ sc-brainstorm-protocol
E       ⚠️  DIFFERS: sc-cleanup-audit-protocol
E           Files src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md and .claude/skills/sc-cleanup-audit-protocol/SKILL.md differ
E           Files src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md and .claude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md differ
E           Files src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass2-structural-audit.md and .claude/skills/sc-cleanup-audit-protocol/rules/pass2-structural-audit.md differ
E           Files src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass3-cross-cutting.md and .claude/skills/sc-cleanup-audit-protocol/rules/pass3-cross-cutting.md differ
E           Files src/superclaude/skills/sc-cleanup-audit-protocol/rules/verification-protocol.md and .claude/skills/sc-cleanup-audit-protocol/rules/verification-protocol.md differ
E           Files src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh and .claude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh differ
E           Only in .claude/skills/sc-cleanup-audit-protocol/templates: finding-profile.md
E           Files src/superclaude/skills/sc-cleanup-audit-protocol/templates/pass-summary.md and .claude/skills/sc-cleanup-audit-protocol/templates/pass-summary.md differ
E       ✅ sc-cli-eval-protocol
E       ⚠️  DIFFERS: sc-closeout-protocol
E           Files src/superclaude/skills/sc-closeout-protocol/SKILL.md and .claude/skills/sc-closeout-protocol/SKILL.md differ
E           Files src/superclaude/skills/sc-closeout-protocol/refs/settle.md and .claude/skills/sc-closeout-protocol/refs/settle.md differ
E           Files src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh and .claude/skills/sc-closeout-protocol/scripts/branch-landed.sh differ
E           Files src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh and .claude/skills/sc-closeout-protocol/scripts/settle.sh differ
E       ⚠️  DIFFERS: sc-coordinator-protocol
E           Files src/superclaude/skills/sc-coordinator-protocol/SKILL.md and .claude/skills/sc-coordinator-protocol/SKILL.md differ
E           Files src/superclaude/skills/sc-coordinator-protocol/refs/chain.md and .claude/skills/sc-coordinator-protocol/refs/chain.md differ
E           Files src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md and .claude/skills/sc-coordinator-protocol/refs/plan-approval.md differ
E       ✅ sc-crash-recovery
E       ✅ sc-decide-protocol
E       ⚠️  DIFFERS: sc-git-protocol
E           Files src/superclaude/skills/sc-git-protocol/scripts/vcs.py and .claude/skills/sc-git-protocol/scripts/vcs.py differ
E           Files src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py and .claude/skills/sc-git-protocol/scripts/vcs_plan.py differ
E           Files src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py and .claude/skills/sc-git-protocol/scripts/vcs_submodules.py differ
E       ✅ sc-graph-protocol
E       ✅ sc-handoff-protocol
E       ✅ sc-impact-protocol
E       ⚠️  DIFFERS: sc-implement-protocol
E           Files src/superclaude/skills/sc-implement-protocol/refs/ledger.md and .claude/skills/sc-implement-protocol/refs/ledger.md differ
E           Files src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py and .claude/skills/sc-implement-protocol/scripts/unattended_report.py differ
E       ✅ sc-init-lite-protocol
E       ⚠️  DIFFERS: sc-issue-protocol
E           Files src/superclaude/skills/sc-issue-protocol/SKILL.md and .claude/skills/sc-issue-protocol/SKILL.md differ
E           Files src/superclaude/skills/sc-issue-protocol/refs/claim.md and .claude/skills/sc-issue-protocol/refs/claim.md differ
E           Files src/superclaude/skills/sc-issue-protocol/refs/create.md and .claude/skills/sc-issue-protocol/refs/create.md differ
E           Files src/superclaude/skills/sc-issue-protocol/refs/labels.md and .claude/skills/sc-issue-protocol/refs/labels.md differ
E           Files src/superclaude/skills/sc-issue-protocol/refs/prepare.md and .claude/skills/sc-issue-protocol/refs/prepare.md differ
E           Only in src/superclaude/skills/sc-issue-protocol/scripts: atomic_file.py
E           Files src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py and .claude/skills/sc-issue-protocol/scripts/build_shortlist.py differ
E           Files src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py and .claude/skills/sc-issue-protocol/scripts/clickup_claim.py differ
E           Files src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py and .claude/skills/sc-issue-protocol/scripts/estimate_filter.py differ
E           Files src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py and .claude/skills/sc-issue-protocol/scripts/estimate_lookup.py differ
E           Files src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py and .claude/skills/sc-issue-protocol/scripts/eval_allowed_files.py differ
E           Files src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py and .claude/skills/sc-issue-protocol/scripts/fetch_candidates.py differ
E           Files src/superclaude/skills/sc-issue-protocol/scripts/find_related_comment.py and .claude/skills/sc-issue-protocol/scripts/find_related_comment.py differ
E           Files src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py and .claude/skills/sc-issue-protocol/scripts/issue_criteria.py differ
E           Files src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py and .claude/skills/sc-issue-protocol/scripts/issue_prepare.py differ
E           Files src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py and .claude/skills/sc-issue-protocol/scripts/jev_trial.py differ
E           Files src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py and .claude/skills/sc-issue-protocol/scripts/merge_related_issues.py differ
E           Files src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py and .claude/skills/sc-issue-protocol/scripts/orca_worktree.py differ
E           Files src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py and .claude/skills/sc-issue-protocol/scripts/origin_repo.py differ
E           Files src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py and .claude/skills/sc-issue-protocol/scripts/precedent_lookup.py differ
E       ⚠️  DIFFERS: sc-iteration-clickup-protocol
E           Files src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md and .claude/skills/sc-iteration-clickup-protocol/SKILL.md differ
E           Files src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md and .claude/skills/sc-iteration-clickup-protocol/refs/apply.md differ
E           Files src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md and .claude/skills/sc-iteration-clickup-protocol/refs/texts.md differ
E           Files src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py and .claude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py differ
E           Files src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/items.py and .claude/skills/sc-iteration-clickup-protocol/scripts/lib/items.py differ
E           Files src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py and .claude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py differ
E       ⚠️  DIFFERS: sc-iteration-plan-protocol
E           Files src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md and .claude/skills/sc-iteration-plan-protocol/SKILL.md differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json and .claude/skills/sc-iteration-plan-protocol/data/error-codes.json differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json and .claude/skills/sc-iteration-plan-protocol/data/vocabulary.json differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md and .claude/skills/sc-iteration-plan-protocol/refs/refresh.md differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py and .claude/skills/sc-iteration-plan-protocol/scripts/iterplan.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/config.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/links.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/live.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qareads.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/qareads.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py differ
E           Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py and .claude/skills/sc-iteration-plan-protocol/scripts/lib/state.py differ
E       ✅ sc-pm-protocol
E       ⚠️  DIFFERS: sc-post-release-protocol
E           Files src/superclaude/skills/sc-post-release-protocol/SKILL.md and .claude/skills/sc-post-release-protocol/SKILL.md differ
E           Files src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py and .claude/skills/sc-post-release-protocol/scripts/resolve.py differ
E       ⚠️  DIFFERS: sc-pr-submit-protocol
E           Files src/superclaude/skills/sc-pr-submit-protocol/SKILL.md and .claude/skills/sc-pr-submit-protocol/SKILL.md differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md and .claude/skills/sc-pr-submit-protocol/refs/augment-poll.md differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/refs/ci-poll.md and .claude/skills/sc-pr-submit-protocol/refs/ci-poll.md differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md and .claude/skills/sc-pr-submit-protocol/refs/conflict-intent.md differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md and .claude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md and .claude/skills/sc-pr-submit-protocol/refs/merge-guard.md differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/refs/review-retrigger.md and .claude/skills/sc-pr-submit-protocol/refs/review-retrigger.md differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md and .claude/skills/sc-pr-submit-protocol/refs/severity-routing.md differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md and .claude/skills/sc-pr-submit-protocol/refs/thread-reply.md differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/refs/troubleshoot-dispatch.md and .claude/skills/sc-pr-submit-protocol/refs/troubleshoot-dispatch.md differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh and .claude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-augment-review.sh and .claude/skills/sc-pr-submit-protocol/scripts/poll-augment-review.sh differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh and .claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh and .claude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/scripts/reply-resolve-thread.sh and .claude/skills/sc-pr-submit-protocol/scripts/reply-resolve-thread.sh differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/scripts/retrigger-review.sh and .claude/skills/sc-pr-submit-protocol/scripts/retrigger-review.sh differ
E           Files src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh and .claude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh differ
E       ⚠️  DIFFERS: sc-recommend
E           Files src/superclaude/skills/sc-recommend/SKILL.md and .claude/skills/sc-recommend/SKILL.md differ
E       ⚠️  DIFFERS: sc-reflect-protocol
E           Files src/superclaude/skills/sc-reflect-protocol/SKILL.md and .claude/skills/sc-reflect-protocol/SKILL.md differ
E           Files src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md and .claude/skills/sc-reflect-protocol/refs/remediation-handoff.md differ
E       ✅ sc-release-pipeline-protocol
E       ✅ sc-release-prep-protocol
E       ⚠️  DIFFERS: sc-release-protocol
E           Files src/superclaude/skills/sc-release-protocol/SKILL.md and .claude/skills/sc-release-protocol/SKILL.md differ
E           Files src/superclaude/skills/sc-release-protocol/scripts/release.sh and .claude/skills/sc-release-protocol/scripts/release.sh differ
E       ✅ sc-release-split-protocol
E       ⚠️  DIFFERS: sc-release-testing-protocol
E           Files src/superclaude/skills/sc-release-testing-protocol/SKILL.md and .claude/skills/sc-release-testing-protocol/SKILL.md differ
E           Files src/superclaude/skills/sc-release-testing-protocol/refs/run.md and .claude/skills/sc-release-testing-protocol/refs/run.md differ
E           Files src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh and .claude/skills/sc-release-testing-protocol/scripts/build-template.sh differ
E           Files src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh and .claude/skills/sc-release-testing-protocol/scripts/common.sh differ
E           Files src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh and .claude/skills/sc-release-testing-protocol/scripts/file-tests.sh differ
E           Files src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh and .claude/skills/sc-release-testing-protocol/scripts/live-session.sh differ
E           Files src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh and .claude/skills/sc-release-testing-protocol/scripts/preflight.sh differ
E           Files src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh and .claude/skills/sc-release-testing-protocol/scripts/run-test.sh differ
E           Files src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md and .claude/skills/sc-release-testing-protocol/templates/catalogue.md differ
E       ✅ sc-spec-panel-stoprule-protocol
E       ✅ sc-swarm-wizard-protocol
E       ✅ sc-sweep-protocol
E       ⚠️  DIFFERS: sc-task-protocol
E           Files src/superclaude/skills/sc-task-protocol/SKILL.md and .claude/skills/sc-task-protocol/SKILL.md differ
E       ✅ sc-troubleshoot-protocol
E       ⚠️  DIFFERS: sc-validate-tests-protocol
E           Files src/superclaude/skills/sc-validate-tests-protocol/SKILL.md and .claude/skills/sc-validate-tests-protocol/SKILL.md differ
E       ✅ sc-workflow-protocol
E     
E     === Agents ===
E       ⚠️  DIFFERS: audit-analyzer.md
E       ⚠️  DIFFERS: audit-comparator.md
E       ⚠️  DIFFERS: audit-consolidator.md
E       ⚠️  DIFFERS: audit-scanner.md
E       ⚠️  DIFFERS: audit-validator.md
E       ✅ auggie-reviewer.md
E       ✅ backend-architect.md
E       ✅ confidence-calibrator.md
E       ✅ debate-orchestrator.md
E       ⚠️  DIFFERS: decide-collector.md
E       ✅ decide-grader.md
E       ✅ decide-reader.md
E       ✅ decide-seat-claude-sonnet-5-6.md
E       ✅ decide-seat-glm-5-4.md
E       ✅ decide-seat-gpt-6-1-sol.md
E       ✅ decide-seat-gpt-6-1-terra.md
E       ✅ decide-seat-gpt-6-luna.md
E       ✅ decide-seat-grok-4-7.md
E       ✅ decide-seat-muse-ember-1-1.md
E       ✅ decide-seat-muse-wonder-1-0.md
E       ✅ decide-seat-muse-wonder-full-1-0.md
E       ✅ decide-seat-qwen4-max.md
E       ✅ deep-research-agent.md
E       ⚠️  DIFFERS: deep-research.md
E       ✅ devops-architect.md
E       ⚠️  DIFFERS: eval-docs-loader.md
E       ✅ eval-run-reporter.md
E       ✅ eval-suite-author.md
E       ✅ evidence-validator.md
E       ✅ finding-grader.md
E       ✅ handoff-claude-haiku.md
E       ✅ handoff-gpt-6-1-sol.md
E       ✅ handoff-gpt-6-1-terra.md
E       ✅ handoff-gpt-6-luna.md
E       ✅ handoff-grok-4-7.md
E       ✅ handoff-muse-ember-1-1.md
E       ✅ handoff-muse-spark-1-3.md
E       ✅ handoff-muse-wonder-1-0.md
E       ✅ handoff-qwen4-max.md
E       ✅ implement-retry-adviser.md
E       ✅ issue-allowed-files.md
E       ✅ issue-estimator.md
E       ✅ issue-judge-t2.md
E       ✅ issue-worker-t1.md
E       ✅ issue-worker-t2.md
E       ✅ issue-worker-t3.md
E       ✅ iterplan-worker.md
E       ✅ merge-executor.md
E       ✅ performance-engineer.md
E       ⚠️  DIFFERS: pm-agent.md
E       ✅ python-expert.md
E       ✅ quality-engineer.md
E       ✅ refactoring-expert.md
E       ✅ reflect-reviewer.md
E       ⚠️  DIFFERS: repo-index.md
E       ✅ requirements-analyst.md
E       ⚠️  DIFFERS: reuse-auditor.md
E       ⚠️  DIFFERS: rf-qa-qualitative.md
E       ⚠️  DIFFERS: rf-qa.md
E       ✅ root-cause-analyst.md
E       ✅ security-engineer.md
E       ✅ self-review.md
E       ⚠️  DIFFERS: socratic-mentor.md
E       ✅ system-architect.md
E       ✅ technical-writer.md
E       ✅ troubleshoot-analyst.md
E       ✅ workflow-reviser.md
E     
E     === Commands ===
E       ✅ adversarial.md
E       ⚠️  DIFFERS: agent.md
E       ✅ analyze.md
E       ⚠️  DIFFERS: auggie-review.md
E       ✅ brainstorm.md
E       ✅ business-panel.md
E       ⚠️  DIFFERS: cleanup-audit.md
E       ⚠️  DIFFERS: cleanup.md
E       ✅ cli-eval.md
E       ⚠️  DIFFERS: closeout.md
E       ⚠️  DIFFERS: coordinator.md
E       ✅ decide.md
E       ✅ design.md
E       ✅ document.md
E       ✅ explain.md
E       ✅ git.md
E       ✅ graph.md
E       ✅ handoff.md
E       ⚠️  DIFFERS: help.md
E       ✅ impact.md
E       ✅ implement.md
E       ✅ init-lite.md
E       ✅ issue.md
E       ✅ iteration-clickup.md
E       ✅ iteration-plan.md
E       ⚠️  DIFFERS: pm.md
E       ✅ post-release.md
E       ⚠️  DIFFERS: pr-submit.md
E       ⚠️  DIFFERS: recommend.md
E       ⚠️  DIFFERS: reflect.md
E       ✅ release-pipeline.md
E       ✅ release-prep.md
E       ✅ release-split.md
E       ⚠️  DIFFERS: release-testing.md
E       ✅ release.md
E       ✅ research.md
E       ✅ spec-panel-stoprule.md
E       ⚠️  DIFFERS: spec-panel.md
E       ✅ swarm-wizard.md
E       ⚠️  DIFFERS: sweep.md
E       ⚠️  DIFFERS: task.md
E       ✅ test.md
E       ⚠️  DIFFERS: troubleshoot.md
E       ⚠️  DIFFERS: validate-tests.md
E       ✅ workflow.md
E       ✅ worktrees.md
E     
E     === Hooks ===
E       ✅ ask-format-check.sh
E       ✅ auggie-flag-clear.sh
E       ✅ block-bare-python.sh
E       ✅ block-detached-background.sh
E       ✅ codegraph-session-start.sh
E       ✅ estimate-agent-guard.sh
E       ✅ freshness-post-read.sh
E       ⚠️  DIFFERS: freshness-pre-edit.sh
E       ✅ freshness-session-start.sh
E       ✅ freshness-subagent-start.sh
E       ✅ freshness-subagent-stop.sh
E       ⚠️  DIFFERS: freshness-user-prompt.sh
E       ✅ launch-job-identity.sh
E       ⚠️  DIFFERS: launch-level-guard.sh
E       ✅ launch-level-pre-push.sh
E       ✅ reject-workspace-writes.sh
E       ✅ require-orca-worktree-agent.sh
E       ✅ run-ledger-record.sh
E       ✅ sc-recommend-phase0.sh
E       ✅ session-init.sh
E       ✅ worker-stop-guard.sh
E       ✅ pragmatic-subagent.js
E       ❌ MISSING in .claude/hooks/: coordinator-project-guard.py (run 'make sync-dev')
E       ❌ MISSING in src/superclaude/hooks/scripts/: freshness-file-changed.sh (not distributable!)
E     
E     === Templates ===
E       ✅ workflow/05_prd_template.md
E       ✅ workflow/03_project_plan_template.md
E       ✅ workflow/03_component_authoring_template.md
E       ✅ workflow/00_mdtm_template_simple_task.md
E       ✅ workflow/01_mdtm_template_generic_task__gfdoc.md
E       ✅ workflow/06_architecture_proposal_template.md
E       ✅ workflow/02_mdtm_template_complex_task.md
E       ✅ workflow/04_feature_brief_template.md
E       ✅ workflow/changelog_template.md
E       ✅ workflow/01_mdtm_template_generic_task.md
E       ✅ workflow/99_mdtm_template_generic_task_old.md
E       ✅ documents/prd_template.md
E       ✅ documents/operational_guide_template.md
E       ✅ documents/GFxAI_Master_Documentation_Template.md
E       ✅ documents/tdd_template.md
E       ✅ documents/agent_template_analysis.md
E       ✅ documents/supplemental-doc-creation-checklist.md
E       ✅ documents/agent_template_qa.md
E       ✅ documents/roadmap_template.md
E       ✅ documents/agent_template_worker.md
E       ✅ documents/release-spec-template.md
E       ✅ documents/supplemental_doc_template.md
E       ✅ documents/technical_reference_template.md
E       ✅ documents/readme_template.md
E       ✅ modularization-template-review/qa-fix-summary_template.md
E       ✅ modularization-template-review/qa-task-research-alignment_report_template.md
E       ✅ modularization-template-review/analyst-synthesis-review_report_template.md
E       ✅ modularization-template-review/research-notes_template.md
E       ✅ modularization-template-review/synthetic-dnsp-finding.contract
E       ✅ modularization-template-review/INDEX.md
E       ✅ modularization-template-review/qa-task-validation-structure_report_template.md
E       ✅ modularization-template-review/qa-cross-source-contradictions_template.md
E       ✅ modularization-template-review/track-scope-map_template.md
E       ✅ modularization-template-review/claim-evidence-matrix_template.md
E       ✅ modularization-template-review/qa-inventory_report_template.md
E       ✅ modularization-template-review/analyst-coverage-matrix_template.md
E       ✅ modularization-template-review/codebase-research_template.md
E       ✅ modularization-template-review/analyst-completeness_report_template.md
E       ✅ modularization-template-review/analyst-gap-analysis_template.md
E       ✅ modularization-template-review/qa-lens_report_template.md
E       ✅ modularization-template-review/qa-consolidated-findings_template.md
E       ✅ modularization-template-review/qa-task-validation-b2_report_template.md
E       ✅ modularization-template-review/qa-research-gap_report_template.md
E       ✅ modularization-template-review/qa-research-evidence_report_template.md
E       ✅ modularization-template-review/qa-qualitative-operational_report_template.md
E       ✅ modularization-template-review/qa-qualitative-sufficiency_report_template.md
E       ✅ modularization-template-review/analyst-cross-validation_report_template.md
E       ✅ modularization-template-review/qa-acceptance-methodology-audit_template.md
E       ✅ modularization-template-review/pipeline-complete_report_template.md
E       ✅ modularization-template-review/qa-source-fidelity_template.md
E       ✅ modularization-template-review/qa-research-depth_report_template.md
E       ✅ modularization-template-review/web-research_template.md
E     
E     === Output styles ===
E       ✅ pragmatic-helper.md
E       ✅ pragmatic.md
E     
E     === Installer Registration ===
E       ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
E     
E     === Hooks Cross-Consistency ===
E       ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
E     
E     ❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to src/. A file deleted or renamed in src/ must be removed from .claude/ by hand.
E     make[1]: Leaving directory '/home/coder/workspaces/worktrees/IronClaude/issue-1672'
E     make[1]: *** [Makefile:159: verify-sync] Error 1
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['make', 'verify-sync'], returncode=2, stdout="make[1]: Entering directory '/home/coder/workspac...home/coder/workspaces/worktrees/IronClaude/issue-1672'\n", stderr='make[1]: *** [Makefile:159: verify-sync] Error 1\n').returncode
@@ raw 1486-1488 sha256=220d0276451a9750537349b168ce422f0a49beb1f2555924a312db4429636116
=========================== short test summary info ============================
FAILED tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero - A...
============= 1 failed, 113 passed, 1 warning in 415.47s (0:06:55) =============

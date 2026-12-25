# Batch 39 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/issue_watch/conftest.py` — [wiring] Shared fakes for the issue-watch tests, in active use (tests/issue_watch/test_generate.py:18). Has `Callable ... | None = None` parameters at lines 274, 277, 519, 704; needs wiring path verification.

## Keep (verified legitimate)

- `tests/issue_watch/__init__.py` — empty package marker (loaded by convention; enables `from .conftest import`, tests/issue_watch/test_generate.py:18)
- `tests/issue_watch/test_approvers_repo_files.py` — checks approver lists and CODEOWNERS (pytest discovery; reads existing .github/issue-watch-approvers/*.txt and .github/CODEOWNERS)
- `tests/issue_watch/test_audit.py` — audit log reason table and writer tests (pytest discovery; target src/superclaude/cli/issue_watch/audit.py exists)
- `tests/issue_watch/test_audit_reader.py` — tests the audit-log tail reader (pytest discovery; target src/superclaude/cli/issue_watch/audit.py:277)
- `tests/issue_watch/test_auto_retry_gate.py` — guards the retry gate (pytest discovery; target src/superclaude/cli/issue_watch/launch.py:135). Docstring says the live-test doc does not exist, but docs/designs/issue-watcher-live-test.md does: stale wording for Pass 3.
- `tests/issue_watch/test_cli.py` — tests the `superclaude issue-watch` command group (pytest discovery; group registered at src/superclaude/cli/main.py:590)
- `tests/issue_watch/test_cli_e2e.py` — end-to-end runs of issue-watch as a real process (pytest discovery; target src/superclaude/cli/main.py:590)
- `tests/issue_watch/test_concurrency.py` — two-process lock tests (pytest discovery; targets src/superclaude/cli/issue_watch/cycle.py and record.py exist)
- `tests/issue_watch/test_crash_injection.py` — crash at each launch boundary (pytest discovery; targets src/superclaude/cli/issue_watch/cycle.py and record.py exist)
- `tests/issue_watch/test_cycle.py` — config, approvers, exit precedence tests (pytest discovery; target src/superclaude/cli/issue_watch/cycle.py exists)
- `tests/issue_watch/test_defaults.py` — central defaults file tests (pytest discovery; target src/superclaude/cli/issue_watch/defaults.py exists)
- `tests/issue_watch/test_dispatch.py` — dispatcher core tests (pytest discovery; target src/superclaude/cli/issue_watch/dispatch.py exists)
- `tests/issue_watch/test_find_orca_parity.py` — parity of two Orca finders (pytest discovery; targets src/superclaude/cli/issue_watch/launch.py:333 and src/superclaude/cli/install_user_setup.py exist)
- `tests/issue_watch/test_first_run.py` — first-run check and repo enabling (pytest discovery; target src/superclaude/cli/issue_watch/first_run.py exists)
- `tests/issue_watch/test_generate.py` — per-repo config generation tests (pytest discovery; target src/superclaude/cli/issue_watch/generate.py exists)
- `tests/issue_watch/test_github.py` — gh argv builders and classify tests (pytest discovery; target src/superclaude/cli/issue_watch/github.py exists)
- `tests/issue_watch/test_launch.py` — Orca launcher prompt and argv tests (pytest discovery; target src/superclaude/cli/issue_watch/launch.py exists)
- `tests/issue_watch/test_marker_contract.py` — claim marker matches the skill files (pytest discovery; reads existing src/superclaude/skills/sc-issue-protocol/refs/claim.md and templates/claim-comment.md)
- `tests/issue_watch/test_membership_single_path.py` — source scan for one approver-membership path (pytest discovery; scans existing src/superclaude/cli/issue_watch/predicates.py and siblings)
- `tests/issue_watch/test_module_boundaries.py` — import-graph boundary scan (pytest discovery; scans existing src/superclaude/cli/issue_watch/*.py)
- `tests/issue_watch/test_no_shell.py` — no-shell static guard (pytest discovery; scans existing src/superclaude/cli/issue_watch/*.py, runner.py exists)
- `tests/issue_watch/test_no_text.py` — no GitHub text leaks into output (pytest discovery; target src/superclaude/cli/main.py:590)
- `tests/issue_watch/test_origin_parity.py` — parity of two origin parsers (pytest discovery; targets src/superclaude/cli/issue_watch/launch.py:385 and src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py exist)
- `tests/issue_watch/test_predicates.py` — pure predicate tests (pytest discovery; target src/superclaude/cli/issue_watch/predicates.py exists)
- `tests/issue_watch/test_record.py` — dispatch record validation and lock tests (pytest discovery; target src/superclaude/cli/issue_watch/record.py exists)
- `tests/issue_watch/test_repo_init.py` — trigger label and Approved field checks (pytest discovery; target src/superclaude/cli/issue_watch/repo_init.py exists)
- `tests/issue_watch/test_repos.py` — `orca repo list` and origin filter tests (pytest discovery; target src/superclaude/cli/issue_watch/repos.py exists)
- `tests/issue_watch/test_runner.py` — command runner tests (pytest discovery; target src/superclaude/cli/issue_watch/runner.py exists)
- `tests/issue_watch/test_security_invariants.py` — cross-module security pins (pytest discovery; targets src/superclaude/cli/issue_watch/github.py and repo_init.py exist)
- `tests/issue_watch/test_shadow_acceptance.py` — shadow-run acceptance reducer tests (pytest discovery; target src/superclaude/cli/issue_watch/cycle.py:3005)
- `tests/issue_watch/test_slo_helper.py` — service-level number tests (pytest discovery; target src/superclaude/cli/issue_watch/cycle.py:2858 and :2908)
- `tests/lifecycle/__init__.py` — empty package marker (loaded by convention; enables tests/lifecycle/conftest.py:30)
- `tests/lifecycle/conftest.py` — per-case project, environment and shim fixture (loaded by convention; referenced by: tests/lifecycle/test_launch_paths.py:22)
- `tests/lifecycle/fake_orca.py` — strict fake of the Orca CLI (referenced by: tests/lifecycle/conftest.py:35, tests/lifecycle/test_fake_orca.py:12)
- `tests/lifecycle/jobs.py` — reads the ask-relay job from shipped source (referenced by: tests/lifecycle/conftest.py:30, tests/lifecycle/test_jobs.py:8)
- `tests/lifecycle/launch_superclaude.py` — `superclaude` entry shim for the matrix (referenced by: tests/lifecycle/conftest.py:34)
- `tests/lifecycle/test_fake_orca.py` — self-test of the fake Orca (pytest discovery; target tests/lifecycle/fake_orca.py and src/superclaude/cli/sweep/probes.py exist)
- `tests/lifecycle/test_jobs.py` — checks the job reader (pytest discovery; targets tests/lifecycle/jobs.py and src/superclaude/cli/asks/net.py exist)
- `tests/lifecycle/test_launch_paths.py` — process-level ask-relay matrix (pytest discovery; targets src/superclaude/cli/sweep/probes.py, commands.py, ledger.py, scope.py exist)
- `tests/merged_pr_log/__init__.py` — one-line package marker (loaded by convention for tests/merged_pr_log/test_merged_pr_log.py)
- `tests/merged_pr_log/test_merged_pr_log.py` — tests the merged pull request log script (pytest discovery; target scripts/merged_pr_log.py exists, loaded by path at line 24)
- `tests/observe/__init__.py` — empty package marker (loaded by convention; enables tests/observe/test_adapter.py:27)
- `tests/observe/conftest.py` — fake clock, runner and console factory (loaded by convention; referenced by: tests/observe/test_adapter.py:27)
- `tests/observe/live_child.py` — child process that draws one live screen (referenced by: tests/observe/test_live_screen_pty.py:19)
- `tests/observe/record_golden.py` — developer tool that records redacted samples (referenced by: tests/observe/test_golden_contract.py:19)
- `tests/observe/record_golden_questions.py` — developer tool that builds redacted question samples (referenced by: tests/observe/test_golden_contract.py:369)
- `tests/observe/release1_surface.py` — builds the questions-off surface for a byte comparison (referenced by: tests/observe/test_render.py:659 and :681)
- `tests/observe/spike_child.py` — key-reader child process on a pseudo-terminal (referenced by: tests/observe/test_keys_spike.py:21)
- `tests/observe/test_adapter.py` — adapter tests (pytest discovery; target src/superclaude/cli/observe/adapter.py exists)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 30 lines of all 50 files were read (three `__init__.py` files are empty). References were searched in `tests/`, `src/`, `scripts/`, `docs/`, `plugins/`; `.dev/` was not searched. The `testpaths` line in `pyproject.toml` was taken from AGENT-CONTEXT.md, not re-read. The wiring check was a single-line regex over the batch folders, so a signature split across lines could be missed.

## Summary

- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0

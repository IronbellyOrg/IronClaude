# Batch 21 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/cli/eval/commands.py` — [wiring] Click commands of the eval harness (imported at src/superclaude/cli/main.py:568); four `Optional[Callable] = None` probe parameters (lines 136, 301, 431, 436). Its docstring names `eval/pty/__init__.py`, which is absent (the folder holds only CHECKLIST.md and PROVENANCE.md).
- [ ] `src/superclaude/cli/eval/coverage.py` — [wiring] Hook-matcher coverage gate (imported at src/superclaude/cli/eval/commands.py:62); `matcher_filter: Optional[Callable[[str], bool]] = None` at line 272 needs its wiring path verified.
- [ ] `src/superclaude/cli/eval/expect.py` — [wiring] Expect assertion primitives (imported at src/superclaude/cli/eval/__init__.py:35); `filter`, `assert_each`, `assert_any` are `Optional[Callable] = None` at lines 303-305.
- [ ] `src/superclaude/cli/eval/runner.py` — [wiring] Per-eval lifecycle runner (imported at src/superclaude/cli/eval/commands.py:94); `on_teardown_error` (line 192) and `home_factory` (line 783) are `Optional[Callable] = None`.
- [ ] `src/superclaude/cli/issue_pipeline/claim_status.py` — [wiring] Read-only claim-time status of an issue (imported at src/superclaude/cli/issue_pipeline/cli.py:26); `roles_timeout_for` and `now` are `Callable | None = None` at lines 137-138.
- [ ] `src/superclaude/cli/issue_pipeline/cli.py` — [wiring] The `superclaude issue-pipeline` command group (imported at src/superclaude/cli/main.py:592); `clock_now: Callable[[], datetime] | None = None` at line 771.
- [ ] `src/superclaude/cli/issue_pipeline/brief.py` — Builds the coordinator's worker brief. No production Python imports it (not in the issue_pipeline/cli.py:23-36 list; 0 hits for `brief\b` in cli/handoff/release/reads/stage_steps); only tests and the instruction at src/superclaude/core/WORKER-CONTRACT.md:471 use it.

## Keep (verified legitimate)

- `src/superclaude/cli/eval/config.py` — frozen eval configuration and scratch-root allowlist (referenced by: src/superclaude/cli/eval/__init__.py:27)
- `src/superclaude/cli/eval/disk_budget.py` — disk-budget poller for eval runs (referenced by: src/superclaude/cli/eval/commands.py:67)
- `src/superclaude/cli/eval/exit_codes.py` — the four canonical eval exit codes (referenced by: src/superclaude/cli/eval/commands.py:44)
- `src/superclaude/cli/eval/hook_adapter.py` — deploys hooks into a per-eval HOME (referenced by: src/superclaude/cli/eval/runner.py:52)
- `src/superclaude/cli/eval/isolation.py` — per-eval HOME isolation record (referenced by: src/superclaude/cli/eval/commands.py:74)
- `src/superclaude/cli/eval/loader.py` — suite manifest validation (referenced by: src/superclaude/cli/eval/commands.py:75)
- `src/superclaude/cli/eval/models.py` — eval data models (referenced by: src/superclaude/cli/eval/commands.py:81)
- `src/superclaude/cli/eval/orchestrator.py` — parallel eval scheduler (referenced by: src/superclaude/cli/eval/commands.py:92)
- `src/superclaude/cli/eval/pty_driver.py` — pseudo-terminal wrapper around the real `claude` binary (referenced by: src/superclaude/cli/eval/__init__.py:81)
- `src/superclaude/cli/eval/pty_stream.py` — ANSI-stripped line reader over the pseudo-terminal (referenced by: src/superclaude/cli/eval/expect.py:42)
- `src/superclaude/cli/eval/reporter.py` — Reporter class over a run summary (referenced by: src/superclaude/cli/eval/commands.py:93)
- `src/superclaude/cli/eval/retry.py` — retry-once policy for evals tagged flaky (referenced by: src/superclaude/cli/eval/runner.py:61)
- `src/superclaude/cli/eval/run_report.py` — writer of summary.md, summary.json, junit.xml (referenced by: src/superclaude/cli/eval/reporter.py:54)
- `src/superclaude/cli/eval/schemas/__init__.py` — loader of summary.schema.json; imported only by tests, no production importer found (referenced by: tests/cli/eval/test_run_report.py:47)
- `src/superclaude/cli/eval/signal_handler.py` — cancellation token and signal handlers (referenced by: src/superclaude/cli/eval/commands.py:95)
- `src/superclaude/cli/eval/suites/__init__.py` — exposes the path of suite.schema.json (referenced by: src/superclaude/cli/eval/commands.py:100)
- `src/superclaude/cli/evidence/__init__.py` — package marker, loaded by Python package convention (package referenced by: src/superclaude/cli/main.py:629)
- `src/superclaude/cli/evidence/cli.py` — the `superclaude evidence` command group (referenced by: src/superclaude/cli/main.py:629)
- `src/superclaude/cli/evidence/secrets.py` — redacts token-shaped values from evidence (referenced by: src/superclaude/cli/evidence/cli.py:25)
- `src/superclaude/cli/evidence/spool.py` — the ignored spool for raw captured output (referenced by: src/superclaude/cli/evidence/cli.py:26)
- `src/superclaude/cli/evidence/summarize.py` — builds the committed summary of a capture (referenced by: src/superclaude/cli/evidence/cli.py:27)
- `src/superclaude/cli/ic.py` — launcher of the `ic` bash script, a console-script entry point (referenced by: pyproject.toml:67)
- `src/superclaude/cli/init_lite.py` — the `init-lite` context audit command (referenced by: src/superclaude/cli/main.py:580)
- `src/superclaude/cli/install_agents.py` — installs agent files to ~/.claude/agents (referenced by: src/superclaude/cli/main.py:71)
- `src/superclaude/cli/install_ccsession.py` — wires the ccsession skill into the user's home (referenced by: src/superclaude/cli/main.py:76)
- `src/superclaude/cli/install_codegraph.py` — pinned, checksum-verified codegraph download (referenced by: src/superclaude/cli/install_mcp.py:23)
- `src/superclaude/cli/install_commands.py` — installs slash commands (referenced by: src/superclaude/cli/main.py:77)
- `src/superclaude/cli/install_core.py` — installs core framework files (referenced by: src/superclaude/cli/main.py:82)
- `src/superclaude/cli/install_hooks.py` — installs hook scripts and merges settings.json (referenced by: src/superclaude/cli/main.py:87)
- `src/superclaude/cli/install_keep.py` — backup-before-overwrite helpers for installers (referenced by: src/superclaude/cli/install_agents.py:11)
- `src/superclaude/cli/install_mcp.py` — MCP server installation (referenced by: src/superclaude/cli/main.py:341)
- `src/superclaude/cli/install_retired_data.py` — generated hash table of retired commands, skills, agents (referenced by: src/superclaude/cli/install_retired_files.py:34)
- `src/superclaude/cli/install_retired_files.py` — removes installed files a release stopped shipping (referenced by: src/superclaude/cli/main.py:288)
- `src/superclaude/cli/install_retired_mcp.py` — removes stale MCP registrations (referenced by: src/superclaude/cli/main.py:273)
- `src/superclaude/cli/install_skill.py` — single-skill installer (referenced by: src/superclaude/cli/install_skills.py:28)
- `src/superclaude/cli/install_skills.py` — batch skill installer (referenced by: src/superclaude/cli/main.py:89)
- `src/superclaude/cli/install_templates.py` — installs document templates (referenced by: src/superclaude/cli/main.py:90)
- `src/superclaude/cli/install_user_setup.py` — installs rules, output styles, settings defaults (referenced by: src/superclaude/cli/main.py:95)
- `src/superclaude/cli/issue_pipeline/__init__.py` — package marker, loaded by Python package convention (package referenced by: src/superclaude/cli/main.py:592)
- `src/superclaude/cli/issue_pipeline/approval_line.py` — the two accepted approval texts (referenced by: src/superclaude/cli/issue_pipeline/cli.py:24)
- `src/superclaude/cli/issue_pipeline/approval_record.py` — locked approval record store (referenced by: src/superclaude/cli/issue_pipeline/cli.py:25)
- `src/superclaude/cli/issue_pipeline/complete.py` — posts the run result comment and moves Project Status (referenced by: src/superclaude/cli/issue_pipeline/cli.py:27)
- `src/superclaude/cli/issue_pipeline/discover.py` — read-only claim listing for the coordinator (referenced by: src/superclaude/cli/issue_pipeline/cli.py:28)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 30 lines of all 50 files were read. Reference greps covered `src/superclaude/**/*.py`, `tests/**/*.py`, `scripts/`, `docs/`, `plugins/` and `pyproject.toml`; `.dev/` was not searched. The wiring check was a line-based grep (`Callable.*None|None.*Callable` and the registry-name pattern), so a signature split across lines could be missed.

## Summary

- DELETE: 0 | REVIEW: 7 | KEEP: 43 | .gitignore: 0

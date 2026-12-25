# Batch 34 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/cli/test_mcp_project_config.py` — guard that the repo's `.mcp.json` registers no local `auggie` stdio server; uncertain because `.mcp.json` does not exist (Glob `.mcp.json` at repo root: 0 files), so the test returns early at line 16-17 and currently checks nothing.

## Keep (verified legitimate)

- `tests/cli/reflect/test_shadow_exit_script.py` — tests the shadow-exit aggregator script (referenced by: pytest discovery `pyproject.toml:103-104`; target `scripts/reflect_shadow_exit.py` exists, loaded at file line 18-19)
- `tests/cli/reflect/test_shadow_skill_contract.py` — pins shadow-mode text of the reflect skill (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/skills/sc-reflect-protocol/SKILL.md` and `refs/reviewer-spec.md` exist)
- `tests/cli/reflect/test_verdict_mapping.py` — unit tests of the verdict and exit-code matrix (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/reflect/contract.py:137` `derive_verdict`)
- `tests/cli/reflect/test_verdict_replay_script.py` — tests the offline verdict replay script (pytest discovery `pyproject.toml:103-104`; target `scripts/reflect_verdict_replay.py` exists, fixture `tests/cli/reflect/fixtures/panel_lint_legacy/return-contract.yaml` exists)
- `tests/cli/reflect/test_verify_denylist_git_mutations.py` — pins the no-mutation denylist sentence in the reflect skill (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/skills/sc-reflect-protocol/SKILL.md` exists)
- `tests/cli/reflect/test_writeback.py` — tests frontmatter write-back and sidecar (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/cli/reflect/runner.py:147` and `:218`)
- `tests/cli/test_ask_format.py` — tests the ask-block parser module (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/sweep/ask_format.py` exists)
- `tests/cli/test_bash_inspection_policy.py` — tests the installed Bash inspection policy resource (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/prompt_policy.py:8`)
- `tests/cli/test_cli_registration.py` — pins the top-level command roster of the `superclaude` CLI (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/main.py` exists)
- `tests/cli/test_codegraph_session_start_hook.py` — runs the codegraph session-start hook against a stub (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/hooks/scripts/codegraph-session-start.sh` exists)
- `tests/cli/test_contract_keep.py` — tests `superclaude contract keep` (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/contract.py:162`, `src/superclaude/cli/sweep/models.py:58`)
- `tests/cli/test_coordinator_standing_alert.py` — tests the waiting state and 24-hour alert (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/coord_standing/waiting.py:45`)
- `tests/cli/test_coordinator_standing_commands.py` — tests the `record` and `clear` commands (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/coord_standing/commands.py` exists)
- `tests/cli/test_coordinator_standing_contract.py` — tests the `decide` and `begin-create` commands (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/cli/coord_standing/commands.py`, `decide.py`, `store.py` exist)
- `tests/cli/test_coordinator_standing_decide_connected.py` — tests the answer when a coordinator terminal is connected (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/coord_standing/decide.py` exists)
- `tests/cli/test_coordinator_standing_decide_idle.py` — tests the answer when no coordinator terminal is connected (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/coord_standing/decide.py` exists)
- `tests/cli/test_coordinator_standing_decide_match.py` — tests the matching rule and identity check (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/cli/coord_standing/decide.py`, `evidence.py` exist)
- `tests/cli/test_coordinator_standing_evidence.py` — tests the read-only evidence readers (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/coord_standing/evidence.py` exists)
- `tests/cli/test_coordinator_standing_interface_doc.py` — checks the interface doc against the shipped command (pytest discovery `pyproject.toml:103-104`; target `docs/developer-guide/coordinator-standing-interface.md` exists)
- `tests/cli/test_coordinator_standing_owned.py` — tests the read-only `owned` ownership report (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/cli/coord_standing/owned.py`, `cli/asks/relay.py`, `cli/engine/allowlist.py`, `cli/sweep/probes.py` exist)
- `tests/cli/test_coordinator_standing_store.py` — tests the standing record, marker and state store (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/coord_standing/store.py` exists)
- `tests/cli/test_estimate_registered.py` — checks the `estimate` command group is registered (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/main.py`; its data folder `.dev/estimation/dataset/941292874988/` exists, 5 files)
- `tests/cli/test_help_examples.py` — keeps help text and install examples aligned with the package (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/cli/install_skill.py`, `main.py` exist)
- `tests/cli/test_how_we_work_install.py` — checks the routing guide ships as a core file (pytest discovery `pyproject.toml:103-104`; also named at `tests/cli/test_issue_body_templates.py:5`; target `src/superclaude/core/HOW-WE-WORK.md` exists)
- `tests/cli/test_ic_launcher.py` — runs the `ic` launcher script with a stub `claude` (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/scripts/ic` exists)
- `tests/cli/test_init_lite.py` — behavior tests for `superclaude init-lite --context-optimized` (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/init_lite.py:25,46,53,81`)
- `tests/cli/test_install_codegraph.py` — tests codegraph download and registration (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/cli/install_codegraph.py`, `install_mcp.py` exist)
- `tests/cli/test_install_failures.py` — regression tests that installers report per-file copy failures (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/main.py:18` `_run_step`, four installer modules exist)
- `tests/cli/test_install_hooks.py` — unit tests for the hook installer's settings merge (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/install_hooks.py` exists)
- `tests/cli/test_install_keep.py` — tests keep and backup of installed files that differ (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/install_keep.py`, `install_core.py:15`)
- `tests/cli/test_install_mcp_cli.py` — tests the generic `superclaude mcp` command (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/install_mcp.py` exists)
- `tests/cli/test_install_mcp_registry.py` — pins MCP registry entries and versions (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/install_mcp.py` exists)
- `tests/cli/test_install_mcp_tavily.py` — drift guard for the Tavily registry entry and install arguments (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/install_mcp.py` exists)
- `tests/cli/test_install_retired_files.py` — tests removal of commands, skills and agents a release stopped shipping (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/cli/install_retired_data.py`, `install_retired_files.py` exist)
- `tests/cli/test_install_retired_mcp.py` — tests removal of stale MCP registrations (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/install_retired_mcp.py:385`)
- `tests/cli/test_install_user_setup.py` — tests the shared user setup installed by `superclaude install` (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/install_user_setup.py` exists)
- `tests/cli/test_issue_body_templates.py` — checks the Handoff and Backlog issue body files ship as core files (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/core/ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `CLAUDE.md` exist)
- `tests/cli/test_issue_pipeline_registered.py` — checks the `issue-pipeline` command group is registered (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/main.py` exists)
- `tests/cli/test_pragmatic_helper.py` — tests the helper output style and its generator (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/cli/pragmatic_helper.py`, `src/superclaude/output-styles/pragmatic-helper.md` exist)
- `tests/cli/test_ruff_launcher.py` — behavior tests for the pinned-version ruff launcher (pytest discovery `pyproject.toml:103-104`; targets `scripts/ruff.sh` and `.ruff-version` exist)
- `tests/cli/test_update_command.py` — tests the `superclaude update` command (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/cli/main.py`, `install_ccsession.py:11`, `install_retired_mcp.py:385`)
- `tests/cli/test_update_script.py` — regression tests for the repository update wrapper (pytest discovery `pyproject.toml:103-104`; target `update.sh` exists)
- `tests/cli/test_verify_sync_hooks.py` — tests the hook sections of `make verify-sync`, serial only (referenced by: `.github/workflows/test.yml:280`, excluded from parallel runs at `.github/workflows/test.yml:122`)
- `tests/commands/test_auggie_review_remediation_chain.py` — pins the single remediation chain of `/sc:auggie-review` (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/commands/auggie-review.md`, `skills/sc-auggie-review-protocol/refs/remediation-handoff.md` exist)
- `tests/commands/test_auggie_review_revagent.py` — pins the `--revagent` option text of `/sc:auggie-review` (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/commands/auggie-review.md`, `agents/auggie-reviewer.md` exist)
- `tests/commands/test_closeout_command.py` — static tests of the `/sc:closeout` command file (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/commands/closeout.md`, `skills/sc-closeout-protocol/SKILL.md` exist)
- `tests/commands/test_coordinator_command.py` — static tests of the `/sc:coordinator` command file (pytest discovery `pyproject.toml:103-104`; targets `src/superclaude/commands/coordinator.md`, `skills/sc-coordinator-protocol/SKILL.md` exist)
- `tests/commands/test_frontmatter_delimiters.py` — checks every shipped command opens with a frontmatter line (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/cli/install_commands.py:13` `_EXCLUDE_FILES`)
- `tests/commands/test_git_command.py` — static tests of the `/sc:git` command file (pytest discovery `pyproject.toml:103-104`; target `src/superclaude/commands/git.md` exists)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none)

Method note: the first 30 lines of all 50 files were read. Each test's import or file target was checked for existence by Glob or Grep, not by running the tests. The wiring check (pattern `Callable.*=\s*None` and module-level `*_REGISTRY|_DISPATCH|_HANDLERS|_ROUTER|_BUILDERS` dictionaries, searched in `tests/cli` and `tests/commands`) found 0 matches in this batch's files; none sits in a provider folder.

## Summary

- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0

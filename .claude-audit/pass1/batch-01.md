# Batch 01 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-25

## Safe to Delete
- [ ] `scripts/githubhttps.sh` — one-off personal setup: rewrites global git config and probes an unrelated third-party repo; transient, no successor needed (grep: 0 references, pattern: "githubhttps", searched src/ tests/ docs/ scripts/ plugins/ skills/ agents/ .github/ and root files; no glob loads scripts/*.sh)

## Need Decision
- [ ] `return-contract.yaml` — run output at repo root (12 completed steps, outcome SUCCESS, looks like a portify run); no code reads the root path, not gitignored; field "suggested_resume_budget" has 0 hits in src/; the file name itself is generic so a grep cannot prove 0
- [ ] `scripts/cleanup.sh` — old cache/build cleaner; 0 references (pattern "cleanup\.sh" in src/ tests/ docs/ scripts/ plugins/ .github/ and root files); points to scripts/validate_pypi_ready.py, which does not exist; Makefile:73 has a `clean` target, body not compared
- [ ] `docs/testing/master-51f0c9a1/c-e2e-run.sh` — stale version-pinned record: install run script for untagged commit 51f0c9a1 (6.1.0), current version is 6.5.0; cited only by its own folder (README.md:20) and copied into v6.4.0; successor is docs/testing/release/e2e-install.sh
- [ ] `docs/testing/v5.0.0/c-e2e-run.sh` — stale version-pinned record: install run script for tag v5.0.0, hardcodes /home/coder paths; cited only by its own folder (docs/testing/v5.0.0/README.md:66); successor is docs/testing/release/e2e-install.sh
- [ ] `docs/testing/v6.0.0/c-e2e-run.sh` — stale version-pinned record for tag v6.0.0; docs/testing/release/e2e-install.sh:4 says it "is the record of a finished run and stays as it is", and docs/designs/sc-release-testing.md:202 cites it, so removal needs a decision
- [ ] `docs/testing/v6.4.0/c-e2e-run.sh` — stale version-pinned record for tag v6.4.0 (current version 6.5.0); cited only by its own folder (docs/testing/v6.4.0/README.md:22); successor is docs/testing/release/e2e-install.sh
- [ ] `docs/testing/v6.4.1/c-e2e-run.sh` — version-pinned record for tag v6.4.1, the newest release record (current version 6.5.0); no code or test runs it; successor is docs/testing/release/e2e-install.sh
- [ ] `plugins/superclaude/hooks/scripts/freshness-file-changed.sh` — plugin copy of a hook whose own header says "NOT REGISTERED IN v1"; no entry in plugins/superclaude/hooks/hooks.json; src copy kept on purpose (src/superclaude/cli/install_hooks.py:47), no test pins this copy

## Keep (verified legitimate)
- `Makefile` — build, test, sync entry point (referenced by: .github/workflows/test.yml:266)
- `docs/designs/issue-881-run-evidence-handover/archive-workspace.sh` — notice stub pointing to /sc:worktrees (referenced by: tests/commands/test_worktrees_command.py:339)
- `docs/testing/release/e2e-install.sh` — shared install and upgrade test script (referenced by: src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh:187)
- `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh` — plugin copy of the Augment-flag clearing hook (referenced by: plugins/superclaude/hooks/hooks.json:123; plugin mirror convention, no test pins this copy)
- `plugins/superclaude/hooks/scripts/block-bare-python.sh` — plugin copy of the UV-only Bash gate (referenced by: tests/cli/test_install_hooks.py:820)
- `plugins/superclaude/hooks/scripts/codegraph-session-start.sh` — plugin copy of the codegraph init hook (referenced by: tests/cli/test_install_hooks.py:735)
- `plugins/superclaude/hooks/scripts/freshness-post-read.sh` — plugin copy of the Read tracker hook (referenced by: plugins/superclaude/hooks/hooks.json:112; plugin mirror convention, no test pins this copy)
- `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh` — plugin copy of the read-before-edit gate (referenced by: plugins/superclaude/hooks/hooks.json:60; plugin mirror convention, no test pins this copy)
- `plugins/superclaude/hooks/scripts/freshness-session-start.sh` — plugin copy of the session-start context hook (referenced by: plugins/superclaude/hooks/hooks.json:18; plugin mirror convention, no test pins this copy)
- `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh` — plugin copy of the subagent counter hook (referenced by: plugins/superclaude/hooks/hooks.json:134; plugin mirror convention, no test pins this copy)
- `plugins/superclaude/hooks/scripts/freshness-subagent-stop.sh` — plugin copy of the subagent stop hook (referenced by: plugins/superclaude/hooks/hooks.json:146; plugin mirror convention, no test pins this copy)
- `plugins/superclaude/hooks/scripts/freshness-user-prompt.sh` — plugin copy of the prompt context hook (referenced by: plugins/superclaude/hooks/hooks.json:39; plugin mirror convention, no test pins this copy)
- `plugins/superclaude/hooks/scripts/launch-job-identity.sh` — plugin copy of the launch identity hook (referenced by: tests/cli/test_install_hooks.py:1035)
- `plugins/superclaude/hooks/scripts/launch-level-guard.sh` — plugin copy of the launch-level guard hook (referenced by: tests/cli/test_install_hooks.py:1201)
- `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` — plugin copy of the pre-push guard (referenced by: tests/cli/test_install_hooks.py:1219)
- `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` — plugin copy of the worktree-needs-agent hook (referenced by: tests/cli/test_install_hooks.py:916)
- `plugins/superclaude/hooks/scripts/run-ledger-record.sh` — plugin copy of the run ledger hook (referenced by: tests/cli/test_install_hooks.py:927)
- `plugins/superclaude/scripts/session-init.sh` — plugin copy of the session start script (referenced by: plugins/superclaude/hooks/hooks.json:8; plugin mirror convention, no test pins this copy)
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` — closeout merged-or-not check (referenced by: plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:41)
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` — closeout settle steps (referenced by: plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:42)
- `scripts/precommit_block_claude_mirrors.sh` — pre-commit guard against staged .claude copies (referenced by: .pre-commit-config.yaml:144)
- `scripts/precommit_dev_evidence_guard.sh` — pre-commit guard against bulky evidence (referenced by: .pre-commit-config.yaml:154)
- `scripts/precommit_verify_bare_review_sync.sh` — pre-commit drift check for sc-bare-review (referenced by: .pre-commit-config.yaml:169)
- `scripts/ruff.sh` — pinned ruff launcher (referenced by: Makefile:3)
- `scripts/run_swarm_real_e2e.sh` — runner for the paid real swarm test (referenced by: tests/swarm/test_e2e_real_proxy.py:19)
- `scripts/swarm_env_readiness.sh` — swarm environment preflight (referenced by: docs/swarm/env-readiness.md:10)
- `src/superclaude/cli/audit/wiring_whitelist.yaml` — suppression list for wiring findings, shipped as package data (referenced by: tests/unit/test_cli_install.py:73)
- `src/superclaude/cli/eval/suites/adversarial_merge_consistency.yaml` — eval suite (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)
- `src/superclaude/cli/eval/suites/agent_grounding_drift.yaml` — eval suite (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)
- `src/superclaude/cli/eval/suites/audit_wiring_guard.yaml` — eval suite (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)
- `src/superclaude/cli/eval/suites/cli_eval_skill_contract.yaml` — eval suite (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)
- `src/superclaude/cli/eval/suites/eval_cli_doc_parity.yaml` — eval suite (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)
- `src/superclaude/cli/eval/suites/eval_smoke.yaml` — eval suite (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)
- `src/superclaude/cli/eval/suites/freshness_blocks_unread_edit.yaml` — eval suite (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)
- `src/superclaude/cli/eval/suites/frontier_vs_cheap_combo.yaml` — eval suite (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)
- `src/superclaude/cli/eval/suites/hook_latency_drift.yaml` — eval suite (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)
- `src/superclaude/cli/eval/suites/installer_sync_drift.yaml` — eval suite (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)
- `src/superclaude/cli/eval/suites/model_capability_matrix.yaml` — eval suite (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)
- `src/superclaude/cli/eval/suites/post_release_command_contract.yaml` — eval suite (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)
- `src/superclaude/cli/eval/suites/real.yaml` — eval suite of 15 real-world checks (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)
- `src/superclaude/cli/eval/suites/suite_schema_guard.yaml` — eval suite (loaded by directory glob: src/superclaude/cli/eval/commands.py:684)

## Add to .gitignore
- `/return-contract.yaml` — run output written into the working directory; the tracked root copy is one (only if the Need Decision item above ends in removal)

## Remaining / Not Audited
- None. No Python file is in this batch, so the wiring check applied to nothing.

## Summary
- DELETE: 1 | REVIEW: 8 | KEEP: 41 | .gitignore: 1

Not checked: `.dev/` was not searched; byte equality of the plugin copies with `src/superclaude/`; the plugin hooks folder holds 15 scripts against 21 in `src/superclaude/hooks/scripts/` (drift for Pass 3); eval suites were read at their name and description lines only.

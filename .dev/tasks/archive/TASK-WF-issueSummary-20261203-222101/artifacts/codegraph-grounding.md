# Codegraph grounding for TASK-WF-issueSummary-20261203-222101

## Run state

- index_state: stale
- token: graph:stale
- checked_at: 2026-12-03T22:21:16Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
- access: none (the session lists no codegraph lookup tools; the CLI `status` was skipped on purpose: `pgrep -f 'codegraph\.js (init|index)'` showed a running `codegraph.js init --yes` for this worktree, pid 3983553, and a CLI `status` during an init can empty the index)
- codegraph --version: 1.6.2 (equals the pin)
- floor used for every lookup below: Grep, Glob, Read (permanent floor, normal evidence)

## Resolved symbols

All ranges below were Read in this run (live files, worktree at origin/integration d06928211 plus this branch).

- `src/superclaude/cli/issue_watch/cycle.py`: `_TOP_KEYS` (59-74), `Config` (101-120, field `approvers_file: Path`), `load_config` (208-323; `approvers_file` required at 293, set at 317), `_approvers_invalid` (334), `validate_approvers` (338-404), `approvers_summary` (407-413), `validate_setup` (416-422), `approver_policy` (425-439), `roster_report` (442-478), `_roster_read_lines` (481-540), `_Cycle.__init__` snapshot (751), `_Cycle.run` (904-927; `validate_setup` at 910, `ApproverSnapshot.static` at 911), `_Cycle._steps` role read (948-974), `_Cycle._conclude` (1890, builds `audit.cycle_line` at 1894), `GH_TIMEOUT_S` (37)
- `src/superclaude/cli/issue_watch/generate.py`: `ensure_config` (174-266), skip `approvers_file_exists` (191-192), local file write and `cycle.validate_approvers` (239-257), `Outcome.approvers_path` (85)
- `src/superclaude/cli/issue_watch/predicates.py`: `ApproverPolicy` (222), `ApproverSnapshot` (234, `static` 246), `verdict` (266), `approval_of` (334)
- `src/superclaude/cli/issue_watch/github.py`: `REPO` (44), `CALL_CAP` (53), `argv_role_holders` (354), `Read` (644), `_call` (749), `_failed` (772), `_rest_read` (784), `ROLE_READ_TOTAL_S` (838), `repo_role_holders` (883), `approver_snapshot` (912), `bounded_timeout_for` (944)
- `src/superclaude/cli/issue_watch/audit.py`: `REASON_TABLE` (28-127; `approver_roles_unreadable` at 124), `_KEYS` (332-355), `_TYPES` (358-381), `_RULES` (440-457), `cycle_line` (506), `warning_line` (577)
- `src/superclaude/cli/issue_watch/cli.py`: `check_config_command` (229-260, uses `cycle.validate_setup` at 244 and `cycle.approvers_summary` at 245)
- `src/superclaude/cli/issue_watch/first_run.py`: `cycle.validate_setup(config)` at 234, `roster_report` at 243
- `src/superclaude/cli/issue_watch/defaults.py`: `BUILTIN_*` constants (23-27), `_KEYS` (29-38), `Defaults` (47-56)
- `src/superclaude/cli/issue_watch/dispatch.py`: skip-reason table entry `approvers_file_exists` (88)
- `src/superclaude/cli/issue_pipeline/cli.py`: `_load_stage_inputs` (570-595, `validate_approvers` at 583), `_load_claim_inputs` (830-857, `validate_approvers` at 836)
- `.github/rulesets/protect-master.json`, `.github/rulesets/protect-integration.json` (both: `required_approving_review_count` 0, `require_code_owner_review` false, bypass actor RepositoryRole 5 mode pull_request)
- `scripts/apply_org_rulesets.py`: `BRANCH_RULES_FILE` (35), `render_branch` (69; renders EVERY branch ruleset from `protect-master.json`, so `protect-integration.json` is only a pinned copy), `plan_bodies` (96), `GITHUB_RULE_DEFAULTS` (123), `compare_bodies` (182)
- `tests/org_rulesets/test_render.py:18-20` pins `render_branch("integration") == protect-integration.json` and `render_branch("master") == protect-master.json`; `tests/org_rulesets/test_apply.py` lists the ruleset names (49, 176-188, 357, 384)
- `tests/issue_watch/test_audit.py:258-293` pins `len(REASON_TABLE) == 77`, the exact name list and the exact table
- `tests/issue_watch/test_module_boundaries.py` encodes the allowed imports per module (`cycle` may import runner, github, predicates, record, launch, audit; `github` may import runner and predicates; `audit` imports nothing; `record` imports predicates only, `superclaude.cli.swarm.atomic` only inside functions)
- Not present today: `.github/CODEOWNERS`, `.github/issue-watch-approvers/`, any `approvers_source`, any `approvers_stale` reason

## Dependents

Callers of the approvers functions that a change must keep working (found with Grep, each site Read):

- `cycle.validate_approvers`: `cycle.validate_setup` (cycle.py:422), `cycle.approvers_summary` (cycle.py:411), `generate.ensure_config` (generate.py:250), `issue_pipeline/cli.py` `_load_stage_inputs` (583) and `_load_claim_inputs` (836)
- `cycle.validate_setup`: `_Cycle.run` (cycle.py:910), `check_config_command` (cli.py:244), `first_run` step 1 (first_run.py:234)
- `cycle.approvers_summary`: `check_config_command` (cli.py:245)
- `Config.approvers_file`: cycle.py (111, 293, 317, 422), cli.py (246, 252), issue_pipeline/cli.py (584, 837), generate.py (230 writes the key), `tests/issue_watch/conftest.py` `make_config` (428)
- `cycle.approver_policy`: cycle.py `_Cycle._steps` (953), `_roster_read_lines` (494), issue_pipeline/cli.py (593, 852)
- Not a dependent (name clash only): `src/superclaude/cli/issue_pipeline/handoff.py` has its own unrelated `_validate_setup`
- Test files that mention the touched names (counts from Grep): `tests/issue_watch/test_cycle.py` 121, `test_cli.py` 45, `test_first_run.py` 10, `test_generate.py` 10, `test_audit.py` 10, `test_github.py` 1, `test_dispatch.py` 1, `test_cli_e2e.py` 1, `test_no_text.py` 1, `conftest.py` 2, `tests/issue_pipeline/test_claim_status.py` 2, `test_stage_status.py` 3
- Docs that name the approvers file: `docs/designs/issue-watcher-setup.md` (39 lines), `docs/designs/issue-watcher.md` (17), `docs/designs/issue-pipeline-fu1.md` (7), `docs/designs/issue-watcher-zero-setup-coder-handoff.md` (2), `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (2), `docs/user-guide/cli-groups.md` (1), `docs/developer-guide/branch-protection.md` and `branch-protection-multi-repo.md`

Differences from the source summary: the summary does not list `issue_pipeline/cli.py` (two `validate_approvers` calls), `first_run.py` (one `validate_setup` call) or `tests/issue_watch/test_audit.py` (the pinned reason table); all three are in the plan.

## Pre-check

Run after the gate passed (8 phases, 13 tasks, all dependencies point to a lower task). Floor used: Ls, Grep, Read (index_state stale, graph:stale).

- Files the 13 tasks name: 34 existing files all present; 3 files the plan creates are absent as expected (`.github/CODEOWNERS`, `.github/issue-watch-approvers/`, `tests/issue_watch/test_approvers_repo_files.py`).
- Symbols the tasks name resolve: `validate_approvers`, `approvers_summary`, `validate_setup`, `approver_policy`, `roster_report`, `_APPROVERS_MAX_BYTES`, `_APPROVER_LINE`, `exit_for` (cycle.py:645), `resolve_exit` (cycle.py:631), `status_report` (cycle.py:2092), `classify` (github.py:522), `valid_repo` (github.py:244), `retry_after` (github.py:573), `AuditLog.append` (audit.py:232), `AuditLog.read_tail` (audit.py:260), the `approvers_file_exists` table entry (dispatch.py:88).
- One line reference was wrong in the first draft (`approver_read_failed` is at dispatch.py:90, not 89) and was corrected in the plan.
- Dependents of the touched names that no task names: `tests/issue_watch/test_cli_e2e.py:92`, `tests/issue_watch/test_dispatch.py:69` and `tests/issue_watch/test_no_text.py:229` write `str(config.approvers_file)` into a config they build; they build file-mode configs, so they keep working while `Config.approvers_file` becomes `Path | None` (a source-mode config would print `None`). `cycle.status_report` and `_roles_warning` (cycle.py:2065-2195) are not changed: a refused source read shows up through the existing cycle reason and streak logic.
- Not verified: no test was run (plan only); the GraphQL field names in Task 3 (`Blob.text`, `isTruncated`, `isBinary`, `oid`, `Repository.ref`) come from GitHub's GraphQL schema as known, and no live call was made; Task 1 exists to settle which ruleset form GitHub accepts on this plan.

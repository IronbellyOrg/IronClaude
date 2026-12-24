# Codegraph grounding

## Run state

index_state: fresh
checked_at: 2026-12-24T05:11:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1736
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1736
access: mcp (codegraph_status: 0 added, 0 modified, 0 removed)

Targets are JSON, Markdown and a YAML workflow, so most lookups used Grep and Read (the floor).

## Resolved symbols

- `render_branch` scripts/apply_org_rulesets.py:79
- `test_branch_rulesets`, `test_owner_command_body_files_are_the_shipped_rulesets`, `test_guide_has_apply_and_check_commands` tests/docs/test_branch_protection_rulesets.py
- `test_branch_bodies_equal_the_files` tests/org_rulesets/test_render.py:18
- `TEXT`, `JOB`, `CHECK` tests/evidence/test_ci_evidence_guard.py
- job `evidence-guard` .github/workflows/test.yml:343
- `ruleset_rules`, `required_checks` scripts/staging_parity.py (read live rules)

## Dependents

- `protect-integration.json`: tests/docs/test_branch_protection_rulesets.py (branch, historical copy, guide tests); tests/org_rulesets/test_render.py:20. tests/identity/conftest.py reads protect-staging.json only.
- `render_branch`: `plan_bodies` scripts/apply_org_rulesets.py:106. Unchanged.
- Live integration rules: scripts/staging_parity.py items `ruleset-rules` and `required-checks` print FAIL once the rule is applied. Out of the plan's scope; recorded in the guide.
- docs/developer-guide/branch-protection.md: tests/identity/test_ci_trial_workflow.py:227, tests/org_rulesets/test_page.py:153.
- docs/developer-guide/release-procedure.md: tests/docs/test_release_procedure.py.

## Outside reads made while planning (2026-12-24)

- Live ruleset 28081844 (protect-integration) holds deletion, non_fast_forward, pull_request and the admin bypass in pull_request mode; no required check.
- GitHub Actions app id is 15368.
- The six open pull requests into integration each show Evidence guard SUCCESS.
- The job was added on 2026-12-23 (d26886bc8), after the last merge-back pull request (1544, merged 2026-12-20), so no merge-back or fork pull request has been observed reporting it.

## Pre-check

4 tasks: every named file exists and every named test and symbol resolves; no dependent of a touched file is left unnamed.


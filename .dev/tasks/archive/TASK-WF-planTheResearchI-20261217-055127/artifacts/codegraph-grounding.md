# Codegraph grounding: TASK-WF-planTheResearchI-20261217-055127

## Run state

- index_state: fresh
- checked_at: 2026-12-17T05:51:40Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-961
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-961
- access: mcp (`codegraph_status` answered "Changes since index: 0 added, 0 modified, 0 removed"; lookup tools are listed)
- degraded: none for the check. Note: codegraph indexes Python and YAML only, and this plan's targets are Markdown, a YAML workflow and two small Python tests, so Glob, Grep and Read did the resolving (floor, normal evidence).

## Resolved symbols

| Named by the source | Resolved to | How |
|---|---|---|
| PR template | `.github/PULL_REQUEST_TEMPLATE.md` (72 lines, read in full) | Read |
| Base-branch check | `tests/core/test_default_branch_agreement.py:17-29` (`test_base_branch_is_the_same_everywhere`; regex ``rebased onto `origin/([^`]+)` ``) | Read |
| Launch-context checks | `tests/core/test_pr_template_launch_contexts.py:13-31` (`test_launch_contexts_line_names_results_and_evidence`, `test_real_host_line_asks_for_a_read_only_run_with_output`; each line must match exactly once) | Read |
| Generator-Constraint workflow | `.github/workflows/contract3-generator-constraint-lint.yml:22-48` (heading regex on the PR body; paths `**/gates.py`, `**/structural_checkers.py`, `**/*_validator.py`) | Read |
| Body argument in the PR-submit parser | `src/superclaude/pr_submit/fsm.py:82` (`body: str \| None = None`), `:119` (`--body`), `:173` (`body=ns.body`) | Grep |
| Plain `--body` creation step | `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:323` (Wave 0, `gh pr create ... --body "..."`) | Read |
| Issue-template sources | `src/superclaude/core/ISSUE-TIERS.md`, `src/superclaude/core/ISSUE-FULL.md`, `docs/reference/complexity-framework.md` (present on integration and in this worktree, no diff against `origin/integration`) | git cat-file, git diff |
| Contributing guide example | `docs/developer-guide/contributing-code.md:219-221` (example is "an illustration only", links the active template) | Grep |

## Dependents

Files that read or name the PR template (Grep `PULL_REQUEST_TEMPLATE` outside `.dev/` and generated docs): `tests/core/test_default_branch_agreement.py`, `tests/core/test_pr_template_launch_contexts.py`, `docs/developer-guide/contributing-code.md`, plus two non-consumers (`docs/testing/master-51f0c9a1/post-release-report.md`, `tests/skills/fixtures/issue_create/issue-702.json`, which only mention it). The Generator-Constraint workflow reads the PR body, not the template file. `src/superclaude/pr_submit/fsm.py` and the PR-submit protocol take a supplied body and never load the template. Caller rows: none used (no Python symbol is changed by this plan).

## Pre-check

Every file the tasks name exists in this worktree, which contains `origin/integration` and shows no diff against it for the template, PR-submit, core and docs paths. No unnamed dependents of the touched files were found. Not checked: live GitHub state of PRs 951, 1175 and any larger sample (the sample tasks read it).

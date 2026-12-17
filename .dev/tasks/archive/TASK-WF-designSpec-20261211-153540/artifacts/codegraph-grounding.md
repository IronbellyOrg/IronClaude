# Codegraph grounding: TASK-WF-designSpec-20261211-153540

## Run state

- index_state: fresh
- checked_at: 2026-12-11T15:37:25Z (codegraph_status answered "Changes since index: 0 added, 0 modified, 0 removed"; the run's one readiness check, made at the start of Wave 1)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-839
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-839
- access: mcp (codegraph_status listed; lookup tools listed)
- degraded tokens: none. The plan touches Markdown files and one new pytest file; codegraph does not index Markdown, so the lookups below were done with Glob, Grep and Read (the floor), which is normal evidence for this source.

## Resolved symbols

No Python symbol is changed or added by name that already exists. The files the source names, confirmed by Read:

| Path | Status | Facts used by the plan |
|---|---|---|
| docs/developer-guide/branch-protection-multi-repo.md | exists, 128 lines | headings: "What the script does, and what you do", "Variables", "Order for each repo", "The canary rule", "The 90-day push check", "Refusals and failures", "Roll back by hand", "Not in this version (follow-ups)" |
| docs/developer-guide/branch-protection.md | exists, 209 lines | not edited; linked from the new page |
| docs/developer-guide/documentation-index.md | exists | section "### 🔒 [Branch Protection](branch-protection.md)" with a "**See also**: [Branch Protection for Other Repos](branch-protection-multi-repo.md) ..." line; flat list entries under "**Release**:" |
| tests/docs/test_branch_protection_rulesets.py | exists | style model: pathlib, plain pytest |
| tests/org_rulesets/test_page.py | exists | pins the multi-repo page and the index (see Dependents) |
| scripts/apply_org_rulesets.py | exists | named by the new page; not edited |
| docs/developer-guide/private-repo-protection-decision.md | absent (to create) | |
| tests/docs/test_private_repo_protection_decision.py | absent (to create) | |

## Dependents

Dependents of the two files the plan edits, found with Grep (word-boundary patterns) and confirmed by Read of tests/org_rulesets/test_page.py:

- docs/developer-guide/branch-protection-multi-repo.md is read by tests/org_rulesets/test_page.py (PAGE). Constraints that bind the new section: every line of the page that contains "gh api" must contain "$OWNER" or "<org>" (test_every_gh_api_command_uses_the_variables_or_a_placeholder); exactly two lines may start with "uv run python scripts/" and contain apply_org_rulesets.py (test_the_script_commands_on_the_page_parse); the text between "## Refusals and failures" and "## Roll back by hand" must keep every row starting with a backtick span that is a script string; the page must keep the phrases listed in test_the_page_says_what_the_operator_needs and test_the_fixed_output_lines_of_the_script_are_on_the_page. The new section sits between "What the script does, and what you do" and "Variables" and uses none of those patterns.
- docs/developer-guide/documentation-index.md is read by tests/org_rulesets/test_page.py (INDEX): the file name "branch-protection-multi-repo.md" must occur exactly twice and "[Branch Protection for Other Repos](branch-protection-multi-repo.md)" exactly twice; "### 🔒 [Branch Protection](branch-protection.md)" and the flat-list line "- [Branch Protection](branch-protection.md) - Rulesets for `master`, `integration` and `v*` tags; apply, check, break glass" must stay byte for byte. New index lines name only the new page, so they change neither count.
- docs/developer-guide/branch-protection.md links to branch-protection-multi-repo.md once (test_the_guide_links_to_the_page_once_and_keeps_its_commands); the plan does not edit it.
- tests/skills/fixtures/issue_create/issue-702.json, docs/developer-guide/README.md and the docs/testing post-release reports mention the guide names; none pins text the plan changes (Grep, read as listed).

## Pre-check

Checked after the gate (Grep, Glob, Read; no codegraph lookup applies to Markdown), read-only:

- Files named by tasks that must exist: docs/developer-guide/branch-protection-multi-repo.md, docs/developer-guide/documentation-index.md, tests/docs/test_branch_protection_rulesets.py, tests/org_rulesets/test_page.py, scripts/apply_org_rulesets.py and the reference file .dev/brainstorms/20261211-owner-decision-private-repo-protection-839/merged-requirements.md all exist. The two files to create are absent, as the plan expects.
- Anchors named by tasks exist: "## What the script does, and what you do" (line 5) and "## Variables" (line 13) in the multi-repository guide; the "**See also**" line (line 42) and the "Branch Protection for Other Repos" list entry (line 172) in the documentation index.
- Dependents of the touched files that no task names: none found. docs/developer-guide/README.md lists only the branch-protection guide (line 60) and needs no change. The repository's pre-commit configuration runs markdownlint (default rules, MD013, MD024 siblings-only, MD029, MD033, MD036 relaxed in .markdownlint.json) on Markdown files at commit time: the new page must pass it; the plan does not name this and the executor handles it at commit.
- Symbols: none (no Python symbol is changed).
- Count: 8 tasks checked, 0 unresolved names, 0 unnamed dependents.

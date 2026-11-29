# Codegraph grounding

## Run state

index_state: fresh
access: mcp
checked_at: 2026-11-29T00:03:08Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-915
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-915

## Resolved symbols

Policy symbols resolved by graph outline and confirmed with Read: ALIASES, ISSUE_WORKER_PINS, TIER_TEXT_ALLOWED, _frontmatter_model and frontmatter/text tests. Proxy named_fallback, model_failed and request forwarding inspected by Read. models.py assign_aliases located by Grep and read directly. No mutation of proxy/launcher behavior is planned.

## Dependents

test_model_alias_policy.py has no indexed dependents; Grep confirms its allow-list constants are local. docs/reference/model-aliases.md describes the policy and must change. Review tier data consumers include tests/review/test_review_cli.py, test_review_panel.py, test_review_panel_exclusion.py and test_review_panel_reflect_profile.py; changing the note affects tiers hashes, so run those tests too and update the packaged-tier golden if the note is hashed. Production agent models remain untouched.

## Pre-check

Three tasks grounded. Named existing code/doc/test paths resolve. src/superclaude/cli/eval/slots/ is explicitly reserved: Glob **/slots/*.yaml and Grep slot-map in cli/eval found no shipped slot map, not an existing implementation. All task evidence paths are package-relative. No unresolved production dependent is intentionally changed. Schema-min passed by inspection: required frontmatter, matching slug/file, contiguous tasks, each with acceptance bullets, no checkbox/numbered lines. Freshness hook rejected three edits before a tracked Read; recovered with Read and this Edit, no bypass.

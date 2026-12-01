# Codegraph grounding

## Run state
- index_state: fresh (codegraph_status: 4476 files, 0 added/modified/removed since index)
- checked_at: 2026-12-01T05:51Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-932
- access: MCP

## Resolved symbols
- src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py: curation (l.218), named_fallback (l.440), Handler._post (l.668), Handler._forward_tier (l.827), transform_models (l.327), Handler._handle_health (l.639)
- src/superclaude/skills/ccsession-tag/models.py: tier_access (l.628), user_access (l.527), unavailable (l.635)
- tests/unit/test_ccsession_tiers.py: _ask (l.953), shim fixture (l.911), test_shim_gives_members_tiers_2_to_4_and_no_models (l.3551), COOLING (l.751)

## Dependents
- curation callers: pretty, transform_models, named_fallback, _handle_health, _forward_tier. Only named_fallback and _forward_tier change behaviour; the other three keep the role-limited default.
- named_fallback callers: _post only. _forward_tier callers: _post only (two call sites).

## Pre-check
Done by an independent reviewer (see ./prior-findings.md and the archived review report): every named file, symbol, line number and caller claim was found as stated. Two blocking defects were found and repaired on this package (see ./revision-log.md).

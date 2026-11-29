# Refactorer reviewer brief

## T1 card excerpt

The policy must preserve exact issue-worker pins, opus exceptions and alias-only skill/command frontmatter. A tier/named request may silently fail over; the proposed pilot must not score unknown or substituted responses. New project-agent discovery can fail when the agents directory did not exist at session startup. Updating the review-data note can change a golden hash, which Task 3 names explicitly.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-29T00:06:07Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-915 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-915

### src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:706-711

```python
        if isinstance(obj, dict) and isinstance(obj.get("model"), str):
            fallback = named_fallback(re.sub(r"\[1m\]$", "", obj["model"]))
            if fallback:
                name, tier = fallback
                return self._forward_tier(name, obj, tier=tier)
        return self._proxy(body=body)
```

### tests/review/test_review_panel_reflect_profile.py:1-7

```python
"""Class map and reflect profile of panel templates (reflect Tier 2 panel, Stage 1).

Task 9 added a `classes` object to the packaged review-tiers.default.json, so `tiers_sha256` of every
resolution made from the PACKAGED tier file changed BY DESIGN. That new value is pinned here
(fixtures/panel-golden-packaged-tiers.json), next to the Task 8 golden taken with the FROZEN tier file
(fixtures/panel-golden-default-live7.json), which is unchanged.
"""
```

Read full plan and source in .dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/ plus artifacts/reflect-pre/{coverage.md,reuse-audit.yaml}. No shell, no mutation. Focus on unnecessary machinery, unsafe duplication, maintained IDs versus review seats, context/effort, unknown served attribution and data-consumer compatibility. No quota of findings. Plan reserves eval slots but must not claim framework built. No headless route is permitted.

## Coverage slice

INF-003, INF-004, INF-005, INF-009, INF-010, INF-011, INF-012, INF-013, INF-016, INF-018, INF-019. Return binary PASS or FAIL, each finding label HIGH/MEDIUM/LOW plus grade Blocking Decision/Missing/Safety or minor, affected action, exact source/plan citations and consequence. No defect means describe checked scope. Parent persists your card; do not write.

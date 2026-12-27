# Codegraph grounding

## Run state

- index_state: stale
- token: graph:stale (`codegraph_status` reports unknown changes since index and unresolved references)
- checked_at: 2026-12-27T07:02:30Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1961
- access: none (Grep and Read used)

## Resolved symbols

- `src/superclaude/skills/sc-issue-protocol/refs/claim.md:90-91` (step 4b c and d)
- `src/superclaude/skills/sc-issue-protocol/SKILL.md:116` (claim-mode item 5)
- `tests/skills/test_issue_estimate_claim_wiring.py:50-54` (`_wave`), `:59-130`, `:176-177`
- `docs/user-guide/freshness-hooks.md:150-155`, `docs/developer-guide/technical-architecture.md:90-91`

## Dependents

- Causes string: pinned at `tests/skills/test_issue_estimate_claim_wiring.py:176-177`.
- "never pass the `model` parameter": pinned at `tests/skills/test_issue_protocol.py:45` and `test_issue_estimate_claim_wiring.py:70`.
- `refs/estimate.md` text is hashed into `data/estimate-table.json` (`scripts/estimate_lookup.py:814`, `tests/skills/test_issue_estimate_apply.py:597`): not edited.

## Pre-check

Files and line ranges above were read or grepped in this run; no unnamed dependent of the edited text found beyond those listed.

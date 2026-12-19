# Draft notes

## New material

- Acceptance criteria translate the requested behavior and open questions into checks, including preserving aliases, unavailable-tier behavior, model effort/context constraints, and distinguishing requested from served models. Source: description.md:7-29; tests/skills/test_model_alias_policy.py:83-119; docs/reference/model-aliases.md:16-17.
- The affected-component list and quick-pass observations come from tests/skills/test_model_alias_policy.py:24-44,83-119, docs/reference/model-aliases.md:44-56, src/superclaude/agents/ frontmatter grep, src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:440-457, and src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:35-46. Codegraph was CLI-only; auggie was unavailable; no live probe was run. Source: analysis tool availability and `codegraph status`.
- Related candidates #523, #546 and #517 and their descriptions come from scout.md:52,60-61.
- Medium priority is based on the planned-feature trigger. Source: /home/coder/.claude/skills/sc-issue-protocol/refs/create.md:73-82 and flags.md:6-11.
- Repo base integration and the plan, implement, and PR sequence are based on `gh repo view IronbellyOrg/IronClaude --json defaultBranchRef -q .defaultBranchRef.name`, the task's base-branch instruction, and /home/coder/.claude/HOW-WE-WORK.md:13-19,88-99. The local origin HEAD instead points at master (`git symbolic-ref refs/remotes/origin/HEAD`).
- Assumption: the exact calling components and implementation depend on the probe; no route has yet been established. Source: description.md:24-29 and docs/reference/model-aliases.md:46-56.
- Assumption: exact test location for the calling route depends on the probe. Source: description.md:24-29.
- The proposed tests, regression commands, and live reviewer probe are derived from tests/skills/test_model_alias_policy.py:83-119, docs/reference/model-aliases.md:46-56, /home/coder/.claude/skills/sc-issue-protocol/refs/create.md:61-69, and project CLAUDE.md testing commands.

## Contradictions

- User-stated fact contradicted by verified code: "allows the text `claude-gw-tier` only in those pins, `src/superclaude/skills/sc-issue-protocol/` and `src/superclaude/skills/ccsession-tag/`"; `tests/skills/test_model_alias_policy.py:38-44` also allows `src/superclaude/cli/review/data/`.

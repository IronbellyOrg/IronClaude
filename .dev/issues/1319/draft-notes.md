# Draft notes

## New material

- VERIFIED routing thresholds and the existing post-regeneration escalation and greater-than-six exception: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:15-23`, `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:65-111`.
- VERIFIED copy-only surgical process, two fix cycles and three total reviews: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:39-57`.
- VERIFIED restricted reviser and Wave 4R ownership: `src/superclaude/agents/workflow-reviser.md:19-35`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md:97-103`.
- VERIFIED existing routing tests: `tests/skills/test_workflow_remediation.py:20-48,63-112`.
- VERIFIED installed tasklist protocol describes a separate roadmap generator: `/home/coder/.claude/skills/sc-tasklist-protocol/SKILL.md:12-16`; its applicability remains to be investigated.
- Related issue #1272 is open and concerns launch-context coverage: `related-issues.md:9`, `scout.md:47`.
- Codegraph CLI status was fresh at 2026-12-12T03:23:42Z; MCP lookups and Auggie unavailable, so the pass used Grep, Glob and Read. Tests were not run.
- Assumption: integration is the base branch, as stated in the project workflow instructions.
- Assumption: 200 changed lines and the listed routing, protocol, command, contract and test files are sufficient; stop for changes outside them.
- Assumption: the requested surgical phase applies even when the second review has more than six blockers; reconcile it with the standing rule before implementation (`src/superclaude/core/WORKER-CONTRACT.md:325`).
- Assumption: sync development mirrors before the sync regression check when source primitives change.
- Proposed simple-feature command order, test coverage, full regression checks, drawback and rollback follow the issue template and the observed routing tests.

## Contradictions

- None

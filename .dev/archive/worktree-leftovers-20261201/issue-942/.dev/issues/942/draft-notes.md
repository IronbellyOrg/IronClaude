Title: Coordinators treat Claude Code's autocomplete suggestion as unsent user text and do not prompt workers

# Draft notes

## New material

- Expected safeguard: do not overwrite real drafts, interrupt busy sessions, or send when the state is ambiguous; source: `src/superclaude/core/WORKER-CONTRACT.md:128` and `:136-144`.
- Medium priority and manual line-clearing workaround; source: task instructions and `~/.claude/skills/sc-issue-protocol/refs/create.md:79`.
- Codebase context and limits of the quick analysis; source: `src/superclaude/core/WORKER-CONTRACT.md:128-144`; Codegraph CLI readiness check; unavailable MCP tools and requested skill directories.
- No possible duplicates were found by the scout search; source: `scout.md:37-39`.
- Repository, base branch, ordered workflow commands, full regression gate and reviewer checks; source: task instructions and `~/.claude/skills/sc-issue-protocol/refs/create.md:68-69`.
- Assumption: a safe distinction may require a different observation method rather than plain screen text.
- Assumption: the shared worker contract is an appropriate place for the guidance.
- Assumption: contract-level tests can enforce the written guidance; detector tests depend on the implementation selected.
- Assumption: a suitable isolated worker terminal is available for the manual check.

## Contradictions

- None

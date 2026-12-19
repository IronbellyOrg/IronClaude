---
adversarial_status: inline-single-agent (no sub-agent ran)
---

# Merged requirements

1. All five ABSOLUTE RULE sections and the worktree section stay byte-identical; guarded by a new hash test added before any cut.
2. Stage 1 deletes duplicated and stale sections (about 7,400 chars); removed text is archived verbatim in docs/developer-guide/technical-architecture.md.
3. Stage 2 condenses Project Structure, Development Workflow and Plugin Override (about 2,500 more chars).
4. Stage 3 (owner gated): omitClaudeMd on read-only agents.
5. Rejected: nested CLAUDE.md for rules (silent weakening risk), rewriting rule prose, .claude/rules (gitignored).

Full text: PROPOSAL.md in this folder.

---
topic: "Reduce the start-up token cost of the user-level CLAUDE.md and the duplicated BASH_INSPECTION_POLICY without weakening any rule or guard; weigh risks first, accept more tokens for less risk"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-11-24
run_mode: unattended, inline (no sub-agents; owner-authorized substitution, see debate-transcript.md)
---

# Seed Brief: user CLAUDE.md and Bash inspection policy

## Problem Statement
`~/.claude/CLAUDE.md` (10,591 bytes installed; 13,513 in `src/superclaude/core/CLAUDE.md`, not yet installed) is loaded by every main and subagent session. It imports `BASH_INSPECTION_POLICY.md` (4,835 bytes). `freshness-subagent-start.sh` injects the same policy a second time into every subagent. Together: 1.61 percent (CLAUDE.md) and 0.90 percent (policy) of the whole bill.

## Known Context (dialogue answered from the evidence, not a person; `--unattended`)
- Q: Is the double copy really paid? A: Yes. In the stored first requests, 9,379 of 10,577 subagent sessions carry both the import and the hook copy (`enrichment/m1-dup-result.txt`).
- Q: Does the hook copy ever serve as the only copy? A: Yes. Built-in Explore (35 sessions) and Plan (11) subagents carry the hook copy and no CLAUDE.md at all (`enrichment/m2-types-result.txt`).
- Q: Does the next install grow the file? A: Yes, by 2,922 bytes (about 1,070 Claude tokens): the source holds the level-table rows 2 and 3 and the hard-limit paragraph that the installed copy lacks.
- Q: Which text is pinned by tests? A: see PROPOSAL.md section 3 and `enrichment/codebase-context.md`.

## Constraints
- No rule, ABSOLUTE RULE, permission rule or verification step may be removed or weakened without a replacement at least as reliable and a test that proves it.
- Risk first: prefer the lower-risk option even at more tokens.
- Edit `src/superclaude/...`; installed files reach workspaces only through the Coder template; `.claude/` copies are never staged.
- Read-only on everything except this folder.

## Success Criteria
- A ranked option list with saving per session, share of the bill, risk register and rollback.
- One recommended path that wins under the risk-first rule, with tests and a measurement method.

## Open Questions
- Which subagent types never receive CLAUDE.md (only Explore and Plan are proven)?
- Does the hook input carry `agent_type` for `general-purpose` (docs say it does; not run here)?

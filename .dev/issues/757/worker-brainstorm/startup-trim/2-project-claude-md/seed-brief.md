---
topic: "Reduce the start-up token cost of the IronClaude project CLAUDE.md in Claude Code sessions on this host without weakening any ABSOLUTE RULE; weigh risks first, accept more tokens for less risk"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-11-24
run_mode: unattended, inline (one agent played every persona; no sub-agent ran)
---

# Seed Brief: project CLAUDE.md start-up trim

## Problem Statement
The project CLAUDE.md (27,339 characters) is loaded whole into every session started in an IronClaude checkout: 1,007 main and 7,443 subagent sessions. Median 9,702 tokens where present, fleet mean 6,521, 2.15 percent of the whole bill. Two thirds of that cost is paid by subagents.

## Known Context (verified this run)
- Docs (code.claude.com/docs/en/memory): a CLAUDE.md that loads at launch is read whole; files over 200 lines "consume more context and may reduce adherence"; `@path` imports "load with the CLAUDE.md importing them" so they save nothing; path-scoped rules (`paths:` frontmatter) and subdirectory CLAUDE.md files load on demand; rules without `paths` load at launch; project-root CLAUDE.md is re-injected after /compact.
- Docs (code.claude.com/docs/en/sub-agents): custom subagents get the user, project and local CLAUDE.md unless the agent definition sets `omitClaudeMd`.
- `.gitignore` line 127 `.claude/*` with only `!.claude/settings.json` re-included, so a tracked `.claude/rules/` directory is not possible without changing that rule.
- Only one test reads the project CLAUDE.md for content: `tests/core/test_claude_md_worktree_rule.py` (worktree section). `tests/core/test_how_we_work_routing_table.py:340` checks it has no `@HOW-WE-WORK` import.
- Section sizes (characters): preamble 116; Python 167; skill invocation 617; never stage .claude 1,859; .dev/tasks 349; PR target 4,503; no hardcoded paths 2,690 (incl. Required Commands about 330); structure 1,395; dev workflow 1,555; component sync 792; plugin override 1,514; core architecture 1,703; testing example 947; git workflow 3,918; key docs 612; principles 655; MCP 2,239; install 1,193; package info 331.

## Constraints
- No ABSOLUTE RULE may be weakened or lose its enforcement text.
- Risk first: more tokens for less risk.
- Edit the root CLAUDE.md directly (it is not under src/ and not synced); never stage `.claude/`.

## Success Criteria
- A ranked set of options with risk registers; one recommendation; tests, rollout, measurement.

## Open Questions
- Is the "integration branch" workflow still true? Is the Orca project-id paragraph (dated 2026-11-02) still current? Does a Write into a subdirectory trigger a nested CLAUDE.md? Does Claude Code 2.1.331 accept `omitClaudeMd`?

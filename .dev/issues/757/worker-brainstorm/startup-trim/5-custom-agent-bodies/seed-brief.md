---
topic: "Reduce the start-up token cost of our custom agent prompt bodies (src/superclaude/agents) in Claude Code subagent sessions without weakening any quality gate; weigh risks first, accept more tokens for less risk"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-11-24
run_mode: unattended, inline (one agent; no sub-agents were spawned, as the owner authorised)
---

# Seed Brief: custom agent prompt bodies

## Problem Statement
Custom subagents carry their agent file body as system prompt. Measured (00-breakdown.md): 1.78-1.83 percent of the whole bill, all from subagent sessions; rf-qa-qualitative and rf-qa alone are 0.75 percent. Recent 3 days: only 1 rf-qa session, so today's saving is small; the weight appears whenever the Rigorflow QA workflows run.

## Known Context (measured here, sizes only)
- 5,676 custom-type subagent sessions; top by bill share: rf-qa-qualitative 0.376 percent, rf-qa 0.371, rf-analyst 0.074, confidence-calibrator 0.055, reflect-reviewer 0.054, evidence-validator 0.026.
- The eight `memory: project` agents get a harness-appended "Persistent Agent Memory" block of about 13,100 characters (about 4,800 Claude tokens) in every session. Only rf-task-builder and rf-task-researcher ever wrote a memory file (5 of 12,757 transcripts); rf-qa, rf-qa-qualitative, rf-analyst, rf-assembler, rf-team-lead, rf-task-executor: zero writes.
- rf-qa, rf-qa-qualitative and rf-analyst each carry a 14.8-15.4 KB "Orchestrator Responsibilities (Not Your Job)" section, pinned by tests/audit/test_dnsp_*.
- Many gate texts are pinned byte-for-byte by tests (severity floor, PASS/FAIL bullets, DNSP block).

## Constraints
- Risk first (owner): lower risk beats more saving. No gate text may get less thorough.
- Edit src/superclaude then `make sync-dev`; no `.claude/` staging; installed primitives never name src/superclaude paths.
- Read-only analysis: no claude runs, no edits.

## Success Criteria
- At least 4 options with saving, risks, rollback; one recommendation; tests listed; measurement method.

## Open Questions
- Does anything read the orchestrator section of the agent file at run time? (UNVERIFIED)
- Does the installed Claude Code (2.1.331) honour `omitClaudeMd`? (UNVERIFIED)

## Enrichment Context
Skipped by flag (`--research none`). Codebase scan done with Read/Grep/Bash (quality_tier: fallback_1: codegraph not needed for text files).

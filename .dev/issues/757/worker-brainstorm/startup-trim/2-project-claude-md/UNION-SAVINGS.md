# Union saving of the whole plan, without double counting

Date 2026-11-24. Script: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/2-project-claude-md/union_savings.py`. Raw output: `union-output.md` in the same folder. Sizes only; no message text was read.

## Method (rerun: `cd <that folder> && uv run python union_savings.py > union-output.md`)

1. Population: the 11,733 sessions of the breakdown (main 2,134, subagent 9,599) from `scripts/s8-all.jsonl` (units, turns, per-tool, per-file and listing character counts), joined to `scripts/s5-all.jsonl` for the agent type. Total bill 11,116 million units (same as the breakdown).
2. Per session, a state of removable blocks in characters: user CLAUDE.md, policy import, project CLAUDE.md, other instruction files, memory index, SubagentStart policy copy, skills listing, each tool definition, system prompt.
3. Each lever removes only blocks the session still carries, in a fixed order, so nothing is counted twice. Per-lever "standalone" runs each lever alone on the baseline.
4. Characters to tokens: the per-model median in `s7-calibration-all.json` (Claude about 2.72, others 4.1 to 4.6).
5. Tokens to cost: first turn (fresh + 1.25 x cache write + 0.1 x cache read) / start-up tokens per token, plus 0.1 per token for every later turn. Share of whole bill = saved cost / total units.
6. Reach = sessions where the lever removed at least one character.

Lever definitions: S2.2 removes 13,095 characters from the system prompt of the six rf agents; S2.3a the three Artifact definitions for the 20 agent files without `tools:`; S2.3b the Skill tool and the listing for those 20 except debate-orchestrator, merge-executor, quality-engineer; S2.4 the hook's policy copy for subagents that carry the import (not Explore, Plan; in the grand run not tier 1 or 2 agents); rank 2 stages 1+2 cut 36.2 percent of each session's project CLAUDE.md; cap pilot cuts the listing from about 30,000 to 18,000 characters in IronClaude checkouts only; rank 4 option 3 removes 704 characters of the user file; G1 removes the Artifact trio from every session; G2 removes every instruction file except the memory index for tier 1 (confidence-calibrator, implement-retry-adviser, audit-scanner, audit-validator, audit-analyzer, audit-comparator) and tier 2 (evidence-validator, reflect-reviewer, troubleshoot-analyst, reuse-auditor); G3 removes Skill, Agent, TeamCreate, TeamDelete, EnterPlanMode, ExitPlanMode and the listing from rf-qa, rf-qa-qualitative, rf-analyst (Skill and listing only for rf-task-researcher).

## SAFE SET (sequential)

| Lever | Sessions reached | Tokens per reached session p10 / median / p90 | Fleet mean tokens per session | Share of whole bill |
|---|---|---|---|---|
| S2.2 memory block off, 6 rf agents | 971 | 2,843 / 4,802 / 4,813 | 364 | 0.15% |
| S2.3a Artifact trio off, 20 agent files | 634 | 16,195 / 16,219 / 16,255 | 852 | 0.24% |
| S2.3b Skill + listing off, zero-call agents | 291 | 4,239 / 11,715 / 11,720 | 255 | 0.07% |
| S2.4 hook skips its policy copy | 9,378 | 1,049 / 1,772 / 1,776 | 1,336 | 0.35% |
| Rank 2 stages 1+2 | 8,450 | 2,158 / 3,510 / 3,652 | 2,360 | 0.78% |
| Rank 3 cap pilot (IronClaude only) | 6,030 | 1,430 / 4,414 / 4,423 | 1,933 | 0.72% |
| Rank 4 option 3 | 11,663 | 153 / 258 / 259 | 234 | 0.08% |
| **Union** | | | **7,335** | **2.38%** |

Rank 3 B (rewriting descriptions) is 0 by the cap model, and S2.1 (the test) is 0. Main sessions 0.58 percent (mean 3,146 tokens), subagents 1.80 percent (mean 8,266).

## GATED SET (sequential, on top of the SAFE SET)

| Lever | Sessions reached | Tokens per reached session p10 / median / p90 | Fleet mean tokens per session | Share of whole bill |
|---|---|---|---|---|
| G1 Artifact switch, user level (after S2.3a) | 5,377 | 9,774 / 16,219 / 16,255 | 7,060 | 2.91% |
| G2 omitClaudeMd tier 1 | 805 | 8,597 / 12,996 / 13,880 | 826 | 0.14% |
| G2 omitClaudeMd tier 2 | 1,469 | 7,693 / 12,500 / 13,867 | 1,432 | 0.29% |
| G3 rf allowlist narrowing | 1,029 | 4,738 / 9,207 / 13,620 | 796 | 0.34% |
| Hook copy kept for tier 1 and 2 (S2.4 falls from 9,378 to 7,131 sessions) | | | -323 | -0.07% |
| **Gated increment** | | | | **3.61%** (3.68 gross, less 0.07) |

Grand total SAFE + GATED: 5.99 percent of the whole bill (main 2.11, subagent 3.88); mean 17,126 tokens per session.

## Overlaps (why the per-rank numbers cannot be summed)

- Standalone figures add to 2.41 (SAFE) and 4.10 (GATED); the sequential unions are 2.38 and 3.61. Naive sum 6.51 against 5.99.
- G1 contains S2.3a: 3.15 standalone, only 2.91 once S2.3a has run (the 20 agents' 634 sessions are already done).
- G2 and the rank 2 stages and rank 4 option 3: tier 1+2 standalone 0.53, increment 0.43; the hook skip is revoked for them.
- G3 and the cap: 0.42 standalone, 0.34 after it. Cap and S2.3b: 0.02 lost.
- The cap pilot reaches IronClaude checkouts only; for all projects (`~/.claude/settings.json`) it is 1.07 percent standalone instead of 0.74 (UNVERIFIED model).

## Assumptions and UNVERIFIED

- Listing after a lower cap is 60 percent of today's size in every session (cap model of rank 3; the 0.006 setting and its effect on subagents are UNVERIFIED).
- `disallowedTools` removes the tool definition and, for Skill, the listing from a subagent request; `enableArtifact:false` removes all three definitions; `omitClaudeMd` is honoured by 2.1.331 and also skips imports (all UNVERIFIED).
- The 13,095-character memory block applies to every session of the six rf agents (measured in one transcript).
- Cost weights (1.0, 1.25, 0.1) and the "every later turn re-reads the whole prefix from cache" model are the breakdown's assumptions.
- The file sizes are those of the sessions' own time; later versions of the project CLAUDE.md differ by a few percent.
- Not in the table: the +1,070 tokens (0.39 percent) the next install of `src/superclaude/core/CLAUDE.md` adds if untrimmed. If it is installed as is, take 0.39 off the SAFE figure (1.99 percent).
- Reach counts are for the whole history (all dates); recent weeks run fewer rf and audit agents, so recent savings would be smaller for S2.2, G2 and G3 (rank 5: 0.106 percent over 14 days for S2.2 at today's mix).

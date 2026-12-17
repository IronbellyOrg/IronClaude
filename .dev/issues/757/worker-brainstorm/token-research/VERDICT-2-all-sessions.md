# Token savings, corrected: the bill of ALL sessions on this host (supersedes VERDICT.md)

Date 2026-11-24. Owner correction: the bill that matters is every work session in every worktree, not the coordinator. VERDICT.md used two coordinator sessions and also counted usage twice. This file redoes the measurement on all 12,753 transcripts (25.55 GB, 474 project folders, 2,177 main sessions and 10,576 subagent sessions). Method: `m8_all_sessions.py` and `m9_startup_and_reads.py` in this folder; results `m8-all-sessions.json`, `m8-all-sessions.json.perfile.jsonl`, `m9-startup-reads.json`. Only counts were read; no message text was stored. Usage is de-duplicated by message id. Cost weights (an assumption): fresh input 1.0, cache write 1.25, cache read 0.1, output 5.0 (UNVERIFIED for our gateway; one-hour cache writes may cost 2.0, which would make start-up context and re-writes matter more).

## What was wrong in VERDICT.md

1. Wrong population: two coordinator sessions, which are long (thousands of turns). The fleet is mostly short sessions: 9,187 sessions under 20 turns and 3,303 between 20 and 100 turns carry 58% of the cost.
2. Double counting: one model response is written as several transcript lines that repeat its usage. On the Coder coordinator session the corrected figures are 3,618 turns (not 5,960), 1.52 billion cache-read tokens (not 2.38 billion) and 202 million units (not 334 million). Everything in VERDICT.md that used turn counts, R, the "75 whole-conversation re-writes" and the "14%" figure is retracted.

## The fleet, measured

| | All sessions | Main sessions | Subagent sessions |
|---|---|---|---|
| Sessions | 12,753 | 2,177 | 10,576 |
| Real turns | 299,350 | 116,883 | 182,467 |
| Cost units | 12,438 million | 5,791 million | 6,647 million |
| Cache reads | 58.6% | 70.2% | 48.4% |
| Cache writes | 21.8% | 16.2% | 26.7% |
| Fresh input | 4.3% | 4.1% | 4.5% |
| Output | 15.3% | 9.4% | 20.4% |
| Tool output, tokens | 550 million (4.4% of units, before re-reads) | 113 million | 437 million |
| Share: Read tool / Bash / Grep | 77.8% / 13.2% / 4.6% | 66.2% / 23.4% / 2.2% | 80.8% / 10.6% / 5.2% |
| Later turns that re-read a tool-output token (R) | Bash 32, Read 22 | Bash 48, Read 36 | Bash 23, Read 19 |

Start-up context (what a session carries before its first answer), `m9`: median 75,296 tokens (10th percentile 28,383, 90th 99,498). Median session length is 9 turns. The start-up context accounts for **26.3% of the whole bill** (28.1% in subagent sessions). Repeated reads of the same file are only 1.5% of Read output; reads over 20,000 tokens are 2.4%.

## RTK and Headroom on the fleet

- RTK acts on Bash output only. A removed token is worth 1.25 + 0.1 × R units. For the commands I could classify as filterable (`git`, `gh`, test runners, `ls`, `find`, `grep`, builds): 25.2 million tokens (4.6% of tool output), R = 26.9, value 3.94 units per token. The classification is crude (compound commands hide some), so this pool may be undercounted.
- Savings at the removal rates both advocates used: 9% = 8.9 million units (**0.07%**); 25% = 24.8 million (**0.20%**); 56% = 55.6 million (**0.45%**).
- Hard ceiling: deleting every byte of Bash output in every session saves 72.6 million tokens × 4.45 = 323 million units (**2.6%**).
- Cost side: the average turn costs 41,500 units. The middle-case saving is cancelled by 600 extra turns in 299,350 (0.2%). The independent studies measured turn increases of more than that (+13.8% in one).
- Headroom compresses the same Bash pool, skips Read results by default, and protects code. The same 0.1 to 0.5% applies. Each cache bust it may cause costs about one start-up context (about 75,000 tokens x 1.15 = 86,000 units), so 290 busts across 12,753 sessions (2.3%) cancel the middle case.
- Verdict: unchanged. Neither is worth adopting; on the fleet the best case is 0.45% and the ceiling 2.6%.

## Where the money is (largest first; levers overlap, do not add them)

| Lever | Size | Evidence and caveat |
|---|---|---|
| Trim the start-up context | Every 10,000 tokens cut = **3.6%** of the bill (444 million units); 20,000 = **7.0%** | `m9`: start-up is 26.3% of the bill; it is paid by every session, 10,576 of them subagents |
| Whole-conversation cache re-writes | about **3.1%** (1,117 re-writes of about 301,000 tokens, each costing about 346,000 units more than a cache hit) | `m8`: 1,567 writes over 100,000 tokens, 21.7% of all cache-write tokens. Size is an average of big writes. Cause unknown |
| Shorter model output | 20% less = about **3.1%** directly, about 5% with re-reads | Output is 15.3% of the bill (20.4% in subagents). Risk: report quality |
| RTK | **0.07 to 0.45%**, ceiling 2.6% | above |
| Headroom | about the same as RTK, with cache risk | above |
| Dedupe repeated file reads | about 0.1% | only 1.5% of Read output is a repeat |

## What the start-up context holds (on disk, not the whole picture)

Instruction files loaded every session: project `CLAUDE.md` 27,339 characters (about 6,800 tokens), user `CLAUDE.md` 10,591 (about 2,600), `BASH_INSPECTION_POLICY.md` 4,835 (about 1,200), memory index 3,472 (about 900): about 11,500 tokens. Skill, command and agent listings: user skills 41 (descriptions about 12,000 characters), commands 50 (about 8,000), agents 50 (about 11,400), plugin skills (several dozen listed); about 5,000 to 10,000 tokens by estimate (UNVERIFIED). The remaining roughly 50,000 tokens (system prompt, tool definitions of every connected MCP server, output style, hook-injected context) cannot be measured from the transcripts. UNVERIFIED which part is largest. `/context` in a fresh worker session prints the per-part sizes and would settle it.

## UNVERIFIED

- The cost weights and the cache lifetime in use.
- The composition of the 75,000-token start-up context.
- The RTK-filterable pool (crude first-word classification).
- The size of whole-conversation re-writes (average of big writes) and their cause.
- Whether quality survives a 20% cut in model output.

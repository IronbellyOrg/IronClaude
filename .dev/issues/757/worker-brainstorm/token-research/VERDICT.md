# Headroom vs RTK for our use case: debate verdict (issue #757 side question)

> **SUPERSEDED 2026-11-24.** The owner's correction: the bill that matters is every work session in every worktree, not the coordinator. The numbers below come from two coordinator sessions and count usage twice (turns, cache reads and the "75 re-writes / 14%" figure are inflated about 1.6 times or more). Read `VERDICT-2-all-sessions.md` in this folder instead. The conclusion on RTK and Headroom (neither is worth adopting) did not change; the ranking of the bigger levers did.

Date 2026-11-24. Method: two research agents (opus) each studied one public project from its README, docs, source pages and independent write-ups, then debated for three rounds (`r1-*.md`, `r2-*.md`, `r3-*.md` in this folder) using one shared cost model and our own measured token data (`m5-profile.jsonl`, `m6-cache.jsonl`, `m7-big-writes.jsonl`). Nothing was installed or run; web queries were generic. The orchestrator (this session) checked the measured inputs and wrote this verdict.

## The two tools in plain words

- **RTK (Rust Token Killer, https://github.com/rtk-ai/rtk).** A small program that hooks into Claude Code's Bash tool and rewrites commands like `git status` or `gh pr view` so they print a shorter version. It shrinks command output before it enters the conversation. It does not touch file reads, earlier messages, or the model's own text.
- **Headroom (https://github.com/headroomlabs-ai/headroom).** A local proxy (or library or MCP server) between Claude Code and the model. It compresses large tool outputs, logs, JSON arrays and search results on the way in, can store the original so the model can ask for it back (for about 30 minutes), and has options that shorten the model's replies.

## What the data says about our sessions (measured, session A = Coder coordinator, 5,960 turns)

| Where the cost goes (relative units) | Share |
|---|---|
| Re-reading the conversation from the cache each turn (about 400,000 tokens a turn) | 71% |
| Writing the conversation to the cache (104 turns re-wrote about 460,000 tokens each) | 20% |
| Fresh input | 3% |
| The model's own output | 6% |

All tool results together are only about 1.1 million tokens. That is a small slice of a 334-million-unit bill. Everything either tool removes is a slice of that slice.

## Debate result

| | RTK | Headroom |
|---|---|---|
| Estimated saving, session A (low / middle / high) | -0.29% / +0.34% / +1.10% | -0.06% / +0.33% / +1.07% |
| Estimated saving, session B (658 turns) | at most 0 | -1.2% to +0.14% |
| Independent measurements | Cost +7.6% (JetBrains, low effort), roughly neutral at high effort; a terminal-bench study found neutral to worse (-5% to +5% overall cost, pass rates 1 to 2% lower); its own "tokens saved" counter overstates | Cost per task +46% in one study, "fewer tokens, bigger bill" in another, about 1.3% of tokens removed over three months in a third |
| Cache risk | None: filters only new output | Real: each cache bust costs about 0.46 million units, as much as four busts of savings |
| Other risks | Earlier versions of the hook skipped other security hooks; one filter silently dropped comments; one retry loop cost 9 times baseline | Proxy sees all traffic in plaintext; turns off Remote Control and Code Mode; extra hop behind our gateway |
| Fit to our heaviest output (about 16% orchestration JSON, 25% file reads) | None for either | Orchestration JSON is under its 200-token minimum; reads are excluded by default |

**Both advocates ended in the same place:** the two tools tie on savings (0.3% of the bill in the middle case, 1.1% at best), RTK carries less downside, and **neither is worth adopting for this use case**. I agree, because the largest result either could reach (about 1.1%) is smaller than the noise of one extra cache miss and is cancelled by about 30 extra turns out of 5,960.

If one must be picked: **RTK**, for the smaller downside and no cache interaction. Headroom's one real upside, shortening the model's output, can be had with one line in the instructions.

## Bigger levers (all measured; they overlap, do not add them)

| Lever | Size in session A | Evidence |
|---|---|---|
| **Whole-conversation cache re-writes after short gaps** | **about 14% of the bill** (75 turns, mean 493,000 tokens each; 42 had a cache read of exactly 0). In the smaller session B: 19 re-writes, about 24% of that session | `m7-big-writes.jsonl`. Cause unknown. Candidates: our gateway routing a request to a different upstream, tool-list changes, model switching (session A used two different models, 4,118 and 1,839 turns, and only 4 re-writes sit next to a model change) |
| Smaller context per turn | about 7% for 10% smaller; 18% for 25% | Cache reads are 71% of the bill |
| Fewer turns (blocking waits instead of polling the orchestration CLI) | about 10% (UNVERIFIED how many of 1,509 calls are polls) | `m5-profile.jsonl` |
| Idle expiry: gaps over 30 minutes | about 3% | `m6-cache.jsonl` |
| Output tokens | up to 4.5% | 20% shorter replies |

## Cheapest next steps (none run, none needed to decide)

1. **Find out why 75 turns re-wrote the whole conversation after a short gap** (read-only: compare what changed before each, using the transcript and the gateway log). It is worth about 40 times either tool.
2. **Optional offline replay** of session A's stored tool outputs through each tool in a scratch folder (needs your approval to install anything). Stop rule from the debaters: if neither removes more than about 130,000 tokens (0.6% of the bill), drop both.
3. One line in the coordinator's instructions asking for shorter replies, then compare output tokens per turn.

## UNVERIFIED

- The relative prices (cache write 1.25, read 0.1, output 5.0); one-hour cache writes may be priced at 2.0, which would make cache re-writes costlier than shown (about 107 million units for session A's writes instead of 67 million).
- R (later turns that re-read a token) is a floor: the reset rule also counts cache misses.
- Removal percentages per command were estimated from the tools' documentation, not measured on our outputs.
- Which of the 1,509 orchestration calls are polls.

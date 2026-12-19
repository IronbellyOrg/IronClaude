# Round 3 final statement: Headroom

Common model: fresh 1.0, write 1.25, read 0.1, output 5.0. A removed tool-result token is worth v = 1.25 + 0.1R.

- Session A: R = 140 gives v = 15.25. The total is 238.4 + 67.0 + 10.3 + 18.7 = **334.4M**, and one turn costs 56.1K.
- Session B: R = 20 gives v = 3.25. The total is 21.06 + 13.41 + 0.00 + 2.09 = **36.6M**.

R is a floor. The reset rule also counts cache misses. A token that survives a miss is written again at 1.25, so removing it saves more than v.

## 1. Final savings estimate (measured R)

**Session A.** Removal volumes come from round 2: 47K / 126K / 235K tokens.

| Case | Gross | Side cost | Net | Share |
|---|---|---|---|---|
| Low | 47K × 15.25 = 0.72M | 2 busts = 0.92M | −0.20M | **−0.06%** |
| Middle | 126K × 15.25 = 1.92M | 1 bust + 6 turns = 0.46 + 0.34 | 1.12M | **+0.33%** |
| High | 235K × 15.25 = 3.58M | 0 | 3.58M | **+1.07%** |

If the true R were 400 (round 1), the high case would reach 9.7M (2.9%). Measured R does not support that.

**Session B.** About 51K tokens can be compressed: Bash output (53.3%) minus orchestration JSON (9.2%), which is below the minimum size Headroom compresses. Read and Grep pass through unchanged.

| Case | Removal | Gross | Side cost | Share |
|---|---|---|---|---|
| Low | 5% | 8K | 1 bust = 0.46M | **−1.2%** |
| Middle | 15% | 25K | 1 turn = 56K | **−0.08%** |
| High | 30% | 50K | 0 | **+0.14%** |

## 2. Cost side

- **Cache busts.** Re-writing a full 400K-token context costs 1.15 × 400K = 0.46M. Four busts cancel the middle case in session A. In session B, one bust costs nine times the high-case saving.
- **The 1-hour cache.** m6 shows no expiries after 10 to 30 minutes idle, so a one-hour cache is probably in use. Claude Code has a `promptCacheTtl` setting ([docs](https://code.claude.com/docs/en/prompt-caching)), and one-hour writes cost 2x ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)). At 2x, v becomes 16.0 and a bust costs 0.76M. That hurts Headroom on net, because each bust is its main risk.
- **Extra turns.** Each extra turn costs 56K, so 34 extra turns (0.6%) erase the middle case.
- **Proxy overhead.** About 300 ms per request, which is roughly 30 minutes of waiting across session A's 5,960 turns, with spikes up to 24.7 s. This adds no billed units. A plaintext proxy, a second network hop and the loss of Remote Control remain non-cost risks.
- **Observed tail.** In the arXiv study, cost per successful task was 1.464 (+46%), with zero compressor activity.

## 3. Verdict

At measured R, RTK's middle case is 95K × 15.25 − 0.26M = 1.19M (**0.36%**), against Headroom's 1.12M (**0.33%**). That is a tie inside the noise. RTK's worst observed result is +7.6% (JetBrains); Headroom's is +46% (arXiv). Session B is too small for either tool.

**Neither tool is worth adopting.** If forced to choose, RTK wins by about 0.03 points on the middle case and by a wide margin on downside risk. I concede the comparison.

## 4. Larger levers neither tool addresses (session A)

1. **Full re-writes when the session was not idle.** There were 104 writes over 100K tokens, holding 89.4% of 53.6M, which is about 460K tokens each and 59.9M units (17.9%). Of these, 86 came after gaps under 10 minutes. Each one avoided saves 1.15 × 460K = 0.53M, or up to **45M (13.6%)** if they are avoidable misses rather than compactions. Their cause is UNVERIFIED: a model switch, a tool-list change or compaction are candidates.
2. **Cache expiry after idle gaps.** 18 re-writes followed more than 30 minutes idle: 18 × 0.53M = **9.5M (2.9%)**. A keep-alive request costs about 40K and is needed less than once an hour, so most of that is recoverable. Compacting before a long pause also works.
3. **Context size per turn.** Turns read 400K on average, so cache reads are 238.4M (71%). A 25% smaller context saves about **60M (18%)**, minus the cost of compacting and some quality risk.
4. **Number of turns.** There were 1,509 orchestration calls averaging about 120 tokens. If each took its own turn, they cost up to 1,509 × 56.1K = 85M. Replacing half of that polling with blocking waits saves about **40M (12%)**.
5. **Output.** Output costs 18.7M directly (5.6%). A 20% cut saves 3.7M directly, plus 0.75M × 15.25 = 11.4M if the output stays in context: about **15M (4.5%)**. It is only 3.7M if thinking tokens are not re-read. One line in `CLAUDE.md` asking for shorter answers is enough; no tool is needed.
6. **Read price.** Models that charge 0.05 per cache read would halve the 238.4M (about 36%).

## 5. Cheapest experiment to settle it

**Offline, no API cost.**

- (a) Replay session A's stored tool results through Headroom `compress()` with the coding profile, and through RTK's filters for the same commands. Count the tokens removed per category and multiply by R = 140.
- (b) From the transcript, record what changed in the prompt prefix before each of the 86 short-gap re-writes. This settles lever 1, which is worth about 40 times either tool.

**Rule.** If neither tool removes more than 130K tokens (about 2M units, 0.6%), drop both. Otherwise run one paired live day that logs `cache_creation_input_tokens` per turn. Headroom fails if its rate of re-writes after short gaps rises more than 0.1 points above the measured baseline of 86 / 5,902 turns (1.46%). That threshold is about 6 extra busts.

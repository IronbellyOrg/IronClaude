# Round 2: RTK rebuttal

**Price check.** Anthropic's page (https://platform.claude.com/docs/en/about-claude/pricing) confirms a 1.25x write (2x for one-hour writes) and output at 5x input. Reads cost 0.1x on most models but 0.05x on Opus/Sonnet 5.5 and 0.025x on Fable 5.1/5.2. Our model is UNVERIFIED. At 0.05 the bill falls to about 215M units and the shares below move by less than 20 percent.

**Common rule.** A removed token saves V = 1.25 + 0.1T, where T is how many later turns read it. A turn reads 2,384M / 5,960 = 400K tokens on average, and the cache-read total caps T at about 700. I use T = 150 / 400 / 700, so V = 16.25 / 41.25 / 71.25. An extra turn costs about 400K × 0.1 + 630 × 5 ≈ 43K units. A cache bust costs 400K × 1.15 = 460K units.

## 1. Steelman of Headroom

Headroom reaches JSON and logs from any tool, not only shell output. Its default cache mode compresses only the newest delta and forwards earlier turns "byte-faithfully" (https://docs.headroomlabs.ai/docs/cache-optimization), so in principle it captures the full value V. One run in the arXiv study found it 12.49 percent cheaper than the baseline (https://arxiv.org/html/2607.12161v5). Output is its biggest lever: at T = 400, 20 percent less output is worth about 10 percent of the bill.

## 2. Three attacks

**A1. Ten cache busts erase its gain.** Headroom's central case removes 110K × 41.25 = 4.5M units, which equals 10 busts in 5,960 turns. #2438 measured repeated `cache_creation` in cache mode on Claude Code traffic: 6.9x the cost, `tokens_saved = 0` in seven runs, closed with no documented fix (https://github.com/headroomlabs-ai/headroom/issues/2438). Barker counted 14 busts even in cache mode (https://brandonbarker.me/writing/headroom-fewer-tokens-bigger-bill). Cost per successful task: Headroom 1.464 [1.397, 1.531], RTK 0.968 [0.937, 1.004] (arXiv, Table 10). RTK's hook changes only new output and cannot bust the cache.

**A2. Its removal volume is not observed in practice.** Blocks under 500 characters are skipped (https://docs.headroomlabs.ai/docs/limitations), and our orchestration calls average 480. Measured removal was zero in #2438 and in the arXiv runs, and 1.3 percent over 29,000 real requests (https://www.mateusz-dev.pl/blog/posts/headroom-ai-token-compression). Applied to all 1.106M tool-result tokens, 1.3 percent is 14K × 41.25 = 0.6M units (0.18 percent). One cache bust from injecting `headroom_retrieve` (UNVERIFIED) costs 0.46M.

**A3. The output lever is not Headroom's.** Output shaping is off by default and only appends a "be terse" note. One line in `CLAUDE.md`, or `rtk:terse`, does the same with no proxy, and the 31.7 percent is a vendor estimate. That roughly 34M units (0.74M × (5 + 1.25 + 40)) belongs to neither tool. Headroom also adds a plaintext MITM of all traffic, an upload beacon that is "on by default" and fails open, and a second hop behind our gateway.

## 3. Concessions

- My round 1 R ≈ 37 was wrong: it counted all cache writes as new content. T is in the hundreds, which raises the value of a removed token for both tools.
- My round 1 also under-counted volume. The shares are of all tool results, so `gh pr` is 183K tokens, not 127K.
- RTK is break-even at best. The arXiv CPS interval includes 1.0, JetBrains measured +7.6 percent cost at low effort (https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings), and Quesma found retry loops.
- The arXiv study tested Headroom v0.27, which is now old.

## 4. Revised RTK estimate for session A

Filterable volume (measured): `gh pr` 183.5K + `gh run` 118.3K + `git -C` 33.2K + `uv run` 29.9K + `gh issue` 16.6K = 381.5K tokens. Other Bash (141K, cut by 20 percent) counts only in the high case.

| Case | Filtered calls | Cut | Removed | T | Gross | Extra-turn cost | Net share |
|---|---|---|---|---|---|---|---|
| Low | 30% | 30% | 34K | 150 | 0.55M | 30 turns = 1.29M | **−0.2%** |
| Middle | 50% | 50% | 95K | 400 | 3.93M | 6 turns = 0.26M | **+1.1%** |
| High | 80% | 70% | 242K | 700 | 17.2M | 0 | **+5.2%** |

Assumptions: the `--json` share, the subcommand coverage (`git -C` and `uv run pytest` are UNVERIFIED) and T are not measured. The turn penalty is scaled from JetBrains (+13.8 percent turns at low effort, about 0 at high). Savings on prefix rewrites are left out. Headroom's central case (1.4 percent) beats RTK's middle by 1.2 times on paper, but falls to 0.18 percent at the observed removal rate.

## 5. What would change my mind

1. **From the transcripts, at no cost:** the share of `gh` and `git` calls that use `--json`, and where compaction happened (which gives T).
2. **A paired run:** sessions with RTK on and off and with Headroom in cache mode, logging `cache_creation_input_tokens` per turn, the number of turns, and the bytes before and after each call. Headroom wins if it shows fewer than 1 bust per 600 turns and removes more than 95K tokens per session.

# Round 2 rebuttal: Headroom

**Price check** ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)): output 5x and 5-minute cache write 1.25x match the model. But 1-hour writes cost 2x, and cache reads are 0.05x on Opus/Sonnet 5.5 and 0.025x on Fable 5.x (0.1x only on older models). I keep 0.1 for comparability; lower read prices shrink every result.

**Value of a removed token**, v = 1.25 + 0.1R (R = later turns that re-read it):
- Low R = 37 (2,384M reads ÷ 64M written or fresh; a floor, since writes include rewrites): v = 4.95.
- Middle R = 150: v = 16.25.
- High R = 400 (new content is only about 5M, output plus tool results, so most writes are rewrites): v = 41.25.

One average turn = 334.4M ÷ 5,960 = **56.1K units**.

## 1. Steelman of RTK

RTK filters shell output before it enters the conversation, so it cannot break the cache, needs no proxy and costs no Claude Code features. The largest paired study rated it cost-neutral: cost-per-success 0.968 [0.937, 1.004], against **1.464** for Headroom v0.27.0 ([arXiv 2607.12161](https://arxiv.org/html/2607.12161v5), verified). Its filters target our heaviest commands: `gh pr`, `gh run`, `git`.

## 2. Three attacks

**A. RTK misses our largest outputs per call.** m5-profile.jsonl line 1: `gh pr` = 614 calls × 1,192 chars = 732K, which is 16.6% of **all** 4.42M tool chars. r1-rtk treated it as a share of Bash only, so its token counts are 1.43x too low (this correction helps RTK). RTK's default filters reach `gh pr`, `gh run`, `gh issue`, `git -C` and `uv run`: 34.5%, 380K tokens, minus any `--json` calls. The heaviest outputs per call have no RTK filter: `orca skills` 16.3K chars, `cd /tmp/...` 16.9K, `echo '===` 5.5K, `orca terminal` 3.8K, `sed -n` 3.3K, and `gh api` 3.7K, which RTK passes through unfiltered ([#354](https://github.com/rtk-ai/rtk/issues/354)). That is 10.1% (112K tokens). Headroom picks a compressor by content type and reaches it: 30% × 112K × 16.25 = **0.55M units** RTK cannot get.

**B. The measured turn penalty exceeds RTK's whole saving.** JetBrains: **+13.8% turns (p=0.03), +7.6% cost (p=0.004)** ([blog](https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings), verified); #354 is titled "truncated, causing repeated fetch attempts". RTK middle case, corrected: half of 380K filtered at 55% = 105K × 16.25 = 1.7M units = **30 turns**. One percent more turns (60 × 56.1K = 3.4M) erases it; JetBrains' 13.8% would add 46M.

**C. The filters corrupt what a coordinator acts on.** [#1560](https://github.com/rtk-ai/rtk/issues/1560) (P1-critical, still reproducing on 0.42.0): reformatted `gh pr`/`gh run` output on the left of a pipe makes the downstream `grep`/`jq` "silently return empty results". Also #720 (dropped comments) and a `find` retry loop costing 9x ([Quesma](https://quesma.com/blog/does-rtk-make-ai-coding-cheaper), verified). One filtered `gh pr` call saves 300 × 50% × 16.25 = 2.4K units, so one re-run turn (56.1K) cancels **23 calls**.

## 3. Concessions

- The arXiv result is the strongest fact here and favours RTK. Headroom's +46% came with **zero compressor activity**, so the cost was proxy overhead. Version 0.27 is old, but nobody has measured newer.
- One cache bust of a 400K prefix costs 1.15 × 400K = **0.46M units**; four cancel my middle case. RTK's hook cannot cause one.
- Headroom also skips Read (25.2%) and orchestration JSON (16.4%, under its 200-token minimum).
- Headroom sees all traffic in plaintext and disables Remote Control.
- Round 1 called R ≈ 400 central; it is the high case.
- On shared categories RTK's filters may remove as much or more; Headroom's edge is mostly Attack A.

## 4. Revised Headroom estimate, session A

Removal rates (low/middle/high, UNVERIFIED on our traffic) → tokens removed:
- `gh pr` 183K at 5/15/30% → 9K/27K/55K
- `gh run` 118K at 10/25/50% → 12K/30K/59K
- `gh api` 33K at 20/40/60% → 7K/13K/20K
- `git -C` 33K at 10/25/50% → 3K/8K/17K
- `orca skills` 33K at 0/20/40% → 0/7K/13K
- `uv run` 30K at 30/60/85% → 9K/18K/25K
- `gh issue` 16.5K at 0/10/20% → 0/2K/3K
- other Bash 143K at 5/15/30% → 7K/21K/43K
- orchestration JSON, Read, Grep → 0

Totals **47K / 126K / 235K tokens**.

- **Low:** 47K × 4.95 = 0.23M, minus 2 busts (0.92M) = −0.69M → **−0.2%** of 334.4M.
- **Middle:** 126K × 16.25 = 2.05M, minus 6 extra turns (0.34M) = 1.71M → **+0.5%**.
- **High:** 235K × 41.25 = 9.7M, no side cost → **+2.9%**.

Output shaping is excluded; `rtk:terse` matches it.

## 5. What would change my mind

1. **Offline:** run Headroom's `compress()` on session A's stored tool results for the real removal per category. Read the transcript's per-turn `cache_creation_input_tokens` to count rewrites and compactions, which gives the real R.
2. **Live:** paired A/B days (baseline, RTK, Headroom) measuring billed units, turns, busts and coordinator errors.

Offline removal under 60K tokens, or more than one bust per session, and I concede.

# Round 3: RTK final statement

Common model: fresh 1.0, write 1.25, read 0.1, output 5.0. Session A = 334.4M units; session B = 0.0013 + 13.41 + 21.06 + 2.09 = **36.6M**. A removed token saves V = 1.25 + 0.1R: **A: R = 140, V = 15.25; B: R = 20, V = 3.25.** R stops at any cache miss, but a token that stays in context after a miss is rewritten and re-read again, so true V can be up to about double.

## 1. RTK savings

**A.** Filterable pool 381.5K tokens (`gh pr` 183.5K, `gh run` 118.3K, `git -C` 33.2K, `uv run` 29.9K, `gh issue` 16.6K).

| Case | Removed | Gross | Extra turns (~50K each) | Net |
|---|---|---|---|---|
| Low | 9% = 34.3K | 0.52M | 30 = 1.5M | **−0.98M (−0.29%)** |
| Middle | 25% = 95.4K | 1.45M | 6 = 0.3M | **+1.15M (+0.34%)** |
| High | 56% = 213.6K + 28.2K other Bash = 241.8K | 3.69M | 0 | **+3.69M (+1.10%)** |

If V doubles, the middle case becomes 0.87%.

**B.** Pool: `gh issue` (0.8K), plus compound `cd …;` commands (30.9K) only if RTK rewrites their inner commands (UNVERIFIED). Low ≈ 0; middle 2.1K × 3.25 = 7K units (0.02%); high 9.1K × 3.25 = 30K (0.08%). One extra turn (56K) exceeds the high case. **Net ≤ 0.**

## 2. Costs

- **Extra turns:** JetBrains measured +13.8% turns and +7.6% cost at low effort. 29 extra turns (0.49% more) cancel A's middle gross.
- **Retry loops:** Quesma saw one loop cost 9 times the baseline. One 20-turn loop (1.0M) erases most of the middle case.
- **Permission hook:** we depend on PreToolUse guards. RTK's hook has returned "allow" and skipped other hooks before (#260, #886, GHSA-7gxq-fvfc-g327).
- **Rewrite errors:** reformatted output on the left of a pipe makes `jq` return empty results with no error (#1560). B runs 34 `jq -c` calls. One wrong coordinator decision costs more than any saving.

## 3. Verdict

On paper they tie: Headroom's round-2 volumes × 15.25 give −0.2M / +1.58M (0.47%) / +3.58M (1.07%). Risk-adjusted, RTK leads by 0 to 0.5% of A: its hook cannot break the cache, each Headroom bust costs 0.46M, and arXiv cost per success was 0.968 against 1.464. **Neither is worth adopting:** the net is −0.3% to +1.1% in A and ≤ 0 in B, inside the noise, with correctness and security risk on both.

## 4. Bigger levers neither tool addresses (A unless stated; they overlap, so do not add them)

| Lever | Size |
|---|---|
| 86 of 104 full rewrites follow gaps under 10 minutes, so not idle expiry; cause unmeasured (candidates: tool-set, model, thinking/effort changes) | 86 × 460K × 1.25 ≈ **49.5M (14.8%)** |
| Context size per turn: reads are 238.4M (71.3%), about 400K a turn | 10% smaller ≈ **23.8M (7.1%)** |
| Number of turns: if half of the 1,509 `orca orchestration` calls are polls that a blocking wait could replace (UNVERIFIED) | 750 × 43K ≈ **32M (9.7%)** |
| Output: 20% less, kept in context, 0.75M × (5 + 15.25) | **≤15.2M (4.5%)** |
| Idle expiry: 18 rewrites after 30 minutes or more; a keepalive costs 46K against 575K for a rewrite | **≈10.4M (3.1%)** |
| B's rewrites: 9.74M × 1.25 | **12.2M (33% of B)** |

Inference: A shows no rewrites after 10 to 30 minutes idle, which fits a one-hour cache. One-hour writes are priced at 2 times input (https://platform.claude.com/docs/en/build-with-claude/prompt-caching), which would make A's writes 107M rather than 67M.

## 5. Cheapest settling experiment

1. **Offline replay, no API cost:** run A's stored outputs of the categories above through RTK's filters and Headroom's `compress()` with no network, count the `--json` share, and value each removed token at its own measured R. **Stop rule:** if neither removes more than 100K tokens (about 1.5M units, 0.46%), stop, because 0.5% more turns cancels it. Run a paired live test only above 200K.
2. In the same pass, record what came just before each of the 86 short-gap rewrites. That lever is about 10 times larger than either tool.

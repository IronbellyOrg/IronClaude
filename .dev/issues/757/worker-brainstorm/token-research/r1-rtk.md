# RTK (Rust Token Killer): round 1 research report

Researched 2026-11-24 from public pages only. Nothing was installed or run.

## 1. What it is and where it sits

RTK is a single Rust binary that sits between the agent's shell tool and the real command. `rtk init -g` registers a Claude Code `PreToolUse` hook on the `Bash` tool; the hook rewrites `git status` to `rtk git status`, RTK runs the real command and returns a shorter version (https://github.com/rtk-ai/rtk). By default the built-in `Read`, `Grep` and `Glob` tools "pass through untouched"; an opt-in pipeline extends compression to them (same README). There are three downloads: `rtk-oss` (Apache-2.0, hook and filters only), `rtk` (Apache-2.0 plus the BUSL-1.1 pipeline engine) and `rtk-proxy` (BUSL-1.1, a daemon that rewrites provider-API traffic). 87.1k stars. Releases are very frequent: about ten versions from 12 to 18 February 2026 (https://github.com/rtk-ai/rtk/blob/develop/CHANGELOG.md), and four dev pre-releases on 23 November 2026 (https://github.com/rtk-ai/rtk/releases).

## 2. Compression mechanisms

| Mechanism | Content touched | Lossy? Recoverable? | Evidence |
|---|---|---|---|
| Per-command filters (100+ commands) | Bash output only. Tests: failures only. Git: compact status, reduced diff context, one line per commit. `gh pr view`: "removes ASCII art and verbose metadata". `gh pr checks`: status and name only. `gh run list`: compact. `gh issue view`: body only | Lossy by design. Full output is stored for `rtk recall` only "when a command fails, or a filter trims a long list"; otherwise the agent must re-run with `rtk bypass` | https://www.rtk-ai.app/docs/resources/what-rtk-covers/ , https://www.rtk-ai.app/docs/getting-started/configuration/ |
| Passthrough rules | `gh api`, `gh --json/--jq/--template` and `--comments` are not filtered | Lossless (no change) | https://github.com/rtk-ai/rtk/issues/354 , https://github.com/rtk-ai/rtk/issues/720 |
| Guards | "Never worse" (never prints more than the raw command); a filter error falls back to raw output | n/a | README; https://github.com/rtk-ai/rtk/blob/develop/CONTRIBUTING.md |
| `rtk:posthook` pipeline (opt-in) | `PostToolUse` on every tool's output in Claude Code | Changes the representation only, "nothing is dropped except by `cap`", which keeps a recall copy | https://www.rtk-ai.app/docs/pipelines/reference-pipelines/ |
| `rtk:delegate-reads`, `rtk:terse` (opt-in) | Big reads summarised by a cheaper model; a directive to write less | Lossy summary; changes model output | same page |
| RTK Proxy (opt-in) | Every request: ANSI, progress-bar and duplicate-line normalisation; optional CCR (a head and tail preview plus an `rtk_retrieve` tool; the original text is kept on disk for 7 days) | CCR is reversible through retrieval; `Read` results are "never rewritten" | https://www.rtk-ai.app/docs/proxy/compression/ |

The hook changes only new tool output at execution time and never earlier messages (https://github.com/rtk-ai/rtk/blob/develop/docs/guide/resources/troubleshooting.md). Proxy rules must be "cache-stable" (identical on every turn, enforced by error E010).

## 3. Claimed savings vs independent evidence

| Claim | Number | Source | Type |
|---|---|---|---|
| Command output reduction | "up to 90%"; "60-90%" | https://github.com/rtk-ai/rtk | Vendor |
| Average on rewritten commands | 56% | https://www.rtk-ai.app | Vendor |
| 30-minute session | 118k to 24k tokens | README, as quoted by JetBrains | Vendor |
| SkillsBench, 86 tasks, Sonnet, low effort | median **+7.6% cost** (p=0.004), +13.8% turns, +14.3% cache reads | https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings | Independent |
| Same, high effort | +0.1% (p=0.99); quality tied | same | Independent |
| Ceiling before the runs | about 3% of input tokens; the hook sees about 20% of tool-result characters | same | Independent |
| `rtk gain` in the same run | "96.2 million tokens saved, 99.8%" while the bill rose | same | Independent |
| Terminal-Bench 2.1, 1,740 attempts | Fable: -5% overall, +1% per task (savings came from one task); DeepSeek: +5% overall, +17% per task; pass rates 1-2% lower | https://quesma.com/blog/does-rtk-make-ai-coding-cheaper | Independent |
| Terminal output share | 11% of Fable input tokens | same | Independent |
| User test, 14 commands | 65.7% bytes; `git log -n 5` grew 53% | https://github.com/rtk-ai/rtk/discussions/2371 | Independent (bytes only) |

RTK's own docs agree that `rtk gain` is a bytes/4 estimate of shell output only, "not a 90% cut in cost" (https://github.com/rtk-ai/rtk/blob/develop/docs/guide/resources/savings-explained.md). Quesma found that two `head -1` calls were credited with 120.5M saved tokens each.

## 4. Prompt caching and a bill dominated by cache reads

The hook does not break the cache: it filters once, before output enters the conversation. The vendor argues smaller results are cheaper to cache (write 1.25x, read 0.1x the input rate; troubleshooting doc). JetBrains and Quesma both make the counter-point: most input cost is cached re-reads at 0.1x, so a removed token is worth little per turn, and **one extra turn costs more than the compression saved**. Quesma saw DeepSeek's turns rise 18% while input per turn fell only 7%. The proxy's `cache-align` "does nothing" for Claude Code, which sets its own breakpoints (proxy compression doc).

## 5. Integration in Claude Code and operating risks

- **Permission bypass history.** The hook emitted `permissionDecision: "allow"` and skipped deny rules and other security hooks (https://github.com/rtk-ai/rtk/issues/260 , https://github.com/rtk-ai/rtk/issues/886). Advisory GHSA-7gxq-fvfc-g327 reported a bypass through shell separators that were not split. A third party reports that v0.49.0 asks when no rule matches (https://greenlitbooks.com/field-notes/is-rtk-safe).
- **CVE-2026-45792 (CVSS 6.9).** RTK loaded project-local filters from cloned repos, so anyone who could commit to a repo could hide content from the agent (https://www.pillar.security/blog/untrusted-project-local-filters-in-rtk-when-your-ais-eyes-are-someone-elses-to-control).
- **Wrong or silent output.** `gh issue view --comments` silently dropped comments (fixed, #720). Piped commands received reformatted text in "roughly 1 in 10 piped Bash calls" (https://github.com/rtk-ai/rtk/issues/1560).
- **Retry loops.** An unsupported `find` flag was rewritten on every retry: 339 errors and 9x the baseline cost (Quesma; https://github.com/rtk-ai/rtk/issues/664).
- **Skip-permissions mode.** Rewrites discarded or prompts appearing under `--dangerously-skip-permissions` (https://github.com/rtk-ai/rtk/issues/1033).
- **Maintenance.** Daily releases; the hook script is SHA-256 checked, so local edits need a wrapper (https://andrewpatterson.dev/posts/token-savings-rtk-headroom).

## 6. Fit to our use case

**Assumptions.** Session 1 tool results are 1.1M tokens, of which Bash is 0.767M. Prices in input-token equivalents: cache read 0.1, cache write 1.25, output 5 (the output ratio is an assumption). Average reads per token that enters the conversation: R = 2,384M / (53.6M + 10.3M) ≈ 37. A removed token therefore saves 1.25 + 0.1 × 37 ≈ **4.95** input-equivalents. The whole bill is 238.4 + 67.0 + 10.3 + 18.5 = **334.2M** input-equivalents.

**Categories RTK can filter by default:**

| Category | Tokens |
|---|---|
| `gh pr` | 0.127M |
| `gh run` | 0.082M |
| `gh issue` | 0.012M |
| `git -C` | 0.023M |
| `uv run` tests | 0.021M |
| **Total** | **0.265M** |

The rewriting of `git -C` and `uv run pytest` is UNVERIFIED. **No benefit:** `gh api` (passthrough), any `--json` call, the orchestration CLI's JSON output (0.126M) and the skills listing (0.023M). Those last two have no built-in filter, so only posthook could shrink them. Read (25.2%) is never rewritten by the proxy.

- **Low case:** half the calls are filtered (the rest use `--json`) at 40% → 0.053M tokens × 4.95 = 0.26M → **0.08% of the bill**.
- **High case:** every call is filtered at 70% → 0.185M, plus posthook takes 30% off the JSON and skills output → 0.045M, for 0.23M × 4.95 = 1.14M → **0.34%**. With R = 100 instead: 0.23M × 11.25 = 2.6M → 0.77%.
- **Hard ceiling:** deleting all Bash output saves 1.1% of the bill; deleting all tool results saves 1.6%.

One extra turn costs about 400k × 0.1 + output ≈ **41k input-equivalents**. The high-case saving is therefore cancelled by about 28 extra turns out of 5,960 (0.5%), and the low case by about 6. JetBrains measured +13.8% turns. Our model output (3.7M tokens, re-read later) is larger than all tool output, so `rtk:terse` targets a bigger pool, but any prompt directive can do the same.

## 7. Counter-arguments the Headroom side will raise

- Shell-only by default: no effect on Read output, history or cache reads, which dominate our bill.
- Both independent benchmarks found no saving or a cost increase; one also found lower pass rates.
- `rtk gain` overstates savings by orders of magnitude.
- Security bugs in the permission path; lossy filters that misled agents.
- The engine and proxy are BUSL-1.1, and the proxy adds little for Claude Code.
- Our rebuttal: the hook never alters the cached prefix, makes no model calls, and has been run alongside Headroom (Patterson blog).

## 8. UNVERIFIED

- Whether `git -C`, `uv run pytest` and our `gh pr`/`gh run` subcommands are rewritten; our `--json` share.
- Current stable version (third party: 1.2.0, 8 November 2026, https://wavect.io/blog/rtk-ai-token-savings-review).
- Fix status of GHSA-7gxq-fvfc-g327 and #1033; whether proxy CCR ever changes a block already sent; whether `rtk-proxy` chains behind our gateway; R and the output price ratio in our gateway.

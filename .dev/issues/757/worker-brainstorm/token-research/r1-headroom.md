# Round 1: Headroom (headroomlabs-ai/headroom)

Researched 2026-11-24. Version facts: v0.43.1 released 2026-11-05; issue #4951 cites 0.44.0 ([releases](https://github.com/headroomlabs-ai/headroom/releases)). The project is Apache-2.0 with about 3,465 commits, and minor releases arrive every few days to weeks.

## 1. What it is and where it sits

Headroom is a local Python/Rust layer that sits in the request path between the agent and the provider. It runs in four modes: the `compress()` library, `headroom proxy` (a local MITM proxy on port 8787), `headroom wrap claude` (starts the proxy, sets `ANTHROPIC_BASE_URL`, installs Serena), and an MCP server (`headroom_compress/retrieve/stats`) ([README](https://github.com/headroomlabs-ai/headroom)). The security page says plainly: "Headroom is a local MITM proxy … the proxy process sees, in plaintext: system prompts, full conversation history, … tool call arguments and results" ([security model](https://docs.headroomlabs.ai/docs/security-model)).

## 2. Compression mechanisms

| Mechanism | Content it touches | Lossy or reversible | Evidence |
|---|---|---|---|
| SmartCrusher | JSON arrays (dicts, strings, numbers, mixed). Arrays under 5 items or 200 tokens pass through | Lossy sampling (Kneedle adaptive K, SimHash dedup). It always keeps error items and values more than 2 standard deviations from the mean | [limitations](https://docs.headroomlabs.ai/docs/limitations) |
| LogCompressor, SearchCompressor, DiffCompressor, TextCrusher | Build and test logs, grep output, diffs, prose | Lossy. Claimed 85-95%, 80-95%, 60-80% and 30-60% respectively | [text-and-logs](https://docs.headroomlabs.ai/docs/text-and-logs) |
| Kompress-v2-base (ModernBERT ONNX) | Fallback for eligible text | Lossy ML token pruning | [README](https://github.com/headroomlabs-ai/headroom) |
| CodeCompressor (AST-based) | Code | In practice it passes code through: code in the last 4 messages is protected, and all code is protected when the user's message contains words such as "fix" or "debug" | [limitations](https://docs.headroomlabs.ai/docs/limitations) |
| CCR (Compress-Cache-Retrieve) | Output of any compressor above | Reversible only within the time-to-live (TTL): the original is kept in SQLite for 1,800 s by default and the model calls an injected `headroom_retrieve` tool to get it back | [ccr](https://docs.headroomlabs.ai/docs/ccr) |
| CacheAligner | Prefix | Detector only. It is off by default and "hard-disabled inside the proxy" | [cache-optimization](https://docs.headroomlabs.ai/docs/cache-optimization) |
| Cold-prefix recompaction | The whole history, after the provider cache has expired | Lossy (cross-turn dedup, drops superseded reads). Off by default | same |
| Output shaping | Appends a "be terse" note to the end of the system prompt | Changes behaviour, not content. Off by default | [README](https://github.com/headroomlabs-ai/headroom) |

Never compressed: source code, system prompts, messages under 50 tokens and images; grep results are listed as "already minimal" ([limitations](https://docs.headroomlabs.ai/docs/limitations)). The default profile `coding` "never lossy-compresses file reads" ([proxy](https://docs.headroomlabs.ai/docs/proxy)).

## 3. Claimed savings vs independent evidence

| Claim or measurement | Number | Source | Who |
|---|---|---|---|
| Coding agents, JSON | "20% fewer tokens", "60-95% for JSON" | [repo](https://github.com/headroomlabs-ai/headroom) | Vendor |
| Four seeded agent scenarios | 21%, 57%, 42%, 30% | [README Proof](https://github.com/headroomlabs-ai/headroom) | Vendor |
| `coding` profile | "~50% of new input tokens … Whole-request and lifetime ratios are much lower in cache mode" | [proxy](https://docs.headroomlabs.ai/docs/proxy) | Vendor |
| Output shaping | "31.7% (95% CI 27.7-35.7%) [estimated]" | [README](https://github.com/headroomlabs-ai/headroom) | Vendor, counterfactual |
| Claude Code, paired billed runs | Cost per successful task ×1.464 (+46%), the worst result in the study; "zero compressor activity" | [arXiv 2607.12161](https://arxiv.org/html/2607.12161v5) | Independent |
| 25 SWE tasks | Token mode: 39% fewer tokens, cost change inside the noise band, 123 cache busts against 14 in cache mode; the savings meter overstates by about 1.9× | [Barker](https://brandonbarker.me/writing/headroom-fewer-tokens-bigger-bill) | Independent |
| 3 months, about 29k requests | 1.3% of tokens removed while the cache served 97% of input | [mateusz-dev](https://www.mateusz-dev.pl/blog/posts/headroom-ai-token-compression) | Independent |
| tokbench | 10.2% removed (matched the bill within 0.0004%), yet billed input was +43% (237 turns against 180, N=1) | [tokbench](https://github.com/Entelligentsia/tokbench) | Independent |
| Claude Code on Haiku 5.5 | −11% cost, then +1.0% after a Claude Code update (the gain came from tool-search deferral, not compression); 0 CCR retrievals | [issue #4260](https://github.com/headroomlabs-ai/headroom/issues/4260) | Independent |
| Personal sessions | 20.7% "saved", of which the content router supplied about 5%; 63% of items skipped as under 50 words, 28% excluded as Read/Glob output | [russ.cloud](https://www.russ.cloud/2026/06/13/playing-with-headroom-compressing-the-context-going-to-my-ai-coding-agents) | Independent, v0.25 |
| Proxy defeats prompt caching | Total cost 2-7× higher, `tokens_saved` 0 | [#2438](https://github.com/headroomlabs-ai/headroom/issues/2438), v0.31, closed 2026-08-14 without a documented fix for the caching cause | Independent |

## 4. Prompt caching on a bill dominated by cache reads

In cache mode (the default) Headroom "compresses only the newest delta … and forwards prior turns byte-faithfully" ([cache-optimization](https://docs.headroomlabs.ai/docs/cache-optimization)), so earlier messages are left alone and the cache survives. Token mode and cold-prefix recompaction do rewrite history. The savings meter prices removed tokens at the list input rate ([savings](https://docs.headroomlabs.ai/docs/savings)), so it overstates savings when most input is billed as cache reads, as Barker and #4260 both found. Removing a token is worth a cache write (1.25× the base input price) plus all of its later cache reads (0.1× each) ([Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)). One cache bust of a 400K-token context costs about 460K base-input-token equivalents, written "b" below.

## 5. Claude Code integration and operating risks

- **Privacy:** the proxy reads all traffic in plaintext. An anonymous upload beacon is on by default; turn it off with `HEADROOM_BEACON=off` ([limitations](https://docs.headroomlabs.ai/docs/limitations)). CCR writes originals to disk.
- **Claude Code features lost:** routing through `ANTHROPIC_BASE_URL` turns off Remote Control ([#1779](https://github.com/headroomlabs-ai/headroom/issues/1779)) and Code Mode ([#4951](https://github.com/headroomlabs-ai/headroom/issues/4951)); earlier issues report 1M context being dropped (#1158).
- **Failure modes:** API 400 errors from a corrupted `server_tool_use` block (#2438), tool-use failures with third-party upstreams (#1417), and a session-start crash after an incomplete uninstall (#748). Russ.cloud measured about 300 ms average overhead per request, with a maximum of 24.7 s.
- **Our stack:** we already route through a local gateway, so Headroom would be a second hop to chain and keep running.

## 6. Fit to our use case

**Assumption:** the Bash sub-shares are shares of all tool-result characters. The call averages support this: 614 calls × 1.2K characters ≈ 16.6% of 4.4M. Of the 1.1M tool-result tokens in session 1:

| Category | Tokens | Headroom path | Low / high removal |
|---|---|---|---|
| `gh pr` | 183K | Text or small JSON | 10% / 30% |
| Orchestration JSON (about 120 tokens per call) | 180K | Under the 200-token SmartCrusher minimum, so passes through | 0 / 0 |
| `gh run` | 118K | LogCompressor | 30% / 70% |
| `gh api`, `git -C`, skills listing | 33K each | JSON, diff, text | 20-30% / 50% |
| `uv run` tests | 30K | LogCompressor | 50% / 85% |
| `gh issue` | 16.5K | Prose | 0 / 20% |
| Other Bash | 141K | Mixed | 10% / 30% |
| Read | 277K | Excluded or passed through | 0 |
| Grep | 16.5K | Passes through | 0 |

That gives about 110K tokens removed in the central case and about 260K in the high case. The independent floor is about 0 (zero compressor activity in the arXiv runs).

**Value per removed token.** Let R be the number of later turns that re-read the token. R ≈ (2,384M cache reads − 5,960 turns × ~50K static prefix) / ~5M conversation tokens added ≈ 400 (plausible range 170 to 1,000). Each removed token is then worth 1.25b + R × 0.1b ≈ 41b.

**Session bill in b:** 238.4M (cache reads) + 67.0M (cache writes) + 10.3M (fresh input) + 18.5M (output at 5×) ≈ 334M b.

**Results:**
- Central: 110K × 41.25 = 4.5M b, about **1.4%** of the session bill.
- High: 10.7M b, about **3.2%**; with R = 1,000 it is 7.9%.
- About 10 cache busts would erase the central saving.

Session 2's 61K tokens of Bash output give only 3-9K tokens to remove.

**The larger lever is output.** If output shaping cut 20% of the 3.7M output tokens and that text stayed in context, the saving would be 3.7M b directly plus 0.74M × 400 × 0.1 = 29.6M b in avoided re-reads, about 10% of the bill. The 31.7% figure behind this is a vendor estimate only.

## 7. Arguments the RTK side will raise

- The study that tested both found RTK v0.44.1 at a cost-per-success ratio of 0.968 and Headroom at 1.464 ([arXiv](https://arxiv.org/abs/2607.12161)).
- RTK rewrites output before it enters the conversation, so it has no proxy hop, no risk of busting the cache and no lost Claude Code features.
- Headroom's own documentation excludes the content we produce most (Read output, short JSON, grep results).
- "Reversible" ends after a 30-minute TTL, and observed retrievals were 0 (#4260).
- Headroom itself bundled RTK as a component until PR #2677 removed it on 2026-07-31 ([#2677](https://github.com/headroomlabs-ai/headroom/issues/2677)).
- Headroom's dashboards overstate savings (Barker, mateusz).

## 8. UNVERIFIED

- Whether cache mode on the current version keeps the prefix byte-stable on Claude Code traffic. #2438 was closed with no documented fix for the caching cause.
- Whether injecting `headroom_retrieve` changes the tool list partway through a session, which would bust the cache once.
- R ≈ 400, the ~50K static prefix, and the 5M conversation tokens added; whether thinking tokens stay in context.
- The removal percentages per category above (none were measured on our traffic).
- Whether Headroom chains behind our gateway, and how our gateway works.
- Whether output shaping (31.7%) has any independent measurement, and whether it lowers coordination quality.
- Conflicting reports on beacon defaults ([mateusz-dev](https://www.mateusz-dev.pl/blog/posts/headroom-ai-token-compression) says opt-in; the docs say on by default).

# Matched Replay Report

Adapted from the cli-eval run-report template for two direct live CLI sessions, not the null eval executor.

## Verdict
**Both before and after passed the sampled documentation routing assertion. No improvement demonstrated.** Both actual sessions served `claude-sonnet-5-5`, matching the recovered historical parent model ID and avoiding any automatic Opus selection. The original question was identical; the only appended-context change was the new research-routing rule. Both went directly to Context7 resolve then Context7 query-docs, returned real documentation, and completed without native web or delegate calls. A baseline that already passes cannot prove the new rule changed behavior.

**Authoritativeness:** real Claude CLI/model sessions and live connected research MCP, not the null eval executor. Runnable local assertions checked both recorded served-model keys, exact context hashes, prompt equality, tool/agent roster equality, scrubbed launch-argument equality and the one-line-only instruction difference. Independent raw-trace reporting review PASS; see `review.md`. The reviewer verified event identities, results, models, costs and the bounded interpretation; it did not independently recompute file hashes.

## Counts / totals
| Arm | Requested and actual model | Turns | Routing calls | Native web / delegates | Tool errors / permission denials | Process exit / completion | Parent wall time | Reported API cost |
|---|---|---|---|---|---|---|---|---|
| before | claude-sonnet-5-5 | 3 | Context7 resolve, Context7 query | 0 / 0 | 0 / 0 | 0 / success | 15.354 seconds | $0.1122579 |
| after | claude-sonnet-5-5 | 3 | Context7 resolve, Context7 query | 0 / 0 | 0 / 0 | 0 / success | 13.613 seconds | $0.0570604 |

Total paid attempts: 2. API list-price total: **$0.1693183 (about $0.17)**; not a provider invoice and does not itemize external MCP usage. Cap per session: $1, six turns and four-minute timeout. No retries or additional samples were launched. Cost/time differences are not evidence of an instruction benefit: the second arm had warmer caching and different returned documentation.

## Per-eval
Same original incident prompt in both arms, byte-identical by recorded SHA256: `b4ce141c2c9c9f815b586a6ac85fc0b0f454b02b31ce944fa12af886dfad80e1`.
- before/stream.jsonl1: init Sonnet5.5 and litellm connected. Lines6/8: actual Context7 resolve/query. Lines7/9: successful live results. Line11: completed result, same model key, cost, three turns, no denials.
- after/stream.jsonl1: same model, tool roster, agent roster and MCP connection. Lines6/8: actual Context7 resolve/query. Lines7/9: successful live results. Line11: completed result, same model key, cost, three turns, no denials.

The final display-settings advice was not independently audited. The primary assertion is research routing, not answer correctness or full issue acceptance.

## Forensics
Files remain under `.dev/issues/597/matched-replay/`:
- `run.py`: bounded two-session launcher. Existing started marker prevents duplicate billed execution. Both commands pin the full Sonnet5.5 ID; no model tier/alias or Opus fallback.
- `prompt.txt`: exact original wording from the earlier captured prompt, with no tool hint added.
- `changed-rule.txt`: only instruction difference. Before is `git show HEAD:src/superclaude/core/CLAUDE.md`; after is the current uncommitted source. The launcher asserted that removing exactly this one line makes after byte-equal to before; no checkout mutation/stash used.
- `before/core-context.md` SHA256 `c77549653ba8dd2f9f14c373456e68a0932ea2d3e2bedb2b089a51c277105d49`.
- `after/core-context.md` SHA256 `7051db7688a61d82cfb77de19d7cd4065218d790bd0da6192336dba1c94015a4`.
- Each arm has raw stream.jsonl, scrubbed attempt.json and an empty stderr.txt. Only the appended context differed; executable/model/prompt/environment/cwd/research MCP config/tool restrictions were the same.
- `criteria.json`: routing interpretation and controls recorded during execution, before results were read. `observations.json`: custom local extraction, not a native eval summary or independent evidence source.

Both runs used permission mode dontAsk, no Bash/Edit/Write/NotebookEdit tools, no permission prompts, no user/project/local settings sources and only the explicitly supplied real litellm MCP server. Research credentials stayed in one private temporary config and were removed after both processes ended. Inline/built-in plugins and normal discovered instructions can still load; this is not a plugin-free or fully instruction-isolated experiment. The canonical core file remained unchanged. No install, commit, push, global config edit or old worker lifecycle message occurred.

## Surfaced issues
- One matched pair only, before first and after second. Stochastic generation, backend/source drift, request timing and caching are uncontrolled. No statistical or causal-improvement claim is supported.
- Both init rosters contain only generic agents; the custom claude-code-guide is absent, so this pair does not exercise the historically unsuitable guide-delegation branch.
- Both used Context7 first. Tavily current-information routing, page confirmation order and legitimate native fallback are untested.
- Earlier coordinator captures did not explicitly inject the changed core; those were baseline captures, not evidence of this rule's effect.
- This report does not permit more paid runs or mark the entire issue fixed. The core rule remains uncommitted.

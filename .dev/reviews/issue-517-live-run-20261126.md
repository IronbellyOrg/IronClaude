# Issue 517 live run of the fix (2026-11-26 10:40 UTC), run by the coordinator

Branch ironbelly/issue-517 at e38fc2a26 (PR 865). Proxy started from that checkout on a spare local port with the same upstream and tier rules as the installed proxy. Two real requests to tier 3, no secret printed. Gateway address replaced by <ip>.

| Request | HTTP | Answered by |
|---|---|---|
| effort medium (the failing case of issue 517) | 200 | qwen3.8-max (second model) |
| effort high, right after | 200 | glm-5.3 (first model, so it was not parked) |

```text
2026-11-26T10:40:23 TIER tier3: glm-5.3 status=400 kind=request count=0; error=This model always engages in thinking and cannot be disabled; please use low, high, or max
2026-11-26T10:40:23 TIER tier3: glm-5.3 rejects this thinking effort; trying the next model, not parking it
2026-11-26T10:40:25 TIER tier3: T3Model02 -> Qwen3.8-max; answered status=200 count=0
2026-11-26T10:40:27 TIER tier3: T3Model01 -> glm-5.3; answered status=200 count=0
```

# Issue 915 part 2 smoke results

| type | discovered | start | end | result_text_or_error |
|---|---|---|---|---|
| issue915-probe-base | yes | 2026-11-30T21:17:46 | 2026-11-30T21:17:52 | ISSUE915_BASE_RECEIPT |
| issue915-probe-tier | yes | 2026-11-30T21:17:54 | 2026-11-30T21:17:59 | ISSUE915_TIER_RECEIPT |
| issue915-probe-sol | yes | 2026-11-30T21:18:01 | 2026-11-30T21:18:07 | ISSUE915_SOL_RECEIPT |
| issue915-probe-terra | yes | 2026-11-30T21:18:08 | 2026-11-30T21:18:13 | ISSUE915_TERRA_RECEIPT |
| issue915-probe-wonder | yes | 2026-11-30T21:18:15 | 2026-11-30T21:18:21 | ISSUE915_WONDER_RECEIPT |
| issue915-probe-ember | yes | 2026-11-30T21:18:23 | 2026-11-30T21:18:28 | ISSUE915_EMBER_RECEIPT |

- base: the type was listed, the call ran with no model argument and returned its receipt.
- tier: the type was listed, the call ran with no model argument and returned its receipt.
- sol: the type was listed, the call ran with no model argument and returned its receipt.
- terra: the type was listed, the call ran with no model argument and returned its receipt.
- wonder: the type was listed, the call ran with no model argument and returned its receipt.
- ember: the type was listed, the call ran with no model argument and returned its receipt.

Each call was made one at a time, in the order base, tier, sol, terra, wonder, ember. The Agent tool returned each result as a background completion notice, so `start` is taken just before the launch and `end` just after the notice arrived.

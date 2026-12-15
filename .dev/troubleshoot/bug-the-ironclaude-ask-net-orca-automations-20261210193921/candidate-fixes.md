# Candidate fixes (Wave 3 step 4)

Calibrated confidences: tier1 root-cause-analyst 0.75; tier2 root-cause-analyst 0.80; tier2 system-architect 0.75; tier2 quality-engineer 0.58. All four agree on the diagnosis (P2, relay.py:214; M1 drives it; M2 is downstream per N11).

| # | Fix | Supporting cards | Verdict | Note |
|---|---|---|---|---|
| fix-1 | Narrow coverage: relay-job exclusion (tool_use contains the shared RELAY_SEND constant) at probes.py:947 + stale filter for unjoined rows at classify.py:1090 + wording + contract sentence | tier1, tier2 root-cause, tier2 system-architect | competing | substring match exempts sessions that only mention the command (N12) |
| fix-2 | Same narrowing with exact trimmed-command match + `excluded_rows` in sweep JSON + `keep` guard in store.observe so excluded rows never close a pending ask | tier2 quality-engineer | competing | keep guard can hold the gate at 0 for an undeliverable excluded ask (calibrator note); schema change |

No split-pending cluster: the only mechanism disagreement (M2 independent vs downstream) was decided by N11.
Wave 4: eligible (--depth deep, 2 distinct proposals for one shared diagnosis) → sc:adversarial-protocol --compare, --depth quick.

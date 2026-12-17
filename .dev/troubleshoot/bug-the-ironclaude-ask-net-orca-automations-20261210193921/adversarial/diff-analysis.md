# Diff Analysis: fix-proposal Comparison

## Metadata
- Generated: 2026-12-10T20:02:15Z
- Variants compared: 2 (variant-1-original.md = Fix 1, variant-2-original.md = Fix 2)
- Mode: A (--compare), depth quick, focus correctness, risk, test-coverage
- Output note: --output was given as the troubleshoot run's `adversarial/` folder; artifacts are written directly in it (no nested `adversarial/adversarial/`), matching the troubleshoot protocol's expected location.
- Total differences found: 9
- Categories: structural (1), content (4), contradictions (1), unique (2), shared assumptions (1 promoted; 3 stated)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 | Section set | Problem, Proposed change (7 items), Evidence, Risks, Test plan, Documented constraints | Same sections; Proposed change 7 items; Risks list adds schema/test-contract impact | Low |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Level |
|---|---|---|---|---|---|
| C-001 | Relay-job recognition | assistant Bash tool_use command *contains* shared constant `RELAY_SEND` | trimmed command *equals* `superclaude asks relay --send` exactly | High | L3 (guard) |
| C-002 | Closing pending asks on a complete scan | unchanged: store.observe closes unseen in-scope pending rows as `reply_observed` (accepted as a risk) | rows excluded from coverage are passed as `keep` and never closed by observe | High | L3 (state) |
| C-003 | Sweep JSON contract | unchanged keys | adds `ask_coverage.excluded_rows`; tests/sweep/test_cli_contract.py:1051-1055 must change | Medium | L2 (interface) |
| C-004 | Tests | relay/worker tail, stale/fresh/Orca-joined classify cases, check() 1 when only relay/stale unknown, no-Run row closed on complete scan, net.PROMPT contains RELAY_SEND | relay `uv run --project … --run R` form stays unknown, observe keep guard, schema test update, check() 1 with only excluded rows | Medium | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|---|---|---|---|
| X-001 | Is closing an unseen pending ask on a now-complete scan acceptable? | Acceptable risk: "A complete scan closes pending rows not seen ... including any never-answered ask that scrolled out of an excluded tail" (Risks) | Not acceptable: "this would record an answer that never happened (against WORKER-CONTRACT.md:150, :157)" (Problem statement) | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | Variant 1 | One shared constant `RELAY_SEND` used by both the job prompt (net.py) and the sweep matcher, so the two cannot drift | Medium |
| U-002 | Variant 2 | `excluded_rows` published in sweep JSON plus `keep` guard in store.observe | High (safety) / adds interface surface |

## Shared Assumptions

Agreement points: same diagnosis (P2, relay.py:214, M1 driver, M2 downstream per N11); same two exclusions (relay job + stale unjoined rows); TRANSCRIPT_TAIL unchanged; contract sentence needs owner's go; Orca-joined rows stay strict.

| # | Agreement Source | Assumption | Classification | Promoted |
|---|---|---|---|---|
| — | C-001 both | the relay job's Bash tool_use is inside the 256 KiB tail | STATED (N9, N12: 147/147) | no |
| — | both Risks | a live long worker with no reply in its tail keeps the gate open, and that is acceptable under S14 | STATED | no |
| — | both | asks are still detected from every row regardless of exclusion (report.py:331-336) | STATED (Variant 2 Evidence; Variant 1 implicit in test plan) | no |
| A-001 | stale filter in both | "stale" uses the sweep window the precheck runs with (default 6 h, relay.py:44 passes no --window); an open but idle worker whose unanswered ask scrolled past the cut before it went idle is excluded after 6 h | UNSTATED | yes |

| # | Assumption | Impact | Status |
|---|---|---|---|
| A-001 | Stale = outside the precheck's default 6 h window; open idle terminals (WORKER-CONTRACT.md:145) can be stale | Medium: could drop S14 coverage for an open idle worker whose ask scrolled out before it idled | [SHARED-ASSUMPTION] open |

## Summary
- Total structural differences: 1
- Total content differences: 4
- Total contradictions: 1
- Total unique contributions: 2
- Total shared assumptions surfaced: 4 (UNSTATED: 1, STATED: 3, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, X-001

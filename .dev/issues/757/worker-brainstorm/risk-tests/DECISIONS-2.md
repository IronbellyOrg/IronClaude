# Issue #757: owner decisions, round 2 (2026-11-24, later) and what they imply

## Decisions received

| # | Decision | Recorded as |
|---|---|---|
| 1 | Sweep 50-worker limit: evaluate raising to 100, back-to-back sweeps of 50, or parallel sweeps sized by a worker count | Evaluated in `sweep-limit-evaluation.md`. Recommended: one sweep, sized by the count, with a small thread pool and list paging. |
| 2 | 3-minute sweep during busy | Coordinator wait is 3 minutes while any worker is running. |
| 3 | Watchman every 25 minutes | Stamp-gated 25-minute cadence (`*/25` in cron would give gaps of 25, 25 and 10). |
| 4 | 45-minute wait while no workers are running | Coordinator wait is 45 minutes with no running worker. |
| 5 | Compare Headroom and RTK by research agents and an adversarial debate | Done: `../token-research/VERDICT.md` (three rounds, shared cost model, measured data). |

## Parameters this fixes

| Parameter | Value | Evidence |
|---|---|---|
| Watchman interval | 25 minutes, minute-by-minute cron entry with a "last run 25 minutes ago" stamp | `raw/t3b-runs.jsonl`: `*/25` gives gaps `[25, 25, 10]` |
| Health limit ("watchman is dead") | **55 minutes** | 30 min: 1.3 to 1.9% false alarms (fails); 45 min: 0.3 to 0.5% busy; **55 min: 0.18% in one seed, 0% in the other two**; 60 min: 0.12%, 0, 0 |
| Time to notice a really dead watchman | busy (3-min wait): mean 45, worst 58 minutes; idle (45-min wait): mean 67, worst 100 minutes | T3b, 3 seeds |
| Busy wait / idle wait | 3 / 45 minutes. "Busy" means at least one worker is running (worker list shows an active, reclaimable or retained terminal). | Owner answer |
| Cron sends | `--from <coordinator terminal handle>` recorded by `set-run` | `results.md`, T0-cron |
| Wake fingerprint | Version 2: drop `safe_to_close.*`, `bound_reached`, per-worker source names | `results.md`, T2 |
| Sweep for the watchman | One sweep; shows sized to the worker count (safety cap 400); 5 threads; follow `worker-list` pages; 120 s budget | `sweep-limit-evaluation.md` |

## Cost of the owner's settings (relative units per hour; one turn about 56,000 units on average, measured: 334.4M / 5,960 turns in session A and 36.6M / 658 in session B; this average already includes cache misses)

| Setting | Turns an hour | Units an hour |
|---|---|---|
| Today, measured empty ticks | 1.6 to 5.4 | 0.09 to 0.30 million |
| Busy: 3-minute wait + narrowed prompt every 10 minutes | 20 + 6 = 26 | 1.46 million |
| Idle: 45-minute wait + narrowed prompt every 10 minutes | 1.33 + 6 = 7.3 | 0.41 million |
| Idle: 45-minute wait, prompt retired | 1.33 | 0.07 million (0.21 million if every wake finds an expired cache: measured 2 of 8 gaps of 30 to 60 minutes did) |
| Idle: 45-minute wait + narrowed prompt every 30 minutes | 1.33 + 2 = 3.3 | 0.19 million |

Reading: with the narrowed prompt at 10 minutes, the prompt is 82% of the idle cost. Every 30 minutes would cut idle cost by more than half and still keep the cache from expiring (0% re-writes seen after 10 to 30 minute gaps). This is a suggestion; the narrowed prompt's interval is your call. Busy cost is dominated by the 3-minute waits, as chosen.

## Things that follow from the tests and need an owner answer

1. **Narrowed prompt interval:** keep 10 minutes, or 30 minutes (suggested).
2. **Cache re-writes after short gaps** (about 14% of session A's bill, about 24% of session B's) are a bigger lever than any token tool: the cause is unknown and can be investigated read-only.
3. **The sweep classifies 99 of 100 Orca rows as "could not determine"** in this Run (26 contract files "outside root"). Suggest a separate issue; it limits what a "class changed" wake can catch.

## Owner answers, round 3 (chat, 2026-11-24, recorded here; no file was asked of the owner)

| Owner answer | Recorded as | Status |
|---|---|---|
| "All approved" (answer to the reply that listed the sweep evaluation, the settings, the Headroom vs RTK verdict and the three follow-ups above) | Approved as written: the sweep is read in one pass sized by the worker count with a small thread pool; busy wait 3 minutes; watchman every 25 minutes with a 55-minute health limit; idle wait 45 minutes; neither Headroom nor RTK is adopted on the strength of the debate; the separate issue for "could not determine" is filed; the cache re-write investigation is the next read-only step | Reading of "all" is the orchestrator's; nothing was built |
| "Recommendations: Every 30 minutes" | The narrowed in-session prompt runs every 30 minutes | Recorded |
| `/sc:issue --create "Read workers show as Could not Determine" --mode bug` with full context and log contents | Filed as issue #766 (https://github.com/IronbellyOrg/IronClaude/issues/766): type Bug, label bug, Complexity Simple; the body embeds the report and log excerpts as Evidence E1 to E8. Folder `.dev/issues/766/` | Done. Issue #590 (open since 2026-11-17) reports the same symptom; #766 links it and names two causes #590 does not (the contract-path regex and the transcript-tail forcing). Nothing was posted on #590 |
| Question 3: costs, risks and downsides of RTK on every workspace and in the IronClaude and Orca workflows | Answered in chat; basis is `../token-research/` (r1, r2, r3, VERDICT.md) | Answered |

## Still unverified

- List paging with `--cursor` (not exercised).
- Ten-thread reads for a long time.
- A Claude session following the new contract text.
- Whether silent coordinator turns cost the same as the measured average (the 56,000 average includes busy turns).

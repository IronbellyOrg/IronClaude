# Coordinator notes for the 1347 plan

Source: orchestration message msg_eaffedc7ea5b from the coordinator terminal term_8b3ae757-375e-4bff-8a55-40fcfb1033da, received 2026-12-21 during Step 3 of the brainstorm. This is the coordinator's own note (a requirement request from the coordinator, not words of the owner, not a Ruling). Its host facts are UNVERIFIED by this agent.

## Note (as relayed)

Since the watcher went live (2026-12-21 19:05Z) every newly started worker transcript arrives as a `[SWEEP-CHANGE]` `new_row` classed "could not determine" (seq 25, 26, 27 within ten minutes). Each wake costs a coordinator turn for no decision.

Add to the plan: a new row that is a worker the coordinator itself just started (or any row still classed "could not determine" for its first minutes) must not wake the coordinator. Wake only on a class change to waiting-on-person, an ask, a done report, or a stuck row. Add a test.

## Effect on the brainstorm

- New CORE requirement NR-1 (watcher noise): a `new_row` that is still classed "could not determine" during its first minutes does not produce a wake. It becomes a wake only when its class changes to waiting-on-person, when an ask appears, when a done report appears, or when the row is stuck.
- NR-1 needs: a defined grace period (value to be chosen and justified in the design), the exact set of wake-worthy class changes, a test per wake-worthy transition, a test that a `could not determine` new row inside the grace period sends nothing, and a boundary test at the end of the grace period.
- Interactions to check in the design: the first-seed baseline (seeding must stay silent), the hysteresis the detector already applies to row changes, the `stuck_partial` and unread-row bookkeeping, and the rule that the watcher never loses a real change (a row that stays "could not determine" past the grace period is a stuck row and must wake).

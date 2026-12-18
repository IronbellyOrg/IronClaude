# Emerging consensus after Round 2 (orchestrator summary; input to Round 2.5)

Tally rule: an agreement point needs at least 2 of 3 advocates (skill: majority). Unanimous = 3 of 3.

| Point | Emerging outcome | Support | Dissent |
|-------|------------------|---------|---------|
| C-001 (producer pin, spec line 30) | Blocking (Missing); no downgrade path; fix in tests/sweep/test_classify.py: `report_module.to_json(run(sweep_input(now, orca_rows=[orca(outcome=o)]), ctx), ctx, "")`, assert detail.dimensions.lifecycle (settled for succeeded, partial, failed; unknown for none; running for in_progress); replace plan line 66 with "stop and ask" | V1, V2, V3 (unanimous) | none |
| C-002 / X-001 (Task 4 grep acceptance, plan line 85, vs lines 20, 79, 106) | Blocking (Decision) | V2, V3 | V1: Medium |
| C-003 / X-002 (scan() has no rule argument) | Medium | V1, V3 | V2: Note |
| C-004 (Row(...) pointer) | Note | unanimous | none |
| C-005 (no REQ ids in plan) | Note (quality-gates.md:30 gate applies only with an sc:issue:criteria block; none exists) | unanimous | none |
| C-006 (replay prints no unread count; candidate pop is in detect) | Note | unanimous | none |
| C-007 (no type-check step for source.md:33) | Medium (mypy configured pyproject.toml:210, dev extra only, not in make lint, not installed in this worktree) | unanimous | none |
| NEW (ruff 0.17.6 local vs pinned 0.15.20, raised by V3 in Round 2) | Note | V3 only; others silent | none |
| C-008, C-009 | verified_ok | unanimous | none |
| X-003 | No downgrade path (V1 withdrew hedge) | unanimous | none |
| A-002 | ACCEPT (verified by run, fact F1) | unanimous | none |
| A-003 | QUALIFY: Missing rests on the absent step in Task 3 (plan lines 60, 62), not on the fallback clause alone | unanimous | none |
| A-004 | QUALIFY: citations re-read and true; no one ran tests, the replay or a type checker | unanimous | none |
| A-005 | QUALIFY: design deliberately reads two narrow classes of settled rows; guarantee holds only if the exemption keeps exact-equality matching | unanimous | none |
| S-001..S-004 | resolved without dispute | unanimous | none |

Emerging overall verdict: FAIL (C-001 Blocking Missing, C-002 Blocking Decision).

Open items the probe should test, not assume: (a) whether the plan plus the suggested fixes ALONE satisfy source.md lines 29 and 30; (b) the exemption design edges (non-string lifecycle, duplicated or mixed sources, row without a dispatch id, a gone-reason set that is empty); (c) interaction of Part A, Part B and the quiet fingerprint; (d) count items (13 members, 23 rows, STUCK_TICKS 6, HYSTERESIS_S 240).

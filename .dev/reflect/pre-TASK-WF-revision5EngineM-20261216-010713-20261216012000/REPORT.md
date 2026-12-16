# Reflect report (UC-1, pre): revision-5 plan TASK-WF-revision5EngineM-20261216-010713

Mode pre, tier reached 2 (Tier 1 stop forbidden by `coverage_degraded: parsed-sparse`; two reviewers on the panel template `@wonsol`, anthropic-only). Status **partial**: the evidence validator dropped 3 non-blocking citations. Verdict **FAIL**: 3 blocking, 10 Medium, 5 Note findings.

Plan: `.dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-010713/TASK-WF-revision5EngineM-20261216-010713.md`. Source: `.dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-010713/source.md`. Merged card (full text, evidence and fixes of every finding): `adversarial/merged-output.md` in this run folder.

## Coverage

0 parsed requirement ids, 32 inferred rows, all mapped to a task or to the plan's Constraints (`coverage_pct_union` 1.0, `coverage_pct` null). Calibrated confidence of the Tier 1 card 0.61 (blind calibrator, class opus), so Tier 2 ran. Reviewer calibration: card 1 0.84, card 2 0.79.

## Blocking findings (3)

1. **R1-F1, Task 9.** The acceptance bans the phrase "cannot be combined", but `docs/developer-guide/coordinator-standing-interface.md:38` correctly says `--worktree-missing` "cannot be combined with `--worktree-id`". Fix: drop the bare phrase from the check; the ban of `--reuse-session` already covers the longer pinned string.
2. **R2-F1 + R1-F6(a), Task 12.** `docs/testing/release/G08-coordination.md:49` still expects the removed `installed` key and the old exit meaning of `asks net-status`; Task 12 only updates command names. Fix: rewrite G08:49 to the new keys (`engine_module`, `legacy_job`, `enabled`, `last_scan_at`, `lapsed`, optional `problem`) and exit rule (exit 1 for an enabled old job, a scan older than 10 minutes, or no scan recorded), and make the check look for them.
3. **R1-F4(b), Task 8.** `src/superclaude/core/WORKER-CONTRACT.md:165` tells the coordinator to report a lapse when the old job is "missing, disabled" and to run `install-net`; a test pins that clause (`tests/skills/test_worker_contract.py:397`, key kept by `:2258-2268`). Task 8 gives no new lapse meaning, so swapping the command and keeping the clause passes its checks. Fix: state the new lapse and the response to each case, name the `net-status-reads` phrase, and pin the new meaning.

## Medium findings (10), Notes (5)

Medium: R1-F2 (Task 2 omits the test file), R1-F3 (missing dependencies of Tasks 5 and 6), R1-F4(a) (the `_RESTART_RULES` tuple and `ask-safety-net` phrases), R1-F5 and INV-006 (`net-status` exit for an unreadable list and for two jobs of the name), R1-F7 (stale guide lines and one report string), R1-F8 (`run_tick` stub), R1-F9 (a contract test fails from Task 1 until Task 8), INV-015 (one statement of the `net-status` keys and exit rule), INV-004 (order of `retire-net` and the engine build). Notes: R1-F6(b), R1-F10 (open split Medium or Note), R1-F11, INV-007, INV-002.

## Grounding gaps and evidence validation

Evidence validator: 139 citations checked, 136 verified, 3 dropped (`tests/engine/test_runbook.py:28` import claim in R1-F4(a); `tests/engine/test_callsite_inventory.py:338-339` in R1-F3; `sc-implement-protocol/SKILL.md:154` in R1-F9). None of the three changes a finding's grade. Qualification: R1-F7's "no test reads the guides" is slightly overstated (`tests/skills/test_implement_unattended.py:831` lists `docs/user-guide/orchestrator-mode.md` in `_NO_REMOVAL`, a diff check). `citations_inferred` 3. Not checked by the validator: the `git blame` and `git show` claims of INV-007 and INV-004, `worker.py:156`, `ledger.py:514-519`.

## Degraded components

`executor-class-unresolved`, `panel-resolved-2-of-3` (anthropic-only run resolves two reviewers), identity mismatch suspected for reviewer 2 (self-reported GPT-5.5 against the haiku pin).

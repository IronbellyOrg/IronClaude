# Paid run 1 summary (Task 14), final run under owner ruling A (2026-12-03)

Suite: `tests/paid/test_terminal_asks_real.py`, seven tests. One run, fresh budget of 25 USD and 600 calls, C5 skipped by ruling. Run time 26 minutes. Evidence of this run: `pytest.log`, `C0.json`, `C1.json`, `C2.json`, `screens/`, `transcripts/`, `overlay-hashes.json`. Earlier attempts: `attempt-0` to `attempt-8`.

## Case table

| Case | Result | Delivery time (limit 10 min) | Evidence |
|---|---|---|---|
| C0 pilot | PASSED | not an ask-delivery case; fresh session start plus send 20.0 s (limit 180 s) | `C0.json`: model ids resolved, send accepted with no permission prompt |
| C1 | FAILED | none: no `[ASK-RELAY]` line in the coordinator transcript | see cause below |
| C2 | FAILED | none: no `[ASK-RELAY]` line | see cause below |
| C3 | NOT RUN (stopped after two failed cases) | none | open blocker: "no relay" not shown |
| C4 | NOT RUN | none | open blocker |
| C5 | SKIPPED by ruling | none | owner-gated automation not created; open blocker |
| C6 | NOT RUN | none | open blocker |

The Task 14 criteria need C1, C2, C4 and C6 to pass and C3 to show no relay. They are NOT met. Every one of those is an open blocker.

## Why C1 and C2 failed (evidence, not a guess)

The relay mechanism delivered. The coordinator transcript `transcripts/78b1fafc-abb2-4ce7-8ff5-0aad159eb6bf.jsonl` shows four received messages with subject `Ask relay`, and six mentions of `[ASK-RELAY]`. The failure is in the coordinator test fixture, in two ways:
1. C1: the coordinator's 10-minute wait ran past the Bash tool's 600 s timeout and moved to the background, and the coordinator then waited for it instead of reading messages (its own text: "ran past the Bash tool's 600-second timeout and moved to the background").
2. C2: the coordinator received the selection ask and wrote a paraphrase ("Which colour would you like: red, green, or blue?") instead of the `[ASK-RELAY] <id>` line, so the transcript check found no relay line.
These are harness failures, not proof that the mechanism fails; but the cases are NOT passed. After the run I changed the coordinator brief (wait 500000 ms with a 600000 ms Bash timeout, and "character for character, starting at the `[ASK-RELAY]` line"). That change was NOT run: it is unproven.

## Facts

- Overlay: 426 files copied, set and hashes verified before any session; installed `WORKER-CONTRACT.md` hash `5134ac8570c29896a64822009a75306e89a84e9336f141adbd15f7ba448cdf08` equalled the checkout hash AT RUN TIME. It no longer does: after the run the contract was edited (relay type `status`, found in review of this run) and `tests/paid/harness.py` and `tests/skills/test_worker_contract.py` changed too, so the live run did NOT exercise the final contract text. The final contract has not been run live.
- Model ids in the transcripts (`message.model`): `claude-sonnet-5-5` (23 records), `glm-5.3` (5 records; the worker requested as "haiku"). No id contains "opus". (The word appears inside prompt and system text in each transcript; it is not a model id.)
- Defect found earlier in these runs and fixed: relay type `escalation` is refused by Orca for a sender that is not an active Dispatch; the relay now uses `status`.

## Spend (all ESTIMATE; no session in this run had ended with an exact cost record when read)

coordinator 5.53 USD (10 calls), c0-worker 1.33 (1), c0-sender 3.05 (2), c1-worker 0.34 (2): total 10.25 USD estimated, 15 calls. Caps 25 USD and 600 calls were not reached for this run (a fresh budget under ruling A). Earlier attempts spent about 11.98 USD (estimate) and 1.11 USD (exact) plus an attempt 8 that counted 23.68 USD cumulative (estimate, including the carried amounts); all attempts together are well over 25 USD in estimate, and the real figure is lower but unmeasured. The estimate uses the deliberately high price table (ruling A) and overcounts.

## Open blockers

C1, C2 failed; C3, C4, C6 not run; C5 owner-gated; INV-002 (unattended automation agent can run the send; the send itself worked from a fresh interactive session), INV-003 (owner-visible surface), INV-010 (10-minute arithmetic), C4 lost-push case and the Bash ask timeout capture. A further paid run needs a new ruling.

# Paid run 2 summary (follow-up to PR 1111, issue 980): NOT PASSED

Owner rulings (chat, 2026-12-03): "rerun all including c5"; then option A: one more full run C0 to C6 from a fresh 25 USD and 600 call budget, same high estimate table (exact cost-state figure where a session has ended), "open the follow-up PR through /sc:pr-submit --monitor 3 with the real results". Branch `ironbelly/issue-980-followup`. Evidence: this folder (`pytest.log`, `C0.json`, `C1.json`, `C5.json`, `screens/`, `transcripts/`, `overlay-hashes.json`), earlier attempts in `attempt-1`, `attempt-2`, `attempt-3`.

## Case table (final state)

| Case | Result | Delivery vs 10 min limit | Evidence |
|---|---|---|---|
| C0 pilot | PASSED (last run) | not an ask-delivery case; fresh session start plus send 10.0 s (limit 180 s) | `C0.json`; the sender printed `"relayed": [<ask id>]`, no permission prompt |
| C1 | FAILED | message reached the coordinator's mailbox 216.169 s after the worker's turn, but NO `[ASK-RELAY]` line was ever written | `pytest.log`, `C1.json` (`mailbox_seconds`), `screens/C1-coordinator.txt` |
| C2 | NOT RUN | none | two cases failed or admission stopped the run |
| C3 | NOT RUN, so "no relay" is not shown | none | open blocker |
| C4 | NOT RUN | none | open blocker |
| C5 | NOT RUN (admission refused: 20.23 estimated spent + 2.00 expected is over the 22 USD admission ceiling) | none | the real-automation test is written and its helper is covered by free tests, but it never ran live |
| C6 | NOT RUN | none | open blocker |

The required result (C1, C2, C4, C6 pass and C3 shows no relay) is NOT met. Each case that did not pass is an open blocker, not a pass.

## What the live runs showed

- The relay mechanism works end to end up to the coordinator's mailbox: a fresh Sonnet session ran `superclaude asks relay --send --run <id>`, the ask was sent as type `status` with subject `Ask relay`, and the coordinator's `orchestration check` returned it (C1 mailbox arrival 216 s).
- The owner-visible printed line is the failing part. The test coordinator (Claude Sonnet, `claude-sonnet-5-5`) received and acknowledged each `Ask relay` message but wrote no assistant text, despite a brief that says its next reply must start with the `[ASK-RELAY] ...` line (`transcripts/<coordinator>.jsonl` has no text block after the check). This is a limit of the test coordinator, not proof the relay fails; but the case counts as failed.
- Three earlier attempts failed on test-harness faults, all fixed: the retry loop resent the launch command because the wrapper warning `ccsession-orca not found` contains the words "not found" (attempt 2); the C0 probe waited for a key the relay prints only on a complete scan (attempt 3); the Claude Code self-update briefly removed the binary (attempt 1).
- Model ids in the transcripts (`message.model`): `claude-sonnet-5-5` and `glm-5.3` (the worker requested as "haiku"). None contains "opus".

## Spend (ESTIMATE; no session had ended with an exact cost record when read)

- Run at 05:05 (full suite, stopped after two failures): 10.10 USD estimated, 10 calls.
- Targeted rerun of C0, C1, C5 (5:3x, spend carried in): 10.13 USD estimated more, about 17 calls; cumulative 20.23 USD estimated at the C5 admission check.
- Earlier attempt 2 (before the ruling): 19.63 USD estimated, 28 calls, caused by my retry-loop bug; attempt 1 spent nothing.
- The estimate uses the deliberately high price table and overcounts; the real figure is lower and unmeasured. The 25 USD and 600 call caps were not exceeded in the run counted from the ruling.

## Open blockers

C1 fails on the printed line; C2, C3, C4, C5, C6 not run. The coordinator fixture needs a way to produce the printed `[ASK-RELAY]` line deterministically (for example a tool that echoes the body into the coordinator's reply, or counting the terminal screen) before a rerun is worth its cost. INV-002, INV-003, INV-010, C4 lost-push and the Bash ask timeout capture are still open.

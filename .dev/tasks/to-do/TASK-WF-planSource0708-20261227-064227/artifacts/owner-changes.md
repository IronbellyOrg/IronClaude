# Changes to the approved plan after its approval, 2026-12-27

## In plain words

Background: the owner ordered the open questions decided by `/sc:decide` (chat, 2026-12-27, quoted by the coordinator): "have that agent invoke /sc:decide to make the decisions". The coordinator passed on the result in message msg_a7151d35c077.
What each answer does: No answer needed.
Risks: the plan file still names the old limit and the old reader seat; it is not edited, because its sha256 is pinned in the ledger.

## Changes

1. The limit of counted lines is 2,200, not 2,000 (result `.dev/decide/20261227T062024Z-1674-owner-queue/result.json`, question q10, option "Raise the limit to 2,200 and build Task 5."). Stop and report again if the count nears 2,200.
2. The second reader seat is Qwen 4 Max (`decide-seat-qwen4-max`), not Grok 4.7 (same file, question q11). Changed before any freeze or trial: `pass-rule.json` (model name `qwen4-max`, to be confirmed by the trial under reading R5), `freeze.py` and the matching tests. `PLAN.md` (Task 6) names the new seat.
3. Consequence for Task 5: `steps.py` holds both halves and has 272 lines, over the plan aim of 160 and over the Task 5 criterion "steps.py has at most 160 lines and the counted total is at most 2,000". The result above raised the total limit; it does not name the 160-line aim.

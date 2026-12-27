# Changes the plan needs after two orders given during its execution

## In plain words

Background: the owner ordered the open questions decided by `/sc:decide` (chat, 2026-12-27), and the coordinator then ordered "one size-only plan revision that restates the steps.py target to its built size (273 lines) under the 2,200 total" (message msg_369bec538618).
What each answer does: No answer needed.
Risks: the plan would otherwise name a limit and a reader model that no longer hold, and Task 5 could not pass.

## Findings

R1. Blocking (Decision): the size figures are out of date. The limit of counted lines is now 2,200, not 2,000 (result `.dev/decide/20261227T062024Z-1674-owner-queue/result.json`, question q10). The coordinator ordered the `steps.py` target restated to its built size, 273 lines. Affected: the size line of the Constraints (the 2,000 limit, the "360 in all" share, the `steps.py` aim of 160 and the fall-back sentences that depend on those aims), the Task 5 criterion "`steps.py` has at most 160 lines and the counted total is at most 2,000", and every other "at most 2,000" or "pass 2,000" in Tasks 8 and 9. Required text: limit 2,200; `steps.py` target 273 lines (its built size); the aims of `freeze.py` (180) and of the already counted files (20 net) stay; stop and tell the coordinator before the total passes 2,200. Change no other requirement.

R2. Blocking (Decision): the second reader seat is now Qwen 4 Max, helper `decide-seat-qwen4-max`, model name `qwen4-max`, not Grok 4.7 (same result file, question q11; its rationale says the plan "need[s] the same note"). Affected: the "Model seats" line of the Constraints and any other line of the plan that names Grok or `decide-seat-grok-4-7`. Replace the name only.

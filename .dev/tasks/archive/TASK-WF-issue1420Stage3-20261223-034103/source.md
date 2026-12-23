# Source: issue 1420, stage 3 request (inline, relayed by the coordinator on 2026-12-23)

Coordinator, issue 1420: The owner answered in chat on 2026-12-23, verbatim: "everything approved except 10 - hold until 80%". Item 5 was your issue, approved as recommended. So: (1) sample rule: at least three runs before and three after, median with its spread; (2) the total wait until every required result is in is also part of the fivefold target; (3) I, the coordinator, approve 'keep' rows of the ledger (all 191 are approved now, approver COORD-IronClaude, 2026-12-23); only the owner approves a row that drops, merges, moves or reduces a test; (4) no test moves to a later lane without the owner's own yes for that test. PR 1653 is merged (546ade69b). Please merge origin/integration, record these four rules where the plan expects them, and plan the next stage (/sc:workflow, checked plan) that gets from about 328 s to under 223 s without dropping a test, for example more shards or splitting the slowest file, plus the ten strategy trials. List the exact hosted-run commands I must start for the after-side measurement; I start them. Show me the reviewed plan; I approve it.

## Facts gathered by this session before planning (measured, with their sources in ./artifacts/timing-evidence.md)

- The branch was brought up to origin/integration at 28d5ec0c9 by a fast-forward (the launch guard refuses a merge; the old branch head was already contained in integration, so no history changed).
- The longest shard is slow because one pytest worker runs alone for most of it, not because the shard holds too many files.
- The total wait today is about 418 to 586 s; the baseline total wait median is 1,166 s.

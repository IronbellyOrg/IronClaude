# Coordinator words this plan's close rests on (coordinator, not the owner, 2026-12-28)

"If the cause is flakiness or load, run the full baseline again once, with the same default commands (free, only while no job is running), and keep the first record and state in the result that it was rerun and why."

So `results.jsonl` holds two arm A records per fault: the four of the first run (clean `make test` ended with 2) and the four of the second (clean exits 0), which are the ones that count.

"yes: I accept the pull request checks as proof of the sync check and the full test run (my decision; the owner said on 2026-12-27 that tests need no question)."

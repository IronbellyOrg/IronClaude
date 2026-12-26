14f75fc66b7688feaac05ca89ad11f6812aa842e
A1 r1-1 F17.2 note src/superclaude/cli/review/handoff_cmd.py:1588 ac=scope n,n,n,n round close is not idempotent once the state is saved.
A1 r1-1 F17.3 note src/superclaude/cli/review/handoff_cmd.py:1570 ac=scope n,n,n,n round open evidence lists frozen.jsonl and the draft only; facts.json and the summaries are not named (MR:159).
A1 r1-1 F17.4 note src/superclaude/cli/review/handoff/accept.py:142 ac=scope n,n,n,n the docstring "draft-2 is never late" is stale.
A1 r1-1 F17.8 note tests/review/test_review_handoff_round.py:368 ac=T17.AC2 n,n,n,n observed: an insertion right after the anchored line moves the finding to resolved_check; two bullets farther down leaves it open and the run ends DEGRADED. The Task 28 reviewer brief must ask omission findings to anchor next to where the item belongs; the PQ-2 answer goes back to the owner.
A1 r1-1 F17.9 note src/superclaude/cli/review/handoff_cmd.py:1500 ac=scope n,n,n,n for Task 27: a round open or assemble that hits a run limit prints no agents and state=degraded, so the skill goes straight to publish.
A2 r2-2 F17.7 minor src/superclaude/cli/review/handoff_cmd.py:1592 ac=scope n,n,n,n a second round close after a successful one exits 2; source.md:399 says round close is safe to repeat.

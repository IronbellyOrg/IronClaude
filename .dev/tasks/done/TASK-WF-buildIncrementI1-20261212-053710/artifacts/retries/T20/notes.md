dee51d8148d43f3a9f87f318489dad4dae6fa76b
A1 r1-1 F1.6 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:190 ac=scope n,n,n,n the full read is written as .json beside the .tsv; REQ and design say .md
A1 r1-1 F1.7 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:73 ac=scope n,n,n,n when the planned key set grows between two reads, each new key is reported as drift against the earlier projection
A2 r2-1 note: the label-cap rule (a story deferred by the trigger-label cap is manual) is not applied in route_of; nothing in the skill implements the cap yet
A3 r3-1 F3.1 medium src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:195 ac=scope n,n,n,n the first live read creates live/plan-facts.tsv, an input of wave 5, so wave 5 reads as stale once even with no drift
A3 r3-1 F3.2 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:934 ac=scope n,n,n,n --require-fresh is not in the design's live row; it is the producer of E-ITER-LIVE-STALE

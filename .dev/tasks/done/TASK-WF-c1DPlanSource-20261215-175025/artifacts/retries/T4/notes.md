d849b0c199616381fcc9702d2e6054240d3848e8
A3 r3-1 F3.1 note .dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:9 ac=T4.AC1 n,n,n,n row R1 cites iterclick.py:1005-1008 for what a stop writes; the write_result call is at line 1009 (lines 1008-1011 hold the write and the contract)
superseded A2 r2-1 F2.3 minor .dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:3 ac=T4.AC1 n,n,n,n say "the C-0 write half and S5 to S8", not "the C-0 probe" (def probe at iterclick.py:600 is built)
superseded A2 r2-1 F2.4 minor .dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:9 ac=T4.AC1 n,n,n,n "after the time shown" holds for _as_stop (iterclick.py:801-802); _stop_for (331-336, used by the probe reads) builds a stop without retry_after
superseded A2 r2-1 F2.5 minor .dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:21 ac=T4.AC1 n,n,n,n add design lines 838 and 783 to the DELETE "nothing is sent" row
superseded A2 r2-2 F2.7 minor .dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:9 ac=T4.AC1 n,n,n,n "every raise of rate_limited" should read "every reachable raise": clickup_api.py:203 is pragma: no cover and unreachable

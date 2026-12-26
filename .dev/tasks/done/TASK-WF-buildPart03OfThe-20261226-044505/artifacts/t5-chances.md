argv: uv run python .dev/eval-workspaces/exp-subtract-first/run.py chances
exit code: 0
result: pass
complete: yes
summary: kind=command kept=5 of=5 truncated=no
raw: .dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/t5-chances-20261226T061445Z-86c1ec26.log sha256=86c1ec26f461a8ac48cd65e12ee1780be8bd00f36d19649d70b37cb5f239309e bytes=620 lines=5 redactions=0
@@ raw 1-5 sha256=86c1ec26f461a8ac48cd65e12ee1780be8bd00f36d19649d70b37cb5f239309e
A truly better side B passes in 40.4% of the runs when the pairs are independent, in 32.3% when the two pairs of a case are linked.
A truly equal side B passes in 0.5% of the runs when the pairs are independent, in 0.9% when the two pairs of a case are linked.
runs 200000, seed 1670
Scenario values (assumed, not measured): accept 0.75, better_cut 0.3, cut_spread 0.35, better_tokens 0.95, token_spread 0.2, link 0.5
Limits: the figures hold only for the assumed values; left-out pairs and the stop are not simulated. The two pairs of one case are not independent, so 24 pairs are less evidence than 24 separate cases.

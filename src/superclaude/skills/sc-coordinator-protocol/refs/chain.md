# Wave 4: Hand the worker its chain

Scaffolding: this file is a placeholder. The wave body was moved out of issue 716: its first version is owned by issue 1158 and its full design by issue 1159.

Purpose: give the worker the ordered commands it runs, built from the coordinator's own template, naming the filed plan. The chain is the ordered commands handed to one worker: the plan stage of a claim with no tasklist is chosen under standing order O6, and the risk-based merge order of standing order O5 is not part of the chain.
Commands: `superclaude coordinator plan-check` (built; the coordinator runs it from its own checkout and the worker never runs it, so it is not part of the chain; it checks the plan's review, not the form of the plan).
Template: none
Ends when: the worker holds a chain that names the filed plan and nothing else.

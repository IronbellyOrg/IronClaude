# Pre-push check not built (issue 1147, Task 15)

Task 14 returned `not feasible` (`./pre-push-spike.md`), so this task changes no file under `src/superclaude/hooks/` or `plugins/superclaude/hooks/`. The hook stays at version 2: the ordinary-actor exit (line 188) and the protected-ref refusal behave as before.

## Reason

- The hook never calls git, so it cannot compute which packages a push touches. A bash check can only scan every live package, and it then refuses pushes the gate allows: a failed package already merged to the base would block every later push from every branch (spike fixture A16, `./pre-push-spike-run.txt`).
- The hook checks only governed or unknown actors, and only for pushes to main, master or integration. A feature-branch push, and any push by an `ordinary` actor (Monitor and `setsid` children included; design LIM-1, LIM-2), is never checked.
- A template byte change makes every claimed repository's hook read `conflict` (reason `stale`) until re-claimed (design LIM-17), a cost not justified by a check this weak.

## Layers that remain

- The plan gate command (`remediate.py gate`), run from the launch-prompt submit block before the worker's push (prose the agent runs).
- Wave 0 of `/sc:pr-submit`, before `gh pr create` and before a `--pr <N>` attach (prose the agent runs).
- The `publish-ok` record, written only by the coordinator-only verb, bound to the head, with the guard (version 4) blocking an agent from typing that verb.
- The `WORKER-CONTRACT.md` text that conditions publication on the gate or the record.

All of these except the guard rule depend on the agent running them: the gate stops inadvertent publication, not a determined agent, as the plan already states.

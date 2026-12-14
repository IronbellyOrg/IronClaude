New work was described with `/sc:issue --create` that duplicates this issue: tracking the switch of the worker Stop guard from log to enforce mode, and checking that settled and fenced workers are allowed in enforce.

What the new description adds:

- Issue 1305 (closed by pull request 1312 on 2026-12-11) built the block path dormant and its Done-when says the enforce flip itself is not part of that issue. The 24-hour log trial, the owner's flip to `enforce` and a live check afterwards are described only in `.dev/issues/1305/rollout.md`. No open issue tracks them.
- Issue 1305's Done-when lists settled and fenced workers as allowed in `enforce`, but the description of pull request 1312 names only errors, closed or missing rows, repeated Stop calls, subagents and mode `off`, and the hook logs the settled, fenced and pending-ask signals as unknown. Whether a fenced worker with an open dispatch row is blocked is unverified (the block tests were not read).
- The owner ruled on 2026-12-11 that no S6 handoff detection is built and a worker told to stop may be blocked up to the cap of 2 per dispatch. The enforce flip needs the owner's typed go.

What this issue already covers:

It asks for a live log-only-then-enforce run, the kill switch and the settled and consumer-fenced allowances. It was closed as a duplicate of issue 1305, which shipped the dormant block path but left the switch-on untracked.

Source: /sc:issue --create 940513fc180366a7

<!-- sc:issue:create-related -->

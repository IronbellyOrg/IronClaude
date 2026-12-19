# Draft notes

## New material

- Linux version and checkout commit come from the session environment and session git context, read 2026-12-15; the installed Coder script version is not known.
- The other workspace was inaccessible for an independent reproduction; the IronClaude observations and recorded warning are in `.dev/troubleshoot/deployment-multiple-coordinator-sessions-after-restart-20261215140943/tier1-observation.md:3,21-50,68-70`.
- Severity high, blast radius and High priority are assessments based on the reported coordinator failure and `/usr/local/bin/coordinator-ensure:159-163`; priority uses the documented-duty-fails trigger.
- `/usr/local/bin/coordinator-ensure:64-65,117-155` confirms connected-terminal counting, the default grace period, the warning and fresh launch; `src/superclaude/cli/asks/net.py:17-24,31-54` confirms five-minute scheduling and fresh-session creation.
- `src/superclaude/core/WORKER-CONTRACT.md:97-104,154-158` states the one-run, restart rebind and recurring ask-net rules.
- The inferred cause combines the launcher's connected-terminal check with the separate fresh-session automation; exact restore ordering is unverified.
- Codegraph CLI status was fresh at 2026-12-15T14:51:22Z; its MCP lookup tools and Auggie were unavailable, so the pass used Read, Grep and Glob.
- Related issue judgement returned no related rulings, per `related-issues.md:9-15`; the description's named IronClaude issues remain context with states unverified.
- Proposed scope, ordered design and implementation steps, stop conditions, rollback, tests and regression checks derive from the quick codebase pass, the issue template and `refs/create.md:78-97`.
- Assumption: the IronClaude changes and tests will require approximately 800 changed lines, with exact paths and size established by planning.
- Assumption: a fake Orca runner can exercise recovery and repeated automation behavior without restarting a real workspace.
- Assumption: exact read-only commands to verify the real workspace restart and run ownership will be selected and verified during design.

## Contradictions

None

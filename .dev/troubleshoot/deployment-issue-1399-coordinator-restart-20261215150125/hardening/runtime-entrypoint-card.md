# HC1 Runtime-Entrypoint Card

Status: **N/A with rationale** (the proof is planned, not executed): the fix is a proposal, so no fix-applied run can exist, the only real-boundary check is a real restart of the owner's workspace, and the owner's rule is that restarts happen only once all work is done (memory: orca-restart-only-when-all-work-done.md, "We restart once all work is done"). The mandatory runtime probe is therefore absent: `waiver_status` is latched.

| Field | Value |
|---|---|
| producer | Orca's saved tabs and agent-resume records replayed after a restart (runtime, no code line here), plus the cron and boot runs of `/usr/local/bin/coordinator-ensure` (`/usr/local/bin/aidev-startup:191, :198`) |
| transformers | the script (`:53-59` lists, `:65` count, `:117-157` decision) then the new verb (planned) then the script's `case` on the answer |
| consumer_or_evaluator | `orca agent launch` at `:155` (creates a session) and Orca's own restore (re-opens saved tabs) |
| boundary_crossed | CLI/subprocess plus persisted state (real restart of the workspace) |
| replay_command | on a disposable workspace (never the owner's, without the owner's go): restart the workspace; at each 5-minute tick record the verb's answer and the Coordinator worktree's terminal list; after the restart compare the sessions; acceptance run on the owner's workspace: restart and check session 2471fb62 is the one connected coordinator |
| production_boundary_reach_proof | the run goes through cron and the boot entry (`aidev-startup:191, :198`), the real script and the real Orca; a fake Orca does not satisfy this card |
| forbidden_interpretation | "a launch with a prompt reopens the saved session" (disproved by source: ccsession-orca:164-190, and by the observed new session 2471fb62); "no connected terminal means no coordinator exists" (wrong after a restart: saved tabs exist but are not connected) |
| negative_witness_command / negative_witness_result | the current script on the same disposable restart: expected to launch a new session after the 600 s grace (the 2026-12-13T20:40:02Z launch is a captured pre-fix replay, see accepted substitute); result: not re-run |
| positive_witness_command / positive_witness_result | the fixed script on the same restart: expected `wait` or `keep`, no launch; result: not run (no fixed script exists) |
| accepted_substitute_rationale | for the negative witness only: captured pre-fix replay (coordinator-ensure.log lines 351-373, tier1-observation O4 and O10) is acceptable because it records the real boundary (real Orca, real cron, a real restart on 2026-12-13T20:25Z). There is no substitute for the positive witness: it needs the fix and a real restart |

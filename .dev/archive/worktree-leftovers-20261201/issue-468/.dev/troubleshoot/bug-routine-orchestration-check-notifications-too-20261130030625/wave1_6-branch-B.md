# Wave 1.6 branch B (log-config inspection), persisted by the parent from the returned data

degraded: false (reachability_verdicts empty: no Branch A logger hit exists to rate)

| config | type | effective value | location |
|---|---|---|---|
| ORCA_E2E_ORCHESTRATION_POINTER_ENTER_DELAY_MS | env_var | default 500 ms; accepts 1-60000, else 500 | /home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-pointer-delivery.ts:21-28 (used at 105, 155) |
| orchestrationHeartbeatsEnabled | Orca global setting | default true; false = workers told not to send heartbeats | /home/coder/workspaces/IronOrca/src/shared/orchestration-heartbeat.ts:37-39; default-global-settings.ts:155; settings UI OrchestrationHeartbeatSetting.tsx:25,34 |
| orchestrationHeartbeatIntervalMinutes | Orca global setting | default 5; range 1-60 | orchestration-heartbeat.ts:10-12,15-31; default-global-settings.ts:156 |

Operator controls: heartbeat interval can be raised up to 60 minutes (a 12x reduction from the default 5) or heartbeats switched off, only in the Orca settings UI; both change how often workers are told to send heartbeats, not how heartbeat pointers are delivered. No per-type pointer suppression, no hold/park switch, no log-level or tracing env var found in IronOrca/src/main/runtime. Dropping `heartbeat` from the coordinator `--types` list: effect on pointers not checked by the branch.

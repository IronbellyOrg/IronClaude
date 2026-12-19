# Wave 1.5 branch B (architectural docs), persisted by the parent from the returned data

| doc_path | currency_verdict | reason |
|---|---|---|
| docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md | unknown | header line 10 `updated_date: "2026-11-12"`, line 6 `status: "Draft"`; it cites a 327-line contract re-read 2026-11-12, while the contract was changed by commit 92337992f on 2026-11-29T22:01:47Z (git log), so line citations are unchecked. Lines 586 and 798 show the wait `check --wait --types <9 types> --timeout-ms 300000`; line 868 lists the open point on `--wait` without `--types`. |
| .dev/brainstorms/20261107-190223-orchestrator-v2-worker-liveness/adversarial/merged-output.md | stale | brainstorm output dated 2026-11-07, not a normative spec. FR-011 (line 323) mandates all 9 types incl. heartbeat; line 328: heartbeat wakes are intended, may be batch-processed without a sweep, "may not filter them out of the wake set". Whether adopted into the contract: the contract's line 104 matches FR-011. |
| docs/designs/issue-pipeline-fu1.md | unknown | loose grep hit only; not read; probably unrelated |

Constraints these docs impose: the wait lists all 9 types incl. heartbeat (FR-011); each batch is handled message by message with a run-notes line before `--ack` (FR-012); heartbeat is never a stall proof; neither doc mentions pointer nudges, heartbeat-only coalescing or a decision ledger. Dropping `heartbeat` from `--types` contradicts FR-011 and needs a contract amendment.

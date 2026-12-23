# Allowed-files eval results

| Model | Cases valid | INVALID | Files missed | Files wrongly added | Recall | Copy + byte-copy-pin recall | Total cost (USD) | Median seconds per case |
|---|---|---|---|---|---|---|---|---|
| claude-gw-gpt-6.1-terra | 7/7 | 0 | touched:11, copy:2, byte-copy-pin:3, wording-pin-test:12, wording-pin-doc:16 | touched:3, byte-copy-pin:1, wording-pin-doc:7 | 0.75 | 0.84 | 0.6917 | 59.2 |
| claude-gw-gpt-6.1-sol | 7/7 | 0 | touched:6, wording-pin-test:8, wording-pin-doc:12 | touched:9, copy:3, byte-copy-pin:5, wording-pin-test:9, wording-pin-doc:7 | 0.85 | 1.00 | 5.6273 | 200.2 |
| claude-gw-glm-5.4 | 4/7 | 3 (unserved:3) | touched:29, copy:1, byte-copy-pin:1, wording-pin-test:7, wording-pin-doc:2 | copy:3, byte-copy-pin:2, wording-pin-test:13, wording-pin-doc:10 | 0.62 | 0.90 | 6.3972 | 1001.8 |
| claude-gw-qwen4-max | 7/7 | 0 | touched:2, wording-pin-test:8, wording-pin-doc:9 | touched:12, copy:4, byte-copy-pin:4, wording-pin-test:11, wording-pin-doc:3 | 0.89 | 1.00 | 3.3100 | 544.7 |
| claude-gw-muse-wonder-1.0 | 7/7 | 0 | touched:9, copy:5, byte-copy-pin:2, wording-pin-test:11, wording-pin-doc:18 | touched:3, copy:2, byte-copy-pin:2, wording-pin-test:3, wording-pin-doc:5 | 0.75 | 0.78 | 0.0000 | 64.5 |
| claude-gw-gpt-6-luna | 7/7 | 0 | touched:12, copy:4, byte-copy-pin:4, wording-pin-test:18, wording-pin-doc:26 | touched:2, wording-pin-test:2, wording-pin-doc:1 | 0.64 | 0.75 | 0.0812 | 70.7 |
| claude-gw-muse-ember-1.1 | 7/7 | 0 | touched:8, copy:4, byte-copy-pin:2, wording-pin-test:10, wording-pin-doc:14 | touched:7, copy:5, wording-pin-test:4, wording-pin-doc:2 | 0.79 | 0.81 | 0.0742 | 48.9 |
| claude-gw-grok-4.7 | 7/7 | 0 | touched:11, copy:3, byte-copy-pin:2, wording-pin-test:11, wording-pin-doc:15 | touched:1, byte-copy-pin:3, wording-pin-test:3, wording-pin-doc:4 | 0.77 | 0.84 | 12.5262 | 257.9 |

Models that ran with every case valid (7): claude-gw-gpt-6.1-terra, claude-gw-gpt-6.1-sol, claude-gw-qwen4-max, claude-gw-muse-wonder-1.0, claude-gw-gpt-6-luna, claude-gw-muse-ember-1.1, claude-gw-grok-4.7.
Refused or unserved: claude-gw-glm-5.4 (unserved:3).
Gold model: claude-gw-tier1a (expected native model claude-opus-5-5).
Cases (7): 1454, 1301, 1319, 1276, 1270, 1452, 1436.

Known limit: the eval runs each model as a headless main session that holds Read, Grep and Glob; in production the finder runs as an agent-file subagent with another system prompt and hooks, so cost, time and accuracy may differ there.

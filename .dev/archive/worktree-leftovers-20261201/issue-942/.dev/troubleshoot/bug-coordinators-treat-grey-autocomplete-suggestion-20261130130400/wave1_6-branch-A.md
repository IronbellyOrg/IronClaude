# Wave 1.6 Branch A (log-call inspection), persisted by the parent on receipt (condensed; worker JSON had 15 hits)

degraded: true. All captured_bytes: null (unobserved). Paths under /home/coder/workspaces/worktrees/IronClaude/issue-942/.

| file:line | call_type | richness | distance to symptom |
|---|---|---|---|
| src/superclaude/core/WORKER-CONTRACT.md:107 | contract-described run-note write: "one run-notes line per message ID before it sends --ack" | low; no hold reason required | near |
| WORKER-CONTRACT.md:155 | L1 probe definition: "a screen read" | none; probe result not required to be recorded | direct |
| WORKER-CONTRACT.md:124 | S3 classification rule: "the screen shows an empty prompt" | none; "empty prompt" is undefined; nothing separates grey placeholder text from typed text (line 127 only names `Autocompact is thrashing`) | direct |
| WORKER-CONTRACT.md:139-140 | A3 gate; A4 L5 report carries "the probe results" (no field named) | medium | direct |
| WORKER-CONTRACT.md:165 | nudge "receipt logged" | low; sends only, holds not recorded | medium |
| WORKER-CONTRACT.md:177 | S12 durable record: identity, evidence times, send intent, allowance, receipt | high, S12 path only | medium |
| WORKER-CONTRACT.md:113, :100 | heartbeat record (3 fields), thresholds in run notes | low | medium / far |
| src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1607-1620 | `behind_ccsession`: `orca terminal read --screen --json`, keeps only `tail`, returns bool; drops `draft`; a failed read becomes None with no log | none | far (launch-time shim check, not input-box emptiness) |
| orca_worktree.py:1852 | warning note W-LAUNCH-NOT-CCSESSION | low | far |
| orca_worktree.py:155, :175 | silent exception conversion in run() and parse_json | minimal / none | far |
| src/superclaude/cli/sweep/commands.py:293 and probes.py:344-419, :521-587 | stage-prefixed stderr; subprocess failures into the report; agentWait / terminal_state fields only (no screen, tail or draft) | minimal | far |

Worker conclusion: no code-level signal exists for the coordinator's prompt-classification decision. Nothing in src/superclaude/cli/sweep/*.py reads `orca terminal read --screen` or the `tail`/`draft` fields; no logger is configured in scope; the contract requires a run-notes line per message ID (:107) and a receipt for sends, so the model's reading of the input box is unrecorded.

Not read in full: WORKER-CONTRACT.md long lines 15, 42, 46, 251, 263, 307, 320-324 (grep omitted them); sweep rows were grep-matched only.

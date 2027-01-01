---
assertion: A11
domain: nonio
polarity: pos
expected_flags: [fix_layer_incomplete]
reasons: [approval-record]
---
--- file: REPORT.md ---
# Troubleshoot Report

**Status**: success

## Diagnosis

**Root cause**: the launcher never checks that its helpers ran

## Evidence

- E1 `launch.sh:4` — `run_headless "$task"`
- E2 Command: `grep -c helper launch.sh` → 0

## Fix Layer

| Control | Kind | Location | Enforced? | Defect |
|---|---|---|---|---|
| launcher script | script | launch.sh | no | missing check |

| Option | Layer | Covers observed case | Compatibility | Effects | Needs |
|---|---|---|---|---|---|
| F1: add a stop hook that refuses an early stop | enforced | yes (E1) | compatible | refuses the early stop | approval (new control) |
| F3: add a pre-run gate to the launcher | enforced | yes (E1) | compatible | refuses a bad start | approval (new control) |
| F2: tell the agent to wait for its helpers | instruction | partly (E2): nothing enforces it | compatible | wording only | none |

Fix layer pick: enforced
Fix layer reason: the launcher already checks its input
Defective existing control: launcher script
New control proposed: yes
Approval: granted
Fallback without approval: F2: tell the agent to wait for its helpers (E2)

## Proposed Fix

Add a stop hook that refuses an early stop.

**Apply with**: `/sc:troubleshoot --fix ...`

## Next Steps

Approval recorded for the stop hook; nothing is built yet.
--- file: fix-layer.md ---
# Fix layer
## Search status
code-commands-scripts: searched
hooks: searched
settings-env: searched
platform-features: searched
## Controls
| Control | Kind | Location | Enforced? | Defect |
|---|---|---|---|---|
| launcher script | script | launch.sh | no | missing check |
omitted: none
## Named fixes
| Id | Change | Layer | New control | Picked | Covers | Source |
|---|---|---|---|---|---|---|
| F1 | add a stop hook that refuses an early stop | enforced | yes | no | yes (E1) | tier1 |
| F3 | add a pre-run gate to the launcher | enforced | yes | yes | yes (E1) | tier1 |
| F2 | tell the agent to wait for its helpers | instruction | no | no | partly (E2): nothing enforces it | tier1 |
## Approval record
proposal: add a stop hook that refuses an early stop | refuses the early stop | launch.sh | launch.sh
answer: granted
words: "yes"
channel: chat
at: 2026-01-05T10:00:00Z

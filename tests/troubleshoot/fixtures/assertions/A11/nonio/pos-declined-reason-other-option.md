---
assertion: A11
domain: nonio
polarity: pos
expected_flags: [fix_layer_incomplete]
reasons: [phrase]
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
| F2: tell the agent to wait for its helpers | instruction | yes (E2) | compatible | wording only | none |

Fix layer pick: instruction-only
Fix layer reason: deterministic option declined by the user: add a pre-run gate to the launcher
Defective existing control: launcher script
New control proposed: yes
Approval: declined
Fallback without approval: F2: tell the agent to wait for its helpers (E2)

## Proposed Fix

Tell the agent to wait for its helpers.

## Next Steps

Refusal recorded; Proposed Fix is now the fallback.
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
| F2 | tell the agent to wait for its helpers | instruction | no | yes | yes (E2) | tier1 |
## Approval record
proposal: add a stop hook that refuses an early stop | refuses the early stop | launch.sh | launch.sh
answer: declined
words: "no"
channel: chat
at: 2026-01-05T10:00:00Z

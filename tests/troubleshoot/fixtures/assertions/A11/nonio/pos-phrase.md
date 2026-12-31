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
| F1: tell the agent to wait for its helpers | instruction | yes (E2) | compatible | wording only | none |
| F2: add the missing check to the launcher | enforced | no | compatible | misses the case | none |

Fix layer pick: instruction-only
Fix layer reason: wording is enough
Defective existing control: none found
New control proposed: no
Approval: not-needed
Fallback without approval: not-applicable

## Proposed Fix

Make the change the pick names.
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
| F1 | tell the agent to wait for its helpers | instruction | no | yes | yes (E2) | tier1 |
| F2 | add the missing check to the launcher | enforced | no | no | no | tier1 |
## Approval record

---
assertion: A11
domain: io
polarity: pos
expected_flags: [fix_layer_incomplete]
reasons: [section]
---
--- file: REPORT.md ---
# Troubleshoot Report

**Status**: success

## Diagnosis

**Root cause**: the launcher never checks that its helpers ran

## Evidence

- E1 `launch.sh:4` — `run_headless "$task"`
- E2 Command: `grep -c helper launch.sh` → 0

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
| F1 | add the missing check to the launcher | enforced | no | yes | yes (E1) | tier1 |
| F2 | tell the agent to wait for its helpers | instruction | no | no | partly (E2): nothing enforces it | tier1 |
## Approval record

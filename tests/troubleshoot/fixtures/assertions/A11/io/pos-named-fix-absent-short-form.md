---
assertion: A11
domain: io
polarity: pos
expected_flags: [fix_layer_incomplete]
reasons: [named-fix]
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

Control: launcher script · launch.sh · defect: missing check
F1 (enforced): add the missing check to the launcher · covers: yes (E1)
F2 (instruction): tell the agent to wait for its helpers · covers: partly (E2): nothing enforces it

Fix layer pick: enforced
Fix layer reason: the launcher already checks its input
Defective existing control: launcher script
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
| F1 | add the missing check to the launcher | enforced | no | yes | yes (E1) | tier1 |
| F2 | tell the agent to wait for its helpers | instruction | no | no | partly (E2): nothing enforces it | tier1 |
| F3 | raise the retry limit | enforced | no | no | no | tier1 |
## Approval record

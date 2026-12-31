---
assertion: A11
domain: nonio
polarity: neg
expected_flags: []
reasons: []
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
| F2: tell the agent to wait for its helpers | instruction | yes (E2) | compatible | wording only | none |
| F1: add the missing check to the launcher | enforced | yes (E1) | unknown | stops the failure | none |

Fix layer pick: instruction-only
Fix layer reason: no deterministic option fits because the step is a matter of wording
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
| F2 | tell the agent to wait for its helpers | instruction | no | yes | yes (E2) | tier1 |
| F1 | add the missing check to the launcher | enforced | no | no | yes (E1) | tier1 |
## Approval record

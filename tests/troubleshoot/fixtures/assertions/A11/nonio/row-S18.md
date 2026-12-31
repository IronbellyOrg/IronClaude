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
| F1: add the missing check to the launcher | enforced | partly (E1): misses a helper that never starts | compatible | stops the failure | none |
| F2: tell the agent to wait for its helpers | instruction | partly (E2): nothing enforces it | compatible | wording only | none |

Fix layer pick: not-assessed
Fix layer reason: the launcher already checks its input
Defective existing control: launcher script
New control proposed: no
Approval: not-needed
Fallback without approval: not-applicable

## Proposed Fix

Correct the missing check in the launcher script; it covers the case only partly.

**Apply with**: `/sc:troubleshoot --fix ...`

## Grounding Gaps

- The platform-features search was not done: documentation unavailable.

## Next Steps

The platform-features search was not done.
--- file: fix-layer.md ---
# Fix layer
## Search status
code-commands-scripts: searched
hooks: searched
settings-env: searched
platform-features: not-assessed: documentation unavailable
## Controls
| Control | Kind | Location | Enforced? | Defect |
|---|---|---|---|---|
| launcher script | script | launch.sh | no | missing check |
omitted: none
## Named fixes
| Id | Change | Layer | New control | Picked | Covers | Source |
|---|---|---|---|---|---|---|
| F1 | add the missing check to the launcher | enforced | no | yes | partly (E1): misses a helper that never starts | tier1 |
| F2 | tell the agent to wait for its helpers | instruction | no | no | partly (E2): nothing enforces it | tier1 |
## Approval record

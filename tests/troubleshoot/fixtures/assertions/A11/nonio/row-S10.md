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
| none found | script | searched scripts/ and settings | unknown | none |

| Option | Layer | Covers observed case | Compatibility | Effects | Needs |
|---|---|---|---|---|---|
| F1: tell the agent to wait for its helpers | instruction | yes (E2) | compatible | wording only | none |
| F2: add a stop hook that refuses an early stop | enforced | yes (E1) | compatible | later work | approval (new control) |

Fix layer pick: instruction-only
Fix layer reason: no deterministic option fits because the step is a matter of wording
Defective existing control: none found
New control proposed: yes
Approval: granted
Fallback without approval: F1: tell the agent to wait for its helpers (E2)

## Proposed Fix

Tell the agent to wait for its helpers.

**Apply with**: `/sc:troubleshoot --fix ...`

## Next Steps

The stop hook is later work this fix does not build.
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
| none found | script | searched scripts/ and settings | unknown | none |
omitted: none
## Named fixes
| Id | Change | Layer | New control | Picked | Covers | Source |
|---|---|---|---|---|---|---|
| F1 | tell the agent to wait for its helpers | instruction | no | yes | yes (E2) | tier1 |
| F2 | add a stop hook that refuses an early stop | enforced | yes | no | yes (E1) | tier1 |
## Approval record
proposal: add a stop hook that refuses an early stop | refuses the early stop | launch.sh | launch.sh
answer: granted
words: "yes"
channel: chat
at: 2026-01-05T10:00:00Z

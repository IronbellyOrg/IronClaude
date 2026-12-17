# Refactoring Plan

## Overview
- Base: Variant 1 (user flags), selected by the create.md line 38 rule over the score
- Incorporated: Variant 2 (t1 flags)
- Changes planned: 3; rejected: 3; overall risk: Low

## Planned Changes
1. Add Variant 2's analysis note (S-001) below the Depth line, labelled as the independent worker's note. Source: variant-2 analysis note. Approach: insert. Risk: Low (additive).
2. Replace the Type reason with an outcome-neutral reason: the guardrail spans hooks, skills and the worker contract, the item 5 fallback has no hook, and the area decides nothing else (labels.md line 26). Source: advocate 1 concession, round 1. Approach: replace. Risk: Low.
3. Replace the Complexity reason: follows depth (deep = Complex), and an independent sizing check agrees (five deliverables across hooks, skills, the worker contract, Jev and a security study). Source: A-001, both advocates. Approach: replace. Risk: Low.
4. Add a line "Disagreement for the pushback comment": the independent choice was feature and hook, because the deliverable is a design with no code change and hooks are the preferred shape; the user's flags are kept per create.md line 38. Approach: append. Risk: Low.

## Changes NOT Being Made
- C-001: mode feature. Rejected: the user's flag binds at filing; recorded for the pushback comment.
- C-002: area hook. Rejected: same rule; area decides nothing else.
- C-003: issue type Feature. Rejected: follows C-001.

## Risk Summary
All changes edit reasons only; no value changes. Rollback: restore variant-1-original.md.

## Review Status
Auto-approved, 2026-12-03T14:59:00Z.

# Merge log

Base: `variant-1-original.md`. Plan: `refactor-plan.md`. Output: `../merged-verdict.yaml`.

## Changes applied (no grade or claim changed)

| Change | Before (base card) | After (merged verdict) | Source |
|---|---|---|---|
| M1 | F1, blocking; narrow fix | Blocking, wider fix | reviewer-1 F1, reviewer-2 F1 |
| M2 | absent | added, Blocking | invariant probe INV-001 |
| M3 | F2 | Medium | reviewer-1 F2 |
| M4 | F3 | Medium | reviewer-1 F3 |
| M5 | F4 | Medium | reviewer-1 F4 |
| M6 | absent | added, Medium | reviewer-2 advocate |
| M7 | absent | added, Medium | both advocates |
| M8 | absent | added, Medium | invariant probe INV-002 |
| N1-N4 | absent | added, Note | reviewer-2, invariant probe, reviewer-2 advocate |
| Header keys and review limits | absent | added | refactor-plan.md |

`source_cards` are written as full paths. Provenance is the comment header plus each finding's `source` field.

## Checks

- Structure: PASS. The YAML parses; 12 findings (2 Blocking, 6 Medium, 4 Note) match `finding_counts`; `decision_kind` appears only on Blocking rows.
- References: PASS. All cited plan lines exist (the plan has 116 lines) and hold the text each finding is about. `source.md:68` and the claims about scanner behaviour were not re-checked.
- New contradictions: none found.

## Points for whoever revises the plan (not changed here)

- M2 and M4 touch the same case. M2's "read no quoted value" must be applied before M4's "read an unclosed mark as an unquoted run", and the revised plan should say what is read after M2 applies.
- M5 offers two repairs (state a limit, or exempt); the plan reviser has to pick one.

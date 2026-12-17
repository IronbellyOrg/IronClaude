# Round 2 brief: rebuttals (sequential; blind mode)

Same rules as `advocate-brief.md` (steelman first, evidence for every claim, honest concessions, refer to variants only as A, B, C, read-only on the repository except your own output file). This is ROUND 2: you now see all three Round 1 statements and every Round 2 statement written before yours (A answers first, then B, then C).

## Read first

1. `debate/advocate-brief.md` (rules, same folder as this file)
2. `debate/round-1-A.md`, `debate/round-1-B.md`, `debate/round-1-C.md`
3. Any `debate/round-2-*.md` that already exists (written by an advocate who answered before you)
4. The three specs in `blind/` and `diff-analysis.md` as needed (folder: `.dev/brainstorms/20261213-regen-surgical-fix/adversarial/adversarial/`)

## What Round 1 established (check it, do not just trust it)

- Fact checks by more than one advocate: `gate` returns `ok` for a placed package that has neither a verdict nor a digest, listing it as `unreviewed` (`remediate.py:1073-1078`, `:1236-1243`), so one spec's claim that `gate` refuses it is false; the O8 prefix `- 2026-12-03 (O8):` is required by `tests/skills/test_worker_contract.py:4639`; the `refs/return-contract.md`, Wave 5 keep-list (`SKILL.md:109`) and `test_review_severity_mapping.py:128-133` also constrain the change.
- Still split after Round 1: S-001, S-002, C-002, X-002, X-006. Positions that moved: all three now accept that a regeneration counts as one of the 2 fix cycles (X-001), that a forced `regenerate` at a later review must not silently escalate a clean plan (X-003), that unreadable Medium ids need a defined behaviour (C-012), and that a forced `surgical` with zero blockers must not produce an empty blocker brief (C-013).

## Your task (at most 150 lines, in this order)

```
# Round 2 statement: advocate for Variant <X>
## Response to criticisms     (answer each criticism made against your variant: counter-evidence with file:line, or a concession)
## Updated assessment         (what you now think of each other variant after seeing their defences)
## New evidence               (facts you verified in this round; each with file:line you read)
## Proposed resolution of the split points   (for S-001, S-002, C-002, X-002, X-006: ONE concrete design that you would accept, in 2-4 lines each, naming flags, keys and wording; it may borrow from any variant)
## Shared assumptions         (A-001..A-006: ACCEPT | REJECT | QUALIFY + one line; you may move)
## Per-point positions        (the same 32-row table as Round 1: point | superior variant (A, B, C or none) | confidence 50-100 | one-line reason; update it, do not copy it)
```

Concrete checks worth doing, because they decide split points: (1) read `remediate.py` `_gate_package` and the `gate` outer function and state exactly what `gate` does for a package with `supersedes` and no digest; (2) read `SKILL.md:109` and say which keys the Wave 5 keep-list names today; (3) read `tests/skills/test_review_severity_mapping.py:100-140` and say which exact sentences of the Medium bullet are pinned; (4) read `refs/remediation.md:3,19` and `tests/skills/test_workflow_remediation.py:1082-1172` for the prose pins a change must update.

When done, reply with only the output file path and the number of lines.

# Round 1: Advocate 2 (Variant 2, qa persona)

## Position summary

Variant 2 is better on the points that decide whether the plan can be checked: it found the two acceptance gaps (Tasks 14 and 18) that Variant 1 missed. Variant 1 is better on evidence listing, the `.claude/` fact and the pattern-test point. Both cards correctly grade nothing as blocking.

## Steelman of Variant 1

Its strength is verification depth: 15 numbered checks with line numbers and counts. It proved every leftover D/E hit sits inside an E8 row, that the pinned lines are Wave 1, and that `.claude/` holds only `cache` and `settings.json` here (I listed it and confirmed). It read the dependency lines transitively and saw Task 13 needs Task 12's tests. Its F6 is sharp: a pattern that never matches still passes Task 13's one-pattern check. Variant 2 ran no commands (its footer says Read and Grep only).

## Strengths claimed (Variant 2)

- **C-005.** Design line 181 says E20 to E23 "have no absence test" and the `rg` is the last check. Task 18's criteria (plan 258-261) never mention it.
- **C-006.** All three Task 14 criteria (plan 209-211) pass with zero edits: the S13 test checks six phrases only, `cmp` passes on an untouched file, `git diff` passes on no change. Tasks 15 and 16 have absence checks; Task 14 does not. Variant 1's check 8 asked whether the edits clash, not whether a skip is detectable.
- **C-010.** F5: design line 110 deletes `,"D":{...},"E":{...}` with its comma; plan line 90 drops the comma. F11: plan line 93 lists nine patterns, omitting `(?:user|sysop)-test-guide` (design 164).
- **C-011.** Golden-rule line 17 keeps "no sysop surface", so a plain `sysop` check fails. Variant 1 noted that line in its check 3 and never raised it.
- **C-007.** Design line 179 says this piece lands after three other PRs, so `origin/integration` will move and the diff will list their files.

## Weaknesses identified (Variant 1)

- No finding for C-005, C-006, C-010, C-011, C-012, C-013.
- F2 leaves Task 9 out of the uncovered tasks, though golden-rule-evidence.md has tier-one hits (its own check 3).
- C-007 "runnable now" is true today and ignores the landing order in design 179.

## Concessions

- Variant 2 ran no commands, so F1's "deletes two stale files" was never checked. Variant 1 is right on C-008.
- Variant 1 is better on S-002 and C-009.
- F7 and F8 each bundle two facts, so my S-001 edge is small. F8 misses Task 12 for Task 13.
- F10's "only while HEAD sits at the tip" is imprecise; the real condition is the branch base equals the ref tip.
- F6 and F7 are form-only (Notes).
- C-005 and C-006 are not blocking: Task 18's prose says to fix any other `rg` hit, so a skipped E20 would surface there. The gap is verifiability, not a missing step.

## Shared assumptions

- **A-001: ACCEPT.** `~/.claude/skills/sc-implement-protocol/SKILL.md:89` numbers tasks "in document order"; grep finds no `Depends on` parsing in that skill; plan line 254 says "done earlier in the order".
- **A-002: QUALIFY.** Both cards checked before-strings against real files. Neither ran the design's after-strings through the tests, so "the design is right" is unverified.
- **A-003: REJECT.** Both headers show `model_observed: claude-gw-tier1b` despite the declared sonnet and haiku. Agreement is one model class, not two checks, so unique findings need their own check; I did that for F2, F3, F5, F9 and F11.

## Per-point positions

| point | taxonomy level | superior approach | confidence | one-line evidence |
|---|---|---|---|---|
| S-001 | L1 | Variant 2 | 55 | One fact per finding grades cleanly; F7 and F8 still bundle |
| S-002 | L1 | Variant 1 | 72 | 15 checks with line numbers; Variant 2 ran no commands |
| C-001 | L2 | Equal | 80 | Same MAJOR non-blocking and same fix (plan 24 vs 256) |
| C-002 | L2 | Equal | 55 | Variant 1 adds Task 12; Variant 2 covers Task 9; harmless per A-001 |
| C-003 | L1 | Equal | 65 | Same Wave 0 vs Wave 1 slip, both MINOR |
| C-004 | L1 | Equal | 75 | Same E7 fragment slip, both MINOR |
| C-005 | L3 | Variant 2 | 80 | Design 181 calls the `rg` the only guard; criteria 258-261 omit it |
| C-006 | L3 | Variant 2 | 85 | Task 14 criteria pass with zero edits |
| C-007 | L3 | Variant 2 | 60 | A moving `origin/integration` (design 179) breaks the file list |
| C-008 | L2 | Variant 1 | 70 | `.claude/` holds only settings.json; Variant 2 assumed files exist |
| C-009 | L3 | Variant 1 | 60 | A never-matching pattern passes the one-pattern check |
| C-010 | L1 | Variant 2 | 70 | Stray comma (design 110 vs plan 90); list gap (plan 93) |
| C-011 | L2 | Variant 2 | 65 | Line 17 keeps "no sysop surface"; Variant 1 saw it, stayed silent |
| C-012 | L1 | Equal | 55 | Wording slip, a Note; no test pins the string |
| C-013 | L2 | Variant 2 | 55 | Plan never cites sections 6, 9, 12; section 9 is "Cut or deferred" |
| A-001 | L3 | Equal | 80 | ACCEPT: executor uses document order, no dependency parsing |
| A-002 | L2 | Equal | 60 | QUALIFY: after-strings never run through tests by either card |
| A-003 | L2 | Variant 1 | 55 | REJECT: same model class; Variant 1's extra command checks are the better independent evidence |

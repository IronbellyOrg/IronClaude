# Diff Analysis: fix-proposal Comparison

## Metadata
- Generated: 2026-12-25T13:50:30Z
- Variants compared: 3 (variant-1 = fix-1.md, variant-2 = fix-2.md, variant-3 = fix-3.md)
- Total differences found: 19
- Categories: structural (2), content (7), contradictions (2), unique (5), shared assumptions (3)
- Focus areas: correctness, risk, test-coverage
- Taxonomy tags (one per debated point): L1 = surface, L2 = structural, L3 = state and guard mechanics

The three variants share their Problem statement and their "Documented constraints to honor" section word for word. All differences are in Proposed change, Evidence, Risks and Test plan.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity | Level |
|---|------|-----------|-----------|-----------|----------|-------|
| S-001 | Presentation of the proposed change | One flat list of seven edits, no argument for why the owner's limit holds | Split by guard, followed by a paragraph "Why nothing refused becomes allowed" for each guard | Split by guard, one-sentence argument for the launch guard only | Low | L1 |
| S-002 | Evidence section | Runs 1 and 2 on today's scripts, plus the name clash of its own flag | Runs 1 and 2, plus Run 3 (the edits applied to scratch copies and compared over 350 combinations), plus three independent readings | Runs 1 and 2; states "This variant was not run" | Medium | L2 |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Variant 3 Approach | Severity | Level |
|---|-------|--------------------|--------------------|--------------------|----------|-------|
| C-001 | Launch guard: how the raw send/ask check learns the program name | Second flag beside `LL_SA`; line 643 runs the check when either flag is set; name is `orca` when `LL_SA=1`, else `orca-ide` | One variable `LL_PN`, default `orca-ide`, set to `orca` when a send or ask under `orca` is seen; line 643 unchanged; pattern uses `${LL_PN}` | Today's block untouched for `orca`; the block runs a second time for `orca-ide` (loop or copy); refused when any flagged name's pattern fails | High | L3 |
| C-002 | Worktree guard line 145: when a word `orca-ide` starts a new collection | Always (`|| b == "orca-ide"`), which resets a pending collection | Only when nothing is pending (`b == "orca-ide" && !isorca[o]`) | Same as variant 2 | High | L3 |
| C-003 | Name of the new launch guard variable | `LL_SI`, a name the script already uses at lines 814, 329, 844, 849 | `LL_PN`, unused today | "a new flag", not named | Low | L1 |
| C-004 | A send under `orca` whose quoted text holds `orca-ide orchestration send` (allowed today) | Stays allowed (name is `orca` when `LL_SA=1`) | Stays allowed (stated in the test plan, measured in Run 3) | Becomes refused | Medium | L3 |
| C-005 | Size and shape of the launch guard diff | Four line edits including the condition at 643 | Four line edits, 643 untouched, no new bracket in the pattern | About 35 lines duplicated or re-indented into a loop | Medium | L2 |
| C-006 | Test plan | Four bullets: fail first, stay refused, stay allowed, old against new | Five bullets with named rows: fail-first list with version pins and a stale-6 case, both stay-refused families, stay-allowed rows with lookalikes, name-swapped re-run, unchanged pin tests and one timing row | "As fix 2" with one row flipped, plus a timing re-run | Medium | L2 |
| C-007 | Cost in time of the raw check | Runs once | Runs once | May run twice; the variant asks for the timing tests to be re-run | Low | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Variant 3 Position | Impact |
|---|-------------------|--------------------|--------------------|--------------------|--------|
| X-001 | Does the worktree guard edit keep the owner's limit ("may not make any command allowed that either guard refuses today")? | Proposes `|| b == "orca-ide"`, and its own Risks say `orca worktree create() orca-ide status` "would go from refused to allowed. That breaks the owner's limit." (conflict inside the variant, and with variants 2 and 3) | "When a collection is already pending ... the new clause is false and the script does what it does today." | Same clause as variant 2 | High (L3) |
| X-002 | Should `orca orchestration send --body "use orca-ide orchestration send"` be allowed after the fix? | Allowed | "Pass before and after, allowed: ... both `--body \"use orca-ide orchestration send\"` rows" | "would become refused"; its own Risks call this "no gain in safety" | Medium (L3) |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | 2 | Run 3: measured old-against-new comparison, 350 combinations, 92 changed, 0 from refused to allowed | High |
| U-002 | 2 | A written argument that classes are only appended (one assignment at line 514), so the launch guard edit can only add refusals | High |
| U-003 | 2 | Named corner cases where `orca-ide` stays stricter than `orca`, and a stale-version claim-check test | Medium |
| U-004 | 3 | Refusing cross-name quoted messages in both directions (treats both names symmetrically) | Low |
| U-005 | 1 | Records that the flag name `LL_SI` is already taken (a defect of the variant itself, useful as a warning for any merge) | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | All three add exactly one name, `orca-ide`, to both guards | `orca-ide` is the only other name under which the program can be called that is in scope; other spellings (upper case, `orca-ide.sh`, a copy under another name, a name built by a variable) are not part of this fix | UNSTATED | Yes |
| A-002 | All three raise the version line from 6 to 7 | A change in what the guard refuses must raise the version, because the claim-time check compares it and forces a reinstall; leaving it at 6 would let machines keep the old guard silently | UNSTATED | Yes |
| A-003 | All three change only the name test (label at line 600, condition at line 145) | The code before those lines reduces `/usr/bin/orca-ide`, wrapped forms and quoted forms to the base word `orca-ide` exactly as it does for `orca`, so one label covers every form | UNSTATED | Yes |
| A-004 | All three accept new refusals for any command naming `orca-ide` | Harmless commands such as `which orca-ide` becoming refused in a governed session is acceptable | STATED (Risks of each variant) | No |

### Promoted Shared Assumptions (debated)

| A-NNN | Assumption | Source Agreement | Impact | Status | Level |
|-------|------------|------------------|--------|--------|-------|
| A-001 | Only the one extra name is in scope | Single-name edits in all variants | Other spellings stay unseen by both guards after the fix | UNSTATED | L3 (guard) |
| A-002 | Behaviour change requires the version to go from 6 to 7 | Version edit in all variants | Every machine must reinstall before a governed launch works | UNSTATED | L2 |
| A-003 | The base-name reduction is the same for both names | Label-only and condition-only edits | If false, path or wrapped forms of `orca-ide` would still pass | UNSTATED | L3 (guard, boundary) |

## Summary
- Total structural differences: 2
- Total content differences: 7
- Total contradictions: 2
- Total unique contributions: 5
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Debated points (convergence denominator): 14 (S 2, C 7, X 2, A 3)
- Taxonomy coverage: L1 = 2 points (S-001, C-003), L2 = 5 points (S-002, C-005, C-006, C-007, A-002), L3 = 7 points (C-001, C-002, C-004, X-001, X-002, A-001, A-003)
- Highest-severity items: C-001, C-002, X-001
- Similarity check: the differing sections are far above the 10 percent threshold, so the debate runs.

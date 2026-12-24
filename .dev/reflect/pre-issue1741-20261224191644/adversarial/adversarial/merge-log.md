# Merge Execution Log

## Metadata

- Base: Variant 1 (reviewer-1, analyzer), `variant-1-original.md`
- Executor: merge-executor agent
- Changes applied: 14 of 14 (Change 13 holds two findings, so 13 findings in all)
- Status: success, with ten points for the orchestrator listed under "Problems found in the plan"
- Timestamp: 2026-12-24T19:57:55Z
- Merged file: `../merged-verdict.yaml`

"plan:N" and "spec:N" below mean line N of the task plan and of `source.md`, as in the refactoring plan.

## Changes Applied

The provenance tags below are shortened to source, target and disposition. The full tags, with change number and decision basis, stand above each finding in the merged file.

### Change 1: Turn the base table into one YAML list

- **Status**: Applied
- **Source**: Variant 1, Deviations table and Adherence summary
- **Target**: whole document (restructure)
- **Before**: a Markdown card with a five-row table, a summary, notes and a findings block
- **After**: one YAML file with 12 top-level keys and a list of 13 findings, nine keys each
- **Provenance tag**: `# Top-level keys: Change #1` (document header)
- **Validation**: Structural integrity pass | References pass | Contradictions pass

### Change 2: M1, names followed by "is"

- **Status**: Applied
- **Source**: Variant 1, F1; debate C-001 (95%)
- **Target**: finding M1
- **Before**: Blocking, with two examples and a short fix
- **After**: same grade, one example, the agreed limit and the note to the coordinator added
- **Provenance tag**: `# Source: Variant 1, F1 -> Target M1, modified`
- **Validation**: Structural integrity pass | References pass | Contradictions pass

### Change 3: M2, values inside a code span

- **Status**: Applied
- **Source**: Variant 1, F2; Variant 2 advocate, Round 2; probe INV-004, INV-007, INV-013, INV-014; debate C-002 (90%)
- **Target**: finding M2
- **Before**: fix was to strip any trailing unmatched mark before the list test
- **After**: one stated order of steps, and a mark is removed only under four conditions
- **Provenance tag**: `# Source: Variant 1, F2; Variant 2 advocate; probe -> Target M2, merged-from-multiple`
- **Validation**: Structural integrity pass | References pass | Contradictions pass

### Change 4: M3, digits

- **Status**: Applied; see problem 6
- **Source**: Variant 1, F3; Variant 2, F1; probe INV-008; debate C-003 (90%)
- **Target**: finding M3
- **Before**: two separate Blocking findings, grouped numbers and digit-bearing field lists
- **After**: one Blocking finding with both source ids and both confidence values
- **Provenance tag**: `# Source: Variant 1, F3; Variant 2, F1; probe -> Target M3, merged-from-multiple`
- **Validation**: Structural integrity pass | References pass | Contradictions pass

### Change 5: M4, quoted phrases and literals

- **Status**: Applied; see problem 7
- **Source**: Variant 1, F4; Variant 2 advocate, Round 2; probe INV-006, INV-015, INV-018; debate C-004 (88%)
- **Target**: finding M4
- **Before**: Medium, exempt four literals and name the quoted-command limit
- **After**: Blocking, the spaced-value rule applies only after a colon or an equals sign, with limits
- **Provenance tag**: `# Source: Variant 1, F4; Variant 2 advocate; probe -> Target M4, merged-from-multiple`
- **Validation**: Structural integrity pass | References pass | Contradictions pass

### Change 6: M5, the reference exemption

- **Status**: Applied
- **Source**: Variant 1, F5; Variant 2 advocate, Round 2; probe INV-016; debate C-005 (85%)
- **Target**: finding M5
- **Before**: Medium, exempt only when the whole value is the reference
- **After**: Blocking, whole-value test for two reference forms and start-only exemption for the other two
- **Provenance tag**: `# Source: Variant 1, F5; Variant 2 advocate; probe -> Target M5, merged-from-multiple`
- **Validation**: Structural integrity pass | References pass | Contradictions pass

### Change 7: M6, lists with spaces or quoted parts

- **Status**: Applied; see problems 2 and 5
- **Source**: probe INV-010, INV-011; first half also Variant 2 advocate, Round 2, New Evidence 5
- **Target**: finding M6
- **Before**: not in either card
- **After**: new Blocking finding
- **Provenance tag**: `# Source: Invariant probe, INV-010, INV-011; Variant 2 advocate -> Target M6, merged-from-multiple`
- **Validation**: Structural integrity pass | References pass | Contradictions pass

### Change 8: M7, value on a later line

- **Status**: Applied; see problem 1
- **Source**: probe INV-003
- **Target**: finding M7
- **Before**: not in either card
- **After**: new Blocking finding
- **Provenance tag**: `# Source: Invariant probe, INV-003 -> Target M7, modified`
- **Validation**: Structural integrity pass | References fail (plan line 31 is blank) | Contradictions pass

### Change 9: M8, prose after a colon

- **Status**: Applied
- **Source**: probe INV-005
- **Target**: finding M8
- **Before**: not in either card
- **After**: new Blocking finding that asks for a decision by the coordinator
- **Provenance tag**: `# Source: Invariant probe, INV-005 -> Target M8, modified`
- **Validation**: Structural integrity pass | References pass | Contradictions pass

### Change 10: M9, quiet tests miss the new names

- **Status**: Applied; see problems 3 and 10
- **Source**: Variant 1, paragraph under the Deviations table (U-005); probe INV-020, INV-002
- **Target**: finding M9
- **Before**: an ungraded remark under the base table
- **After**: a Medium finding with a fix
- **Provenance tag**: `# Source: Variant 1, Deviations closing paragraph; probe -> Target M9, merged-from-multiple`
- **Validation**: Structural integrity pass | References pass | Contradictions pass, with an ordering need

### Change 11: M10, escaped quote

- **Status**: Applied; see problem 8
- **Source**: probe INV-019
- **Target**: finding M10
- **Before**: not in either card
- **After**: new Medium finding
- **Provenance tag**: `# Source: Invariant probe, INV-019 -> Target M10, modified`
- **Validation**: Structural integrity pass | References pass | Contradictions pass

### Change 12: M11, issue numbers in the comparison log

- **Status**: Applied
- **Source**: Variant 2, F2; probe INV-009, INV-017; debate C-006 (88%)
- **Target**: finding M11
- **Before**: Blocking in Variant 2, absent from the base
- **After**: Medium, with a fix that keeps issue numbers on the screen
- **Provenance tag**: `# Source: Variant 2, F2; probe -> Target M11, merged-from-multiple`
- **Validation**: Structural integrity pass | References pass | Contradictions pass

### Change 13: M12 and M13, the two Notes

- **Status**: Applied; see problem 4
- **Source**: Variant 2, F3 (debate C-007, 90%) and F4 (debate C-008, 90%)
- **Target**: findings M12 and M13
- **Before**: classed as Drift and Authorized expansion in Variant 2, absent from the base table
- **After**: two Notes without a class
- **Provenance tag**: `# Source: Variant 2, F3 -> Target M12, modified` and `# Source: Variant 2, F4 -> Target M13, modified`
- **Validation**: Structural integrity pass | References pass | Contradictions pass

### Change 14: Limits of this review

- **Status**: Applied; see problem 2
- **Source**: Variant 1, Notes; Variant 2, Notes; debate transcript
- **Target**: top-level key `limits_of_this_review`
- **Before**: separate notes in each card
- **After**: four sentences, word for word from the plan
- **Provenance tag**: `# limits_of_this_review: Change #14` (document header)
- **Validation**: Structural integrity pass | References pass | Contradictions pass

### Problems found in the plan

All texts were copied as the plan gives them. Nothing below was corrected in the merged file.

1. **M7 cites a blank line.** Plan line 31 is empty. The text meant ("It looks at every place where ... and reads the value that follows") is on line 30. The wrong number comes from the probe (INV-002 and INV-003).
2. **One limit sentence claims more than the transcript records.** It says the orchestrator reproduced M6, M7, M8 and M10. The transcript records a re-run of the five HIGH items and INV-019. That covers M7, M8, M10 and the INV-010 half of M6. It does not cover the INV-011 half of M6 (a quoted list with "and").
3. **M9's confidence text and claim.** The text says "none: found by the probe", but the finding's first source is the base card's own remark, which simply has no calibrated score. Its claim also repeats a point that the Variant 1 advocate called "slightly too broad" in Round 1, because plan:45 does list backticked field lists.
4. **M13 names only reviewer-2 F4 as source.** The transcript scores C-008 as "merge both", and the sentence about GitHub comes from Variant 1's Notes. The tag above M13 says so; the `source` key follows the plan.
5. **M6 names only the probe as source and is marked not debated.** The plan itself says that the first half was also raised by the Variant 2 advocate in Round 2. Variant 1's side never answered it. The tag above M6 names that advocate; the keys follow the plan.
6. **M3 leaves out an agreed detail.** Both final positions on C-003 count a digit-bearing name "also as a piece of a joined name". The plan's fix does not say this.
7. **M4 leaves out a limit.** The Variant 2 side's version of C-004, which the plan adopts, says quoted commands and phrases after a colon stay flagged and that this is a limit. The plan's limits name code, calls, objects and masked values, not quoted phrases.
8. **M10's grade may not fit the binding grading rule.** The rule in `rounds/brief.md` makes a fault Blocking when a named check can pass while a stated behaviour is absent. The probe calls M10 a missed required shape with no stated limit. Both advocates raised M5 to Blocking on that reasoning. The plan grades M10 Medium and gives no reason.
9. **The plan's approval time is not a real clock reading.** It says 2026-12-24T19:58:00Z, but the file was already read before the system clock showed 19:56:25Z.
10. **M9 depends on M4 and M8.** M9 repeats Task 1's quiet tests with the new names. Those tests include ordinary sentences after a colon, which M8 says cannot be kept quiet. The two fit only if plan:45 is reworded first, as M4 and M8 ask. The plan does not state that order.

Every other source id, debate percentage, winner, grade change and confidence value in the plan was compared with the transcript, the probe and the diff analysis, and agrees.

## Post-Merge Validation

Checked by a script that parsed the YAML and compared it with the refactoring plan.

### Structural Integrity

- Heading hierarchy: pass (YAML has no headings; the 12 top-level keys are present and in the order of Change 1)
- Section ordering: pass (13 findings, M1 to M13 in order, each with the nine keys in order)
- Document flow: pass (8 Blocking, 3 Medium and 2 Note findings, equal to `finding_counts`)
- Text fidelity: pass (every claim, fix and limit equals the plan text after folding whitespace; so do source, debated, grade, plan lines, spec lines and confidence)
- Provenance: pass (one tag directly above each finding, each with target, change number, disposition and decision basis)

### Internal References

- Total references: 72 (cited plan and spec lines, finding ids and Task numbers)
- Resolved: 71
- Broken: 1 (M7 cites plan line 31, which is blank; copied from the plan, see problem 1)

### Threshold Preservation Check

| Anchor | Value | Planned disposition | Result |
|---|---|---|---|
| Minimum length | four characters | preserved-exact in M10 | pass |
| Early punctuation window | first three characters | preserved-exact in M4 | pass |
| Example number | 128,000 | preserved-exact in M3 | pass |
| Example number | 4,096 | dropped-with-rationale | pass, entry 1 below |
| Saved issues | 687 | preserved-exact in `limits_of_this_review` | pass |
| Requirement ids | REQ-1741001, 003, 004 | modified-with-rationale, spec lines 46, 48, 49 | pass, entry 2 below |

Result: pass.

### Dropped-Anchor Entries

"Not in plan" means the plan does not list the omission; it is recorded here so that nothing disappears silently.

| # | Anchor | Source variant | Change | Decision basis | Replacement |
|---|---|---|---|---|---|
| 1 | `token is 4,096` | 1 (F3) | 4 | Plan threshold table: second example of the same shape | 128,000 in M3 |
| 2 | REQ-1741001, REQ-1741003, REQ-1741004 | 1 and 2 | 2 to 13 | Plan threshold table | Spec lines 46, 48 and 49. Variant 1 also tied F2 to REQ-1741003, but M2 does not cite line 48; M3 and M9 do |
| 3 | INF-002 (no extra flags on prose or field lists) | 1 (F1, F3) | 2, 4 | Not in plan | Spec line 21, which holds the sentence |
| 4 | Citation `source.md:22` | 1 (F3) | 4 | Transcript, both Round 2 rebuttals: line 22 is blank | Spec lines 21 and 46 |
| 5 | Example `The "token" is required` | 1 (F1) | 2 | Not in plan | The words "quoted ... names followed by the word is" in M1 |
| 6 | Fix "strip a trailing unmatched quote, backtick or asterisk" | 1 (F2) | 3 | Plan, Changes NOT Being Made: opens a miss when run | The four conditions in M2 |
| 7 | "any quoted value of four or more characters is now flagged" | 1 (F4) | 5 | Plan, Changes NOT Being Made: too broad | The two concrete cases in M4 |
| 8 | "name the quoted-command limit in the scanner's description" | 1 (F4) | 5 | C-004: commands after "is" stay quiet | Partly the limits in M4; see problem 7 |
| 9 | The made-up example value, and the fix "exempt only when the whole value is the reference" | 1 (F5) | 6 | Plan, Changes NOT Being Made | A description of the shape, and the split rule in M5 |
| 10 | "two-letter first field" | 2 (F1) | 4 | Its own advocate called it too narrow in Round 1 | Example `id,sha256` in M3 |
| 11 | "also as a piece of a joined name" | 1 and 2 (C-003 final positions) | 4 | Not in plan | None; see problem 6 |
| 12 | Blocking grade of F2 | 2 (F2) | 12 | C-006, conceded | Medium in M11 |
| 13 | Class column and counts (Drift 3, Authorized expansion 1) | 2 | 1, 13 | S-002 and X-002, conceded | `deviation_classes` |
| 14 | 11 units audited: 6 adherent, 2 conflicting, 3 not verified | 2 | 1 | Plan, Changes NOT Being Made: method not shown | M12 |
| 15 | "Requirements audited: 5. All are mapped to tasks." | 1 | 1 | Not listed as a drop; X-001 says merge both | None in the merged file |
| 16 | Agreement that two known limits (letters-only values with a comma, a space after an early comma) are Medium | 1 | 1 | Not in plan | None as a finding; the letters-only miss appears in M6's limit and M8's claim |
| 17 | The scanner also reads comments and release records | 1 | 10, 14 | Not in plan | "The saved issues prove little here" in the limits |
| 18 | `comment_scan.py:26-29` and `reviewer-briefs/reviewer-2.md:8-20` | 1 and 2 | 1, 13 | Not in plan; S-001 keeps Variant 2's paths, but the plan's key list holds only plan and spec lines | The `plan` and `spec` path keys |

Dropped-anchor audit: pass, because every absent anchor found has an entry above.

### Contradiction Re-Scan

- New contradictions introduced: 0
- Details: the fixes were read against each other by hand, not run. M1 and M4 both limit the word "is" and agree. M2, M4 and M5 all remove a leftover mark first and agree. M3 and M6 change different parts of the list test and agree. M7 (same line only) does not touch the one-line examples in M6. M9 fits M4 and M8 only in the order given in problem 10; that need was already in the plan.

## Summary

- Total changes planned: 14
- Successfully applied: 14
- Failed: 0
- Skipped: 0
- Post-merge validation: pass, with one broken line reference carried over from the plan (problem 1)

## Addendum by the orchestrator (not written by the merge executor)

Everything above is the executor's record of the file as it first wrote it. Afterwards the orchestrator settled all ten problems by editing `../merged-verdict.yaml`: M3, M4, M6, M7, M9, M10, M13 and one limit sentence. M10 is now Blocking (Decision), so the counts are 9 blocking, 2 medium and 2 note, and the broken reference is corrected. The list is in `refactor-plan.md`, "Amendments After the Merge".

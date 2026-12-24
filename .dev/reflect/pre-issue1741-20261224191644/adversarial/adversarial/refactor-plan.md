# Refactoring Plan: Merge into Base (Variant 1)

## Overview

- Base: Variant 1 (reviewer-1, analyzer), `variant-1-original.md`
- Incorporating strengths from: Variant 2 (reviewer-2, qa), and faults found only by the invariant probe
- Planned changes: 14
- Risk level: Medium (the card's table becomes one YAML list; no finding is dropped)
- Output file: `../merged-verdict.yaml`, the name the calling protocol looks for. It must be valid YAML. Provenance goes in `#` comments, because YAML has no HTML comments.

Short names: "plan" is `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/TASK-WF-issueSummary-20261224-191452.md`, "spec" is `source.md` beside it. "New names" means quoted names and names joined to a prefix by an underscore. "Limit" means a sentence added to the list of limits in plan Task 4 (plan:96).

## Planned Changes

### Change 1: Turn the base table into one YAML list

- **Source**: Variant 1, Deviations table and Adherence summary
- **Target**: whole document (restructure)
- **Integration point**: top-level keys, in this order:
  - `merge_method: adversarial`
  - `mode: pre`
  - `verdict: FAIL`
  - `base_variant: "variant-1-original.md (reviewer-1, analyzer)"`
  - `convergence_score: 0.80`
  - `convergence_status: BLOCKED_BY_INVARIANTS`
  - `finding_counts:` with `blocking: 8`, `medium: 3`, `note: 2`
  - `deviation_classes: "not applicable before execution"` (points S-002 and X-002)
  - `plan:` and `spec:` (the two repo-relative paths above)
  - `limits_of_this_review:` a list (Change 14)
  - `findings:` a list, one item per Change 2 to 13b, in id order
- Each finding has exactly these keys, in this order: `id`, `source` (a list of strings), `debated` (true or false), `grade`, `claim`, `plan_lines` (a list of strings), `spec_lines` (a list of strings), `fix`, `confidence` (blind-calibrated values quoted as text, or `"none: found by the probe"`).
- Copy the claim and fix texts below word for word. Put a provenance comment directly above each finding, in the requirement-level form of `refs/debate-protocol.md` Step 5.
- **Rationale**: S-001 (90%), both advocates want the base's example and fix per finding with Variant 2's paths. The caller asked for one list.
- **Risk**: Medium, whole-document change

### Change 2: M1, names followed by "is" (base F1, kept)

- **Source**: Variant 1, F1. Debate C-001 (95%)
- id M1; source `reviewer-1 F1`; debated true; grade `Blocking (Decision)`; confidence `reviewer-1 F1 0.88`
- plan_lines 55; spec_lines 21, 46
- claim: The added check accepts quoted and underscore-joined names followed by the word "is", so ordinary sentences such as 'the access_token is expired' are newly refused.
- fix: In Task 2, accept only a colon or an equals sign after these two name shapes. Add quiet tests for both shapes followed by "is". Limit: an underscore-joined name followed by "is" and a real password stays missed. Tell the coordinator, because the added scope names no joining word for that shape.
- **Risk**: Low

### Change 3: M2, values inside a code span (base F2, fix replaced)

- **Source**: Variant 1, F2; fix from the Variant 2 advocate, Round 2; probe INV-004, INV-007, INV-013, INV-014. Debate C-002 (90%; fix detail disputed, the probe found this version better)
- id M2; source `reviewer-1 F2`, `probe INV-004, INV-007, INV-013, INV-014`; debated true; grade `Blocking (Decision)`; confidence `reviewer-1 F2 0.88`
- plan_lines 33-35, 57; spec_lines 21, 46
- claim: A field list inside a code span, `token: id,name`, is newly refused, because the closing backtick stays on the value and defeats the list rule; the same leftover mark defeats every other exemption.
- fix: State one order in Task 1: read the value, remove a leftover closing mark, measure the length, then test for literal, number, reference and list. Remove a trailing quote, backtick or asterisk (and punctuation after it) only when the same mark is open before the name, touches the text after it, does not directly follow a letter or digit, and is not a quote closed right after the name. Drop other end punctuation only for the number and literal tests. Add a code-span quiet test for each exemption and a catching test for an early-comma password ending in an asterisk. Limit: a file pattern with an asterisk earlier on the line.
- **Risk**: Medium, replaces the base's fix, which opened a miss

### Change 4: M3, digits (base F3 merged with Variant 2 F1)

- **Source**: Variant 1, F3; Variant 2, F1; probe INV-008. Debate C-003 (90%)
- id M3; source `reviewer-1 F3`, `reviewer-2 F1`, `probe INV-008`; debated true; grade `Blocking (Decision)`; confidence `reviewer-1 F3 0.87, reviewer-2 F1 0.80`
- plan_lines 35; spec_lines 21, 46, 48
- claim: Because any digit means "not a list", ordinary numbers such as 'max token: 128,000' and field lists such as 'token: id,sha256' are newly refused.
- fix: Keep strictly grouped numbers quiet, also with a leading sign or currency mark and as a range. Accept a short fixed list of digit-bearing field names (for example sha256, md5, base64, ipv4, oauth2) as list parts; do not allow digits in general, because that hides a short early-comma password. Add quiet tests for both and a catching test for letters, comma, letters, digits. Limits: other names with digits (id,col1), typed lists (id,name:str) and plain number lists (8,16,32) are refused.
- **Risk**: Medium, joins two findings; keep both source ids

### Change 5: M4, quoted phrases and literals (base F4, grade raised)

- **Source**: Variant 1, F4; fix from the Variant 2 advocate, Round 2; probe INV-006, INV-015, INV-018. Debate C-004 (88%; fix detail disputed, the probe found this version better)
- id M4; source `reviewer-1 F4`, `probe INV-006, INV-015, INV-018`; debated true; grade `Blocking (Decision)`; confidence `reviewer-1 F4 0.85`
- plan_lines 32, 35, 43, 45, 55; spec_lines 21, 46
- claim: A quoted phrase or command after "is" (token is `gh auth token`) and empty literals ("token": null, next_token = None) are newly refused; plan:43 requires refusing the first while plan:45 requires leaving it alone.
- fix: Apply the spaced-value rule (plan:43) only after a colon or an equals sign, unless a comma or semicolon is among the first three characters. Exempt an unquoted null, none, true or false after removing closing brackets and end punctuation. Reword plan:45 to match and test each case both ways. Limits: a spaced password after "is" stays missed; code, calls, objects and masked values assigned to a listed name are refused. Tell the coordinator, because the first limit narrows the added scope.
- **Risk**: Medium, grade changed from Medium to Blocking by both advocates

### Change 6: M5, the reference exemption (base F5, grade raised)

- **Source**: Variant 1, F5; fix from the Variant 2 advocate, Round 2; probe INV-016. Debate C-005 (85%; fix detail disputed, the probe found this version better)
- id M5; source `reviewer-1 F5`, `probe INV-016`; debated true; grade `Blocking (Decision)`; confidence `reviewer-1 F5 0.72`
- plan_lines 57, 63-65; spec_lines 46
- claim: The exemption for values that point somewhere else looks only at how a value starts, so an early-comma password that begins with a dollar sign and a capital letter stays missed while every planned check passes.
- fix: Exempt an upper-case variable or an angle-bracket placeholder only when the whole value is made of such references, after a leftover closing mark is removed, reading an unquoted "<" to its closing mark. Keep the start-only exemption for a command substitution and a braced variable, so that nested commands and GitHub Actions references stay quiet. Add a catching test that uses an underscore-joined name, so that it fails before Task 2 as plan:63 asks. Limits: a password that really starts with one of those two forms stays missed; a variable followed by a path is refused.
- **Risk**: Medium, grade changed from Medium to Blocking by both advocates

### Change 7: M6, lists with spaces or quoted parts (probe only)

- **Source**: probe INV-010, INV-011; first half also Variant 2 advocate, Round 2, New Evidence 5
- id M6; source `probe INV-010, INV-011`; debated false; grade `Blocking (Decision)`; confidence `none: found by the probe`
- plan_lines 33, 35, 55; spec_lines 21, 46
- claim: Field lists after the new name shapes are newly refused when they have a space after the comma or quotes around each part, for example "token": ["id", "name"] or access_token: user_id, name, email.
- fix: For the new name shapes, treat a name-only value whose trailing comma or semicolon was just removed as a list, and remove a matching pair of quotes around each part. Allow "and" or "or" between names inside a quoted list. Add quiet and catching tests. Limit: a letters-only password followed by a comma stays missed after the new name shapes.
- **Risk**: Low, additive

### Change 8: M7, value on a later line (probe only)

- **Source**: probe INV-003
- id M7; source `probe INV-003`; debated false; grade `Blocking (Decision)`; confidence `none: found by the probe`
- plan_lines 31, 55; spec_lines 21, 46
- claim: The joiner may cross a line end, so a heading such as 'Set the deploy_token:' followed by an ordinary sentence on a later line, or a YAML key with a child line, is newly refused.
- fix: For the new name shapes, read the value only on the same line as the name. Add a quiet test for both examples. Limit: a password on the line after such a name stays missed.
- **Risk**: Low, additive

### Change 9: M8, prose after a colon (probe only)

- **Source**: probe INV-005
- id M8; source `probe INV-005`; debated false; grade `Blocking (Decision)`; confidence `none: found by the probe`
- plan_lines 45, 55; spec_lines 21, 46
- claim: Ordinary explanations after the new name shapes, such as 'refresh_token: used to renew the session', are newly refused, and no rule on shape can tell them from a letters-only password.
- fix: This needs a decision, not a pattern: ask the coordinator to accept it as a written limit (or to narrow the added scope), state it in Task 4, and reword plan:45 so that its "ordinary sentences" test does not promise more than the rule can do.
- **Risk**: Low, additive

### Change 10: M9, quiet tests miss the new names (base remark plus probe)

- **Source**: Variant 1, paragraph under the Deviations table (U-005); probe INV-020, INV-002
- id M9; source `reviewer-1 Deviations, closing paragraph`, `probe INV-020, INV-002`; debated true; grade `Medium`; confidence `none: found by the probe`
- plan_lines 45, 64; spec_lines 48
- claim: The planned quiet tests do not use the new name shapes or the shapes in M1 to M3, so the plan's checks would pass with these false alarms present.
- fix: In Task 2, repeat Task 1's quiet tests with quoted and underscore-joined names. Add one test where an exempt value is followed by a real one in the same text.
- **Risk**: Low, additive

### Change 11: M10, escaped quote (probe only)

- **Source**: probe INV-019
- id M10; source `probe INV-019`; debated false; grade `Medium`; confidence `none: found by the probe`
- plan_lines 32; spec_lines 46
- claim: A JSON password with an early comma directly followed by an escaped quote is cut at that quote, read as shorter than four characters and missed.
- fix: Skip escaped quote marks when looking for the closing mark, with a catching test, or state the miss as a limit.
- **Risk**: Low, additive

### Change 12: M11, issue numbers in the comparison log (Variant 2 F2, grade lowered)

- **Source**: Variant 2, F2; probe INV-009, INV-017. Debate C-006 (88%)
- id M11; source `reviewer-2 F2`, `probe INV-009, INV-017`; debated true; grade `Medium`; confidence `reviewer-2 F2 0.50`
- plan_lines 74, 81-82; spec_lines 21, 49
- claim: The comparison prints issue numbers and a verdict per issue into a log that is pushed, while the spec summary asks for counts only; the binding criterion (spec:49) forbids only issue text and secret values.
- fix: Let compare.py write the log itself with counts and verdict totals only, and show issue numbers on the screen, never in a file of the package. Also count the places flagged by the added check, so that a new flag inside an already held issue is seen.
- **Risk**: Low, grade changed from Blocking to Medium; its own advocate conceded

### Change 13: M12 and M13, the two Notes (Variant 2 F3 and F4)

- **Source**: Variant 2, F3 (debate C-007, 90%) and F4 (debate C-008, 90%)
- 13a: id M12; source `reviewer-2 F3`; debated true; grade `Note`; confidence `reviewer-2 F3 0.65`; plan_lines 37, 47; spec_lines 7, 11, 30-31, 38
  - claim: The coverage matrix of the first review card leaves out five instructions in the spec body (planning route, trial hold, tests first, caller tests, the duplicate follow-up draft); the plan already does tests first and the caller checks.
  - fix: No plan change. Add the rows to the matrix if the review card is reissued.
- 13b: id M13; source `reviewer-2 F4`; debated true; grade `Note`; confidence `reviewer-2 F4 0.90`; plan_lines 20, 55; spec_lines 38
  - claim: The three added shapes are authorised by the coordinator's comment quoted in the plan, except that accepting "is" after a quoted name goes past its words ("before the colon").
  - fix: No change beyond M1. The comment itself was not checked on GitHub.
- **Risk**: Low, additive

### Change 14: Limits of this review

- **Source**: Variant 1, Notes; Variant 2, Notes; debate transcript
- `limits_of_this_review` items, word for word:
  - "Examples were traced on throwaway prototypes of the plan's rule, which are one reading of its text, not finished code."
  - "The saved issues prove little here: the old and planned rules both hold 9 of 687 for this kind of secret, and only 5 places use a new name shape."
  - "M6, M7, M8 and M10 come from the invariant probe and were not debated by the two advocates; the orchestrator reproduced each of them on its own prototype."
  - "The fixes interact and were not run together as one finished rule."
- **Risk**: Low

## Threshold and Anchor Preservation

| Anchor | Source variant | Value | Disposition |
|---|---|---|---|
| Minimum length | 1 (F4), plan:35 | four characters | preserved-exact, as "shorter than four characters" in M10 |
| Early punctuation window | probe INV-015, plan:43 | first three characters | preserved-exact in M4 |
| Example numbers | 1 (F3) | 128,000 | preserved-exact in M3 |
| Example number | 1 (F3) | 4,096 | dropped-with-rationale: second example of the same shape |
| Saved issues | 1 | 687 | preserved-exact in `limits_of_this_review` |
| Requirement ids | 1 and 2 | REQ-1741001, 003, 004 | modified-with-rationale: replaced by spec line numbers 46, 48 and 49, which hold them |

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base or Rejected Approach | Rationale |
|------------|-------------------------------|-----------|
| X-002, S-002 | Variant 2's Category column and its counts (Drift 3, Authorized expansion 1) | Classes are for finished work; its own advocate conceded |
| X-001 | Variant 2's count of 11 audited units, 6 adherent | Method not shown; the five criteria are all mapped. The missing rows survive as M12 |
| C-006 | Variant 2's Blocking grade for F2 | Conceded by its advocate; spec:49 is met |
| C-002 | Variant 1's fix "strip a trailing unmatched quote, backtick or asterisk" | Opens a miss when run |
| C-003 | Variant 1 advocate's Round 1 fix "letters then trailing digits" | Hides a common password shape when run; withdrawn |
| C-005 | Variant 1's fix "exempt only when the whole value is the reference" for commands and braced variables | Newly refuses ordinary commands and a standard GitHub Actions line when run |
| base F5 text | The example in Variant 1 F5 | It shows a made-up password value; described by shape instead |
| base F4 text | "any quoted value of four or more characters is now flagged" | Too broad: field lists and references are exempt. The two concrete cases are kept |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | The file does not parse and the caller cannot read it | Use this plan's texts by hand |
| 3, 4, 5, 6 | Medium | A fix or grade is attributed to the wrong side | Correct from the debate transcript |
| 2, 7 to 14 | Low | One finding missing | Add it from this plan |

## Review Status

- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-24T19:55:30Z (file time; an estimated time stood here before)
- Drafted by the orchestrator. No separate analytical agent reviewed it.

## Amendments After the Merge

The merge executor applied the 14 changes above word for word and reported ten problems (numbered in `merge-log.md`). The orchestrator then edited `../merged-verdict.yaml` itself. The change texts above are left as executed; where they differ, the amendments below win.

| Problem | Finding | Amendment |
|---|---|---|
| 1 | M7 | plan line 31 (blank, copied from the probe) corrected to 30 |
| 2 | limits | The sentence no longer claims that the INV-011 half of M6 was reproduced, and says whose grades these are |
| 3, 10 | M9 | Claim narrowed ("do not ask for", "could pass"), confidence text corrected, order after the plan:45 rewording stated |
| 4 | M13 | Variant 1's Notes added as a source |
| 5 | M6 | Variant 2's advocate added as a source; `debated` stays false, because the other side never answered it |
| 6 | M3 | "also as a piece of a joined name" restored |
| 7 | M4 | Limit restored: quoted phrases and commands after a colon are refused |
| 8 | M10 | Grade raised from Medium to Blocking (Decision): a required shape stays missed while the plan's checks pass, the reason both advocates raised M5. Not debated; the probe rated it MEDIUM. Counts are now 9 blocking, 2 medium, 2 note |
| 9 | none | Approval time corrected above |

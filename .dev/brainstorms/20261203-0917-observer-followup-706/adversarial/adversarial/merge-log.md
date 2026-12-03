# Merge Log

- Pipeline: /sc:adversarial, step 5 (merge execution)
- Base: Variant 2 (`variant-2-sonnet-analyzer.md`)
- Plan: `refactor-plan.md` (16 changes, 7 not made)
- Output: `../merged-output.md` (237 lines; target 150 to 260)
- Merge date: 2026-12-03
- Orca: no `orca` command was run.
- Code citations confirmed by reading during the merge: `sweep/commands.py:101-114,155-210,317-320`; `sweep/classify.py:553-570,824-837,925-970`; `sweep/report.py:10-21,809-927`; `sweep/models.py:226-252`; `observe/adapter.py:1-60`; `observe/view.py:124,134,240,480,532` (grep); `tests/sweep/test_readonly.py` exists (glob); no assignment of `phase=`, `approval=`, `admission=`, `evidence_packet=`, `tests_review=` in `src/superclaude/cli/sweep/` (grep).

## Applied changes

| Change | Status | Before (base V2) | After (merged) | Source |
|---|---|---|---|---|
| 1 Data-source premise | Applied | Section 1 and 2.1 said the observer reads "a file the sweep already wrote"; FR-2 read "a file path" | Section 1 states the sweep publishes only `<stem>.md` and prints JSON to stdout; evidence rows added; option (a) now has the sweep also write `<stem>.json`; P-1 (file, newest by modification time, ignore `.tmp`, same publish function, `test_readonly.py` still passes) and P-2 (who runs the sweep) added in section 3.1; FR-2 reads the newest file | probe INV-001, INV-013; `commands.py:155-210,317-320` |
| 2 Separate owner questions | Applied | One combined question for item 1 | Four questions in 2.1: (i) source a/b/c/d, (ii) read one local file, (iii) four dimensions as JSON keys reversing OQ-11, (iv) who runs the sweep; one line per answer | V1 U-001, debate S-003 |
| 3 Deterministic summary | Applied | FR-4 free `summary` string | FR-8: one string by fixed rule from `class`, `rule`, `evidence`; machine wording stated; plain English only partly met | probe INV-007 |
| 4 Named steps blocked | Applied | FR-6 `steps` list; blocked-table fallback "phase/lifecycle text" | FR-10: item 4 BLOCKED, `lifecycle` word only, V3 step contract kept as later target; evidence rows for `classify.py:935-937,969`; blocked table corrected | debate C-002; probe INV-004 |
| 5 Join rule | Applied | FR-3 only; join UNVERIFIED | Section 3.3, FR-5 to FR-7: `orca:<dispatch>` join, empty id never joins, "unknown (no sweep row)", duplicate note shown, scope comparison, counts and cut flags; V-8 rewritten | V1 FR-6 corrected; probe INV-008, INV-009, INV-010 |
| 6 File safety | Applied | FR-8 age and FR-9 unavailable | FR-11 (open once, regular file on handle, bounded read, duplicate keys reject, one bad row not fatal), FR-12 (base FR-9), FR-13 (age from `collected.end`, clock skew, last-good with expiry and Run scope, limits from cadence and 100-session fixture) | V3 FR-27 to FR-34, FR-40 reduced; probe INV-002, INV-005, INV-011 |
| 7 Sanitizer and export allow-list | Applied | FR-7 question text rule | FR-14 sanitizer on every string including `report_path`; FR-15 export and log allow-list, question text on screen only, errors never quote file content (base FR-7 merged in); V-12 added | V3 FR-36 to FR-39; probe INV-006, INV-015 |
| 8 Issue link and repository | Applied | FR-5 issue from branch pattern, PR null | FR-9: exact `<login>/issue-<N>`, labelled "from branch name", never a verified association; URL only with the sweep's new top-level `repository` key from `origin` equal to `IronbellyOrg/IronClaude`, never Orca's project id; PR null; HTTPS and repository match | V1 FR-3; V3 FR-16, FR-17; probe INV-016 |
| 9 Last-scan line | Applied | Item 7 showed nothing for scans | FR-19 "ask relay: last complete scan", `lapsed` as ask-delivery warning only; 2.3 text and answer updated | debate X-004 |
| 10 Item 7 and item 5 wording | Applied | FR-11 path only | 2.2 and FR-17 add the dispatch id and "cannot open sessions from here"; item 7 stays facts only | debate X-001, C-006; V1 FR-10 |
| 11 Read-only wording | Applied | 2.4 options (a)/(b), C-1 | 2.4 and C-1 use one boundary: "read-only in this issue; stable ids only; no action code; #727 decides writing" | debate X-003 |
| 12 Key layout | Applied | Flat keys | FR-3: one namespaced per-row object, per-field source tag, top-level `sources` kept; flat keys named as minority view | debate C-003 |
| 13 Shortfall statement | Applied | None | New section 2.0 at the top of the decisions | probe INV-018 |
| 14 Scale test dimension | Applied | C-5 independence only | C-5 extended with sweep-file cases; V-16 added | probe INV-019 |
| 15 Verification list | Applied | V-1 to V-10 | V-1 type survival; V-4 export, snapshot and log; V-11 adapter grep; V-12 sanitizer; V-13 parity inventory; V-14 P-1 and P-2 gates; V-15 ask relay and other readers; V-8 join check kept | V1 U-002; V3 V-9; debate A-003 to A-005 |
| 16 Package and blocked table | Applied | Four-letter package; five-row table | Package line adds questions 2.1 (ii) to (iv) and shortfall acceptance; table adds P-1, P-2 and the `repository` key; root-cause section kept with the corrected premise | V2 sections 5 and 7 |

Not applied, as the plan requires: V3 suggestion text (X-001), steps from `phase` or a full step list now (C-002), `safety_net.limit_seconds` or 45 s as the stale limit (C-004), 40 requirements and whole-snapshot invalidation on duplicate ids (S-001), a new `session_id` key (C-003), the "prepare for two-way" label (X-003), free `summary` or `summary_text` (C-001).

Merge-time additions and judgment calls (flagged for the orchestrator):
- FR-9 adds a per-row `branch` field. Change 8 derives the issue number from the branch name but the JSON has no branch today (`report.py:858-877`) and the observer never runs git, so the branch must come from the sweep. Taken from V1 FR-3. How the sweep reads the branch is left to design time.
- 2.1 (iii) marks "Yes" as recommended, because FR-10 shows `lifecycle`, which is not a JSON key today (`models.py:237-238`). The plan did not state a recommendation for that question. 2.1 (iv) has no recommendation; the plan calls it an open owner fact.
- FR-8 leaves open whether the sweep or the view builds the summary string; the plan specifies only its inputs.

## Post-merge validation

### 1. Heading hierarchy

PASS. Levels: one H1 (line 3); H2 sections 1 to 7; H3 only under H2 sections 2 (2.0 to 2.4) and 3 (3.1 to 3.6). No level is skipped, no H3 appears before its H2, and numbering is continuous.

### 2. Internal references

PASS. Defined ids: FR-1 to FR-20, V-1 to V-16, P-1 and P-2, C-1 to C-6. Every FR-n, V-n, P-n and C-n referenced in the body resolves to one of them (checked by extracting all defined and referenced ids with grep). References to other variants' numbers (V1 FR-3, V1 FR-6, V3 FR-16, FR-17, FR-27 to FR-40) appear only inside provenance comments and are prefixed with their variant. Debate ids (C-003, C-006, X-001, X-004, S-003, A-003 to A-005) are always prefixed "debate". "Change n" appears only in provenance comments and covers Changes 1 to 16, all present in the plan. Section references (2.0, 2.1 (i) to (iv), 2.2 (a), 2.3, 3.1) resolve.

### 3. Contradiction re-scan

Two contradictions introduced by the merge were found and fixed; the rest checked clean.

| Check | Result |
|---|---|
| Issue link from branch name against a no-guessing rule | Clean. The merged text has no "never guessed from branch names" rule (V3 FR-13 was not incorporated). FR-9 takes the number only from the exact pattern, labels it "from branch name" and never calls it a verified association; C-2 is about labelling sweep facts as Orca fields, which FR-9 does not do. |
| File-source premise against the sweep code | Clean. No text says the sweep already writes a JSON file; section 1, 2.1, P-1 and FR-2 all state that the file is a prerequisite (`commands.py:155-210,317-320`). |
| FR-12 ("sweep data unavailable" on a failed read) against FR-13 (last good data stays visible after a failed read) | Fixed. FR-12 now says "unavailable" is the read status and sweep facts come only from last good data as FR-13 allows, or show "unknown". |
| Section 2.0 shortfall wording against plan Change 13 | Fixed. The draft said "items 2 to 5 stay open"; the plan says "items 3 to 5"; corrected to the plan. |
| `phase` as a source anywhere | Clean. `phase` appears only as "never set" (evidence table, FR-10); the base's item 4 fallback and 2.3 "class/phase" colour line were removed. |
| Stale limit sources | Clean. No fixed number; FR-13 sets limits from P-2 cadence and a 100-session fixture; `safety_net.limit_seconds` is never used as a sweep stale limit (FR-19). |
| Freshness among the "four filled dimensions" against Orca rows | Clean. Question 2.1 (iii) states freshness reads unknown on every Orca row. |
| FR-15 ignores `asks` against FR-19 shows `safety_net` | Clean. Different keys. |
| Read-only constraint against the sweep's new file write | Clean. C-1 binds the observer; P-1 routes the sweep's write through its existing publish function and keeps `tests/sweep/test_readonly.py` passing. |
| Orca-capability claims tagged | Clean. Every Orca-capability row in section 1 is VERIFIED (file:line, repository only where it is adapter code) or UNVERIFIED; 2.2, 2.3 and FR-9 repeat the UNVERIFIED tags. |

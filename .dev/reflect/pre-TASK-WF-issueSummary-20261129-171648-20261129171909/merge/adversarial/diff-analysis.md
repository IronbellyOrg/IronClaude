# Diff Analysis: reviewer-card Comparison

## Metadata

- Generated: 2026-11-29T17:47:46Z
- Mode: A (compare existing files); invocation: skill-direct; depth: standard; focus: correctness, coverage, deviation-classification
- Variants compared: 3
  - V1 = variant-1-original.md (reviewer-1, persona analyzer, model_class sonnet, calibrated 0.83)
  - V2 = variant-2-original.md (reviewer-2, persona qa, model_class haiku, calibrated 0.88)
  - V3 = variant-3-original.md (reviewer-3, persona refactorer, model_class opus, calibrated 0.88)
- Identity: every card says `identity_source: requested-pinned`. The model each reviewer was served was not observed, so backend and vendor independence are unverified. All three calibrations record `calibrator_diversity: degraded`.
- Total differences found: 25 debatable points (S=3, C=15, X=0, A=7 sent to debate). There are also 10 unique contributions.
- Categories: structural (3), content (15), contradictions (0), unique (10), shared assumptions (10 extracted: 3 STATED, 5 UNSTATED, 2 CONTRADICTED)
- Produced by: the Step 1 analytical agent (read-only), assembled by the orchestrator. The orchestrator separately re-read each shared citation (see "Orchestrator verification record").

## Structural Differences

| ID | Element | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| S-001 | Finding label | `F1 HIGH, Blocking (Decision):` has no deviation-category slot (V1:9) | `HIGH, Blocking (Decision), Drift (plan omission)` (V2:9) | Same as V2 (V3:9) | Medium |
| S-002 | Blocks under Findings | F1 only | F1 only | F1, then a separate unnumbered `Note:` (V3:11) | Low |
| S-003 | Header values | analyzer / sonnet | qa / haiku | refactorer / opus. All three: `identity_source: requested-pinned`. The difference is by design. | Low |

The section order is identical: H1 `Reviewer N card`, three header fields, `## Findings`, `## Scope and limits`.

## Content Differences

| ID | Topic | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| C-001 | Severity and blocking label | HIGH, Blocking (Decision) | HIGH, Blocking (Decision) | HIGH, Blocking (Decision) | Low |
| C-002 | Deviation category | None given | Drift (plan omission) | Drift (plan omission) | Medium |
| C-003 | Plan lines cited | plan:22, plan:49 | plan:22, :44, :49 | plan:22,44,49 | Low |
| C-004 | panel.py sites cited | 490-502 (load), 579-582 (hash) | 579-582 only | 490-495 (load), :714 (hash embedded in each resolution) | Medium |
| C-005 | Test location | test:75-89, and names `test_packaged_tiers_hash_and_resolutions_are_pinned` | test:75-89, unnamed | test:75-89, unnamed | Low |
| C-006 | Failure mechanism | Load, then hash, then the test pins the whole-object hash and two serialized resolutions | Hash, then the test compares the hash and resolutions | Load, then the hash is embedded at :714; the fixture holds three hash entries | Medium |
| C-007 | Fixture named | Full path `tests/review/fixtures/panel-golden-packaged-tiers.json` | "the golden fixture", no path | Full path | Medium |
| C-008 | Counts claimed | 2 serialized resolutions | 49 rows: 48 accounted for, 1 gap | 3 `tiers_sha256` entries; 3 slice units (2 planned, 1 omission) | Low |
| C-009 | Repair scope | "permit **only** that test-data regeneration" and include the test | "Permit the coupled test-data update and pinned-profile test". No "only", no path. | "permit **only** regeneration of that golden" and add the test | Medium |
| C-010 | What the repair must preserve | Parsed equality outside the note | Nothing stated | The frozen fixture and panel behavior stay unchanged | Medium |
| C-011 | Verdict | FAIL | FAIL | FAIL | Low |
| C-012 | Review scope and coverage | The hash, load and assertion sites; Task 1 runtime sources were out of scope (V1:13) | All 49 rows checked against the full source body; no requirement missing from the matrix (V2:13) | The three slice units. "Other review tests do not pin this note." Live comments and Task 1 sources were out of scope (V3:15). | Medium |
| C-013 | Observed or inferred | Inferred, no test run | Inferred from assertions, not observed | Inferred from code, not observed | Low |
| C-014 | Extra notes | Optional quote and model-name suggestions do not block | Lexical misses are not real omissions | plan:22 mixes "byte" and "parsed" wording | Low |
| C-015 | Affected action | Task 2 scope and acceptance checks | Delivering the companion clarification while keeping existing checks | Task 2 delivery scope and related checks | Low |

Note on C-002: neither source.md nor the plan package mentions a fixture, golden file, hash or `tests/review`. The plan therefore does not diverge from the spec, and "Drift" is a questionable label. The defect is better described as a coverage or feasibility gap in the plan, and the repair as a Necessary deviation from the three-file limit at plan:22. The debate decides this.

## Contradictions

None found. Checked:
- panel.py ranges (490-502 and 490-495 are both accurate)
- pinned counts ("two resolutions" and "three entries" agree: 2 embedded plus 1 top-level, fixture:2-4)
- V2's tally (48 + 1 = 49, matching the briefs)
- "only" versus no "only" in the repair scope (a difference of emphasis)
- V3's "frozen fixture unchanged" against "regenerate the golden" (different files; test:5-6, :90-91)
- the deviation label (V1 is silent rather than contradicting)
- the scope claims (each card describes its own brief's slice)

## Unique Contributions

| ID | Variant | Contribution | Verified | Value |
|---|---|---|---|---|
| U-001 | V3 | panel.py:714 embeds `tiers_sha256` in every resolution, which explains why both resolution strings break | panel.py:708-719 | High |
| U-002 | V3 | "Other review tests do not pin this note": the scope of what breaks | Yes, see A-004 | High |
| U-003 | V3 | The fixture holds exactly three `tiers_sha256` entries, which sizes the regeneration | fixture:2-4 | Medium |
| U-004 | V3 | Keep the frozen fixture and panel behavior unchanged | test:5-6, :90-91 | Medium |
| U-005 | V3 | plan:22 mixes byte and parsed equality | plan:22 | Low |
| U-006 | V1 | Names the exact test function | test:75 | Medium |
| U-007 | V1 | Preserve parsed equality outside the note | Matches plan:48 | Medium |
| U-008 | V1 | The optional suggestions do not block | n/a | Low |
| U-009 | V2 | Tally over the full 49-row matrix | Echoes reviewer-2 brief:10 ("accounts for all 49, with one concrete blocking defect"); unclear whether checked independently | Medium |
| U-010 | V2 | Lexical misses are not real omissions | Restates the brief's instruction | Low |

## Shared Assumptions

| ID | Assumption | Source Agreement | Classification | Evidence (file:line read) | Impact | Status |
|---|---|---|---|---|---|---|
| A-001 | The cited plan lines are accurate: plan:22 limits the edit to three files, plan:44 orders the note edit, plan:49 leaves out the review test | All 3 | STATED | plan:22, :44, :49 (plan:36 also leaves out the review test) | None; accurate | documented, not promoted |
| A-002 | The note is part of the hashed object, so editing it changes the hash and both resolutions | All 3 | STATED | review-tiers.default.json:29-31 (`environments.gateway.note`); panel.py:490-502, :579-582, :714; test:77, :89 | None; accurate | documented, not promoted |
| A-003 | [SHARED-ASSUMPTION] The pinned test passes today, so the break is caused by the edit | All 3 (implicit) | UNSTATED | ../artifacts/baseline-dependent-tests.log:7-12 (6 selected, 6 passed, including test_review_panel_reflect_profile.py) | Low; makes the inference stronger | promoted |
| A-004 | The golden is the only coupled file that breaks | All rely on it; stated only by V3 (V3:15) | STATED (V3) | exclusion test uses a frozen copy (test_review_panel_exclusion.py:3-5); test_review_panel.py:308 checks length only; test_model_alias_policy.py:54-56 reads only `aliases`; test_review_cli.py:115-132 copies the file and pins nothing | Holds for tests | documented, not promoted |
| A-005 | [SHARED-ASSUMPTION] source.md requires the JSON note edit, so the repair must regenerate the fixture rather than drop the edit | All 3 | UNSTATED (no card cites source.md) | source.md:51 ("the review JSON note"); 922.md:26 | Medium: the merged card should cite source.md:51 | promoted |
| A-006 | [SHARED-ASSUMPTION] Regenerating the fixture fits the documentation-only scope, and the repair's deviation category need not be stated | All 3 | UNSTATED | plan:20, :22; source.md:26 ("all runtime data"); test:3-6 (precedent for regenerating by design) | High: the repair amends plan:22 and should be classified | promoted |
| A-007 | [SHARED-ASSUMPTION] The note edit has no effect beyond the test fixture | All 3 (implicit) | CONTRADICTED | The note feeds `tiers_sha256` (panel.py:714), which feeds `policy_sha256` (manifest.py:97-106). A changed policy hash starts a new invocation when a review run is resumed (manifest.py:432-448). | Medium: a provenance-hash change, by design, that the plan or PR should disclose; the repair is unchanged | flagged for debate |
| A-008 | [SHARED-ASSUMPTION] Story order and issue ownership do not affect the repair | All 3 (silent) | UNSTATED | 922.md:15 (#915, #922, #926 edit the shared files in that order); 922.md:34 (#926 changes tier contents, so it will break the same golden again); plan:23; source.md:51 (#926 owns the shared model-tier check) | Low-Medium: the PR should say #926 must regenerate again, and that this test is a targeted check, not #926's | promoted |
| A-009 | [SHARED-ASSUMPTION] "Blocking (Decision)" is the right gate | All 3 | UNSTATED (subtype not justified) | Brief status "Missing coupled golden fixture/check" (reviewer-3 brief:125) and the grade options (:129). Because plan:22 forbids touching the fixture, an executor that follows the plan must leave the suite failing, so Blocking holds. Decision versus Missing is debatable. | Low | promoted |
| A-010 | [SHARED-ASSUMPTION] Three-way agreement is independent confirmation | All 3 (implicit) | CONTRADICTED | All three briefs pre-seeded the defect: the T1 card excerpt B-001 (reviewer-N brief:14-19) and the coverage slice row "Missing coupled golden fixture/check" (reviewer-1 brief:125, reviewer-2 brief:171, reviewer-3 brief:125) | Medium: weight the consensus as anchored. Each card added citations not in its brief, and the facts were re-checked independently. | flagged for debate |

The convergence denominator counts the 7 A-points sent to debate (5 UNSTATED promoted plus 2 CONTRADICTED flagged). That makes convergence harder, not easier.

## Similarity Measurement

30 comparable items; 16 DIFFERENT (5, 9, 10, 11, 12, 13, 15, 16, 18, 20, 21, 25, 26, 27, 28, 30). Ratio: 16/30 = 0.533. Excluding item 30 (persona and model_class, different by design): 15/29 = 0.517. Both are above the 10% skip threshold, so the debate runs. On the six core items (severity, blocking subtype, core mechanism, core repair, verdict, observed versus inferred) all three agree. The debate therefore tests detail, classification and coverage claims, not the existence of the defect.

## Orchestrator verification record (independent re-read, not delegated)

- plan:22, :44, :49: read; as cited.
- panel.py:490-502: `load_tiers` loads the whole object.
- panel.py:579-582: `sha256_json` over the canonical whole-object JSON.
- panel.py:714: `"tiers_sha256": sha256_json(tiers)` inside each resolution.
- test_review_panel_reflect_profile.py:32-33: the fixture `tiers` is `pnl.load_tiers()`, the packaged file.
- test_review_panel_reflect_profile.py:75-91: pins the top-level hash and two serialized resolutions, plus a frozen inequality.
- panel-golden-packaged-tiers.json:2-4: three `tiers_sha256` occurrences.
- review-tiers.default.json:30-31: `environments.gateway.note`.
- Grep of tests/src/docs: the note text appears only in review-tiers.default.json. The golden is referenced only by test_review_panel_reflect_profile.py. test_model_alias_policy.py:54-56 reads `["aliases"]` only. test_review_cli.py:115-132 does not hash.
- source.md:51: requires the JSON-note clarification.
- 922.md:15, :34: shared-file order and #926's later tier-content change.
- manifest.py:97-106, :432-448: confirmed.
- ../artifacts/baseline-dependent-tests.log: 6 passed at baseline. This shows the baseline only. No post-edit failure was observed; that failure is inferred from a deterministic hash over a changed value.

## Summary

- Total structural differences: 3
- Total content differences: 15
- Total contradictions: 0
- Total unique contributions: 10
- Total shared assumptions surfaced: 10 (UNSTATED: 5, STATED: 3, CONTRADICTED: 2)
- Highest-severity items:
  - A-006 (High impact)
  - A-007 (CONTRADICTED)
  - A-010 (CONTRADICTED, anchoring)
  - S-001 / C-002 (Medium, the deviation label)
  - C-004, C-006, C-007, C-009, C-010, C-012 (Medium)
  - U-001, U-002 (High value)
- Not checked: whether #926's "shared model-tier check" includes the review-panel test (no definition found). The 49-row coverage matrix was not re-audited by the analyst or the orchestrator.

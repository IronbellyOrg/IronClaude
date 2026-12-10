# Scoring pass 1 (order V1, V2, V3)

Status: STUB, sections appended below. Scorer: pass 1 (forward order). Read-only except this file.

## 1. Source checks run this pass (lines I re-read or ran before crediting)
Verified true: SKILL.md 41, 43-49, 71, 73, 74, 76, 91, 95, 98, 136, 157, 159, 189-191, 272, 294, 303-305; additive-diff 13, 14, 42, 52, 60; test_post_release_base_branch 36-81; test_worker_contract 2822 and 3394-3409; test_cli_install 222-223; manifest template 27-29, 58-70; report template 9-10, 22-24, 64-89; command 3, 15, 36, 40-42, 77; HOW-WE-WORK 237; routing fixture 227, 234, 237; commands.md 471, 484; release-procedure 195, 201; CHANGELOG 5; Makefile 178; `git tag --list 'v6.1'` prints nothing, `'v6.1.0'` prints the tag; sibling P3 design lines 118, 119, 128, 202, 211, 248, 272, 292-306; P2 lines 131, 145, 229-233; P1 lines 119-125.
Found wrong: V1 cites P3 `design.md:201` for NOT_ANCESTOR (it is :145 and :202). V2 cites `guide_phrases` at L238 (it is L237). V3 cites "newest first" at SKILL:96 (it is :95; :96 is the path list) and P3 line 249 for MERGE_SHAPE (249 is the CHECKS row). V3 test T4 uses `(?i)` with `\bA.E\b`: it matches "are", 18 hits in SKILL.md alone, so the test fails on a correct edit set. Command line 77 ("five-workstream") is missed by all three; V3's own T4 would flag it and SKILL:159 (not in V3's edit list).

## 2. Quantitative
| Variant | RC | IC (sampled, contradictions) | SR (of 40) | DC (resolved/refs) | SC (H2) | quant |
|---|---|---|---|---|---|---|
| V1 | 12/12 = 1.000 | 22/24 = 0.917 | 37/40 = 0.925 | 13/14 = 0.929 | 9/9 = 1.0 | 0.957 |
| V2 | 11/12 = 0.917 | 24/26 = 0.923 | 38/40 = 0.950 | 14/14 = 1.000 | 9/9 = 1.0 | 0.948 |
| V3 | 12/12 = 1.000 | 23/28 = 0.821 | 38/40 = 0.950 | 15/15 = 1.000 | 9/9 = 1.0 | 0.948 |
RC detail: R1 has 5 items (D1 to D5). V2 D5 has no reversal line (brief: each decision needs a reversal), so V2 gets 4 of 5 in R1; R2 to R8 are present in all three (edit list with lines and pins, left-out list, handoffs P1/P2/P3, open questions with recommendations, registration, tests, not-checked).
IC contradictions: V1 (2): "354 to about 351 lines" while S7 is -3 and S8 is +3 (net 0); P3 cite :201. V2 (2): "SKILL 354 to about 344 (net -10)" while its own list deletes 5 lines (48-49, 189-191); `guide_phrases` L238. V3 (5): :96 cite; T4 regex false match; edit list omits SKILL:159 and command:77 that T4 flags; D3 rejects a Wave 0 network read but D4b adds `git fetch origin tag` in Wave 0; P3 :249 cite.
DC unresolved: V1 "D5.2" (no such id in V1; likely P2's own id, not stated). V2 and V3: none found in 14 and 15 refs sampled (D-ids, row numbers, T-ids, section numbers).
SR sample: concrete = names a file, line, command, test id or number; vague = unanchored words ("a little too narrow", "well under any ceiling", "harmless"). Formula: quant = 0.30*RC + 0.25*IC + 0.15*SR + 0.15*DC + 0.15*SC.

## 3. Qualitative (Claim-Evidence-Verdict)
V1 Completeness-1 | evidence: D1 to D5 each with answer, reason, reversal; sections 2 to 9 | MET
V1 Completeness-2 | evidence: D4(b) "v1.4.1 against v1.4.10"; never-post-released baseline; schema 1 manifests | MET
V1 Completeness-3 | evidence: section 4 P3(c) shared HOW-WE-WORK contention; "record.sh is unbuilt" | MET
V1 Completeness-4 | evidence: section 5 "After edits run: uv run pytest ... make verify-sync"; 4 new tests | MET
V1 Completeness-5 | evidence: section 7 "Deliberately left out" table with triggers | MET
V1 Correctness-1 | evidence: 5 spot-checked cites hold (SKILL:71, :91, additive-diff:60, test:73-75, cli_install:222); P3 :201 cite form-only | MET
V1 Correctness-2 | evidence: line-neutral rule and in-place edits are feasible; S8 uses existing `carried_forward_from` | MET
V1 Correctness-3 | evidence: roles daily/release and "baseline tag" used consistently; `previous_tag` field kept | MET
V1 Correctness-4 | evidence: "354 to about 351" vs S7 -3 and S8 +3 (net 0) | NOT MET
V1 Correctness-5 | evidence: reran `git tag --list`; UNVERIFIED flags in section 9 | MET
V1 Structure-1 | evidence: decisions, edit list, untouched, handoffs, tests, registration, left out, questions | MET
V1 Structure-2 | evidence: nine H2, tables inside each, same grain throughout | MET
V1 Structure-3 | evidence: untouched (3) separate from left out (7) and not checked (9) | MET
V1 Structure-4 | evidence: ids S1 to S8, R1 to R3, T1 to T3, M1, H1 to H4, TX, D1 to D5 | MET
V1 Structure-5 | evidence: decisions table plus edit list with Test pinned column | MET
V1 Clarity-1 | evidence: "read from P2 :131 and D5.2" has no resolvable D5.2 | NOT MET
V1 Clarity-2 | evidence: S6 lists 15 exact line numbers with the phrase to change | MET
V1 Clarity-3 | evidence: each H2 has one stated job (Decisions, Edit list, Untouched ...) | MET
V1 Clarity-4 | evidence: header defines CC, P1/P2/P3, roles daily/release | MET
V1 Clarity-5 | evidence: section 8 five questions, each "Yes: ... No: ..." with recommendation | MET
V1 Risk-1 | evidence: D4(c) silent loss of v6.0.0 to v6.1.0 delta; P3 merge contention; false finding at :74 | MET
V1 Risk-2 | evidence: one-line reversal per decision; trigger column in section 7 | MET
V1 Risk-3 | evidence: "Restore from git history" (D2); "Restore the fallback" (D4b) | MET
V1 Risk-4 | evidence: "record.sh is unbuilt ... S8 is idle text until then"; P3 PR A wording | MET
V1 Risk-5 | evidence: tests "test_retired_workstreams_stay_retired", "test_tag_match_is_exact" and the run line | MET
V1 Edge-1 | evidence: S5 "else the highest tag below the version" (no manifest); prefix lists candidates (many) | MET
V1 Edge-2 | evidence: tree equality `<tag>^{tree}` vs merge commit differing from tested commit | MET
V1 Edge-3 | evidence: default moved off daily (Q3); daily moved ahead gives false WARN (S4) | MET
V1 Edge-4 | evidence: substring v1.4.1/v1.4.10; "newest first" is file time after checkout (S5) | MET
V1 Edge-5 | evidence: P3(c) two PRs edit rows 237/353 and byte copy; (d) Q1 flip changes D4a | MET
V2 Completeness-1 | evidence: D5 has no reversal line, brief needs one per decision | NOT MET
V2 Completeness-2 | evidence: "Handling non-vX.Y.Z tags (v3.9, two archive/ tags)"; baseline for never-post-released v6.1.0 | MET
V2 Completeness-3 | evidence: "Land this PR after pieces 2 and 3, or rebase and re-copy" | MET
V2 Completeness-4 | evidence: section 5 "Run before commit" pytest list, "must stay green with NO edit" | MET
V2 Completeness-5 | evidence: section 7 twelve bullet "Deliberately left out" | MET
V2 Correctness-1 | evidence: 5 cites hold (SKILL:91, :349 pins, Makefile:178, v6.0.0 jq keys, cli_install:222); L238 form-only | MET
V2 Correctness-2 | evidence: delete-only route and pins untouched are feasible; no new script | MET
V2 Correctness-3 | evidence: `previous_tag` kept and redefined; roles used throughout | MET
V2 Correctness-4 | evidence: "354 to about 344 (net -10)" vs list deleting only 5; L74 "NOT edited" yet moves to 72 | NOT MET
V2 Correctness-5 | evidence: ran `git tag --list 'v6.0'`, jq on v6.0.0 manifest; UNVERIFIED list | MET
V2 Structure-1 | evidence: Decisions, edit list, untouched, handoffs, tests, registration, left out, questions, unchecked | MET
V2 Structure-2 | evidence: H3 per decision, tables elsewhere; stale "Status: STUB" line is cosmetic | MET
V2 Structure-3 | evidence: untouched table (3) separate from left out (7) | MET
V2 Structure-4 | evidence: D1 to D5, numbered rows 1 to 15 referenced as "row 9", "rows 11 and 12" | MET
V2 Structure-5 | evidence: decisions with Answer/Why/Reverse; edit list with Test pinned column | MET
V2 Clarity-1 | evidence: each decision states Answer in bold and a Reverse line (except D5) | MET
V2 Clarity-2 | evidence: row 1 lists 22 line blocks with the replacement text | MET
V2 Clarity-3 | evidence: each H2 has one purpose | MET
V2 Clarity-4 | evidence: "Short names: SKILL, CMD, CC, piece 1/2/3" defined at top | MET
V2 Clarity-5 | evidence: section 8 five questions, Yes/No consequence and recommendation each | MET
V2 Risk-1 | evidence: orphan templates after sync-dev (Makefile:109-125); default branch moved; shared-file contention | MET
V2 Risk-2 | evidence: "Reverse:" per decision; hand-remove orphans; re-run `cp` | MET
V2 Risk-3 | evidence: "`git revert` of the deletion commit restores templates, playbook sections and keys" | MET
V2 Risk-4 | evidence: piece 3 PR A wording; retired-install data UNVERIFIED for single files | MET
V2 Risk-5 | evidence: 3 new tests plus run commands and verify-sync | MET
V2 Edge-1 | evidence: no handling of an empty manifest chain; only non-vX.Y.Z tags noted | NOT MET
V2 Edge-2 | evidence: D5 "does NOT read the release result block's merge_commit (a second source that could disagree)" | MET
V2 Edge-3 | evidence: section 9 "if default were set to the release branch, the ancestry check would pass without proving the merge-back" | MET
V2 Edge-4 | evidence: substring clause; "L76 must say highest version below, not file time" | MET
V2 Edge-5 | evidence: "pieces 2, 3 and this one all edit HOW-WE-WORK.md and CHANGELOG.md ... re-run the cp" | MET
V3 Completeness-1 | evidence: D1 to D5 plus D4a/b/c each with reason and reversal; all sections present | MET
V3 Completeness-2 | evidence: D4b "tag made in another session ... invisible"; "tag peels to one-parent squash" left out | MET
V3 Completeness-3 | evidence: "record.sh does not exist"; section 6 "Merge order ... before or after piece 3's PR A" | MET
V3 Completeness-4 | evidence: section 5 "Acceptance on the first real release": six mechanical checks | MET
V3 Completeness-5 | evidence: section 7 twelve bullets, each with its reason | MET
V3 Correctness-1 | evidence: T4 `(?i)\bA.E\b` hits "are" 18 times in SKILL.md; :96 cite wrong; edit list omits 159 and cmd:77 | NOT MET
V3 Correctness-2 | evidence: in-place edits, text pins, no new script are feasible under the stated constraints | MET
V3 Correctness-3 | evidence: `<version>@<sha7>`, roles daily/release, T-ids used consistently | MET
V3 Correctness-4 | evidence: D3 "network read in a read-only phase" vs D4b Wave 0 `git fetch origin tag`; `tag: none` vs D4c baseline | NOT MET
V3 Correctness-5 | evidence: header lists `git tag --list`, `ls-remote`, `cat-file`, `rev-list --parents` runs; 7 plain/6 param test count matches | MET
V3 Structure-1 | evidence: sections 1 to 9 in the same order as the brief's criteria | MET
V3 Structure-2 | evidence: nine H2, tables inside | MET
V3 Structure-3 | evidence: tests (5), registration (6), left out (7), unchecked (9) separate | MET
V3 Structure-4 | evidence: D1 to D5, D4a to D4c, T1 to T6, "Mismatch 1 to 6" referenced later | MET
V3 Structure-5 | evidence: decisions table, edit list with Test column, tests with Asserts/Prevents | MET
V3 Clarity-1 | evidence: each decision has Answer/Reason/One-line reversal columns | MET
V3 Clarity-2 | evidence: T4 regex given verbatim; acceptance check 2 names `git rev-parse <tag>^{commit}` | MET
V3 Clarity-3 | evidence: each H2 one purpose; "Becomes untested" paragraph | MET
V3 Clarity-4 | evidence: header defines CC, RT, REL, ID and roles | MET
V3 Clarity-5 | evidence: section 8 five questions with recommendation and what each answer does | MET
V3 Risk-1 | evidence: stale tag "worst silent error"; half-removed D/E "likeliest silent defect"; audit-verb trap | MET
V3 Risk-2 | evidence: T1 to T6 each with "Prevents"; one-line reversal per decision | MET
V3 Risk-3 | evidence: reversal lines; "text pins only, no behaviour test ... the first real release is their test" | MET
V3 Risk-4 | evidence: record.sh unbuilt; GitHub default; "needs a remote and a clone" | MET
V3 Risk-5 | evidence: six first-release acceptance checks plus reviewer check `git diff -U0` then `grep -c` must print 0 | MET
V3 Edge-1 | evidence: "with no manifest, the highest tag below `<version>`"; no-match lists candidates | MET
V3 Edge-2 | evidence: tag local vs remote state; peeled commit vs release `merge_commit` | MET
V3 Edge-3 | evidence: Wave 0 lists local tags before Wave 1 fetch (:71 vs :91) | MET
V3 Edge-4 | evidence: v1.4.1 vs v1.4.10; "newest first" file time vs manifest tag; line 74 moves to 72 | MET
V3 Edge-5 | evidence: "Mismatch 3: REL ... keeps citing SKILL.md line 74"; parity test after shared HOW-WE-WORK edits | MET

## 4. Subtotals and combined score
| Variant | Completeness | Correctness | Structure | Clarity | Risk | Edge cases | qual (total/30) | quant | combined |
|---|---|---|---|---|---|---|---|---|---|
| V1 | 5 | 4 | 5 | 4 | 5 | 5 | 28/30 = 0.933 | 0.957 | 0.945 |
| V2 | 4 | 4 | 5 | 5 | 5 | 4 | 27/30 = 0.900 | 0.948 | 0.924 |
| V3 | 5 | 3 | 5 | 5 | 5 | 5 | 28/30 = 0.933 | 0.948 | 0.941 |
Edge-case floor: V1 5/5, V2 4/5, V3 5/5. All at or above 1/5, so all three are eligible as base.
Raw ranking by combined: V1 (0.945), V3 (0.941), V2 (0.924).

## 5. Tie check and tiebreakers
Top two (V1 0.945, V3 0.941) are within 0.05 (gap 0.004). V2 is also within 0.05 of both (gap 0.021 to V1). Tiebreaker 1, debate points won (round 2 final positions, per-point verdicts):
- V1 about 1.5: C-006 (no header sha, shared with V2) and its :95 "newest first" fix inside C-004. It lost C-001, C-002, C-005, C-007, C-008, C-010.
- V2 about 9: S-001 (shared), C-001, C-002 (delete the untagged route, all three advocates converge), C-004 core, C-005, C-006, C-007, C-008, C-010.
- V3 about 8.5: S-001, S-002, C-001, C-003 (fetch-before-list concern, mechanism later changed to ls-remote), C-004 (leave AD:13), C-005, C-008, C-009 (five tests derive from its T1 to T6), C-010. It lost C-002 and C-006.
Tiebreaker 1 applied to the top two: V3 beats V1. Tiebreaker 2 (Correctness count) would have favored V1 (4 vs 3) but is not reached.
Final ranking by the stated rule: 1. V3, 2. V1, 3. V2. Caveat for the lead: V2 leads the debate tally (9) and is within 0.05 of both; if the tiebreak is applied to the whole band the order would be V2, V3, V1. Content notes: V1 and V2 both omit V3's tag-visibility guard (SKILL:71 lists local tags before the only fetch at :91); V3's T4 regex and its Wave 0 fetch need the round 2 fixes before use.

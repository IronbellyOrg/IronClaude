# Scoring pass 2 (reverse order: V3, V2, V1)

Status: complete (sections 1 to 5). Order evaluated: Variant 3 (qa), Variant 2 (refactorer), Variant 1 (architect).
Sources read: seed-brief.md, three variants, diff-analysis.md, round-2-advocate-1/2/3, invariant-probe.md (empty table), repo spot checks below.
Repo checks run or read this pass (all read-only): SKILL.md lines 41-107, 155-199, 268-354; test_post_release_base_branch.py (all); additive-diff.md (all); sibling REL design lines 115-129, 196-217, 244-307; RT design lines 126-147, 222-236; git tag/cat-file/rev-list on v6.1.0; grep of `\bA.E\b` (hits "are" 16x in SKILL.md); Makefile 109-125, 178; docs/testing/v6.0.0 README and manifest.

## 1 Quantitative (formula: 0.30*RC + 0.25*IC + 0.15*SR + 0.15*DC + 0.15*SC)

| Metric | V3 | V2 | V1 |
|---|---|---|---|
| RC (of 12: R1 x5, R2..R8) | 11.9/12 = 0.992 (R2 0.9: SKILL:159 and command:77 unlisted) | 11.85/12 = 0.988 (R2 0.85: command:40, command:77, SKILL:305 unlisted) | 11.75/12 = 0.979 (R2 0.95: command:77; R5 0.8: no owner question on deleting D/E or on ancestry stop) |
| IC (claims sampled, contradictions) | 25, 4 => 0.840 | 27, 4 => 0.852 | 28, 3 => 0.893 |
| SR (of 40 sampled) | 38/40 = 0.950 | 38/40 = 0.950 | 37/40 = 0.925 |
| DC (resolved / sampled refs) | 12/12 = 1.000 | 12/12 = 1.000 | 11/12 = 0.917 (unresolved: "D5.2" in section 9; V1 has only D1 to D5) |
| SC (H2 count / max 9) | 9/9 = 1.00 | 9/9 = 1.00 | 9/9 = 1.00 |
| **quant** | **0.950** | **0.952** | **0.943** |

IC contradictions found (each checked against a source line):
- V3: (a) "SKILL :96 says newest first" but the phrase is on line 95 (line 96 is the glob list); (b) "REL line 249, cut 6, MERGE_SHAPE" but cut 6 is line 250; (c) T4 regex `(?i)\bA.E\b` matches the word "are" 16 times in SKILL.md alone, so T4 cannot pass; (d) its D2 says one grep checks deletion, but its edit list skips SKILL:159 and command:77, which `five[- ]workstream` still hits.
- V2: (a) header "Status: STUB" on a finished file; (b) D2 "Nobody asked for them in two of three runs" vs CC section 4 (guides written in v5.0.0 and PR 1258, skipped only in v6.0.0); (c) D5 puts "stop if no tag" in Wave 0 but SKILL:71 lists local tags and the only `--tags` fetch is SKILL:91 (Wave 1), so a tag made in another session gives a false STOP; (d) rejects the retire note because the folder "would still say five workstreams", yet leaves command:40 and :77.
- V1: (a) S4 edits :74 to "tagged tree" while :59, :91 (pinned) and the :304 row still say "tree"; (b) S8 needs the record's tested commit but section 7 cuts "parsing the record in the skill"; (c) "SKILL.md 354 to about 351" but S7 is -3 and S8 is +3, S2 is net 0.

## 2 Qualitative, Variant 3 (qa), scored first
V3 Completeness-1 | evidence: section 1 D1 to D5 each with Answer, Reason, One-line reversal; sections 2,3,4,7,8 present | MET
V3 Completeness-2 | evidence: D4b "Wave 0 lists local tags before Wave 1's fetch"; D4a untagged anchor; T2 one-line trap | MET
V3 Completeness-3 | evidence: section 9 "Whether record.sh ships" and section 6 "Merge order" with piece 3 | MET
V3 Completeness-4 | evidence: section 5 "Acceptance on the first real release (a reviewer checks each mechanically)", six checks | MET
V3 Completeness-5 | evidence: section 7 "Deliberately left out", 11 bullets (no flag, no record read, no renumbering) | MET
V3 Correctness-1 | evidence: SKILL:96 cited for "newest first" (real line 95); REL 249 for cut 6 (real 250); T4 hits "are" | NOT MET
V3 Correctness-2 | evidence: T4 cannot pass after its own edits ("are" x16; SKILL:159 and command:77 still say five-workstream) | NOT MET
V3 Correctness-3 | evidence: roles daily/staging/release and D1 to D5, T1 to T6 used the same way throughout | MET
V3 Correctness-4 | evidence: D2 "checkable with one grep" vs edit list omitting SKILL:159 that the grep matches | NOT MET
V3 Correctness-5 | evidence: header lists commands re-run: `git tag --list v6.1` empty, `cat-file -t` tag (I reproduced all three) | MET
V3 Structure-1 | evidence: sections 1 to 9: decisions, edit list, untouched, handoffs, tests, registration, left out, questions, unchecked | MET
V3 Structure-2 | evidence: uniform "## n Title" H2 with tables, no skipped levels | MET
V3 Structure-3 | evidence: section 3 untouched vs section 7 left out vs section 6 registration are separate | MET
V3 Structure-4 | evidence: ids D1 to D5, T1 to T6, "Mismatch 1" to "Mismatch 6", "(CC section 4)" cross refs | MET
V3 Structure-5 | evidence: spec form: decisions table, file/lines/test edit table, tests table, owner questions | MET
V3 Clarity-1 | evidence: D4c "newest prior manifest whose tag is below" never says newest by what; section 9 leaves it open | NOT MET
V3 Clarity-2 | evidence: edit rows give exact lines and sizes, e.g. "SKILL.md | 76, 96, 99 | 3 lines in place" | MET
V3 Clarity-3 | evidence: each H2 states one purpose by its title and first line | MET
V3 Clarity-4 | evidence: line 5 defines CC, RT, REL, ID; "mainline" and roles defined in header | MET
V3 Clarity-5 | evidence: section 8 "Should a failed ancestry check STOP? ... WARN: ... STOP: ..." with recommendation | MET
V3 Risk-1 | evidence: A-001 residual risk "both would silently follow" GitHub default; v1.4.1 vs v1.4.10 "worst silent error" | MET
V3 Risk-2 | evidence: every decision has a one-line reversal; D4b fetch-first; T4/T5 guards | MET
V3 Risk-3 | evidence: "Becomes untested ... the first real release is their test"; stale deferred:P4 row "fails" | MET
V3 Risk-4 | evidence: record.sh unbuilt (REL line 306); piece 3 Q1 flip Mismatch 6; remote needed for ancestry test | MET
V3 Risk-5 | evidence: reviewer check "git diff -U0 -- SKILL.md | grep -c ... must print 0"; six acceptance checks | MET
V3 Invariant-1 | evidence: D4c "with no manifest, the highest tag below"; D4b "no match: STOP and print the tags" (zero/one/many) | MET
V3 Invariant-2 | evidence: D5 header "<tag> at <40 hex>" vs release result merge_commit; old D/E manifest keys "ignored" | MET
V3 Invariant-3 | evidence: D4b fetch order gap (:71 vs :91); T2 "exactly one such line" pin trap | MET
V3 Invariant-4 | evidence: Mismatch 3 "WARN bullet moves to line 72"; "6 parametrized cases and 7 plain tests" (I counted 6 and 7) | MET
V3 Invariant-5 | evidence: "Shared file" row: HOW-WE-WORK 237/353 vs piece 3 rows; parity test fails if copy stale | MET
V3 subtotals: Completeness 5, Correctness 2, Structure 5, Clarity 4, Risk 5, Invariant 5 = 26/30 => qual 0.867. Floor: Invariant 5/5 passes.

## 3 Qualitative, Variant 2 (refactorer)
V2 Completeness-1 | evidence: D1 to D5 with "Reverse"; section 2 (15 rows), 3, 4, 5, 6, 7, 8 all present | MET
V2 Completeness-2 | evidence: section 7 "non-vX.Y.Z tags (v3.9, two archive/ tags)"; section 6 sync-dev orphan templates | MET
V2 Completeness-3 | evidence: section 4 "Land this PR after pieces 2 and 3, or rebase and re-copy" | MET
V2 Completeness-4 | evidence: section 5 "Run before commit" pytest list plus make sync-dev and verify-sync; "must stay green with NO edit" | MET
V2 Completeness-5 | evidence: section 7 "Deliberately left out", 12 bullets | MET
V2 Correctness-1 | evidence: D2 "Nobody asked for them in two of three runs" contradicts CC section 4 (written in v5.0.0 and PR 1258). Cited lines held | NOT MET
V2 Correctness-2 | evidence: net -10 lines, no new machinery; edits implementable and pins stay green (checked test file) | MET
V2 Correctness-3 | evidence: "previous_tag" kept and redefined in RUN header, manifest, report | MET
V2 Correctness-4 | evidence: D1 to D5 agree with section 2 and 5; only stale "Status: STUB" label, treated as minor | MET
V2 Correctness-5 | evidence: D4 "`git tag --list 'v6.0'` printed nothing"; Makefile cp-only and `diff -rq` (I read both) | MET
V2 Structure-1 | evidence: sections 1 to 9 in decision, edit, untouched, handoff, tests, registration order | MET
V2 Structure-2 | evidence: H2 sections with H3 D1 to D5 and tables | MET
V2 Structure-3 | evidence: section 3 untouched table vs section 7 left out list | MET
V2 Structure-4 | evidence: row numbers 1 to 15 cited as "(row 9)", "rows 11 and 12 of section 2" | MET
V2 Structure-5 | evidence: decisions with reverse lines, edit table with pinned-test column, test table | MET
V2 Clarity-1 | evidence: D4 "tag recorded in the newest prior manifest below" has no rule for newest; section 9 admits SKILL:95 is silent | NOT MET
V2 Clarity-2 | evidence: row 1 lists 22 blocks by line; section 5 names three test functions | MET
V2 Clarity-3 | evidence: each H2 has a single stated job | MET
V2 Clarity-4 | evidence: line 5 "SKILL = ...; CMD = ...; CC = ...; piece 1 = identity file" | MET
V2 Clarity-5 | evidence: section 8 five questions with "Yes:/No:" consequences and recommendation | MET
V2 Risk-1 | evidence: A-001 "check would pass without proving the merge-back"; warn "may need a rebase"; Q1 flip | MET
V2 Risk-2 | evidence: every decision carries "Reverse:"; stop message text drafted | MET
V2 Risk-3 | evidence: D4 STOP message "nothing was written"; warn finding tells reader to rebase | MET
V2 Risk-4 | evidence: section 9 piece 3 PR A wording unwritten; GitHub default may move | MET
V2 Risk-5 | evidence: section 5 pytest command list and verify-sync gate | MET
V2 Invariant-1 | evidence: baseline "the last post-released tag, or none"; exact match for v1.4.1 vs v1.4.10 | MET
V2 Invariant-2 | evidence: old v5/v6 manifests keep D/E keys, "drop those two keys when carrying forward", schema_version stays 1 | MET
V2 Invariant-3 | evidence: "SKILL:76 and additive-diff.md:13 diff from the previous tag, while :7 and :52 treat the prior manifest as baseline" | MET
V2 Invariant-4 | evidence: section 4 "Item 3 lists 8 files ... Mismatch (list incomplete)"; section 9 newest-by-version note | MET
V2 Invariant-5 | evidence: "pieces 2, 3 and this one all edit HOW-WE-WORK.md and CHANGELOG.md ... re-run the cp" | MET
V2 subtotals: Completeness 5, Correctness 4, Structure 5, Clarity 4, Risk 5, Invariant 5 = 28/30 => qual 0.933. Floor passes.

## 4 Qualitative, Variant 1 (architect)
V1 Completeness-1 | evidence: section 1 D1 to D5 with Reversal; sections 2 to 9 cover edit list, untouched, handoffs, tests | MET
V1 Completeness-2 | evidence: D4b "a prefix such as v6.1 ... now stops and lists the tags"; "If the tag message cites no record, C runs exactly as today" | MET
V1 Completeness-3 | evidence: section 9 "record.sh is unbuilt"; section 4 P3 asks (a) to (d) | MET
V1 Completeness-4 | evidence: section 5 "After edits run: uv run pytest ... then make sync-dev and make verify-sync" | MET
V1 Completeness-5 | evidence: section 7 table "Cut / Why / Trigger to add it", 10 rows | MET
V1 Correctness-1 | evidence: checked SKILL:95, REL:248, v6.0.0 README:12, manifest:5, report:94 all hold; only own total 354 to 351 off | MET
V1 Correctness-2 | evidence: S8 "idle text until then" (section 9) plus schema bump and leading-v rule break "smallest set of edits" | NOT MET
V1 Correctness-3 | evidence: P1/P2/P3, "baseline tag" tied to previous_tag at R1 row; consistent | MET
V1 Correctness-4 | evidence: S4 "tagged tree" at :74 vs :59/:91/:304 "tree"; S8 reads record vs section 7 "parsing the record" cut | NOT MET
V1 Correctness-5 | evidence: D4b "git tag --list 'v6.1' prints nothing" run; line cites with UNVERIFIED flags in section 9 | MET
V1 Structure-1 | evidence: sections 1 to 9 same logical order as the others | MET
V1 Structure-2 | evidence: "## n." H2 with tables, consistent | MET
V1 Structure-3 | evidence: untouched (3), left out with triggers (7), registration (6) separate | MET
V1 Structure-4 | evidence: ids S1 to S8, R1 to R3, T1 to T3, M1, H1 to H4, TX cross-cited ("row S8", "open question 1") | MET
V1 Structure-5 | evidence: decisions with reversal, id-keyed edit list with test column, tests table | MET
V1 Clarity-1 | evidence: S5 "'newest first' means highest tag in the manifests ... not file time (a checkout gives every file the checkout time)" | MET
V1 Clarity-2 | evidence: S6 "98, 136, 157, 159, ... 332 | 15 lines, 1 phrase each" with named rewrites | MET
V1 Clarity-3 | evidence: each H2 has one job; section 8 titled "no answer needed to start" | MET
V1 Clarity-4 | evidence: line 5 "CC = ...; P1/P2/P3 = the sibling designs" | MET
V1 Clarity-5 | evidence: section 8 five questions with Keep/Remove/Formalize consequences and recommendation | MET
V1 Risk-1 | evidence: S4 cites the documented false finding at release-procedure.md:195; GitHub default may leave daily; missed delta | MET
V1 Risk-2 | evidence: section 7 "Trigger to add it" column; each decision has a Reversal | MET
V1 Risk-3 | evidence: D3 "If the tag message cites no record, C runs exactly as today"; D1 failed check "Stay a WARN" | MET
V1 Risk-4 | evidence: P3 PR A may not accept asks 4(a), 4(b); record.sh unbuilt | MET
V1 Risk-5 | evidence: four named tests plus pytest list and verify-sync (section 5) | MET
V1 Invariant-1 | evidence: S5 "newest prior manifest if one exists, else the highest tag below"; prefix lists candidates | MET
V1 Invariant-2 | evidence: T2 schema_version 1 to 2 "so a missing D or E block reads as retired"; carried_forward_from | MET
V1 Invariant-3 | evidence: S8 "checked, never assumed" tree equality; S4 tag vs tree guard | MET
V1 Invariant-4 | evidence: line-neutral rule "keep lines 41, 74 and 91 numbers"; "P2's list ... is short by seven" (I counted seven) | MET
V1 Invariant-5 | evidence: P3 (c) "whichever merges second must redo the byte copy and make verify-sync" | MET
V1 subtotals: Completeness 5, Correctness 3, Structure 5, Clarity 5, Risk 5, Invariant 5 = 28/30 => qual 0.933. Floor passes.

## 5 Combined and ranking (combined = 0.5*quant + 0.5*qual)
| Variant | quant | qual | combined |
|---|---|---|---|
| V2 refactorer | 0.952 | 0.933 | 0.943 |
| V1 architect | 0.943 | 0.933 | 0.938 |
| V3 qa | 0.950 | 0.867 | 0.908 |

Edge-case floor: V1 5/5, V2 5/5, V3 5/5 on Invariant and Edge Case; all eligible as base.
Top two (V2, V1) are 0.004 apart, within 0.05 (V3 is 0.030 behind V1, also inside the band). Tiebreakers applied:
1. Debate points won (final positions after round 2, else the round-1 majority): V2 9 (S-001, C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-010); V3 9 (S-001, S-002, C-001, C-003, C-005, C-007, C-008, C-009, C-010); V1 1 full (C-006) plus shares of C-004 (the :95 fix) and C-009. V1 lost its S8, schema bump, retire lines and the untagged route (A1 conceded C-002 and C-005 in round 2). V2 beats V1 on this tiebreaker.
2. Correctness count (not needed): V2 4, V1 3, V3 2.
3. Input order (not needed).
Ranking: 1 V2, 2 V1, 3 V3. Note for the merge: V3's unique finds (fetch before listing, one-line WARN pin trap, acceptance checks) are worth folding into V2; V3's T4 regex and its :96 and REL 249 cites must be fixed first.
Not checked: sibling design claims not at the cited lines I read (ID lines 119-125, test_routing_* test internals), the PR 1258 values, and whether any variant's new tests pass (none was run).

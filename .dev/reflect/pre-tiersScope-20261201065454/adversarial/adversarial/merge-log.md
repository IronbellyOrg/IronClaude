# Merge Execution Log

## Metadata

- Base: Variant 3 (reviewer-3, opus:refactorer), `variant-3-original.md`
- Executor: merge-executor agent
- Plan: `refactor-plan.md` (14 planned changes; auto-approved 2026-12-01T08:06:33Z)
- Merged output: `/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/reflect/pre-tiersScope-20261201065454/adversarial/merged-card.md`
- Shape followed: `/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/reflect/pre-issue916Ironbell-20261201041318/adversarial/merged-card.md` (section layout and provenance style only)
- Changes applied: 14 of 14
- Status: success
- Timestamp: 2026-12-01T08:19:29Z (post-merge validation run)
- Method: both files were created as stubs (headings with placeholders) and filled section by section with Edit; the validation run found 0 placeholders left in the merged card.

## Changes Applied

### Change 1: M1 Blocking (Decision), Task 8's acceptance grep cannot see docs line 50
- **Status**: Applied
- **Source**: V3 F1 (base); V1 F1 (per-line account, corroboration)
- **Target**: merged card, M1 (restructure)
- **Before**: V3 F1 bold-lead paragraph with Evidence, Fix and Confidence 0.7 sub-bullets; V1 F1 separate, graded "Blocking (Decision)" with a "Borderline Medium" hedge and a looser fix.
- **After**: M1 with Grade (Blocking (Decision), affected action "the Task 8 acceptance check (plan line 107)", A-001 clause), V3's statement kept exactly, V1's per-line account (lines 3, 33 and 194 caught; line 50 matches nothing), What changes if corrected, Raised by V1 F1 and V3 F1 (folds A-001), debate confidence 97% (C-001), four citations (plan line 107, docs:50, source.md:18, plan:104 [debate]), V3's fix pattern `wait(s|ing)? for \[?issue #?932`, and one INV-014 cross-reference sentence (no grade change).
- **Provenance tag**: `<!-- Source: V3 F1 (base) restructured with V1 F1 (per-line account, corroboration) → M1, Change #1, Disposition: merged-from-multiple, Decision basis: debate C-001 (unanimous, 97%) and A-001 (accepted by all three advocates) -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 2: M2 Medium, the plan narrows the spec's edit scope
- **Status**: Applied
- **Source**: V3 F3 (base); V1 F2 (`tiers.md:68`); debate Round 2 (eight cleanup-audit lines)
- **Target**: merged card, M2 (modify)
- **Before**: V3 F3 named three cleanup-audit lines (SKILL.md:68, :95; commands/cleanup-audit.md:46) and the Haiku-only guard, with no fix; V1 F2 named `tiers.md:68` and wrongly said the spec also excludes it.
- **After**: M2 with the scope narrowing attributed to plan line 21 against source.md:25 (X-001); groups (a) `tiers.md:68` [V1], (b) all eight cleanup-audit lines [V3 three, debate five], (c) the guard at test:323-330 [V3]; V3's grade reason kept with docs:140; fix derived from the debate; one sentence pointing to INV-009, INV-010 and INV-011. V1's spec attribution dropped.
- **Provenance tag**: `<!-- Source: V3 F3 (base) + V1 F2 (tiers.md:68) + debate Round 2 (full list of eight cleanup-audit lines) → M2, Change #2, Disposition: merged-from-multiple, Decision basis: debate C-004 (unanimous Medium, 93%) and X-001 ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS (heading reworded; see Deviations D-1)

### Change 3: M3 Medium, docs line 39 becomes false and Task 8 does not point at it
- **Status**: Applied
- **Source**: V3 F2 (base)
- **Target**: merged card, M3 (modify: line 45 removed)
- **Before**: V3 F2 covered docs lines 39 and 45; fix "add lines 39 and 45 to Task 8's reading list".
- **After**: M3 covers line 39 only (plan:49, test:325, plan:104, plan:107); fix adds line 39; one "Dropped" line records line 45 and its reason (allow-list context, docs:41-45, plan:19).
- **Provenance tag**: `<!-- Source: V3 F2 (base), line 45 removed → M3, Change #3, Disposition: modified, Decision basis: debate C-006 (unanimous Medium on line 39, 90%) ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 4: M4 Medium, the parity test drops the spec's "(README excluded)"
- **Status**: Applied
- **Source**: V2 F1 (statement, What changes if corrected); V3 F7 (present-file facts)
- **Target**: merged card, M4 (replaces V3 F7's Note and its reasoning)
- **Before**: V2 F1 graded Blocking (Decision); V3 F7 graded Note with the reasoning that a future README compares None with None.
- **After**: M4 graded Medium (majority 2 of 3, 72%); statement from source.md:16 and plan:91; facts (no plugin README today; source README has no frontmatter; a plugin README with a `model:` line would fail; a plugin file "whose source is missing" fails, test:122-131); fix `path.name != "README.md"` as at test:196 (docstring :191); dissent: V1 advocate holds Note.
- **Provenance tag**: `<!-- Source: V2 F1 (statement, What changes if corrected) + V3 F7 (present-file facts) → M4, replaces V3 F7's Note and its reasoning, Change #4, Disposition: merged-from-multiple, Decision basis: debate C-002 (majority 2 of 3 Medium, 72%) ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 5: M5 Medium, the parity test has no guard against finding zero files
- **Status**: Applied
- **Source**: V3 F6 (base)
- **Target**: merged card, M5 (preserve, one sentence reworded)
- **Before**: "The repo's other parity tests guard against this."
- **After**: "Other tests in the repo guard against this (for example `tests/agents/test_tavily_tool_parity.py:51`)." Fix `assert files`, checked on the list after any README skip (INV-012). A clarifying clause notes that the "M1" inside the quoted assertion message is that test file's own label (Deviations D-2).
- **Provenance tag**: `<!-- Source: V3 F6 (base) → M5, Change #5, Disposition: modified (one sentence reworded), Decision basis: debate C-008 (unanimous Medium, 90%) ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 6: M6 Medium, the spec's "behaviour does not change" holds only in a tier workspace
- **Status**: Applied
- **Source**: V3 F4 (base); V1 F3 (plugin-user exposure)
- **Target**: merged card, M6 (modify: V1's exposure appended; tag dropped)
- **Before**: V3 F4 "Medium, consumer-unknown", evidence source.md:7, docs:17, test:26-28; V1 F3 said the plan carries the sentence and the 12 "fail".
- **After**: M6 keeps V3's spec-premise framing; evidence source.md:7, docs:12, :17, test:26-28 and tiers.md:60 (scoped to issue workers and judges); outcome for the 12 UNVERIFIED, no failure claimed; V1's plugin exposure (`plugins/superclaude/agents/workflow-reviser.md`) appended; one sentence pointing to INV-005. `consumer-unknown` tag and V1's withdrawn claims not carried.
- **Provenance tag**: `<!-- Source: V3 F4 (base) + V1 F3 (plugin-user exposure) → M6, Change #6, Disposition: merged-from-multiple, Decision basis: debate C-005 (unanimous Medium, 90%) and X-002 ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 7: M7 Medium, Task 1's named reads omit the computed model choice for `confidence-calibrator`
- **Status**: Applied
- **Source**: debate shared assumption A-003 (no card)
- **Target**: merged card, M7 (new finding)
- **Before**: [Finding did not exist in any card]
- **After**: M7 labelled "Raised in the debate (shared assumption A-003), not by a card"; statement and nine [debate] citations (plan:28; SKILL.md:1219-1233, :1227, :344, :619; confidence-calibrator.md:6; reflection-rubric.md:139; calibration.yaml:30; source.md:17); UNVERIFIED items kept; fix; grade reason; one sentence pointing to INV-004.
- **Provenance tag**: `<!-- Source: debate shared assumption A-003 (V3 advocate R1; all three advocates REJECT, Medium, R2) → M7 (new finding, no card source), Change #7, Disposition: merged-from-multiple, Decision basis: debate A-003 (unanimous, 92%) ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 8: M8 Note, Task 1 leaves no record of the retry.md re-check
- **Status**: Applied
- **Source**: V3 F8 (base); V2 F2 (record point, evidence)
- **Target**: merged card, M8 (modify)
- **Before**: V3 F8 Note ("Task 1 drops the spec's instruction ... nothing changes"); V2 F2 Blocking (Missing).
- **After**: M8 graded Note; substance met (retry.md inside the sweep, 0 matches for the 12, lines 187-189 are the adviser launch rules), record missing; V3's second sentence kept; citations source.md:17, plan:28, retry.md:187, :189, coverage-matrix.md:18.
- **Provenance tag**: `<!-- Source: V3 F8 (base) + V2 F2 (record point, evidence) → M8, Change #8, Disposition: merged-from-multiple, Decision basis: debate C-003 (unanimous Note, 95%) and A-002 ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 9: M9 Note, the developer guide's model-line sentence is stale
- **Status**: Applied
- **Source**: V3 F5 (base)
- **Target**: merged card, M9 (grade Medium to Note)
- **Before**: V3 F5 "Medium (follow-up)", evidence guide:414, no fix.
- **After**: M9 graded Note; guide:414 kept; added that it was already wrong (test:159-161; `claude-gw-tier3` is none of the worker pins, docs:43) and is outside source.md:25 and plan:21; fix line derived from the plan's "What changes if corrected" text (Deviations D-3).
- **Provenance tag**: `<!-- Source: V3 F5 (base), grade lowered Medium to Note → M9, Change #9, Disposition: modified, Decision basis: debate C-007 (unanimous Note after Round 2, 92%) ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 10: M10 Note, Task 1 could adapt the part-1 sweep script
- **Status**: Applied
- **Source**: V3 F9 (base)
- **Target**: merged card, M10 (claim corrected)
- **Before**: "The part-1 script already runs the same per-name sweep over skills and commands, and could be reused with the 12 names plus `src/superclaude/cli`."
- **After**: `.dev/issues/916/sweep-callers.sh:2-5` lists the 32 agents moved to `inherit` (not the 12), searches only skills and commands Markdown with a same-line "model" filter and a fixed `cd` (line 1); its regex can be copied, the script cannot be rerun as is. V3's adaptation anchor (the 12 names plus `src/superclaude/cli`) kept in the statement and fix.
- **Provenance tag**: `<!-- Source: V3 F9 (base), claim corrected → M10, Change #10, Disposition: modified, Decision basis: debate C-013 (unanimous Note, 90%) ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 11: Verdict line and per-finding "What changes if corrected"
- **Status**: Applied
- **Source**: V2 verdict line and finding fields (S-001, S-003)
- **Target**: merged card, Verdict section and every finding
- **Before**: V3 had no verdict line and no "What changes if corrected" field.
- **After**: Verdict "FAIL. One Blocking finding (M1). Six Medium (M2-M7) and three Note (M8-M10) findings do not block." plus INV-014 (HIGH, raised by no card) open and blocking convergence. All 10 findings carry "What changes if corrected" (validation count 10 of 10).
- **Provenance tag**: `<!-- Source: V2 verdict line (form) + debate Scoring Matrix grades → Verdict, Change #11, Disposition: merged-from-multiple, Decision basis: debate S-001 and S-003 (unanimous); invariant-probe.md gate (INV-014) -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 12: "Folded or not carried" section
- **Status**: Applied
- **Source**: `debate-transcript.md` "Rejected or not carried"; refactor plan "Changes NOT Being Made"
- **Target**: merged card, new section after Findings
- **Before**: [Section did not exist]
- **After**: 14 bullets: V1 F1's looser fix and hedge; V1 F2's spec attribution; V1 F3's "plan carries" and "fail" claims; the `consumer-unknown` tag (V1 F3 and V3 F4); V1 F4, F5, F6 rejected; V2 F1 and V2 F2 Blocking grades withdrawn; V2 F3 resolved by INF-019 with its false sub-claim; V3 F2's line 45; V3 F5's Medium grade; V3 F7's conditional reasoning; V3 F9's "same sweep" claim.
- **Provenance tag**: `<!-- Source: adversarial/debate-transcript.md "Rejected or not carried" + refactor plan "Changes NOT Being Made", Change #12, Disposition: merged-from-multiple, Decision basis: debate Round 2 concessions and Scoring Matrix -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 13: "Probe notes (raised by no card)" section
- **Status**: Applied
- **Source**: `invariant-probe.md`
- **Target**: merged card, new section
- **Before**: [Section did not exist]
- **After**: statement that these are not findings and carry no grade, and that the gate is blocked by INV-014 (depth standard, no Round 3, no person to accept the risk); one line each for INV-014 (HIGH), INV-004, INV-005, INV-009, INV-010, INV-011 (MEDIUM); LOW IDs INV-001, -002, -003, -006, -007, -008, -012, -013 listed with a pointer to the table.
- **Provenance tag**: `<!-- Source: adversarial/invariant-probe.md (Round 2.5 fault-finder), not a card, Change #13, Disposition: modified (IDs and one-line statements only), Decision basis: refactor plan Change 13 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 14: "What the cards checked" and "Not checked"
- **Status**: Applied
- **Source**: "Checked, no defect" sections of V1, V2, V3; V1's and V2's disclosures; judges (Completeness 1)
- **Target**: merged card, final two sections
- **Before**: [Sections did not exist in merged form]
- **After**: What the cards checked: 12 tagged bullets (V3's list in full; V1's counts with the "12 + 21" truncation noted; V2's checks). Not checked: V1 truncated and its self-confidence not delivered; V2 ran no commands or tests; no card audited spec item 5 (Task 9, `blocker.md`); the outcome for the 12 outside a tier workspace is UNVERIFIED.
- **Provenance tag**: `<!-- Source: union of the V1, V2 and V3 "Checked, no defect" sections (V3's list in full), Change #14, Disposition: merged-from-multiple, Decision basis: refactor plan Change 14 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

## Deviations and Dropped Anchors

No planned change was halted. No anchor in the plan's "Threshold and Anchor Preservation" table was dropped or paraphrased without the disposition the plan gives it. The editorial points below change no anchor value.

### Editorial deviations (no anchor affected)
- **D-1 (Change 2, M2 heading)**: the plan's change title says the plan "leaves sentences it makes false". The card heading reads "leaves text it makes false or stale". Reason: M2 keeps V3's grade reason that the cleanup-audit text in (b) is "stale rather than plainly false", and (c) is a test guard, not a sentence; the verbatim title would contradict the grade line inside the same finding. Only `tiers.md:68` becomes plainly false.
- **D-2 (Change 5, M5 citation)**: V3's quoted assertion message `assert files, "... (vacuous; M1)"` is kept exactly; a clause was added saying that this "M1" is the test file's own label, not this card's M1, so the internal-reference check does not misread it.
- **D-3 (Changes 8, 9, 10, Fix lines)**: the instructions require a Fix line on every finding. Where the source card gave no fix text, the Fix line was derived only from the plan's own text: M8 "one line in Task 1"; M9 "a follow-up line in the pull request or a backlog issue" (the plan's "What changes if corrected" text); M10 from V3 F9's own words ("reused with the 12 names plus `src/superclaude/cli`") corrected to "adapt, not rerun" per C-013. Each is tagged Disposition: modified with its basis.
- **D-4 (Change 1, M1 wording)**: "What changes if corrected" uses the plan's "until line 50 is rewritten"; the Fix keeps V3's "until line 50 is fixed". Same meaning; both kept.
- **D-5 (header)**: a line defining "Plan", `source.md`, "docs" and "test" was added under the title so the short forms used in the plan's text (plan:91, docs:43, test:228-243) resolve. It adds no claim.

### Dropped or rewritten source anchors
Each entry gives: anchor or verbatim text; source variant; change number; decision basis; replacement target.
- `waiting for` (V1's fix: "add `waiting for` to the pattern"); V1 F1; Change #1 and #12; debate C-001, V1 conceded (R2 response 3), refactor plan "Changes NOT Being Made"; replaced by `wait(s|ing)? for \[?issue #?932` in M1 Fix, recorded in "Folded or not carried".
- "Borderline Medium" (V1 F1 hedge); V1 F1; Change #1 and #12; A-001 accepted by all three, V1 withdrew the hedge; replaced by M1 Grade "Blocking (Decision)".
- `docs/reference/model-aliases.md:45` ("No production model field changes here"); V3 F2; Change #3; debate C-006, R2-V3 response 3 (allow-list context, docs:41-45; plan:19); no replacement, recorded in M3 "Dropped" line and in "Folded or not carried".
- V3 F2 fix "add lines 39 and 45 to Task 8's reading list"; V3 F2; Change #3; debate C-006; replaced by M3 Fix "add line 39 to Task 8's reading list".
- V3 F2 label "Medium (follow-up candidate)"; V3 F2; Change #3; grades come from the debate (refactor plan Overview); replaced by M3 Grade "Medium".
- V3 F3 cleanup-audit list of three lines ("Three cleanup-audit texts", SKILL.md:68, :95; commands/cleanup-audit.md:46); V3 F3; Change #2; modified-with-rationale, debate C-004, R2-V3 response 4 (live Grep found 8 lines in 3 files); replaced by M2 (b), eight lines, all three of V3's kept.
- V1 F2 "Plan Constraints (plan line 21) and the spec (source.md:25) limit edits to the listed paths"; V1 F2; Change #2 and #12; debate X-001, V1 conceded; replaced by M2 statement (plan line 21 narrows source.md:25).
- V3 F4 tag "consumer-unknown" and V1 F3 tag "(consumer-unknown)"; V1 F3, V3 F4; Change #6 and #12; debate C-005 (the consumer is Task 8's docs rewrite; calibrator called the tag misapplied); no replacement, recorded in "Folded or not carried".
- V1 F3 "the plan carries over 'behaviour does not change'" and "makes them fail for users outside such a workspace"; V1 F3; Change #6 and #12; debate X-002 and C-005, V1 withdrew both (R2 response 2); replaced by M6 statement (premise at source.md:7; outcome UNVERIFIED).
- V1 F3 "The spec decided this (D13 and the plugin mirror)" and "`workflow-reviser` is documented as failing closed"; V1 F3; Change #6; the plan carries only V1 F3's plugin exposure, and the spec-premise framing comes from V3 F4 (source.md:7); no replacement.
- V2 F1 grade "Blocking (Decision)"; V2 F1; Change #4 and #12; debate C-002, V2 withdrew (R2 response 1); replaced by M4 Grade "Medium".
- V3 F7 grade "Note" and reasoning "a future one would compare 'no model line' with the source README's 'no model line', so the outcome is the same"; V3 F7; Change #4 and #12; debate C-002, V3 conceded the reasoning was conditional (R2 response 1); replaced by M4 facts (None with None passes only without a `model:` line).
- V3 F6 sentence "The repo's other parity tests guard against this."; V3 F6; Change #5; debate C-008, V3 R1 concession (common, not universal; test:193-198 has no such check); replaced by "Other tests in the repo guard against this (for example `tests/agents/test_tavily_tool_parity.py:51`)".
- V2 F2 grade "Blocking (Missing)" and its claim that the sweep "does not ensure the unrelated `implement-retry-adviser` calls are inspected"; V2 F2; Change #8 and #12; debate C-003 and A-002 (QUALIFY by all three), V2 withdrew (R2 response 2); replaced by M8 Grade "Note" and "Substance is met ... What is missing is the record".
- V3 F8 "Task 1 drops the spec's instruction ... so nothing changes"; V3 F8; Change #8; debate C-003 and A-002 (met in substance, not on record); replaced by M8 statement.
- V3 F5 grade "Medium (follow-up)"; V3 F5; Change #9 and #12; debate C-007, V3 conceded (R2 response 2); replaced by M9 Grade "Note".
- V3 F9 "already runs the same per-name sweep"; V3 F9; Change #10 and #12; debate C-013, V3 conceded (R1 concession 4, R2 response 5); replaced by M10 statement (lists the 32 `inherit` agents, not the 12; regex can be copied).
- V1 F4 (Task 7 "line 186"; lines 186-198, 201); V1 F4; Change #12; debate C-009 and X-003, V1 conceded; rejected, recorded in "Folded or not carried".
- V1 F5 (spec's "150"; `model-aliases.md:129-142`); V1 F5; Change #12; debate C-010, V1 conceded; rejected, recorded in "Folded or not carried".
- V1 F6 (Task 6 `tools:` warning; `tools:`, `effort:`, `permissionMode:`; frontmatter closes at line 5 or 6); V1 F6; Change #12; debate C-011, V1 conceded; rejected, recorded in "Folded or not carried".
- V2 F3 (coverage matrix edit-location row; `coverage-matrix.md:25`) and its sub-claim "The plan does preserve this restriction"; V2 F3; Change #12; debate C-012 (resolved by INF-019) and X-001 (sub-claim false); not carried, recorded in "Folded or not carried".
- V2 verdict reason "Two required instructions are missing from the plan."; V2 verdict; Change #11; debate S-001 (V2's form kept, basis taken from the merged grades); replaced by the merged Verdict.
- Per-finding self-reported confidences (V1 F1-F6: 0.6, 0.6, 0.4, 0.9, 0.9, 0.8; V2 F1-F3: 0.96, 0.98, 0.99; V3 F1-F9: 0.7, 0.6, 0.5, 0.5, 0.7, 0.6, 0.8, 0.7, 0.6) and card self-assessed confidences (V1 not delivered, V2 0.96, V3 0.7); V1, V2, V3; Changes #1-#10; refactor plan Overview (every finding carries debate confidence) and debate Metadata ("calibrated confidence ..., not the cards' self-reports"); replaced by each finding's debate confidence and by `calibration_weights` in the header (V1 0.60, V2 0.73, V3 0.82). V1's undelivered self-confidence is recorded under "Not checked".

## Post-Merge Validation

### Structural Integrity

- Heading hierarchy: PASS. One H1 (title), six H2 (Verdict, Findings, Folded or not carried, Probe notes (raised by no card), What the cards checked, Not checked), ten H3 (M1 to M10), all under Findings. No level gaps; no H3 outside an H2; no orphan subsections.
- Section ordering: PASS. Verdict; Findings (M1 to M10 in the plan's order: M1 Blocking; M2-M7 Medium; M8-M10 Note); Folded or not carried; Probe notes (raised by no card); What the cards checked; Not checked.
- Finding fields: PASS. Grade, Statement, What changes if corrected, Raised by, Debate confidence, Citations and Fix each counted 10 of 10.
- Provenance: PASS. Every finding block opens with a Source tag; a scan of the Findings section found 0 citation bullets and 0 Grade, Statement, What changes, Debate confidence, Fix or cross-reference lines without a `<!-- Source: ... -->` tag. Every modified or merged tag names a decision basis.
- Document flow: PASS. 0 placeholders left.

### Internal References
- Total references: 147 M-number occurrences (M1 to M10 only); 14 distinct INV IDs; 21 distinct debate IDs (A-001 to A-003, C-001 to C-013, S-001, S-003, X-001 to X-003); 4 named sections ("Probe notes", "Folded or not carried", "What the cards checked", "Not checked"); 3 named artifacts (`adversarial/debate-transcript.md`, `adversarial/invariant-probe.md`, `adversarial/base-selection.md`, relative to the merged card).
- Resolved: all. M1 to M10 exist in the card; INV-001 to INV-014 all exist in `invariant-probe.md`; every debate ID exists in `diff-analysis.md` and the debate Scoring Matrix; every named section exists in the card; the three artifacts exist in `adversarial/adversarial/`.
- Broken: 0. The "M1" inside V3's quoted assertion message (`tests/agents/test_tavily_tool_parity.py:51`) is that test's own label and is marked as such in M5 (D-2).

### Contradiction Re-Scan
- New contradictions introduced: 0.
- Checked: the Verdict counts (1 Blocking, 6 Medium, 3 Note) match the ten headings and Grade lines; each finding's grade matches its entry in "Folded or not carried" (M4 Medium vs V2 F1 Blocking withdrawn and V3 F7 Note moved; M8 Note vs V2 F2 Blocking withdrawn; M9 Note vs V3 F5 Medium lowered); M4's fix and M5's fix agree (README skip first, `assert files` on the list after it, INV-012); M1's "What changes if corrected" and the INV-014 probe note agree (the corrected pattern catches line 50; INV-014 is a separate gap, stated as a cross-reference, not a grade change); M6 ("holds only inside a tier workspace", a necessary condition) and INV-005 (not sufficient: the owner's role must include tier1b) do not conflict; M3's "Task 8 points the executor only at lines 3, 33, 50 and 194" and V3's checked item that "doc lines 3, 33, 50 and 194" are right agree; M4's hypothetical "plugin file whose source is missing" and V3's checked item "every plugin file has a source with the same name" (today) do not conflict.
- One potential contradiction was avoided before it was written: the plan's M2 title ("sentences it makes false") against M2's kept grade reason ("stale rather than plainly false"); the heading was worded "false or stale" (D-1).

### Threshold and Anchor Preservation Check

Each row of the plan's "Threshold and Anchor Preservation" table was checked by an exact-string search of the merged card (count = lines containing the string). Result per row:
- Task 8 grep line, "plan line 107": PASS, present (2), M1.
- Unmatched docs line, `docs/reference/model-aliases.md:50` (1) and "waiting for issue #932" (3): PASS, M1.
- Lines caught by the pattern, 3, 33, 194: PASS, "lines 3, 33 and 194" (1), M1.
- Fix pattern `wait(s|ing)? for \[?issue #?932`: PASS, present exactly (1), M1 Fix.
- V1's looser fix, add `waiting for`: dropped-with-rationale as planned; listed in "Folded or not carried" (bare `waiting for`, 2) and in this log's dropped-anchor list.
- Spec line for item 4, `source.md:18`: PASS (2), M1.
- Edit scope lines, "plan line 21" (2) and `source.md:25` (6): PASS, M2.
- Stale tiers sentence, `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68`: PASS (2), M2.
- Cleanup-audit lines, `SKILL.md:68, :95, :114`; `templates/final-report.md:77, :78, :79`; `commands/cleanup-audit.md:46, :56`: PASS, each string present (1 each), M2 (b); modified-with-rationale as planned (V3 named 3, the debate verified 8), logged.
- Haiku-only guard, `tests/skills/test_model_alias_policy.py:323-330`: PASS (2), M2.
- Docs line 39, `docs/reference/model-aliases.md:39`: PASS (2), M3.
- Docs line 45: dropped-with-rationale as planned; named in M3 "Dropped" line and "Folded or not carried", logged.
- Task 8 reading list, "lines 3, 33, 50 and 194 (plan:104)": PASS (1), M3.
- README clause, `source.md:16` (2) and `plan:91` (5): PASS, M4.
- Sibling README skip, `tests/skills/test_model_alias_policy.py:196` (2) and docstring `:191` (1): PASS, M4.
- Non-empty guard precedent, `tests/agents/test_tavily_tool_parity.py:51`: PASS (2), M5.
- Spec premise, `source.md:7`: PASS (4), M6.
- Docs tier-mode limits, `docs/reference/model-aliases.md:12`, `:17`: PASS (1), M6.
- Issue-worker stop evidence, `tests/skills/test_model_alias_policy.py:26-28` (2) and `tiers.md:60` (2): PASS, M6, scoped to issue workers and judges.
- Section 11.3, `SKILL.md:1219-1233` (1), `:1227` (1), `refs/reflection-rubric.md:139` (2), `SKILL.md:344` (1), `:619` (1), `confidence-calibrator.md:6` (2), `calibration.yaml:30` (2): PASS, M7.
- retry.md lines, `retry.md:187`, `:189` (1), `source.md:17` (4), `plan:28` (4), `coverage-matrix.md:18` (1): PASS, M8.
- Developer guide line, `SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414`: PASS (1), M9.
- Part-1 sweep script, `.dev/issues/916/sweep-callers.sh:2-5`: PASS (2), M10, claim corrected as planned.
- Counts: 12 `sonnet` sources (1), 32 `inherit` (2), 2 `opus` (1), 6 pins (1), 52 agents with a model line (2), 22 plugin `.md` files (2), 20 copies gaining a line ("20 named in Task 6", 1; "12 + 1 + 20", 1), 33 staged agent files ("33 (12 + 1 + 20)", 1; "33-file", 1): PASS, What the cards checked.
- Calibrated confidence, V1 0.60, V2 0.73, V3 0.82: PASS, header `calibration_weights` (1 each).
- Debate confidence per point, C-001 97%, C-004 93%, C-006 90%, C-002 72%, C-008 90%, C-005 90%, A-003 92%, C-003 95%, C-007 92%, C-013 90%: PASS, each present once on its finding's "Debate confidence" line.

Result: PASS. 26 of 26 rows present with their exact values or carry the planned disposition with a log entry.

### Dropped-Anchor Audit
- Accepted anchors in the plan: all present in the merged card with an inline requirement-level provenance tag (the Findings-section scan found 0 untagged citation bullets or field lines).
- Anchors dropped, paraphrased or rewritten: 23 entries, each recorded above under "Dropped or rewritten source anchors" with anchor or verbatim text, source variant, change number, decision basis and replacement target.
- Unaccounted-for accepted anchors: 0.
- Result: PASS.

## Summary
- Total changes planned: 14
- Successfully applied: 14
- Failed: 0
- Skipped: 0
- Editorial deviations: 5 (D-1 to D-5), none affecting an anchor value
- Post-merge validation: PASS (heading hierarchy, internal references, contradiction re-scan, threshold and anchor preservation, dropped-anchor audit)

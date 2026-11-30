# Round 1: Variant 2 Advocate (variant-2-original; qa)

## Position

Variant 2 got the verdict right and the coverage scope right, but its adherence count is too generous.

- **Verdict (keep).** PASS with zero Blocking (V2:8) is correct under the governing rule. No candidate finding meets the Decision, Missing or Safety test. Every source-required behaviour has a plan carrier, and the executor's QA treats the plan's `## Constraints` as binding: a quoted constraint breach is a B4 blocking finding (src/superclaude/skills/sc-implement-protocol/refs/qa.md:16,52; SKILL.md:111).
- **Coverage scope (keep).** V2 is the only card whose audited set spans all 47 matrix rows (V2:15; coverage.json:18-64). It also names the one source instruction the matrix dropped (V2:12; source.md:41 against coverage.json:52). V1 audited about 37 IDs (V1:16; diff X-007) and V3 audited 28 (V3:20).
- **Deviation classification (keep in part).** V2 refused to read the mechanical 20/47 as missing behaviour (V2:25; coverage.json:72-78). It also refused to adopt T1's omission count (V2:26). Both were correct for F1, F3 and F4 and for the label finding T1 F5.
- **Where V2 is wrong (concede).** "Fully adherent audit mappings: 47" (V2:17) is too high.
  - MODEL-TIERS still marks the old pair "**Tier 2, 2b, 3**" in their Status cells (MODEL-TIERS.md:117-118, 174-175). Plan:47 says only "preserve ... old score/price rows as historical". That is a real substance gap (INF-008), so it is Medium.
  - The Coder proposal in `model-tier-check.json` has no required content (plan:49, 56 against source.md:53). That is also Medium. The PR channel still carries the content verbatim (.dev/iterations/iteration-3/stories/926.md:29, plan:22, plan:49).
- **Merged verdict I argue for.** PASS. Zero Blocking. Two Medium: MF-02 and MF-03. Notes: MF-01, MF-07, MF-09, MF-10, MF-11, MF-13. Not defects: MF-04, MF-05, MF-06, MF-08, MF-12.

## Steelman of Variant 1

V1's strongest argument is that it is the most mechanically grounded card on the live-data path. Its "zero Medium" verdict follows from checking the risky executor steps one by one against code.

- **What it gets right.**
  - **Exact IDs.** The exact IDs and lowercase `qwen4-max` match source.md:50 and gateway-observations.json:9-10. The ID passes the `_ID` regex at models.py:65 (V1:22; verified).
  - **Cache precedence.** It is traced through `load()`: the cache is appended first and `max()` keeps the first equal item (models.py:233-244; V1:23).
  - **Alias policy.** The alias-policy negatives that must change are pinned to test_model_alias_policy.py:312-313 (V1:25).
  - **Reflect-profile test.** It does not depend on old IDs: the assertions check classes (V1:12,26; test_review_panel_reflect_profile.py:57-91).
  - **Labels.** They are a plan choice that follows the existing pattern. This matches T1 F5 (V1:13; t1-card.md:117-118).
- **Why that matters.** These are the places where a wrong plan would break tests or runtime selection. V1 shows the plan handles each of them.
- **Critique.**
  - **Smaller audit set than claimed.** It covers about 37 IDs, not the "about 20" it states (V1:16; diff X-007). It never examines INF-027, 028, 036-038 or 043-047. So its "all of them" adherent (V1:17) says nothing about the Coder proposal content (MF-03) or the #915 fact (MF-10).
  - **Missed Status cells.** It never looked at MODEL-TIERS Status cells (MF-02), although they fall inside its INF-001..026 range.
  - **Window citation is wrong.** It cites plan:20 and :37 for the 850K/900K windows, but neither figure appears in the plan (Grep of the plan for `850|900`: no match; diff C-014).
  - **Remote-fetch note is not a gap.** `_fetch` writes into the same `models.json` cache that `load()` reads (models.py:283-293, :236). It refuses a copy older than the cache (models.py:284-287). The hosted copy is this repo's own master file (models.py:59-61). So the planned local-cache precedence test (plan:37-38) already covers a fetched copy.

## Steelman of Variant 3

V3's strongest argument is that it is the only card that read the current documentation the plan must rewrite, and every substantive citation it gives checks out.

- **Retry text (row 1).** It found the sentence that is current and dated at once: retry.md:162 says "it now holds glm-5.3", which describes the deployed first Tier 3 slot (V3:13).
- **Status cells (row 2).** It found the Status cells that would keep the old pair "in use" after the swap. The cells are at MODEL-TIERS.md:117-118 and 174-175, and the Status vocabulary at :98-100 defines "**Tier N** (in use)" (V3:14).
- **Coder proposal (row 3).** It traced the concrete failure path if the Coder proposal carries only the slots. A model missing from `CCSESSION_MODEL_ORDER` sorts after the listed models (local-gateway-alias-proxy.py:363-366; README.md:688), so qwen4-max would lose its picker position (V3:15).
- **Challenges to T1 (V3:34-36).** These are grounded: gateway-observations.json:30-31 and the merged PR941 at d42e1b241.
- **Calibration and agreement.** Its calibration is the highest (calibration-3:20, C=0.83). Its row 3 matches T1 F2 (t1-card.md:104-107).
- **What it gets right.** Rows 2 and 3 are real substance gaps, and V2 missed both.
- **Critique: row 1 over-grades.**
  - The source offers two allowed options: "needs updating or explicit historical dating" (source.md:21). A plan that picks "update" has not dropped a requirement.
  - The risk V3 names, a false claim that deployed slots changed, is already forbidden by C4: "Do not claim deployed tiers changed" (plan:21). Plan:47 also requires that the executor "separate desired package contents from old deployed Coder slots".
  - So adding "or date" to the plan changes no decision, behaviour or acceptance check. That makes row 1 a Note, not Medium.
- **Critique: row 4 is not a deviation.** Plan:31 already places the checks in the existing suites the source names (source.md:40), as calibration-3:14 also notes. Labelling it "Drift" (V3:16) also leaves no audited unit for it (diff X-008).
- **Critique: coverage.** V3 audited only 28 units (V3:20). It never looked at INF-001..007, 025-030 or 039, and its "Fully adherent: 24" covers only that slice.

## Key strengths claimed

1. **Full coverage of the inventory.**
   - V2 counts 48 audited units: all 47 rows of coverage.json:18-64 plus one requirement the matrix missed (V2:15). No other card covers INF-001 to INF-047 end to end (diff C-003).
   - Evidence that the extra unit is real: source.md:41 says "Retain the story's quick written workflow, then implement its printed checked plan". coverage.json:52 (INF-035) quotes only the exclusion sentence from that line. The plan satisfies the instruction through `depth: quick` (plan:5) and is itself the printed checked plan.
   - calibration-2:31 confirms this independently.
2. **Correct grading of the mechanical number.**
   - V2:25 rejects reading the 20/47 overlap as missing behaviour.
   - coverage.json:11 shows the matcher ignores `## Constraints`. Yet the executor's QA compares every diff against those constraints, and a quoted breach is blocking (refs/qa.md:16,52).
   - So rows carried only by a constraint, for example INF-044 on C4 at plan:21, are enforced. They are not merely aspirational.
3. **Right split between executor work and PR work (V2:26).**
   - F3 (who writes the record) and F4 (sibling sequencing) are orchestration duties.
   - Sequencing is in fact already satisfied: #922 is merged at HEAD d42e1b241. The #915 work is in done (.dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/t3-pilot.md exists, by Glob), and its text is already in MODEL-TIERS.md:28-35.
4. **Correct treatment of T1 F1 (MF-10).**
   - V2:26 says the #915 no-smoke fact is kept by preserving the evidence.
   - Evidence: plan:49 copies gateway-observations.json byte for byte, and that file records the fact at :30-31. The record must "point to the gateway observations" (plan:49).
   - V3 reached the same downgrade independently (V3:34).
5. **The PR channel for the Coder content is real.**
   - The story file already carries the source.md:53 text word for word: "replace the existing slots, short aliases and model order together ... in the order required by #924 decision 10" (.dev/iterations/iteration-3/stories/926.md:29).
   - Plan:49 requires the story decisions and the later PR to stay aligned, and C5 (plan:22) retains them in the PR. So the PR proposal that the source asks for (source.md:53) is carried. Only the record's copy is thin; see the concession on MF-03.
6. **Honest scope disclosure.**
   - V2:24 says the tests are planned, not observed passes.
   - V2:31 says runtime, deployment and backend limits were not reviewed. This matches A-016 and makes no claim the evidence cannot back.

## Weaknesses identified in Variant 1

- **Internal count mismatch (X-007).**
  - V1 says "about 20 source requirements" but lists ranges that hold 37 IDs (V1:16). Its "Fully adherent ...: all of them" (V1:17) therefore has no definite base.
  - calibration-1:13,33 records the same problem.
- **Coverage hole.** Ten matrix rows are never examined: INF-027, 028, 036-038 and 043-047 (diff C-003). Those are exactly the Coder proposal (MF-03), #915 evidence (MF-10) and ownership (MF-13) rows.
  - V1:30 admits it "did not independently re-derive the T1 omission list".
  - So V1's "zero Medium" (V1:8) is unsupported for the proposal content.
- **Missed MF-02 inside its own range.** INF-008 (source.md:19) is in V1's INF-001..026, yet V1 never checks the Status cells at MODEL-TIERS.md:117-118 and 174-175.
- **Citation that does not support its claim.** V1:24 attributes "external 850K/900K" to plan lines 20 and 37. Grep of the plan for `850|900` finds no match. The figures come from source.md:51 and gateway-observations.json:28 (calibration-1:12).
- **Over-cautious remote-fetch note (V1:33).**
  - `_fetch` writes into the cache file that `load()` reads (models.py:283-293, :236) and refuses an older copy (:284-287). DEFAULT_URL is this repo's own master copy of ccsession-models.json (models.py:59-61).
  - The planned precedence test (plan:37-38) therefore covers the fetched-copy outcome. A hosted higher-version copy that still has the old IDs would need someone to bump master without this change, which is outside the plan's scope.
- **Off-taxonomy rows (C-002).** Both rows say "No substantive deviation" (V1:12-13), which is not one of the four taxonomy categories, yet the tally uses the four (V1:18).
- **Unverified hit count (C-015).** "56 old-ID hits" (V1:34) does not reproduce: the diff analysis found 50 lines and 58 occurrences.

## Weaknesses identified in Variant 3

- **Row 1 over-grades a permitted choice (X-001).**
  - source.md:21 allows "updating or explicit historical dating". The plan chooses updating (plan:47).
  - The harm V3 names is already blocked by C4 (plan:21, "Do not claim deployed tiers changed"), and the executor's QA enforces C4 as a blocking constraint (refs/qa.md:16,52). Plan:47 also requires the deployed Coder slots to be kept apart from the package contents.
  - The leftover tension is real but small. AC1 says "All named current references describe the new pair" (plan:54), while retry.md:162 describes a deployed slot. An executor resolves that by writing the package/deployed split, which is in effect the dating option.
  - That is a defect of form only, so it is a Note, not a Medium Drift.
- **Row 4 is advice filed as Drift (X-008).**
  - Plan:31 already directs the checks into the existing suite files that source.md:40 names. Nothing in the plan requires parallel helpers.
  - The tally "Fully adherent: 24" plus 4 Drift equals 28 (V3:21-22), so row 4 has no audited unit (its requirement, INF-029, is not in V3:20). calibration-3:14 calls it "advice rather than a deviation".
- **Narrow coverage (C-003).** 28 of 47 rows were audited (V3:20). INF-001..007, 015-016, 025-030, 032-034 and 039 were never examined. These include the exact-ID, version-bump and alias-policy rows where a defect would break behaviour.
- **One unverified citation (C-010).** test_review_panel_exclusion.py:54 for the frozen golden was not confirmed; the diff analysis's Grep finds the frozen load at :59 and :64 (diff C-010).
- **No word on the mechanical number (C-004).** V3 never says why 20/47 does not mean 27 missing rows. That leaves the reader to reconcile its 24/28 with the matcher.
- **Partial window flag (A-012).**
  - V3:40 contrasts the 850K per-model window (MODEL-TIERS.md:68) with 900K for Tiers 2b/3.
  - It misses that the Tier-window column gives Tier 2 as 500K (MODEL-TIERS.md:75), not the 850K that source.md:51 and gateway-observations.json:28 give. So the external figures mix a per-model value for Tier 2 with tier values for Tiers 2b and 3.

## Concessions

1. **MF-02 (Status cells) is a real Medium that V2 missed.**
   - MODEL-TIERS.md:98 defines Status "**Tier N** (in use)". Lines 117-118 and 174-175 still say "**Tier 2, 2b, 3**" for Qwen3.8 Max and GLM-5.3.
   - Read literally, plan:47 ("Preserve ... old score/price rows as historical") keeps those cells unchanged, which would contradict section 1 after the swap. Source.md:19 asks for "update current membership".
   - The page's own rules also call for recording removals (MODEL-TIERS.md:226) and an owner-exception pattern for unscored tier models (:212-214). The plan names neither.
   - AC1 (plan:54) catches the current-reference part, so nothing named rests on the gap, but it is a real gap in substance. V2:17 "Fully adherent audit mappings: 47" is therefore wrong by at least one.
2. **MF-03 (Coder proposal content) is a real Medium at the record level.**
   - V2:26 is right that the PR carries the content: 926.md:29 has the content word for word, and plan:49 and plan:22 retain it.
   - But AC3 (plan:56) makes `model-tier-check.json` hold "the owner-filed Coder follow-up proposal" with no required content. The source says #924/#10554 read the shared record (source.md:47).
   - A proposal copied from that record without the model-order rule produces the picker-order loss V3 traces (local-gateway-alias-proxy.py:363-366; README.md:688).
3. **MF-07, V2's own finding, is about the audit artifact, not the plan (diff S-005).**
   - Its Location is coverage.json:52 (V2:12), and the plan already satisfies the instruction (plan:5).
   - It is a Note on inventory completeness. It is not a plan deviation, and calling it "Drift" (V2:12, 18) stretches the plan-deviation taxonomy.
4. **Evidence quality (calibration-2:12-13, 32).**
   - V2's reasoning bullets carry no file:line citations (V2:22-26), and its 48/48 substantive coverage has no per-row anchors.
   - Its C=0.60 is the lowest of the three cards and should carry reduced weight on any point that rests only on V2's word. This round adds the missing citations for the points I defend.
5. **Thin recommendation (calibration-2:16).** "Record the coverage-inventory note" (V2:29) names no target and no verifier.

## Shared Assumption Responses

| A-NNN | ACCEPT/REJECT/QUALIFY | Evidence |
|---|---|---|
| A-001 | ACCEPT | The pre-execution verdict is binary: "FAIL only if a blocking finding exists" (t1-card.md:10). All three calibrators say a low score is "not an automatic blocking plan defect" (calibration-1:25, calibration-2:23, calibration-3:25). The governing rule for this debate also reserves Blocking for Decision/Missing/Safety. So two Medium findings (MF-02, MF-03) leave the verdict at PASS. |
| A-002 | QUALIFY | A channel exists for some findings but not for all of them. MF-02 reaches the executor through AC1, "All named current references describe the new pair" (plan:54), which the per-task QA compares against (refs/qa.md:15). MF-03's PR content reaches the PR through C5 (plan:22) and plan:49 (story decisions aligned with the PR; 926.md:29 carries it word for word). But no plan line routes the reflect REPORT itself to the executor, so the record-level part of MF-03 and the Notes depend on the merged verdict naming its channel. The REPORT sits in the package artifacts, which C6 always stages (plan:23). |
| A-003 | ACCEPT | The executor binds to plan `## Constraints`. sc-implement-protocol SKILL.md:111 lists `## Constraints` as global constraints. refs/qa.md:16 says every diff is compared to "parent spec constraints (`## Constraints` ...)". refs/qa.md:52 makes `quoted-constraint-breach` a B4 blocking finding. The matcher's exclusion (coverage.json:11) is a keyword-overlap limit, not an enforcement gap. |
| A-005 | ACCEPT | The plan does not leave this as an assumption; it requires a test. Plan:29 says to advance the version "above `2026-11-11.1`", and AC2 (plan:37) and plan:38 require a runnable assertion that the newer bundled version beats a predecessor-version cache through the unchanged loader. `_version_key` (models.py:227-230) splits text from digits so positions never mix types: any later date (for example `2026-11-30`, compared as 30 > 11) or `2026-11-11.2` sorts higher. A wrong pick fails the mandated test rather than shipping silently. |
| A-009 | QUALIFY | The proxy matches error text, not IDs: `_TEXT_ONLY` and `_EFFORT_REJECT` (local-gateway-alias-proxy.py:419-426), and the comments name only GLM 5.3. Nothing verifies that the new models produce the same strings. The only evidence is two tiny text smokes (gateway-observations.json:15-16), and qwen4-max returned `["thinking","text"]` content (:16), so the always-thinking path is plausible for it. If the error string differs, README.md:647 says malformed-request errors "never count or switch", so the request fails visibly instead of failing over. This is runtime residual risk. It is outside the plan's declared scope: no routing code (source.md:30, plan:18, plan:57). It is not a plan defect. |
| A-011 | QUALIFY | Keeping 1,000,000 is an owner-applied decision, not an unstated plan assumption: "Keep existing configured 1,000,000-token ... settings ... without claiming those limits were verified" (source.md:51; plan:20). `_TOO_LARGE` exists (local-gateway-alias-proxy.py:415-417). But README.md:647 says "main-model context errors never count or switch", so an over-limit request fails visibly with no failover. "Safe" therefore means no silent data loss, not "keeps working". AC2 (plan:55) requires the windows to be called configured policy, which is the correct disclosure. |
| A-012 | REJECT | The figures are not settled current values. source.md:51 and gateway-observations.json:28 give Tier 2 850K and Tiers 2b/3 900K. MODEL-TIERS.md:68 gives an 850K per-model window (Grok 500K), and the Tier-window column at :75-77 gives 500K/900K/900K. So the external figures mix a per-model value (Tier 2) with tier values (2b/3). The authoritative Coder `defaults.sh` is not in this repo (source.md:31). No plan line states either figure (Grep of the plan for `850|900`: no match), so the plan is unaffected. The record should not restate them as verified; see MF-09 (Note). |

## Per-Point Positions

| Point | Superior approach | Reason (one line, cite evidence) |
|---|---|---|
| S-001 | EQUAL | The four shared sections come in the same order (V1:7-32, V2:7-28, V3:7-38); the section name changes nothing a reader acts on. |
| S-002 | V3 | A separate "Challenges to T1" with three cited bullets (V3:32-36) can be audited; V2:26 gives the dispositions without citations. |
| S-003 | EQUAL | All three use H1 plus H2 only, depth 2 (diff S-003). |
| S-004 | V3 | Its table rows include the two verified substance gaps (V3:14-15; MODEL-TIERS.md:117-118; plan:56); V1 and V2 tables hold none. |
| S-005 | V3 | The Location column should point at the audited plan (V3:13-16); V2:12 points at coverage.json, outside the plan (conceded). |
| S-006 | V3 | "zero Blocking, three Medium, one Note" (V3:9) gives the full severity split the merge needs. |
| S-007 | V2 | Only V2's unit count spans all 47 matrix rows plus the missed one (V2:15; coverage.json:18-64); its adherent figure is overstated by MF-02 (conceded). |
| S-008 | V3 | Every reasoning bullet carries file:line and checks out except :54 (V3:26-30; diff C-015); V2:22-26 has none. |
| S-009 | V3 | Its notes carry two real items (V3:40-41, verified); V1:33's fetch caveat is not a gap (models.py:283-293). |
| C-001 | V3 | Closest to the merged grade: two of its three Mediums hold (MF-02, MF-03); V1 and V2 report none. |
| C-002 | V3 | It uses the taxonomy term on plan rows (V3:13-15); V1's "No substantive deviation" is off-taxonomy (V1:12-13), and V2 applies Drift to an audit artifact (V2:12). |
| C-003 | V2 | It alone audits INF-001..047 plus the missed source.md:41 instruction (V2:15); V1 covers ~37 (X-007), V3 covers 28 (V3:20). |
| C-004 | V2 | It states that a low overlap is not missing behaviour (V2:25) and applies that across all 47 rows; V1:30 says the same over a smaller set; V3 is silent. |
| C-005 | V3 | It surfaced the verified current-and-dated sentence at retry.md:162 (V3:13); the grade drops to a Note (see X-001, MF-01). |
| C-006 | V3 | Status cells still say "**Tier 2, 2b, 3**" (MODEL-TIERS.md:117-118, 174-175) and plan:47 does not say how to handle them. |
| C-007 | V3 | AC3 (plan:56) names the proposal without its content (source.md:53); the failure path is verified (local-gateway-alias-proxy.py:363-366). |
| C-008 | V2 | Raising nothing is correct (V1 ties): plan:31 already targets the existing suites that source.md:40 asks for (calibration-3:14). |
| C-009 | V1 | It records the label choice with verified citations (V1:13; t1-card.md:118) and correctly calls it no deviation. |
| C-010 | V1 | It verified that the reflect-profile assertions check classes, not IDs (test_review_panel_reflect_profile.py:57-91); V3:27 has an unverified :54. |
| C-011 | V2 | It is the only card to catch the matrix gap: source.md:41 has no INF row beyond the exclusion sentence (coverage.json:52); plan:5 satisfies it. |
| C-012 | V3 | Its T1 challenges are grounded (gateway-observations.json:30-31; PR941 at d42e1b241); V2:26 reaches compatible dispositions without citations. |
| C-013 | V1 | It gives the most complete cited precedence trace (models.py:233-244); its fetch caveat is unneeded but harmless. |
| C-014 | V3 | It flags a verified conflict (MODEL-TIERS.md:68 against gateway-observations.json:28); V1:24 cites plan lines that hold no figures. |
| C-015 | V3 | All spot-checked citations matched (diff C-015; calibration-3:12, 0.90). |
| C-016 | V1 | It pins the exact negatives at test_model_alias_policy.py:312-313 and `NAMED_IDS` at :55-69 (V1:25). |
| C-017 | V3 | It grounds "no routing change" in the proxy's text matching (local-gateway-alias-proxy.py:419-426); residual risk sits under A-009. |
| C-018 | V3 | It cites the byte-identity test (tests/commands/test_workflow_command.py:204-220) and the single plugin copy (V3:29). |
| C-019 | V1 | Only V1 addresses the package-dependent versus historical split, and correctly leaves it to the mandated pytest run (plan:39; V1:34). |
| C-020 | V1 | It verified the IDs against source.md:50, gateway-observations.json:9-10 and the `_ID` regex at models.py:65 (V1:22). |
| C-021 | V1 | It checks the #935/#941 note and the tier5a/5b/5c seats (V1:27; review-tiers.default.json:11-13, :31). |
| C-022 | V2 | It gives the only explicit proceed recommendation with no revision cycle (V2:29), which matches the PASS-with-Medium outcome (A-001). |
| C-023 | V3 | Verified: source.md:36-37 links analysis/ and accuracy-check.md, and Glob finds neither in the package; plan:49 copies them to claim-evidence/. |
| C-024 | V2 | It gives the fullest not-checked disclosure: no shell, git, writes, research or tests, plus runtime, deployment and backend limits (V2:31). |
| X-001 | V2 | Adherent is the right class: the source allows either option (source.md:21), C4 (plan:21) and plan:47 block the false deployed claim, and the residue is a Note. |
| X-002 | V3 | Plan:47 read literally keeps current Status cells (MODEL-TIERS.md:117-118, 174-175) against source.md:19 "update current membership". |
| X-003 | V3 | The record's proposal lacks its content (plan:56 against source.md:53); V2's PR channel (926.md:29) covers only the PR. |
| X-004 | V2 | Adherent (V1 ties): plan:31 places checks in the existing suites named at source.md:40; V3's Drift label has no unit (X-008). |
| X-005 | V3 | Its "Note, not Medium" (V3:34) is the precise grade; the fact is kept at gateway-observations.json:30-31, copied byte for byte by plan:49. |
| X-006 | V3 | The window figures are unsettled (MODEL-TIERS.md:68, :75-77 against source.md:51); V1:24 calls them settled and cites the wrong lines. |
| X-007 | V2 | V2's count is internally consistent (48 = 47 + 1, V2:15); V1's "about 20" against 37 listed IDs is not. |
| X-008 | V2 | V2 has no intra-card contradiction (diff line 9); V3 row 4 is Drift with no audited unit (V3:16, 21-22). |
| X-009 | V3 | Not a real contradiction: Drift is the gap in plan:47, and "Strict AC1 would catch it" (V3:14) is why it is Medium, not Blocking. |

## Candidate Finding Grades

| ID | Candidate finding | Grade (Blocking/Medium/Note/Not a defect) | Rule basis (Decision/Missing/Safety/substance/form/none) | Evidence |
|---|---|---|---|---|
| MF-01 | Retry text: plan drops the explicit-dating option (INF-012) | Note | form | source.md:21 allows "updating or explicit historical dating", and the plan picks updating (plan:47). The false-deployed-claim risk is barred by C4, "Do not claim deployed tiers changed" (plan:21), which QA enforces as blocking (refs/qa.md:16,52), and by plan:47's package/deployed split. Residue: AC1's "All named current references describe the new pair" (plan:54) against retry.md:162, which describes a deployed slot. Rewording changes no decision or check. |
| MF-02 | MODEL-TIERS old rows keep current "Tier 2, 2b, 3" Status cells (INF-008) | Medium | substance | Status means "in use" (MODEL-TIERS.md:98). The old pair still carries "**Tier 2, 2b, 3**" (:117-118, :174-175). Plan:47 says only "preserve ... old score/price rows as historical", against source.md:19 "update current membership". The page's own rules for removals (:226) and unscored exceptions (:212-214) are not named. Not Blocking: AC1 (plan:54) already requires current references to describe the new pair, so no acceptance check changes. |
| MF-03 | Coder follow-up proposal content (slots, short aliases, model order, #924 decision 10) not required by the plan (INF-036/045; T1 F2) | Medium | substance | AC3 (plan:56) and plan:49 name the proposal with no content, against source.md:47 and :53. Consequence: a model missing from `CCSESSION_MODEL_ORDER` sorts last (local-gateway-alias-proxy.py:363-366; README.md:688). Not Missing: the PR proposal the source asks for (source.md:53, "The pull request proposes") is carried word for word by 926.md:29, plan:49 and C5 (plan:22). |
| MF-04 | Extend existing test helpers instead of parallel ones | Not a defect | none | source.md:40 asks for "existing suites". Plan:31 names the existing files and "the smallest focused" assertion. Nothing requires parallel helpers, and calibration-3:14 calls it advice. The helpers exist at test_review_panel_live7.py:94-100 and test_ccsession_tiers.py:315-325, and the executor may reuse them. |
| MF-05 | New display labels are a plan decision (T1 F5) | Not a defect | none | The source says "current labels" (source.md:19). A plan must pick concrete labels, and "GLM 5.4 / Qwen 4 Max" (plan:36) follows the existing "GLM 5.3" / "Qwen 3.8 Max" pattern (ccsession-models.json:169,177 per t1-card.md:118). |
| MF-06 | Reflect-profile golden path used rather than editing assertions | Not a defect | none | The assertions check classes, not IDs (test_review_panel_reflect_profile.py:57-91, :72). Plan:33 refreshes the packaged golden through that test's path, and plan:39 runs `tests/review`. That satisfies source.md:24-25. |
| MF-07 | coverage.json omits the quick-workflow route instruction (V2 row 1) | Note | form | source.md:41 has no INF row beyond the exclusion sentence (coverage.json:52). The plan already complies (`depth: quick`, plan:5). This is an audit-inventory gap, not a plan deviation. |
| MF-08 | Remote `_fetch` path / hosted higher-version models.json not covered by the cache-precedence test (V1 note) | Not a defect | none | `_fetch` writes the same `models.json` that `load()` reads (models.py:283-293, :236) and refuses older copies (:284-287), so plan:37-38's cache test covers a fetched copy. The hosted copy is this repo's master file (models.py:59-61). A higher-version copy with old IDs needs a master change outside scope. |
| MF-09 | External slot-window figures disagree (source.md:51 and gateway-observations.json:28 versus MODEL-TIERS.md:68,75-77) (A-012) | Note | form | The figures mix a per-model value (850K, :68) with tier values (500K/900K/900K, :75-77). Coder `defaults.sh` is not in the repo (source.md:31). No plan line states a figure (Grep `850\|900`: none), and the windows stay unchanged (plan:20). The record should cite the figures to their source as configured and UNVERIFIED (plan:55). |
| MF-10 | #915 no-smoke fact not a required item of model-tier-check.json (T1 F1) | Note | form | The fact is preserved byte for byte at gateway-observations.json:30-31 (plan:49), the record must point to that file (plan:49), and AC3 bars a duplicate smoke (plan:56). It is also in 926.md:28. Adding an AC item would only restate a carried fact. |
| MF-11 | Source snapshot relative links do not resolve inside the package (V3 note) | Note | form | source.md:36-37 uses relative `analysis/...` and `accuracy-check.md`, and Glob finds neither in the package. Plan:49 copies them to `./artifacts/claim-evidence/`, and source.md must stay unchanged (plan:56). No decision or check depends on link resolution, and the record can map the paths. |
| MF-12 | Sibling stories #915/#922/#926 sequencing not in the plan (T1 F4) | Not a defect | none | Sequencing is already met. #922 is merged at HEAD d42e1b241. #915 is in done (.dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/t3-pilot.md, Glob) and its text is in MODEL-TIERS.md:28-35. #926 runs last, as source.md:49 allows ("run in sequence"). PR timing is outside the executor (plan:22). |
| MF-13 | Ownership of the combined check and Decided block stated two ways (T1 F3) | Note | form | source.md:39 has the orchestrator write the check, while source.md:52 says #926 owns the "final model-tier consistency check" in the package. That check needs actual test outputs, which exist only after execution, so plan:49 assigning it to Task 2 is a necessary refinement. The Decided append is a claim step (source.md:45), and the story is already edited (926.md:28-29). Location is unambiguous, so the worst case is duplicated work, with no loss. |

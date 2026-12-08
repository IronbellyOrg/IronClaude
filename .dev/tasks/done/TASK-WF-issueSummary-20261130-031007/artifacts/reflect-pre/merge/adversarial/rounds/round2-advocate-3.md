# Round 2: Variant 3 Rebuttal

## Response to criticisms

### From the Variant 1 advocate, Round 1 (round1-advocate-1.md:75-86)

| # | Criticism | Response |
|---|---|---|
| 1 | Row 1 (retry text) is over-graded: source.md:21 is a disjunction, and C4 (plan:21) plus plan:47's separation clause already forbid the false deployed claim (:77-80) | **Concede; MF-01 moves to Note.** My Round 1 case rested on a tension: AC1 says "describe the new pair", while C4 forbids deployed claims. I missed the rest of AC1, which I have now re-read: "All named current references describe the new pair and unchanged relative tier positions, **with explicit Coder deployment coordination**" (plan:54). So AC1 itself requires the package/deployed split for a sentence like retry.md:162. The plan already holds the rule the dating option would have supplied. Restoring "or date" changes no decision, behaviour or acceptance check. That is form, not substance. |
| 2 | Row 4 is advice classed as Drift (:81) | **Concede in full**, as in Round 1, and I now go further: MF-04 moves from Note to **Not a defect**. Plan:31's wording ("Add the smallest focused ... assertion" within the named existing suites) has no defect even of form against source.md:40. |
| 3 | The tally contradicts the rows (X-008, X-009) (:82-84) | **Concede X-008.** **Concede the X-009 label, keep the substance.** The V1 advocate's own wording is the right reading: "Its severity survives (MF-02 Medium); its category does not" (:84). |
| 4 | The coverage slice omits the core swap (C-003, C-004) (:85) | **Concede the omission and the silence on 20/47.** I contest one implication only. V3's PASS does not "lean on the other cards" for its own findings: every V3 row is self-contained and verified (diff-analysis.md:45). It does lean on V1 for the clean checks of the swap mechanics, and the merge should take those from V1. |
| 5 | "PASS (with notes)" is not the binary verdict (S-006) (:86) | **Concede**, as in Round 1 (t1-card.md:10). |

### From the Variant 2 advocate, Round 1 (round1-advocate-2.md:89-104)

| # | Criticism | Response |
|---|---|---|
| 1 | Row 1 over-grades a permitted choice (X-001) (:91-95) | **Concede**; same as V1 item 1. AC1's "explicit Coder deployment coordination" (plan:54) settles it. |
| 2 | Row 4 is advice filed as Drift (X-008) (:96-98) | **Concede**; same as V1 item 2. |
| 3 | Narrow coverage (C-003) (:99) | **Concede the 28-of-47 scope** (V3:20). See V1 item 4 for the one point I contest. |
| 4 | One unverified citation, test_review_panel_exclusion.py:54 (C-010) (:100) | **Reject; now resolved in V3's favour.** :54 loads `panel-golden-default-live7.json`, the golden source.md:26 lists as frozen, and :59 and :64 resolve it with `frozen_tiers`, loaded at :24 (re-read). The V2 advocate withdrew this criticism (round2-advocate-2.md:75,111), and the V1 advocate agrees (round2-advocate-1.md:125). |
| 5 | No word on the mechanical number (C-004) (:101) | **Concede.** |
| 6 | Partial window flag: V3 misses Tier 2's 500K tier window (A-012) (:102-104) | **Reject as a criticism of the card; it applies to my Round 1 statement instead.** V3:40 compares only the per-model 850K at MODEL-TIERS.md:68 with the 900K slot windows of Tiers 2b/3, and that narrow framing is the correct one. The Tier 2 tier window of 500K is a different quantity: README.md:739 defines `T<N>_WINDOW` and README.md:740 defines the per-slot `T<N>Model0M_WINDOW` (re-read). Leaving it out was right. The V2 advocate has since conceded this (round2-advocate-2.md:29). It was my Round 1 advocate statement, not the card, that widened the conflict to Tier 2 (see the next table). |

### From the Variant 1 advocate, Round 2 (round2-advocate-1.md:48-54)

| # | Criticism | Response |
|---|---|---|
| 1 | A-002: "lost for good" (round1-advocate-3.md:7) is wrong, because story step 6 is a hand channel | **Concede the overstatement.** Re-read: "Read both. Fix every gap the check names before implementing" (.dev/iterations/iteration-3/stories/926.md:56), run before `/sc:implement` (:57). My conclusion survives unchanged: the hand channel works only if the merged REPORT names each Medium item with its fix, and the V1 advocate agrees (round2-advocate-1.md:52). |
| 2 | A-009: a non-matching 400 is not counted or parked (round1-advocate-3.md:67) | **Concede; my mechanism was wrong.** Re-read: counting applies only to `cut_off or status in (408, 429, 500, 502, 503, 504)` (local-gateway-alias-proxy.py:938). Any other 400 is logged as `kind=request` (:950-952) and returned with `# not a switch error` (:973). The consequence is a visible failure with no failover, not parking. The grade (QUALIFY, not a plan defect) is unchanged. The error was in my advocate statement, not in card V3 (V3:28 makes no claim about it). |
| 3 | MF-09 at Medium compares a slot window with a tier window (round1-advocate-3.md:130) | **Concede; MF-09 moves to Note.** README.md:740 makes per-slot windows their own setting. gateway-observations.json:28 is keyed `existing_external_named_model_slot_windows`. Tier 2's 850K agrees with MODEL-TIERS.md:68, and the 900K for 2b/3 matches the tier windows at :76-77. The only line in conflict is MODEL-TIERS.md:68's blanket "850K for each model" against the 900K slots in 2b/3: a pre-existing documentation inaccuracy that this plan neither edits nor relies on. AC2 (plan:55) asks only for "configured policy", and AC3 (plan:56) for "preserved configured windows with maximum support UNVERIFIED". Neither needs reconciled figures. |
| 4 | MF-01 stays a Note because the V3 advocate's own family-based wording shows a truthful path (round2-advocate-1.md:51) | **Concede**; same as V1 Round 1 item 1. |

### From the Variant 2 advocate, Round 2 (round2-advocate-2.md:49-55)

| # | Criticism | Response |
|---|---|---|
| 1 | MF-01 at Medium is contested: AC1's "explicit Coder deployment coordination" already directs the split (:53; New evidence 1 at :59-63) | **Concede.** This is the evidence that moved me (plan:54, re-read). |
| 2 | MF-09 at Medium compares a slot window with a tier window (:54) | **Concede**; same as V1 Round 2 item 3. |
| 3 | A-009 mechanism error (:55) | **Concede**; same as V1 Round 2 item 2. |

**Net effect on Variant 3.** Its two strongest rows, row 2 (Status cells) and row 3 (Coder proposal contents), stand as Medium, and both other advocates now agree (round2-advocate-1.md:155-156; round2-advocate-2.md:141-142). Row 1 drops to a Note and row 4 to not a defect. V3's card text survives the rebuttals better than my Round 1 statement did: the window framing (V3:40) and the frozen-golden citation (V3:27) were both right, while the A-009 and MF-09 errors were in my advocacy, not in the card.

## Updated assessment of other variants

**The three advocates now agree on every grade.** With my changes, all three statements give the same result:

- PASS, 0 Blocking.
- 2 Medium: MF-02 and MF-03.
- 5 Notes: MF-01, MF-09, MF-10, MF-11 and MF-13.
- 6 not plan defects: MF-04, MF-05, MF-06, MF-07, MF-08 and MF-12.

That matches round2-advocate-1.md:168 and round2-advocate-2.md:154. On the shared assumptions, A-001 and A-005 are ACCEPT, and A-002, A-003, A-009, A-011 and A-012 are QUALIFY for all three. (V1 moved A-003 to QUALIFY at round2-advocate-1.md:97; V2 moved A-012 to QUALIFY at round2-advocate-2.md:87; I move A-012 below.) The per-point table still differs on four Low points: C-003, C-004, X-001 and X-008. None of them changes a grade.

**Variant 1 (card and advocate).**

- The card's clean-check surface is still the best source for the swap mechanics, and the merge should take it from V1: IDs and casing (V1:22; models.py:65), cache precedence (models.py:233-244), alias-policy lines (test_model_alias_policy.py:312-313), and seats and the #935/#941 note (review-tiers.default.json:11-13,31).
- The advocate's two Round 2 corrections of my statement are right and verified: A-009 (local-gateway-alias-proxy.py:938, :973) and the slot-versus-tier window split (README.md:649-650, :739-740). So is its A-002 evidence (926.md:56).
- What remains against the card: its verdict line "zero Medium" (V1:8) is not the merged line, because V1 never examined INF-036/045 or the Status cells (the advocate concedes this at round2-advocate-1.md:10-11).

**Variant 2 (card and advocate).**

- The advocate's concessions are accurate: MF-02, MF-03, MF-07 moved to not a defect, A-012 to QUALIFY, and C-022 to V3 (round2-advocate-2.md:9-30).
- It adopted my A-003 refinement (round2-advocate-2.md:83), as did the V1 advocate (round2-advocate-1.md:97). Constraints bind as prohibitions, outcomes are checked against the task's acceptance criteria (src/superclaude/skills/sc-implement-protocol/refs/qa.md:15-16,52), and that is why C4 does not carry MF-03's contents.
- One point is still contested, C-003, where it argues breadth alone (round2-advocate-2.md:104). V2 did *list* all 47 rows. But for INF-008 and INF-036/045 its audit missed real Medium gaps inside rows it called covered, and its advocate concedes both. Breadth that does not find gaps that are there is nominal coverage. I keep V3 on C-003: its 28 units are fewer but countable, and it missed no Medium gap inside its slice. Its errors there were over-grades (row 1, and row 4, which in any case lies outside the slice), and I have conceded both. The V1 advocate agrees (round2-advocate-1.md:118).

## New evidence

1. **AC1 already requires the package/deployed split (this settles MF-01 against my Round 1 grade).** Plan:54 reads "All named current references describe the new pair and unchanged relative tier positions, with explicit Coder deployment coordination" (re-read). A truthful rewrite of retry.md:162 therefore satisfies AC1, plan:47 and C4 (plan:21) together, so the dating option in source.md:21 adds no rule the plan lacks.
2. **MF-02's fix must not invoke the score-based "Removed" rule; the page's owner-exception pattern is the right model.** This refines the smallest fix without changing the grade.
   - MODEL-TIERS.md:99 defines "Removed" as "superseded by a newer model from the same provider", and placement rule 1 (:196-198) prunes on a score-and-price comparison.
   - The replacements have no scores: they read "Not known yet" (source.md:19; plan:47, "mark replacement scores/prices unknown"). So the page's own rule cannot justify the change from evidence.
   - The page already has the pattern for an unscored, owner-placed model: Claude Haiku 5.5, "in Tier 4 by the owner's instruction ... which overrides rules 1 and 2" (MODEL-TIERS.md:212-214, repeated at :257-259). V3:14 cited exactly these lines as page rules the plan leaves unaddressed.
   - Smallest fix in plan:47:
     - The old rows' Status cells stop saying "**Tier 2, 2b, 3**" (MODEL-TIERS.md:117-118, :174-175). They become "Removed" by owner decision, dated, with a section 4 entry (:226).
     - The new pair is recorded as unscored and owner-placed, following the :212-214 pattern.
     - The tier summaries at :75-77 already fall under plan:47's "rather than carrying old numbers into current tier summaries".
3. **A non-matching 400 is returned, not counted (correcting my A-009 mechanism).** Counting covers only `cut_off or status in (408, 429, 500, 502, 503, 504)` (local-gateway-alias-proxy.py:938). The text-only and effort cases are at :961-972, and everything else is returned at :973.
4. **Per-slot and tier windows are separate settings (correcting my MF-09 basis).** README.md:739 defines `T<N>_WINDOW` as the "Tier context window", and README.md:740 defines `T<N>Model0M_WINDOW` as "each model's own window (a backup smaller than the tier window is never used)". gateway-observations.json:28 records slot values. The only conflict left is MODEL-TIERS.md:68 against 900K for the 2b/3 slots.
5. **Step 4 is the agent's step, and it is done (MF-13).** 926.md:54 makes the Decided-block append step 4 of the agent. .dev/issues/926/issue-summary.md:43 holds the heading and :53 the Coder text. This confirms that neither "both" nor "neither" can happen for the append. The only residue is plan:49's unexplained departure from source.md:39 for the check record, which is a Note.
6. **The PR channel for MF-03 is confirmed, and so is its limit.** 926.md:60 says the PR body "carries the story's **Decided for this work** block", so the PR half of source.md:53 is carried. The record half is not: AC3 (plan:56) is read by the executor through "Ti text + AC ids + global constraints" (sc-implement-protocol/SKILL.md:135), and the source makes the record what "915, 917, 924 and 10554 all read" (source.md:47).

## Shared Assumption Responses (updated)

| A-NNN | ACCEPT/REJECT/QUALIFY | Evidence |
|---|---|---|
| A-001 | ACCEPT | Unchanged, and all three advocates agree. The verdict is binary, "FAIL only if a blocking finding exists" (t1-card.md:10). The plan "is changed only by Wave 4R, only for blocking findings" (src/superclaude/skills/sc-workflow-protocol/SKILL.md:95). Two Medium findings leave the verdict at PASS. |
| A-002 | QUALIFY | Grade unchanged; Round 1 overstatement withdrawn. There is no automatic channel: Wave 4R handles blocking findings only (sc-workflow-protocol/SKILL.md:95), and `/sc:implement` reads "Ti text + AC ids + global constraints" (sc-implement-protocol/SKILL.md:135). The hand channel is story step 6, "Fix every gap the check names before implementing" (926.md:56), which runs before step 7 (926.md:57). MF-03 also has a PR-phase backstop (926.md:60). "Lost for good" (round1-advocate-3.md:7) was wrong. The consequence still holds: the merged REPORT must state each Medium item with its smallest fix, plan:47 for MF-02 and AC3 (plan:56) for MF-03, and mark the Notes that need no action. |
| A-003 | QUALIFY | Unchanged; the other two advocates have now adopted it (round2-advocate-1.md:97; round2-advocate-2.md:83). Constraints bind as prohibitions: they are read on every task (sc-implement-protocol/SKILL.md:111,135), and a breach is B4 `quoted-constraint-breach` (refs/qa.md:16,52). Outcomes are checked against "that task's AC" (refs/qa.md:15). The Constraint-only rows are bans or preservation rules, so they stay enforced. The proposal content behind C4 (plan:21) is the one positive item with no acceptance criterion, which is MF-03. |
| A-005 | ACCEPT | Unchanged; all three advocates agree. Plan:37-38 require a runnable test that the newer bundled version beats a predecessor-version cache. `_version_key` alternates text and digit runs (models.py:227-230), so a badly chosen string fails that test (tests/unit/test_ccsession_tiers.py:310-312 shows the pattern). |
| A-009 | QUALIFY | Grade unchanged; mechanism corrected. A 400 that matches neither `_TEXT_ONLY` nor `_EFFORT_REJECT` is not counted, parked or failed over. Counting applies only to 408/429/5xx or cut-off replies (local-gateway-alias-proxy.py:938); the matched cases are at :961-972, and the rest is returned at :973, a visible failure. The qwen4-max smoke returned thinking content (gateway-observations.json:16), so the always-thinking path is plausible and unverified. Routing is out of scope (source.md:30; C1 plan:18). List it as UNVERIFIED in `model-tier-check.json`; it is not a plan defect. |
| A-011 | QUALIFY | Unchanged; all three advocates agree. `_TOO_LARGE` lets only a backup move on (local-gateway-alias-proxy.py:955-960), and "main-model context errors never count or switch" (README.md:647). An over-limit request therefore fails visibly. That is an owner-accepted, recorded risk (source.md:51; C3 plan:20; AC2 plan:55), not proven safety. |
| A-012 | QUALIFY | (changed from REJECT.) Per-slot windows are their own setting, `T<N>Model0M_WINDOW` (README.md:740), separate from the tier window `T<N>_WINDOW` (README.md:739, :649). gateway-observations.json:28 records slot values: Tier 2's 850K agrees with MODEL-TIERS.md:68, and the 900K for 2b/3 matches the tier windows at :76-77. Only :68's blanket "850K for each model" disagrees for 2b/3, a pre-existing documentation gap. The authority, Coder `defaults.sh` (MODEL-TIERS.md:11-12), is not in the repo, so the values stay UNVERIFIED and I cannot ACCEPT. "Retained" holds whatever the true values are, because the plan edits no window (plan:20) and states no figure. "Recorded" should mean cited to gateway-observations.json:28 and marked UNVERIFIED. |

## Per-Point Positions (updated)

| Point | Superior approach | Reason |
|---|---|---|
| S-001 | EQUAL | (changed) The four shared sections come in the same order (V1:7-32, V2:7-28, V3:7-38). V3's extra section is judged at S-002, so counting it here would count it twice (round2-advocate-1.md:107). |
| S-002 | V3 | Its own "Challenges to T1" section with three cited bullets (V3:32-36); all three advocates agree. |
| S-003 | EQUAL | All three use depth 2 with no H3. |
| S-004 | EQUAL | Row count follows content; the finding sets are judged at C-001. All three advocates agree. |
| S-005 | V3 | Plan line anchors (V3:13-16) point at the audited object, and V2:12 points outside it; all agree. |
| S-006 | V1 | "PASS." plus severity counts (V1:8) keeps the binary verdict (t1-card.md:10); V3's "(with notes)" is conceded. |
| S-007 | V3 | The ID list sums and the tally is tied to rows (V3:20-22). V1 contradicts itself (X-007), and V2's "47 fully adherent" is wrong by MF-02 and MF-03 (conceded at round2-advocate-2.md:10-11). |
| S-008 | V1 | Nine cited topic bullets (V1:22-30) cover the swap mechanics; V3 has five and V2 none. |
| S-009 | V3 | Both V3 notes survive as merged Notes (MF-09, MF-11; V3:40-41). V1's fetch caveat resolves to not a defect (models.py:283-293). |
| C-001 | V3 | Both merged Medium findings (MF-02, MF-03) come from V3 (V3:14-15); V1 and V2 report none. V3's third Medium is now a Note. |
| C-002 | EQUAL | (changed) All three misuse the taxonomy: V1 uses an off-taxonomy label (V1:12-13), V2 applies Drift to an artifact (V2:12), and V3 applies Drift to advice and to a row AC1 carries (V3:14,16; conceded). |
| C-003 | V3 | A countable slice with no Medium gap missed inside it (V3:20). V2's 47-row breadth contains two missed Medium findings (conceded at round2-advocate-2.md:10-11), and V1 contradicts itself (X-007). |
| C-004 | V1 | V1:30 names the mechanism precisely ("Mechanical 20/47 measures keyword overlap"), consistent with coverage-recomputed.json:4-9. V2:25 says the same less exactly; V3 is silent (conceded). |
| C-005 | V3 | V3 alone read retry.md:162 (V3:13). Its grade drops to a Note under AC1's "explicit Coder deployment coordination" (plan:54); see MF-01. |
| C-006 | V3 | Plan:47 leaves the Status cells "**Tier 2, 2b, 3**" (MODEL-TIERS.md:117-118,174-175) unaddressed; all agree. |
| C-007 | V3 | AC3 (plan:56) has no content, against source.md:53; the failure path is at local-gateway-alias-proxy.py:363-366. All agree. |
| C-008 | EQUAL | (changed) Plan:31 already targets the existing suites (source.md:40). V3's reuse pointers are executor advice, not a defect (MF-04, now not a defect), so raising nothing is equally sound. |
| C-009 | V1 | The only cited label check (V1:13; ccsession-models.json:169,177). |
| C-010 | EQUAL | (changed) The cards complement each other. V1 covers the reflect-profile assertions (test_review_panel_reflect_profile.py:57-91), and V3 covers both goldens, with :54 verified (test_review_panel_exclusion.py:24,54,59). |
| C-011 | V2 | The only card to find that coverage.json:52 drops source.md:41's route sentence; all agree. |
| C-012 | V3 | Cited dispositions for F1 and F4 (gateway-observations.json:30-31; HEAD d42e1b241; MODEL-TIERS.md:28); all agree. |
| C-013 | V1 | The widest cited precedence trace plus the `_fetch` boundary (models.py:233-244,260), which resolves as not a defect (models.py:283-293). |
| C-014 | V3 | V3:40's narrow framing (MODEL-TIERS.md:68 against the 2b/3 slots) is the accurate one once slot and tier windows are kept apart (README.md:739-740). V1:24 miscites. |
| C-015 | V3 | Every spot-check matches, now including :54 (calibration-3.md:12; diff-analysis.md:45). |
| C-016 | V1 | The exact lines test_model_alias_policy.py:312-313 and the `NAMED_IDS` source. |
| C-017 | V3 | It checks the model-specific runtime code (local-gateway-alias-proxy.py:419-426) and the agent consumers. The card makes no 400-counting claim (V3:28), so my withdrawn A-009 error does not touch it. |
| C-018 | V3 | The byte-identity test (tests/commands/test_workflow_command.py:219-220) plus the single plugin copy. |
| C-019 | V1 | The only card to name the executor-judgment boundary with a pytest backstop (V1:34; plan:39). The count must be dropped. |
| C-020 | V1 | Casing is checked against models.py:65 and gateway-observations.json:9-10; V3 has no check. |
| C-021 | V1 | Explicit check of the seats and the #935/#941 note (review-tiers.default.json:11-13,31). |
| C-022 | V3 | Naming the residual hazard (V3:42) serves the step-6 fix pass (926.md:56); all three advocates agree. |
| C-023 | V3 | Unique and verified (source.md:36-37; Glob finds no target in the package). |
| C-024 | EQUAL | All three disclose what they left unchecked (V1:33,35; V2:31; V3:42). |
| X-001 | V1 | (changed) The point is adherent, with a Note-level residue (V2 ties). source.md:21 is a disjunction, and AC1's "explicit Coder deployment coordination" (plan:54) with plan:47 and C4 (plan:21) requires the truthful wording. V3:13's Medium Drift is conceded. |
| X-002 | V3 | Plan:47 leaves "in use" Status cells (MODEL-TIERS.md:98,117-118,174-175) against source.md:19; all agree. |
| X-003 | V3 | The record's proposal has no content (plan:56 against source.md:53), and the PR backstop (926.md:60) covers only the PR. All agree. |
| X-004 | V1 | Adherent (V2 ties): plan:31 places the checks in the existing suites; conceded. |
| X-005 | V3 | Note, anchored at gateway-observations.json:30-31, which plan:49 copies; all agree. |
| X-006 | V3 | The figures are unverified, and V3:40 names the real narrow conflict. V1:24 calls them settled and miscites. |
| X-007 | V3 | V3's count sums (7+8+1+4+8=28, V3:20), and V1's does not (V1:16). V2's 48 = 47 + 1 is also consistent (tie). |
| X-008 | V2 | V2's tally matches its row (V2:12,18), as does V1's (tie). V3's row 4 has no unit (conceded). |
| X-009 | V3 | (changed) Graded by consequence, row 2's substance survives (plan:47 against AC1 plan:54) and only its Drift label is wrong. I now accept the other advocates' reading (round2-advocate-1.md:148; round2-advocate-2.md:134). |

## Candidate Finding Grades (updated)

| ID | Candidate finding | Grade (Blocking/Medium/Note/Not a defect) | Rule basis | Evidence |
|---|---|---|---|---|
| MF-01 | Retry text: plan drops the explicit-dating option (V3 row 1; INF-012) | Note | form | (changed from Medium.) AC1 requires current references to describe the new pair "with explicit Coder deployment coordination" (plan:54). With plan:47's "separate desired package contents from old deployed Coder slots" and C4 (plan:21), the plan already requires a truthful rewrite of retry.md:162, and the reason in that sentence is family, which holds for any GLM version. "Preserve dated decisions" (plan:47) covers README.md:641 and review-panel-live7.md:50. Restoring "or date" (source.md:21) changes no decision, behaviour or acceptance check. Optional wording aid; no action required. |
| MF-02 | MODEL-TIERS old rows keep current "Tier 2, 2b, 3" Status cells (V3 row 2; INF-008) | Medium | substance | Unchanged; all three advocates agree. "**Tier N**" means "in use" (MODEL-TIERS.md:98), and the old rows still say "**Tier 2, 2b, 3**" (:117-118, :174-175). Plan:47's "preserve ... old score/price rows as historical" leaves those cells, against source.md:19 ("update current membership"). AC1 (plan:54) carries the outcome, so this is not Blocking. Smallest fix in plan:47, refined by New evidence 2: the old rows' Status becomes "Removed" by dated owner decision, with a section-4 entry (:226). The new pair is recorded as unscored and owner-placed, following the Haiku 5.5 pattern (:212-214, :257-259), because the score-based Removed rule (:99, :196-198) cannot be applied while the new scores are "Not known yet". |
| MF-03 | Coder follow-up proposal content (slots, short aliases, model order, #924 decision 10) not required by the plan (V3 row 3; INF-036/045; T1 F2) | Medium | substance | Unchanged; all three advocates agree. Plan:49 and AC3 (plan:56) give no content, against source.md:47,53. The executor sees task text, acceptance criteria and Constraints only (sc-implement-protocol/SKILL.md:135), and C4 is a prohibition with no content (A-003). Failure path: a model missing from `CCSESSION_MODEL_ORDER` sorts last (local-gateway-alias-proxy.py:363-366; README.md:688). Not Missing, because the PR body carries the text (926.md:29,60; issue-summary.md:53). Smallest fix: copy the source.md:53 clause into AC3. |
| MF-04 | Extend existing test helpers instead of parallel ones (V3 row 4) | Not a defect | none | (changed from Note.) Plan:31's "Add the smallest focused ... assertion" within the named existing suites matches source.md:40 ("in existing suites"), so the plan text has no defect even of form. The helpers (test_review_panel_live7.py:94-100; test_ccsession_tiers.py:315-325) are executor advice only. |
| MF-05 | New display labels are a plan decision (V1 row 2; T1 F5) | Not a defect | none | Unchanged; all agree. Plan:36 follows ccsession-models.json:169,177 and review-tiers.default.json:20, within source.md:19's "current labels". |
| MF-06 | Reflect-profile golden path used rather than editing assertions (V1 row 1) | Not a defect | none | Unchanged; all agree. The assertions check classes, not IDs (test_review_panel_reflect_profile.py:57-91). Plan:33 refreshes the golden through that path, and plan:39 runs `tests/review`. |
| MF-07 | coverage.json omits the quick-workflow route instruction (V2 row 1) | Not a defect | none | Unchanged; all three now agree (round2-advocate-2.md:146). The gap is in the audit matrix (coverage.json:52), not the plan, and the plan complies (plan:5). It is an audit-hygiene remark only. |
| MF-08 | Remote _fetch path / hosted higher-version models.json not covered by the cache-precedence test (V1 note) | Not a defect | none | Unchanged; all agree. `_fetch` writes the cache that `load()` reads (models.py:283-293, :236) and refuses a rollback (:284). DEFAULT_URL is master (:59-61), which stays at 2026-11-11.1 (ccsession-models.json:3) until release. The remaining case would need an out-of-scope publish. |
| MF-09 | External slot-window figures disagree (source.md:51 and gateway-observations.json:28 versus MODEL-TIERS.md:68,75-77) (V3 note; A-012) | Note | form | (changed from Medium.) The figures are per-slot windows (README.md:740), not tier windows (README.md:739, :649). Tier 2's 500K at MODEL-TIERS.md:75 is a different quantity. The only conflict is :68's blanket 850K against the 900K slots in 2b/3, a pre-existing documentation gap. The plan edits no window (plan:20) and states no figure, and AC2 and AC3 (plan:55-56) ask only for "configured policy" and "maximum support UNVERIFIED". No decision or check changes. Record note: cite gateway-observations.json:28, mark it UNVERIFIED, and leave the MODEL-TIERS.md:68 wording out of this story. |
| MF-10 | #915 no-smoke fact not a required item of model-tier-check.json (T1 F1) | Note | form | Unchanged; all agree. The fact is at gateway-observations.json:30-31, which plan:49 copies byte for byte and the record must point to. It is also confirmed at .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/t3-pilot.md:38. |
| MF-11 | Source snapshot relative links do not resolve inside the package (V3 note) | Note | form | Unchanged; all agree. source.md:36-37 uses relative links, Glob finds no target in the package, and plan:49 copies the evidence to `./artifacts/claim-evidence/` while source.md stays unchanged (plan:56). One mapping line in the record fixes it. |
| MF-12 | Sibling stories #915/#922/#926 sequencing not in the plan (T1 F4) | Not a defect | none | Unchanged; all agree. PR #941 (issue 922) is merged at HEAD d42e1b241, and #915's text is at MODEL-TIERS.md:28, so #926 runs last, as source.md:49 allows. PR timing is outside the executor (plan:22). |
| MF-13 | Ownership of the combined check and Decided block stated two ways (T1 F3) | Note | form | Unchanged; all three now agree. Plan:49 departs from source.md:39 without saying why. The departure is correct: only Task 2 holds actual outcomes (plan:56), and source.md:52 gives #926 the final check. The Decided append is the agent's step 4 (926.md:54) and is done (issue-summary.md:43,53). One explanatory clause would remove the apparent conflict. |

**Net merged grade by consequence:** 0 Blocking; 2 Medium (MF-02, MF-03); 5 Notes (MF-01, MF-09, MF-10, MF-11, MF-13); 6 not plan defects (MF-04, MF-05, MF-06, MF-07, MF-08, MF-12). The verdict is PASS. This is the same set as round2-advocate-1.md:168 and round2-advocate-2.md:154. Under 926.md:56, the merged REPORT should give the two Medium fixes (plan:47 with the owner-exception wording for MF-02, and AC3 at plan:56 for MF-03). It should list MF-09, MF-10, MF-11 and MF-13 as optional record-wording Notes, and say that MF-01 needs no action.

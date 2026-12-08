# Round 2: Variant 2 Rebuttal

## Response to criticisms

### From the Variant 1 advocate, Round 1 (round1-advocate-1.md:67-73)

| # | Criticism | Response |
|---|---|---|
| 1 | The 48/48 coverage claim has no anchors (V2:16-17, 22-26; calibration-2.md:12-13,32) | **Concede the evidence gap.** The scope claim stands: V2 is still the only card whose audited set spans every row of coverage.json:18-64 (diff C-003). My Round 1 added the missing anchors for the points I defend (round1-advocate-2.md:49-71). |
| 2 | It misses MF-02 | **Concede in full**, as in my Round 1 Concession 1. The Status cells at MODEL-TIERS.md:117-118 and 174-175 still say "**Tier 2, 2b, 3**". |
| 3 | MF-03 is "only half" carried by the later PR | **Concede.** The PR half is real: story step 10 says "The body carries the story's **Decided for this work** block" (926.md:60), and 926.md:29 holds the source.md:53 text word for word. The record half is not carried, because AC3 (plan:56) names the proposal with no content. |
| 4 | The only table row is outside the audited object (S-005, C-002) | **Concede.** I also change MF-07 from Note to **Not a defect** (see the grades table). The plan already complies (plan:5), and the defect lies in coverage.json:52, which this verdict does not grade. |
| 5 | The recommendation understates what happens next (926.md:56) | **Concede for the merged finding set.** Story step 6 says "Read both. Fix every gap the check names before implementing" (926.md:56), so "Proceed" with nothing to fix is wrong once MF-02 and MF-03 stand. One part of V2:29 still holds. "Without starting a blocking revision cycle" correctly describes the automatic path: the plan "is changed only by Wave 4R, only for blocking findings" (src/superclaude/skills/sc-workflow-protocol/SKILL.md:95). The fix is a hand edit in step 6, not a Wave 4R cycle. |

### From the Variant 3 advocate, Round 1 (round1-advocate-3.md:41-47)

| # | Criticism | Response |
|---|---|---|
| 1 | The 48/48 has no row evidence, and the three verified gaps lie inside rows V2 calls covered (INF-008, INF-012, INF-036/045) | **Concede INF-008 and INF-036/045. Contest INF-012.** source.md:21 is a disjunction ("updating or explicit historical dating"), and plan:47 takes the permitted branch. AC1 itself asks for current references "with explicit Coder deployment coordination" (plan:54), which is exactly the wording that makes an update of retry.md:162 truthful (see New evidence 1). The V1 advocate also holds INF-012 adherent, with at most a Note (round2-advocate-1.md:140,154). |
| 2 | "The later PR carries it" does not cover the plan's own deliverable, because the executor reads only "Ti text + AC ids + global constraints" (sc-implement-protocol/SKILL.md:135) | **Concede.** That line is verified, and plan:49 asks only that 926.md and the PR stay "aligned". It does not ask the executor to copy the content into model-tier-check.json. MF-03 stays Medium. |
| 3 | The only row grades an artifact outside the plan | **Concede** (same as V1 advocate item 4). |
| 4 | The T1 dispositions are unsupported | **Concede the missing citations, not the dispositions.** Each disposition in V2:26 matches the grounded one now shared by all three advocates. F1 is a Note: gateway-observations.json:30-31 holds the fact and plan:49 copies that file. F4 is not a defect: HEAD d42e1b241 merges PR #941, and MODEL-TIERS.md:28 has the #915 text. F3 is a Note, and round2-advocate-1.md:166 moved to Note too. |
| 5 | "Proceed" without a target (calibration-2.md:16) | **Concede** (same as V1 advocate item 5). The merged REPORT should name plan:47 for MF-02 and AC3 (plan:56) for MF-03. |

### From the Variant 1 advocate, Round 2 (round2-advocate-1.md:41-46)

| # | Criticism | Response |
|---|---|---|
| 1 | My A-012 framing ("mix a per-model value (Tier 2) with tier values (2b/3)") misreads which window is which | **Concede.** README.md:740 lists "`T<N>Model0M_WINDOW` (workspace env)" as "each model's own window", and README.md:649 defines the separate tier window `T<N>_WINDOW`. So all three figures in gateway-observations.json:28 (`existing_external_named_model_slot_windows`) are per-slot windows of one kind. Tier 2's 500K at MODEL-TIERS.md:75 is the tier window, a different quantity. The only real conflict is that MODEL-TIERS.md:68's blanket "850K for each model" disagrees with the 900K slots in Tiers 2b/3. My A-012 response moves from REJECT to QUALIFY. My MF-09 grade (Note) is unchanged, and its basis is now stronger. |
| 2 | "Proceed ... with no revision cycle" is weaker than story step 6 requires | **Concede** (same as Round 1 item 5 above). C-022 moves to V3. |

## Updated assessment of other variants

**Settled across all three advocates. The merge can adopt these without more debate.**

- PASS, zero Blocking (round1-advocate-1.md:5, round1-advocate-3.md:5).
- MF-02 and MF-03 are Medium (round1-advocate-1.md:164-165; round1-advocate-3.md:123-124; round2-advocate-1.md:155-156).
- MF-10, MF-11 and MF-13 are Notes (round2-advocate-1.md:163-166; round1-advocate-3.md:131-134).
- MF-05, MF-06, MF-08 and MF-12 are not defects.
- A-001 and A-005 are ACCEPT. A-009 and A-011 are QUALIFY.

**Variant 1.**

- Its clean-check surface is undisputed and is the best part of any card for the swap mechanics. That covers IDs and casing (V1:22; models.py:65), cache precedence (models.py:233-244), alias-policy lines (test_model_alias_policy.py:312-313) and seats (review-tiers.default.json:11-13,31).
- The V1 advocate's Round 2 correction of the window categories is right; see New evidence 2. So is its A-002 evidence (926.md:56).
- I now agree with V1's grades on every MF except MF-07. There we also agree: I move MF-07 to Not a defect.
- **Remaining weakness.** V1's own card still reports "zero Medium" (V1:8) because it never audited INF-036/045 (V1:16). The V1 advocate concedes this (round2-advocate-1.md:10), so V1's verdict line should not be the merged one.

**Variant 3.**

- Rows 2 and 3 stand as Medium. V3 is the only card that supplies their evidence and failure path (MODEL-TIERS.md:117-118; local-gateway-alias-proxy.py:363-366).
- The V3 advocate's A-003 refinement is correct, and I adopt it: Constraints bind as prohibitions, while outcomes are checked against the task AC (refs/qa.md:15-16).
- **Still contested: MF-01 at Medium.** The V3 advocate's own example of truthful wording (round1-advocate-3.md:122) shows the plan already permits a correct result. AC1 also requires "explicit Coder deployment coordination" (plan:54), so the AC already points the executor to the package/deployed split for sentences like retry.md:162.
- **Still contested: MF-09 at Medium.** Its premise, "Tier 2 is 850K in one and 500K in the other" (round1-advocate-3.md:130), compares a slot window with a tier window (README.md:649 against :740). AC2 (plan:55) asks for the windows to be called "configured policy", and AC3 (plan:56) for "preserved configured windows with maximum support UNVERIFIED". Neither asks for reconciled figures.
- **A-009 error.** The V3 advocate's claim that a mismatched 400 "takes generic failure counting and parking" (round1-advocate-3.md:67) is wrong. Counting applies only to `cut_off or status in (408, 429, 500, 502, 503, 504)` (local-gateway-alias-proxy.py:938). Any other 400 is returned as "not a switch error" (:973).

## New evidence

1. **AC1 already asks for the package/deployed split that MF-01 is about.**
   - AC1 reads "All named current references describe the new pair and unchanged relative tier positions, with explicit Coder deployment coordination" (plan:54).
   - So for a sentence about a deployed slot, such as retry.md:162 ("it now holds glm-5.3, which is in neither the `claude-` nor the `gpt-` family"), AC1 itself requires the deployment coordination to be stated. Plan:47 requires "separate desired package contents from old deployed Coder slots", and C4 (plan:21) bars a claim that deployed tiers changed.
   - A wording that names the package's new first Tier 3 model and says the deployed slot still holds the old one until the Coder change satisfies AC1, plan:47 and C4 together.
   - The dating option in source.md:21 therefore adds no rule the plan lacks. MF-01 stays a Note.
2. **Per-slot windows are their own environment setting (A-012, MF-09).**
   - README.md:740 lists "`T<N>Model0M`, `T<N>Model0M_WINDOW` (workspace env) | Tier models in order, and each model's own window (a backup smaller than the tier window is never used)".
   - README.md:739 defines `T<N>_WINDOW` as the "Tier context window". README.md:650 says a named model's window comes "from the tier slot that holds that model".
   - So gateway-observations.json:28 (Tier 2 850K, Tiers 2b/3 900K) records per-slot values. They agree with the per-model 850K for Tier 2 (MODEL-TIERS.md:68) and with the tier windows for 2b/3 (:76-77). The only line that disagrees is MODEL-TIERS.md:68's blanket "850K for each model", read for the 2b/3 slots. That is a pre-existing documentation gap, and this plan neither edits nor relies on it.
   - A Grep of the plan for `850|900` finds no match.
3. **A mismatched 400 is returned visibly; it is not counted (A-009).** Counting covers only `cut_off or status in (408, 429, 500, 502, 503, 504)` (local-gateway-alias-proxy.py:938). The text-matched 400 cases are at :961-972, and everything else is returned (`# not a switch error`, :973). This confirms my Round 1 reading, "fails visibly instead of failing over" (round1-advocate-2.md:133).
4. **The automatic path really skips Medium findings, and the hand path really exists (A-002).**
   - sc-workflow-protocol/SKILL.md:95: "the plan is changed only by Wave 4R, only for blocking findings and only on a copy".
   - sc-implement-protocol/SKILL.md:135: the executor reads "Ti text + AC ids + global constraints".
   - 926.md:56: "Fix every gap the check names before implementing". 926.md:57: `/sc:implement` is step 7.
   - So the Medium findings reach the plan only through the story agent's step-6 hand edit, and only if the merged REPORT names each one with its fix.
5. **V3's frozen-golden citation holds (C-010).** tests/review/test_review_panel_exclusion.py:54 loads `panel-golden-default-live7.json`, and :59 runs it with `frozen_tiers`, loaded at :24 (all re-read). My Round 1 reason for picking V1 on C-010 (an unverified :54) therefore fails.

## Shared Assumption Responses (updated)

| A-NNN | ACCEPT/REJECT/QUALIFY | Evidence |
|---|---|---|
| A-001 | ACCEPT | Unchanged; all three advocates agree. The verdict is binary, "FAIL only if a blocking finding exists" (t1-card.md:10). The plan "is changed only by Wave 4R, only for blocking findings", and "findings never change the workflow `status`" (sc-workflow-protocol/SKILL.md:95). Two Medium findings leave the verdict at PASS. |
| A-002 | QUALIFY | Sharpened. There is no automatic channel for non-blocking findings: Wave 4R handles blocking ones only (sc-workflow-protocol/SKILL.md:95), and `/sc:implement` reads "Ti text + AC ids + global constraints", not the reflect report (sc-implement-protocol/SKILL.md:135). The hand channel is story step 6: "Fix every gap the check names before implementing" (926.md:56), run before `/sc:implement` (926.md:57). MF-03 also has a PR-phase backstop: the PR body carries the Decided block (926.md:60; 926.md:29). So the merged REPORT must state each Medium with its smallest fix: plan:47 for MF-02, AC3 (plan:56) for MF-03. It should mark Notes that need no action. V2:29's "proceed" understated this (conceded). |
| A-003 | QUALIFY | (changed from ACCEPT.) I adopt the V3 advocate's refinement (round1-advocate-3.md:65). Constraints bind as prohibitions: QA compares each diff with "parent spec constraints (`## Constraints` ...)" (refs/qa.md:16), and a breach is B4 `quoted-constraint-breach` (refs/qa.md:52). Outcomes are checked against "that task's AC" (refs/qa.md:15). The constraint-only rows are bans or preservation rules (INF-003, 006, 007, 018, 022, 023, 035, 044 per t1-card.md:67-85), so they stay enforced. The one positive item, the proposal content behind C4's "document ... the owner-filed follow-up proposal" (plan:21), has no content in any AC. That is MF-03. |
| A-005 | ACCEPT | Unchanged; all three agree. Plan:37-38 require a runnable test that the newer bundled version beats a predecessor-version cache. `_version_key` alternates text and digit runs (models.py:227-230), so a badly chosen string fails that test rather than shipping. |
| A-009 | QUALIFY | Unchanged in grade; mechanism confirmed. The proxy matches only error-body text (local-gateway-alias-proxy.py:422,426, checked at :961-972). A 400 that matches neither is not counted, parked or failed over: counting covers only 408/429/5xx or cut-off replies (:938), and the rest is returned (:973). The qwen4-max smoke returned thinking content (gateway-observations.json:16), so the always-thinking path is plausible and unverified. Routing is out of scope (source.md:30; C1 plan:18). The record should list this as UNVERIFIED (plan:49 separates verified from unverified). It is not a plan defect. |
| A-011 | QUALIFY | Unchanged; all three agree. `_TOO_LARGE` lets only a backup move on (local-gateway-alias-proxy.py:955-960), and "main-model context errors never count or switch" (README.md:647). An over-limit request therefore fails visibly, with no silent loss. This is an owner-accepted, recorded risk (source.md:51; C3 plan:20; AC2 plan:55), not proven safety. |
| A-012 | QUALIFY | (changed from REJECT.) Conceded to the V1 advocate (round2-advocate-1.md:45,63-72). Per-slot windows are a separate environment setting, `T<N>Model0M_WINDOW` (README.md:740), apart from the tier window `T<N>_WINDOW` (README.md:739, 649). The figures in gateway-observations.json:28 are slot values. Tier 2's 850K matches MODEL-TIERS.md:68, and the 900K for Tiers 2b/3 matches the tier windows at :76-77. Only :68's blanket "850K for each model" disagrees for 2b/3. The authority, Coder `defaults.sh` (MODEL-TIERS.md:11-12), is not in the repo, so the values stay UNVERIFIED. "Retained" holds whatever the true values are, because the plan edits no window (plan:20) and states no figure. "Recorded" should mean cited to gateway-observations.json:28 and marked UNVERIFIED. |

## Per-Point Positions (updated)

| Point | Superior approach | Reason |
|---|---|---|
| S-001 | EQUAL | The shared sections come in the same order (V1:7-32, V2:7-28, V3:7-38). V3's extra section is judged at S-002. |
| S-002 | V3 | A separate "Challenges to T1" section with three cited bullets (V3:32-36); all three advocates agree. |
| S-003 | EQUAL | All three use H1 plus H2 only, depth 2. |
| S-004 | EQUAL | (changed) Row count follows content; the finding sets are judged at C-001, as both other advocates argue (round1-advocate-1.md:119; round1-advocate-3.md:78). |
| S-005 | V3 | Plan-line anchors (V3:13-16) point at the audited object; V2:12 does not (conceded). |
| S-006 | V1 | (changed) "PASS." plus severity counts (V1:8) keeps the binary verdict (t1-card.md:10). The V3 advocate concedes "(with notes)" (round1-advocate-3.md:55), and V2:8 counts by object audited. |
| S-007 | V3 | (changed) The ID list sums and the tally is tied to rows (V3:20-22). V2's "47 fully adherent" is wrong by MF-02 and MF-03 (conceded), and V1 contradicts itself (X-007). |
| S-008 | V1 | (changed) Nine cited topic bullets (V1:22-30) cover the core swap mechanics, with one bad pointer (V1:24). V3 has five, V2 none. |
| S-009 | V3 | Both V3 notes survive as merged Notes (MF-09, MF-11; V3:40-41). V1's fetch caveat resolves to not a defect (models.py:283-293). |
| C-001 | V3 | The merged set's two Mediums (MF-02, MF-03) are both in V3's set (V3:14-15); V1 and V2 report none. |
| C-002 | EQUAL | (changed) All three misuse the taxonomy. V1 uses an off-taxonomy label (V1:12-13), V2 applies Drift to an artifact (V2:12, conceded), and V3 applies Drift to advice and to an AC-carried row (V3:14,16; conceded at round1-advocate-3.md:51-52). |
| C-003 | V2 | Only V2's audited set spans all 47 rows plus the missed source.md:41 unit, and its count is exact (V2:15; coverage.json:18-64). Missing anchors are judged at S-008/C-015, not here. |
| C-004 | V2 | V2:25 names the same basis as V1:30, "constraints and task acceptance criteria", and that basis holds for prohibitions (refs/qa.md:16,52), applied across all 47 rows. V3 is silent. |
| C-005 | V3 | V3 alone read the sentence (retry.md:162; V3:13). The grade is still a Note (X-001, MF-01). |
| C-006 | V3 | Status cells "**Tier 2, 2b, 3**" (MODEL-TIERS.md:117-118,174-175) are left unaddressed by plan:47; all agree. |
| C-007 | V3 | AC3 (plan:56) has no content, against source.md:53; failure path at local-gateway-alias-proxy.py:363-366; all agree. |
| C-008 | EQUAL | (changed) Plan:31 already targets the existing suites (source.md:40). V3's pointers are useful advice, not a defect, and raising nothing is equally defensible (round2-advocate-1.md:123). |
| C-009 | V1 | The only cited label check (V1:13; ccsession-models.json:169,177). |
| C-010 | EQUAL | (changed) My reason failed: test_review_panel_exclusion.py:54 does load `panel-golden-default-live7.json`, run with `frozen_tiers` at :59 (re-read). V1 covers the reflect-profile assertions and V3 both goldens; they complement each other. |
| C-011 | V2 | The only card to find that coverage.json:52 drops source.md:41's route sentence; all agree. |
| C-012 | V3 | Cited dispositions for F1 and F4 (gateway-observations.json:30-31; HEAD d42e1b241). V2:26 reaches the same dispositions uncited. |
| C-013 | V1 | The widest cited precedence trace (models.py:233-244) plus the `_fetch` boundary, which resolves as not a defect (models.py:283-293). |
| C-014 | V3 | It flags the conflict as unverified (V3:40). Its narrow 2b/3 framing is the accurate one (README.md:740; MODEL-TIERS.md:68,76-77). V1:24 miscites. |
| C-015 | V3 | Every spot-check matches (calibration-3.md:12), now including :54 (New evidence 5). |
| C-016 | V1 | The exact lines test_model_alias_policy.py:312-313 and the `NAMED_IDS` source. |
| C-017 | V3 | It checks the model-specific runtime code (local-gateway-alias-proxy.py:419-426) as well as agent consumers. |
| C-018 | V3 | The byte-identity test (test_workflow_command.py:219-220) plus the single plugin copy. |
| C-019 | V1 | The only card to name the executor-judgment boundary with a pytest backstop (V1:34; plan:39). The count must be dropped. |
| C-020 | V1 | Casing checked against models.py:65 and gateway-observations.json:9-10. |
| C-021 | V1 | Explicit check of the seats and the #935/#941 note (review-tiers.default.json:11-13,31). |
| C-022 | V3 | (changed) Naming the residual hazard (V3:42) serves the step-6 fix pass (926.md:56). V2:29's "proceed" with nothing to fix understates it (conceded). |
| C-023 | V3 | Unique and verified (source.md:36-37; Glob finds no target in the package). |
| C-024 | EQUAL | (changed) All three disclose what they left unchecked (V1:33,35; V2:31; V3:42). V2's longer list adds no decision-relevant item. |
| X-001 | V2 | Adherent, residue a Note (V1 ties). source.md:21 is a disjunction, and AC1's "explicit Coder deployment coordination" (plan:54) plus plan:47 and C4 (plan:21) require the truthful wording (New evidence 1). |
| X-002 | V3 | Plan:47 leaves "in use" Status cells (MODEL-TIERS.md:98,117-118,174-175) against source.md:19; all agree. |
| X-003 | V3 | The record's proposal has no content (plan:56 against source.md:53). The PR backstop (926.md:60) covers only the PR. |
| X-004 | V2 | Adherent (V1 ties): plan:31 places the checks in the existing suites. The V3 advocate concedes (round1-advocate-3.md:111). |
| X-005 | V3 | The precise grade, Note, anchored at gateway-observations.json:30-31; all agree. |
| X-006 | V3 | The figures are unverified, and V3 names the real narrow conflict (MODEL-TIERS.md:68 against 2b/3 slots). V1:24 miscites. |
| X-007 | V2 | 48 = 47 + 1 is consistent (V2:15). V1's "about 20" against 37 IDs is the recorded defect. |
| X-008 | V2 | V2's tally matches its one row (V2:12,18), as does V1's (tie). V3's row 4 has no unit (conceded). |
| X-009 | V3 | Graded by consequence, row 2's substance survives (plan:47 against AC1 plan:54), and only the label is wrong. The V1 advocate agrees (round2-advocate-1.md:148). |

## Candidate Finding Grades (updated)

| ID | Candidate finding | Grade (Blocking/Medium/Note/Not a defect) | Rule basis | Evidence |
|---|---|---|---|---|
| MF-01 | Retry text: plan drops the explicit-dating option (V3 row 1; INF-012) | Note | form | Unchanged; the V1 advocate agrees (round2-advocate-1.md:154). source.md:21 permits "updating", and plan:47 takes it. AC1's "with explicit Coder deployment coordination" (plan:54), plan:47's package/deployed split and C4 (plan:21) together require a truthful update of retry.md:162 (New evidence 1). Restoring "or date" changes no decision, behaviour or acceptance check. Wording aid only; no action required. |
| MF-02 | MODEL-TIERS old rows keep current "Tier 2, 2b, 3" Status cells (V3 row 2; INF-008) | Medium | substance | Unchanged; all three agree. Status means "in use" (MODEL-TIERS.md:98), and the old rows still say "**Tier 2, 2b, 3**" (:117-118, :174-175). Plan:47's "preserve ... old score/price rows as historical" leaves the cells as they are, against source.md:19. AC1 (plan:54) carries the outcome, so this is not Blocking. Smallest fix in plan:47: old rows' Status becomes non-current (Removed with a section-4 entry per :226, or dated), and new rows read "Not known yet". |
| MF-03 | Coder follow-up proposal content (slots, short aliases, model order, #924 decision 10) not required by the plan (V3 row 3; INF-036/045; T1 F2) | Medium | substance | Unchanged; all three agree. AC3 (plan:56) and plan:49 give no content, against source.md:47,53. The executor sees only task text, AC and constraints (sc-implement-protocol/SKILL.md:135), and C4 is a prohibition that specifies no content (A-003). Failure path: local-gateway-alias-proxy.py:363-366 and README.md:688. Not Missing: the PR body carries the text (926.md:29,60). Smallest fix: copy the source.md:53 clause into AC3. |
| MF-04 | Extend existing test helpers instead of parallel ones (V3 row 4) | Not a defect | none | Unchanged. Plan:31 already directs "the smallest focused" assertion into the existing suites (source.md:40). The V3 advocate concedes "No behaviour depends on reuse versus a new helper" (round1-advocate-3.md:125). The plan text has no defect of form, so this is executor advice. |
| MF-05 | New display labels are a plan decision (V1 row 2; T1 F5) | Not a defect | none | Unchanged; all three agree. Plan:36 follows ccsession-models.json:169,177 within source.md:19's "current labels". |
| MF-06 | Reflect-profile golden path used rather than editing assertions (V1 row 1) | Not a defect | none | Unchanged; all three agree. The assertions check classes (test_review_panel_reflect_profile.py:57-91), plan:33 refreshes the golden, and plan:39 runs `tests/review`. |
| MF-07 | coverage.json omits the quick-workflow route instruction (V2 row 1) | Not a defect | none | (changed from Note.) Conceded to both advocates (round1-advocate-1.md:169; round1-advocate-3.md:128). The gap is in the audit matrix (coverage.json:52), not the plan, and the plan complies (plan:5). Keep it as an audit-hygiene remark outside the plan findings. |
| MF-08 | Remote _fetch path / hosted higher-version models.json not covered by the cache-precedence test (V1 note) | Not a defect | none | Unchanged; all three agree. `_fetch` writes the cache that `load()` reads (models.py:283-293, :236) and refuses rollback (:284-287). DEFAULT_URL is master (:59-61). The remaining case needs an out-of-scope publish. |
| MF-09 | External slot-window figures disagree (source.md:51 and gateway-observations.json:28 versus MODEL-TIERS.md:68,75-77) (V3 note; A-012) | Note | form | Grade unchanged; basis corrected per the V1 advocate. The figures are per-slot windows (README.md:740), not tier windows (README.md:739,649). The only conflict is MODEL-TIERS.md:68's blanket 850K against 900K slots for 2b/3, a pre-existing documentation gap. The plan edits no window (plan:20) and states no figure. AC2 and AC3 (plan:55-56) ask for "configured policy" and "maximum support UNVERIFIED", not reconciled figures, so no decision or check changes. Record note: cite gateway-observations.json:28 and mark UNVERIFIED. |
| MF-10 | #915 no-smoke fact not a required item of model-tier-check.json (T1 F1) | Note | form | Unchanged; all three agree. The fact is at gateway-observations.json:30-31, which plan:49 copies byte for byte and the record must point to; it is also at 926.md:28. |
| MF-11 | Source snapshot relative links do not resolve inside the package (V3 note) | Note | form | Unchanged; all three agree. source.md:36-37 uses relative links, Glob finds no target in the package, and plan:49 copies the evidence to `./artifacts/claim-evidence/`. One mapping line in the record fixes it. |
| MF-12 | Sibling stories #915/#922/#926 sequencing not in the plan (T1 F4) | Not a defect | none | Unchanged; all three agree. PR #941 (issue 922) is merged at HEAD d42e1b241, and #915's text is at MODEL-TIERS.md:28-35, so #926 runs last as source.md:49 allows. |
| MF-13 | Ownership of the combined check and Decided block stated two ways (T1 F3) | Note | form | Unchanged; now all three agree (round2-advocate-1.md:166). Plan:49 departs from source.md:39 without saying why. The departure is correct: only Task 2 can hold actual outcomes (plan:56), and source.md:52 gives #926 the final check. The Decided block is appended (926.md:28-29). One explanatory clause removes the apparent conflict. |

**Net merged grade by consequence:** 0 Blocking; 2 Medium (MF-02, MF-03); 5 Notes (MF-01, MF-09, MF-10, MF-11, MF-13); 6 not plan defects (MF-04, MF-05, MF-06, MF-07, MF-08, MF-12). Verdict PASS. This now matches round2-advocate-1.md:168 exactly. Under 926.md:56, the merged REPORT should give the two Medium fixes (plan:47; AC3 at plan:56). The record-wording Notes (MF-09, MF-10, MF-11, MF-13) are optional, and MF-01 needs no action.

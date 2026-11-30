# Round 2: Variant 1 Rebuttal

## Response to criticisms

### From the Variant 2 advocate (round1-advocate-2.md:73-87)

| # | Criticism | Response |
|---|---|---|
| 1 | The count contradicts itself: "about 20" against 37 IDs (X-007; round1-advocate-2.md:75-77) | **Concede in full**, as in my Round 1 Concession 1. V1:16-17 has no definite base. |
| 2 | Coverage hole: INF-027, 028, 036-038 and 043-047 never examined, so "zero Medium" is unsupported for the proposal content (:78-80) | **Concede.** V1 never audited INF-036/045 (V1:16), and V1:28 speaks only to the ban on Coder edits. MF-03 is Medium; I graded it so in Round 1. For the other unexamined rows, the conclusions V1 would have reached still hold. MF-10 is a Note: the fact sits at `gateway-observations.json:30-31`, which plan:49 copies. MF-12 is not a defect: PR #941 is merged at HEAD `d42e1b241`. The gap is one of evidence for those rows, not a wrong verdict. |
| 3 | MF-02 missed inside V1's own range (:81) | **Concede in full.** INF-008 (`source.md:19`) is inside INF-001..026, and the Status cells at `MODEL-TIERS.md:117-118,174-175` were never checked. |
| 4 | The window citation does not support its claim (:82) | **Concede the pointer.** Plan:20 and :37 hold no 850K/900K figures (a Grep of the plan for `850\|900` finds none). What V1:24 argued, that windows are retained as configuration with maxima UNVERIFIED, is exactly plan:20, :37 and :55. |
| 5 | The remote-fetch note is over-cautious (:83-85) | **Partly concede.** V1:33 did not claim a defect; it disclosed an unchecked boundary: "I did not inspect the remote fetch path ... outside this plan's named scope". That is honest scope disclosure (rubric "risk surface"; `calibration-1.md:15` gives risk 0.85). But its last sentence, "The plan's loader-precedence test covers only the local cache", is incomplete. `_fetch` writes into that same cache (`models.py:283-293`, against `load()` at `:236`), so the test covers a fetched predecessor copy too. I already graded MF-08 "Not a defect" in Round 1. |
| 6 | Rows outside the taxonomy (:86) | **Concede.** "No substantive deviation" is not a category (C-002). Those two rows belong in a clean-check list. |
| 7 | Hit count does not reproduce (:87) | **Concede.** Grep finds 50 lines in `tests/unit/test_ccsession_tiers.py`, not 56. The judgement V1:34 draws, that the executor sorts package-dependent from historical cases with the plan:39 pytest run as backstop, does not depend on the number. |

### From the Variant 3 advocate (round1-advocate-3.md:33-39)

| # | Criticism | Response |
|---|---|---|
| 1 | "All adherent" covers the three verified gaps without examining them; the retry bullet checks mirroring, not content (:35) | **Concede for MF-02 and MF-03.** **Concede the method for retry, not the classification.** V1:29 checked only mirroring, and V3 is the card that read `retry.md:162`; I move C-005 to V3 below. But V1's resulting class, adherent with at most a Note, is still right. `source.md:21` allows "updating or explicit historical dating". Plan:47's own rule for sentences that describe deployed slots, "separate desired package contents from old deployed Coder slots", together with C4 (plan:21), gives a truthful update path. The V3 advocate names one himself: the reason at `retry.md:162` is the model *family*, and "a GLM model is 'neither claude- nor gpt-' whatever its version" (round1-advocate-3.md:122). A truthful path that the plan already permits leaves no substance defect; see MF-01. |
| 2 | The coverage count is incoherent (:36) | **Concede** (same as V2's item 1). |
| 3 | The citation does not support its claim, "leading to a wrong conclusion" that the windows are settled (:37) | **Concede the pointer; reject "wrong conclusion" about the plan.** V1:24's conclusion is that the plan retains windows "as configuration, leaving maxima UNVERIFIED", and the plan does say that (plan:20, :55). The V3 advocate agrees: "Retaining the *existing* windows is still the right decision" (round1-advocate-3.md:69). Where V1 is wrong is in treating the figures 850K and 900K as settled. They are UNVERIFIED external values (`MODEL-TIERS.md:11-12`). But the plan states neither figure, so no plan conclusion rests on them. |
| 4 | Vocabulary outside the taxonomy (:38) | **Concede** (same as V2's item 6). |
| 5 | Unverified count (:39) | **Concede** (same as V2's item 7). |

**Net effect on Variant 1.** Its PASS and zero-Blocking verdict stands; both other advocates agree (round1-advocate-2.md:13; round1-advocate-3.md:5). Its "zero Medium" does not stand. V1's best contribution to the merge is its clean-check surface, which no one disputes. Both other advocates name it as V1's strongest case (round1-advocate-2.md:17-25; round1-advocate-3.md:13): IDs and casing, cache precedence, golden path, alias-policy lines, agent consumers, seats.

## Updated assessment of other variants

**Where the three advocates now agree.**

- PASS, zero Blocking.
- MF-02 and MF-03 are Medium: round1-advocate-2.md:13,189-190 and round1-advocate-3.md:123-124 agree with my Round 1 grades.
- MF-10 and MF-11 are Notes.
- MF-05, MF-06, MF-08 and MF-12 are not defects.
- A-001 and A-005 are ACCEPT; A-009 and A-011 are QUALIFY.

The merge can settle these without more debate. What is still open is MF-01, MF-04, MF-07, MF-09, MF-13, A-002, A-003 and A-012.

**Variant 2 (and its advocate).**

- The advocate's concessions are correct and grounded. "Fully adherent audit mappings: 47" was too high (round1-advocate-2.md:10-12), and the matrix finding concerns the audit, not the plan (:117-119).
- Its strongest surviving point stands: the PR channel is real. `926.md:29` and `.dev/issues/926/issue-summary.md:53` carry the `source.md:53` text word for word, and `926.md:60` puts the Decided block into the PR body.
- **Error 1 — A-012.** It says the external figures "mix a per-model value (Tier 2) with tier values (2b/3)" (round1-advocate-2.md:135; also :104). That misreads which window is which. `README.md:650` says a named model's window comes "from the tier slot that holds that model". `README.md:649` defines the separate tier window `T<N>_WINDOW`. So all three figures in `gateway-observations.json:28` (`existing_external_named_model_slot_windows`) are slot values of one kind. Tier 2's tier window of 500K (`MODEL-TIERS.md:75`) is lower because Grok's slot is 500K (`:68,78`); it is not a second value for the same slot. See New evidence item 2.
- **Error 2 — the recommendation.** "Proceed ... with no revision cycle" (round1-advocate-2.md:171, C-022) is weaker than the story requires. `926.md:56` says "Fix every gap the check names before implementing."

**Variant 3 (and its advocate).**

- The advocate conceded row 4, the row 2 label, the verdict wording and the narrow slice (round1-advocate-3.md:51-57). That moves V3 toward my Round 1 position.
- The MF-01 argument is now stronger than V3's card. It points to the same current-plus-dated form at `README.md:641` and `review-panel-live7.md:50`, and to AC1 (plan:54) pulling against C4 (plan:21). But its own example of a truthful wording (round1-advocate-3.md:122) shows the plan already permits a correct result. I keep MF-01 at Note; see New evidence item 3.
- **Factual error 1 — A-002.** "Medium findings never reach the plan ... A gap the merged verdict calls 'adherent' is therefore lost for good" (round1-advocate-3.md:7). Half of this is right: workflow Wave 4R repairs only blocking findings (`src/superclaude/skills/sc-workflow-protocol/SKILL.md:95`). The other half is wrong. The story agent's step 6 is a second channel by hand: "Fix every gap the check names before implementing" (`926.md:56`), and it runs before `/sc:implement` (`926.md:57`). The conclusion the advocate draws (list every Medium item with its smallest fix) is still correct, and I agree with it.
- **Factual error 2 — A-009.** "If the strings differ, the request takes generic failure counting and parking" (round1-advocate-3.md:67) is wrong for a 400 status. The counting path applies only to `cut_off or status in (408, 429, 500, 502, 503, 504)` (`local-gateway-alias-proxy.py:938`). A 400 that matches neither `_TEXT_ONLY` nor `_EFFORT_REJECT` is logged as `kind=request` (`:950-952`) and returned to the client (`:973`): it is not counted, not parked, and not failed over. The V2 advocate's "fails visibly instead of failing over" (round1-advocate-2.md:133) is the correct reading.
- **MF-09 at Medium rests on the same category error as V2's.** "Tier 2 is 850K in one and 500K in the other" (round1-advocate-3.md:130) compares a slot window with a tier window.

## New evidence

1. **The channel for non-blocking findings is named in the story (A-002).**
   - `.dev/iterations/iteration-3/stories/926.md:56` (step 6): "the planning step (`/sc:workflow`) prints a plan path ... and an advisory check result. Read both. Fix every gap the check names before implementing."
   - Step 7, `/sc:implement`, follows (`926.md:57`).
   - This sits alongside `sc-workflow-protocol/SKILL.md:95`: the automatic Wave 4R handles blocking findings only, and the story agent fixes the rest by hand.
   - Consequence for the merge: the Medium findings will be acted on, so each must carry its smallest fix (agreeing with round1-advocate-3.md:64), and each Note should say "no action needed" where that is true.
2. **Slot windows and tier windows are different quantities (A-012, MF-09).**
   - `README.md:649`: "Context | The tier window (`T<N>_WINDOW`) for the whole session".
   - `README.md:650`: "`--model <name>` | Window from the tier slot that holds that model".
   - `README.md:656`: a named request "skips backups with a smaller context window than the requested model".
   - `gateway-observations.json:28` is keyed `existing_external_named_model_slot_windows`: Tier 2 850K, Tier 2b 900K, Tier 3 900K.
   - Against `MODEL-TIERS.md`:
     - Tier 2: the 850K slot figure agrees with the per-model "850K for each model except Grok 4.7 (500K)" (`:67-68`). The Tier 2 tier window of 500K (`:75`) matches Grok's 500K slot (`:68,78`).
     - Tiers 2b/3: the 900K slot figures match the 900K tier windows (`:76-77`).
   - The only line that disagrees is `MODEL-TIERS.md:68`'s blanket "850K for each model" for the models in Tiers 2b/3. That is a pre-existing inaccuracy in the documentation. This plan neither causes nor relies on it, since plan:20 retains windows and the plan states no figure.
   - The authoritative values are in Coder `defaults.sh` (`MODEL-TIERS.md:11-12`), so they stay UNVERIFIED.
3. **A truthful update of `retry.md:162` already fits the plan (MF-01).**
   - The sentence's reason is family: "it now holds glm-5.3, which is in neither the `claude-` nor the `gpt-` family" (`src/superclaude/skills/sc-implement-protocol/refs/retry.md:162`).
   - Plan:47 asks the executor to "separate desired package contents from old deployed Coder slots". Every tier description on these pages is a deployed-slot description, because "Where tiers actually take effect: the Coder workspace env" (`MODEL-TIERS.md:11-12`). So the separation clause is the plan's general rule for sentences that are both current and deployed. It covers `retry.md:162` and `README.md:627-629,641`.
   - Plan:47's "Preserve dated decisions" covers the dated half of `README.md:641` and `review-panel-live7.md:50`.
   - With both rules in the plan, the dating option adds wording convenience, not a missing rule. The canonical and plugin `retry.md` must stay byte-identical (`tests/commands/test_workflow_command.py:219-220`), and plan AC1 (plan:54) already requires the mirror to match.
4. **A non-matching 400 is returned, not counted (A-009).**
   - `local-gateway-alias-proxy.py:938`: counting applies only to `cut_off or status in (408, 429, 500, 502, 503, 504)`.
   - `:961-972`: the two text-matched 400 cases.
   - `:973`: everything else is returned with `# not a switch error`.
5. **The Constraint-binding mechanism, in this checkout's source (A-003).**
   - `src/superclaude/skills/sc-implement-protocol/SKILL.md:111` (global constraints, `quoted-constraint-breach`) and `:135` ("Read Ti text + AC ids + global constraints").
   - `refs/qa.md:15-16`: the diff is compared to "that task's AC" and to "parent spec constraints (`## Constraints` ...)".
   - My Round 1 cited the installed copy (`~/.claude/skills/...:106`). The source line is `:111`; the text is the same.
6. **The Decided block is already appended, and the PR carries it (MF-03, MF-13).**
   - `.dev/issues/926/issue-summary.md:43` is the heading `## Decided for this work (iteration 3)`.
   - `issue-summary.md:53` is the Coder-coordination text, identical to `source.md:53` and `926.md:29`.
   - `926.md:60` says the PR body "carries the story's **Decided for this work** block".

## Shared Assumption Responses (updated)

| A-NNN | ACCEPT/REJECT/QUALIFY | Evidence |
|---|---|---|
| A-001 | ACCEPT | Unchanged, and all three advocates agree. The verdict is binary, FAIL only on a blocking finding (`t1-card.md:10`). The workflow changes a plan "only for blocking findings", and "findings never change the workflow `status`" (`src/superclaude/skills/sc-workflow-protocol/SKILL.md:95`). Two Medium findings therefore leave the verdict at PASS. |
| A-002 | QUALIFY | Sharpened with new evidence. Two channels exist. (1) Automatic: none for non-blocking findings, since Wave 4R repairs blocking findings only (`sc-workflow-protocol/SKILL.md:95`), and `/sc:implement` reads task text, AC ids and constraints, not the reflect report (`sc-implement-protocol/SKILL.md:135`). (2) By hand: the story agent must "Fix every gap the check names before implementing" (`926.md:56`), before step 7 runs `/sc:implement` (`926.md:57`). For MF-03 there is a third, PR-phase backstop: the PR body carries the Decided block (`926.md:60`; `issue-summary.md:53`). So the cards' unstated channel exists, but it works only if the merged verdict names each Medium item with its smallest fix. Neither "proceed with no revision" (V2:29) nor "lost for good" (round1-advocate-3.md:7) is accurate. |
| A-003 | QUALIFY | **(changed from ACCEPT.)** I accept the V3 advocate's refinement (round1-advocate-3.md:65). Constraints are binding *prohibitions*: they are read on every task (`src/superclaude/skills/sc-implement-protocol/SKILL.md:111,135`) and QA checks every diff against them (`refs/qa.md:16`; B4 `quoted-constraint-breach` at `:52`). Outcomes, though, are checked against "that task's AC" (`refs/qa.md:15`). Checking the rows the cards called Constraint-carried: the executor-phase rows (INF-003, 006, 007, 018, 022, 023, 035, 044 per `t1-card.md:67-85`) are prohibitions or preservation rules. The positive Constraint content (C4 "document ... the owner-filed follow-up proposal", plan:21; C5 PR retention, plan:22) is restated in Task 2 (plan:47,49) or falls in the PR phase. So the cards' adherence claims survive the refinement; MF-03 is the one positive item whose content no AC carries. |
| A-005 | ACCEPT | Unchanged; all agree. AC2 and AC3 (plan:37-38) require a runnable cache-precedence test, and `_version_key` alternates text and digit runs (`models.py:227-230`), so a badly chosen string fails that test (`tests/unit/test_ccsession_tiers.py:310-312` shows the pattern). |
| A-009 | QUALIFY | Corrected mechanism. A non-matching 400 is not counted or parked. Counting applies only to `cut_off or status in (408, 429, 500, 502, 503, 504)` (`local-gateway-alias-proxy.py:938`). The two text-matched 400 cases are at `:961-972`, and anything else is returned to the client (`:973`), so the failure is visible and there is no failover. The `qwen4-max` smoke returned thinking content (`gateway-observations.json:16`), so the always-thinking path is plausible. Routing is out of scope (`source.md:30,41`; C1 plan:18). List it as UNVERIFIED in `model-tier-check.json`; it is not a plan defect. |
| A-011 | QUALIFY | Unchanged; all agree. `_TOO_LARGE` lets only a backup move on (`local-gateway-alias-proxy.py:908,955-960`), and "main-model context errors never count or switch" (`README.md:647`). So an over-limit request fails visibly with no silent loss. This is an owner-accepted risk (`source.md:38,51`), carried as configured policy (C3 plan:20; AC2 plan:55). |
| A-012 | QUALIFY | I hold QUALIFY against the other advocates' REJECT, and refine the evidence. The assumption fails only in the narrow sense that the figures are UNVERIFIED (the Coder `defaults.sh` is not in the repo, `MODEL-TIERS.md:11-12`), so I cannot ACCEPT it. The claimed contradiction is mostly a category error, so REJECT overstates it. All three figures in `gateway-observations.json:28` are slot windows (`README.md:650`, "Window from the tier slot that holds that model"). The tier window is a different quantity (`README.md:649`). Tier 2's 850K matches `MODEL-TIERS.md:68`, and Tier 2's 500K tier window (`:75`) comes from Grok's 500K slot (`:68,78`). Tiers 2b/3 at 900K match their tier windows (`:76-77`). Only `:68`'s blanket "850K for each model" disagrees for 2b/3, and that is a pre-existing documentation inaccuracy. "Retained" holds whatever the true values are, because the plan edits no window (plan:20). "Recorded" should mean recorded with their source and marked UNVERIFIED. |

## Per-Point Positions (updated)

| Point | Superior approach | Reason |
|---|---|---|
| S-001 | EQUAL | The shared sections come in the same order (V1:7-32, V2:7-28, V3:7-38). V3's extra section is handled at S-002, so it is not counted twice here. |
| S-002 | V3 | Its own "Challenges to T1" section with three cited bullets (V3:32-36); all three advocates agree. |
| S-003 | EQUAL | All three use depth 2 with no H3. |
| S-004 | EQUAL | Row count follows content; the finding sets are judged at C-001 (agrees with round1-advocate-3.md:78). |
| S-005 | V3 | Plan line anchors (V3:13-16) point at the audited object; all three advocates agree. |
| S-006 | V1 | "PASS." followed by severity counts (V1:8) keeps the binary verdict (`t1-card.md:10`). The V3 advocate concedes this (round1-advocate-3.md:55). |
| S-007 | V3 | An exact, summable unit list tied to rows (V3:20-22). V1 contradicts itself (X-007), and V2 has no per-row basis (`calibration-2.md:13`). |
| S-008 | V1 | Nine verified, cited topic bullets (V1:22-30) cover the most ground; the V3 advocate agrees (round1-advocate-3.md:82). |
| S-009 | V3 | (changed) V3's two notes each carry a verified item that survives as a merged Note (MF-09, MF-11; V3:40-41). V1's notes carry a non-reproducing count (V1:34) and a fetch caveat that turned out not to be a gap (MF-08). |
| C-001 | V3 | The merged set is 2 Medium (MF-02, MF-03), and both are in V3's set (V3:14-15); V1 and V2 have none. |
| C-002 | EQUAL | All three misuse the taxonomy: V1 uses a label outside it (V1:12-13), V2 applies Drift to an audit artifact (V2:12), and V3 applies Drift to advice and to an AC-carried row (V3:14,16; conceded at round1-advocate-3.md:51-52). |
| C-003 | V3 | A declared slice that adds up (V3:20). V2's 48 has no anchors and contains MF-02 and MF-03 (conceded at round1-advocate-2.md:10-12). |
| C-004 | V1 | It states the basis for semantic coverage (V1:30), which the mechanism supports (`sc-implement-protocol/SKILL.md:111`; `refs/qa.md:16,52`). The V3 advocate agrees (round1-advocate-3.md:87). |
| C-005 | V3 | (changed) V3 is the only card that read the sentence (`retry.md:162`; V3:13). V1:29 checked only mirroring (round1-advocate-3.md:35). The grade is still a Note, not Medium: see X-001 and MF-01. |
| C-006 | V3 | The Status cells (`MODEL-TIERS.md:117-118,174-175`) are left unaddressed by plan:47; all three advocates agree. |
| C-007 | V3 | AC3 (plan:56) has no content, against `source.md:53`; the failure path is at `local-gateway-alias-proxy.py:363-366`. All three advocates agree. |
| C-008 | EQUAL | Plan:31 already targets the existing suites (`source.md:40`). V3's reuse pointers are useful executor advice, not a plan defect; raising nothing is equally defensible. |
| C-009 | V1 | It alone gives a cited label check (V1:13; `ccsession-models.json:169,177`); the advocates agree. |
| C-010 | EQUAL | They complement each other: V1 covers the reflect-profile assertions (`test_review_panel_reflect_profile.py:72,77-89`), and V3 covers both goldens. V3's `:54` is verified (`test_review_panel_exclusion.py:54` loads `panel-golden-default-live7.json`), so the V2 advocate's reason for picking V1 (round1-advocate-2.md:159) does not hold. |
| C-011 | V2 | It alone found that `coverage.json:52` drops the route sentence of `source.md:41`; all three advocates agree. |
| C-012 | V3 | Cited dispositions for F1 and F4 (`gateway-observations.json:30-31`; HEAD `d42e1b241`); the advocates agree. |
| C-013 | V1 | The widest cited precedence trace plus the `_fetch` boundary (`models.py:233-244,260`); the advocates agree, and the boundary resolves as not a defect (`models.py:283-293`). |
| C-014 | V3 | It flags the figure conflict as unverified (V3:40), and its narrow 2b/3 framing is the accurate one (`README.md:650`; `MODEL-TIERS.md:68,76-77`). V1:24 miscites. |
| C-015 | V3 | Every spot-check matches (`calibration-3.md:12`). V1 has one bad pointer and one bad count. |
| C-016 | V1 | Exact negative lines `test_model_alias_policy.py:312-313` and the `NAMED_IDS` source (`:54-70`); the advocates agree. |
| C-017 | V3 | It checks the model-specific runtime code (`local-gateway-alias-proxy.py:419-426`) as well as agent consumers; the advocates agree. |
| C-018 | V3 | Byte-identity test plus the single plugin copy (`test_workflow_command.py:219-220`); the advocates agree. |
| C-019 | V1 | It alone names the executor-judgment boundary with a pytest backstop (V1:34; plan:31,39). The number must be dropped. |
| C-020 | V1 | It checks casing against `models.py:65` and `gateway-observations.json:9-10`; the advocates agree. |
| C-021 | V1 | It explicitly verifies the seats and the #935/#941 note (`review-tiers.default.json:11-13,31`); the advocates agree. |
| C-022 | V3 | Naming the residual hazard (V3:42) serves the step-6 fix pass (`926.md:56`). V2's "proceed with no revision cycle" (V2:29) runs against that step. |
| C-023 | V3 | Unique and verified (`source.md:36-37`; Glob finds no target in the package). |
| C-024 | EQUAL | All three disclose what they left unchecked (V1:33,35; V2:31; V3:42). |
| X-001 | V1 | Adherent, with the residue at most a Note (V2 ties; the V2 advocate agrees at round1-advocate-2.md:174). `source.md:21` is a disjunction, and plan:47's separation clause plus C4 (plan:21) permit the truthful family-based wording (New evidence item 3). |
| X-002 | V3 | Plan:47 leaves current "in use" Status cells (`MODEL-TIERS.md:98,117-118,174-175`) against `source.md:19`; all three advocates agree. |
| X-003 | V3 | The record's proposal has no content (plan:56 against `source.md:53`); the PR backstop covers only the PR (`926.md:60`). All three advocates agree. |
| X-004 | V1 | Adherent (V2 ties): plan:31 places the checks in the existing suites. The V3 advocate concedes (round1-advocate-3.md:111). |
| X-005 | V3 | Note, anchored at `gateway-observations.json:30-31`; all three advocates agree. |
| X-006 | V3 | The figures are unsettled. V3 identifies the narrow real conflict (2b/3 against `MODEL-TIERS.md:68`), and V1:24 miscites. |
| X-007 | V2 | 48 = 47 + 1 is consistent (V2:15). V1's count is the defect this point records (conceded). |
| X-008 | V1 | V1's tally matches its rows (V1:12-13,18); V2 ties. V3's row 4 has no unit (conceded at round1-advocate-3.md:51). |
| X-009 | V3 | Graded by consequence, row 2's substance survives (plan:47 against AC1 plan:54) and only the label is wrong; the V2 advocate agrees (round1-advocate-2.md:182). |

## Candidate Finding Grades (updated)

| ID | Candidate finding | Grade (Blocking/Medium/Note/Not a defect) | Rule basis | Evidence |
|---|---|---|---|---|
| MF-01 | Retry text: the plan drops the explicit-dating option (V3 row 1; INF-012) | Note | form | Unchanged; the V2 advocate agrees (round1-advocate-2.md:188). `source.md:21` is a disjunction, and plan:47 takes the "updating" branch. The V3 advocate's tension (AC1 plan:54 against C4 plan:21 for a deployed-slot sentence) is real, but plan:47's "separate desired package contents from old deployed Coder slots" is the plan's own rule for exactly such sentences (tiers take effect in the Coder env, `MODEL-TIERS.md:11-12`). A truthful wording exists that the plan already permits: the reason at `retry.md:162` is family, and a GLM model is outside both families whatever its version (round1-advocate-3.md:122). "Preserve dated decisions" (plan:47) covers `README.md:641` and `review-panel-live7.md:50`. Restoring "or date" changes no decision, behaviour or acceptance check. Suggested wording aid for the step-6 pass (`926.md:56`): optional, no action required. |
| MF-02 | MODEL-TIERS old rows keep their current "Tier 2, 2b, 3" Status cells (V3 row 2; INF-008) | Medium | substance | Unchanged; all three advocates agree. Status "**Tier N**" means "in use" (`MODEL-TIERS.md:98`), and the old rows still say "**Tier 2, 2b, 3**" (`:117-118,174-175`). Plan:47 "Preserve ... old score/price rows as historical" leaves those cells, against `source.md:19`. AC1 (plan:54) carries the outcome, so it is not Blocking. Smallest fix in plan:47: the old rows' Status cells become non-current (dated, or Removed with a section 4 entry per `:226`), and the new rows read "Not known yet". |
| MF-03 | The plan does not require the Coder follow-up proposal's content: slots, short aliases, model order, #924 decision 10 (V3 row 3; INF-036/045; T1 F2) | Medium | substance | Unchanged; all three advocates agree. Plan:49 and AC3 (plan:56) give no content, against `source.md:47,53`. The failure path: `local-gateway-alias-proxy.py:363-366` sorts unlisted models last, and the order line is at `README.md:688`. It is not Missing, because the PR body carries the text word for word (`926.md:29,60`; `issue-summary.md:53`). Smallest fix: copy the `source.md:53` clause into AC3. A-003's refinement explains why C4 (plan:21) does not carry it: a Constraint guards against a breach and does not specify content. |
| MF-04 | Extend the existing test helpers instead of adding parallel ones (V3 row 4) | Not a defect | none | Unchanged; the V2 advocate agrees (round1-advocate-2.md:191). Plan:31 already says "smallest focused" within the existing suites (`source.md:40`). The V3 advocate's Note concedes that "No behaviour depends on reuse versus a new helper" (round1-advocate-3.md:125). With no defect of form in the plan text, this is executor advice, not a Note. |
| MF-05 | The new display labels are a plan decision (V1 row 2; T1 F5) | Not a defect | none | Unchanged; all three advocates agree. Plan:36 follows `ccsession-models.json:169,177` and `review-tiers.default.json:20`, within the "current labels" of `source.md:19`. |
| MF-06 | The reflect-profile golden path is used rather than editing its assertions (V1 row 1) | Not a defect | none | Unchanged; all three advocates agree. `test_review_panel_reflect_profile.py:72` checks classes; `:77-89` use the golden that plan:33 refreshes; plan:39 runs `tests/review`. |
| MF-07 | `coverage.json` omits the quick-workflow route instruction (V2 row 1) | Not a defect | none | Unchanged; the V3 advocate agrees (round1-advocate-3.md:128). The defect is in the audit matrix (`coverage.json:52`), not the plan, and the plan complies (plan:5). The V2 advocate's Note (round1-advocate-2.md:194) grades the matrix, which this verdict does not judge. Mention it as an audit remark only. |
| MF-08 | The remote `_fetch` path and a hosted higher-version `models.json` are not covered by the cache-precedence test (V1 note) | Not a defect | none | Unchanged; all three advocates agree. `_fetch` writes the cache that `load()` reads (`models.py:283-293,236`) and refuses rollback (`:284`). `DEFAULT_URL` is master (`:59-61`). The remaining case needs an out-of-scope publish. |
| MF-09 | The external slot-window figures disagree (`source.md:51` and `gateway-observations.json:28` against `MODEL-TIERS.md:68,75-77`) (V3 note; A-012) | Note | form | I hold Note against the V3 advocate's Medium (round1-advocate-3.md:130). Its "Tier 2 is 850K in one and 500K in the other" compares a slot window (`README.md:650`) with a tier window (`README.md:649`); Tier 2's 500K tier window comes from Grok's 500K slot (`MODEL-TIERS.md:68,75,78`). The figures are consistent except `MODEL-TIERS.md:68`'s blanket 850K against 900K for 2b/3, which is a pre-existing documentation inaccuracy. The plan edits no window (plan:20) and states no figure (Grep `850\|900`: none). AC2 and AC3 (plan:55-56) ask for "configured policy" and "preserved configured windows with maximum support UNVERIFIED", not for reconciled figures. Correcting this changes no decision, behaviour or acceptance check. Note for the record: cite the figures to `gateway-observations.json:28`, mark them UNVERIFIED, and leave the `MODEL-TIERS.md:68` wording out of this story. |
| MF-10 | The #915 no-smoke fact is not a required item of `model-tier-check.json` (T1 F1) | Note | form | Unchanged; all three advocates agree. The fact is at `gateway-observations.json:30-31`, copied byte for byte (plan:49), and also at `926.md:28`. |
| MF-11 | The source snapshot's relative links do not resolve inside the package (V3 note) | Note | form | Unchanged; all three advocates agree. `source.md:36-37` uses relative links, and plan:49 copies the evidence to `./artifacts/claim-evidence/`. One mapping line in the record fixes it. |
| MF-12 | Sequencing of sibling stories #915/#922/#926 is not in the plan (T1 F4) | Not a defect | none | Unchanged; all three advocates agree. PR #941 (issue 922) is merged at HEAD `d42e1b241`, and the #915 text is at `MODEL-TIERS.md:28`, so #926 runs last as `source.md:49` allows. |
| MF-13 | Ownership of the combined check and the Decided block is stated two ways (T1 F3) | Note | form | (changed from Not a defect.) Both other advocates grade it Note (round1-advocate-2.md:200; round1-advocate-3.md:134), and I accept one defect of form. Plan:49 departs from `source.md:39` ("The orchestrator will write one combined ... check") without saying why. The departure is correct: only Task 2 can hold "actual targeted/full-suite/lint/sync outcomes" (plan:56), and `source.md:52` gives #926 the final check. The Decided block is already appended (`issue-summary.md:43,53`). No behaviour changes; one explanatory clause would remove the apparent conflict. |

**Net merged grade by consequence:** 0 Blocking; 2 Medium (MF-02, MF-03); 5 Notes (MF-01, MF-09, MF-10, MF-11, MF-13); 6 not plan defects (MF-04, MF-05, MF-06, MF-07, MF-08, MF-12). The verdict is PASS. Because the story agent must "Fix every gap the check names before implementing" (`926.md:56`), the merged REPORT should give each Medium item its smallest fix (plan:47 for MF-02, AC3 plan:56 for MF-03) and mark every Note "no action required" except the record-wording Notes MF-09, MF-10 and MF-11.

# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 standard rounds (Round 1 parallel, Round 2 sequential in input order), plus 1 forced taxonomy round for L3 (phase F1 proposals and phase F2 positions, each parallel) and the Round 2.5 invariant probe (invariant-probe.md). Round 3 skipped (depth standard).
- Convergence achieved: 100% (57 of 57 debate points agreed; Round 1 alone was 46 of 49 = 93.88%)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (Variant 1 = variant-1-original, reviewer-1 analyzer; Variant 2 = variant-2-original, reviewer-2 qa; Variant 3 = variant-3-original, reviewer-3 refactorer). Advocates ran on the session's default model; reviewer requested classes were sonnet/haiku/opus; no backend identity or model independence is verified.
- Card calibration attached as evidence weight (blind calibrator, diversity degraded): C1 = 0.79, C2 = 0.60, C3 = 0.83 (artifacts/calibration-{1,2,3}.md)
- Debate point set: 57 points. From diff-analysis.md: 9 structural (S-001..S-009), 24 content (C-001..C-024), 9 contradictions (X-001..X-009), the 6 UNSTATED shared assumptions promoted to [SHARED-ASSUMPTION] points (A-001, A-002, A-003, A-005, A-009, A-011) and the 1 CONTRADICTED assumption flagged for debate (A-012); plus the 8 L3 points created by the forced round (L3-V1-1..3, L3-V2-1..3, L3-V3-1..2). Unique contributions (U-NNN) and the 9 STATED, unpromoted assumptions are not debate points under the protocol formula. Counting A-012 and the L3 points is a documented interpretation; the convergence result is the same without them (49 of 49 diff points agreed after Round 2). Candidate findings MF-01..MF-13 were graded alongside the points but are not convergence points.
- Taxonomy levels (mechanical signal-term scan, L3 > L2 > L1, fallback L2): L1 = 1 (S-006), L2 = 48, L3 = 0 before the forced round; L3 = 8 after it.
- Agent failures: none. All three advocates returned complete Round 1 and Round 2 files on the first attempt (42 diff-point positions, 7 shared-assumption responses and 13 candidate-finding grades each; zero leftover TODO markers). No retry and no N-1 fallback was used.
- Round files on disk (verbatim sources of the sections below): rounds/round1-advocate-{1,2,3}.md, rounds/round2-advocate-{1,2,3}.md, rounds/forced-l3-advocate-{1,2,3}.md, rounds/forced-l3-positions-advocate-{1,2,3}.md (all under this adversarial/ directory)

## Round 1: Advocate Statements

<!-- verbatim from rounds/round1-advocate-1.md; headings demoted two levels -->
### Round 1: Variant 1 Advocate (variant-1-original; analyzer)

#### Position

The merged verdict should be **PASS, zero Blocking**. All three cards agree on that (V1:8, V2:8, V3:9), and nothing I re-read changes it. V1 is the best-grounded card on the core swap mechanics: exact IDs and casing, cache precedence and the remote-fetch boundary, golden generation, alias policy, agent consumers, review seats and the live/historical boundary (V1:22-29). Every one of those claims re-reads true. V1 also classifies two contested points correctly where V3 over-grades them. The retry text (X-001) satisfies a source disjunction, and helper reuse (X-004) is advice, not drift.

V1 is not complete. Inside its own claimed range it misses the MODEL-TIERS Status cells (MF-02). It never audited the Coder proposal content (MF-03), so its "all of them" adherent claim (V1:17) is too strong. Grading every candidate by consequence, the merged result should carry **2 Medium**:

- MF-02: old-model Status cells.
- MF-03: Coder proposal content.

It should also carry **4 Notes**: MF-01, MF-09, MF-10 and MF-11. The other seven candidates are not plan defects.

This matters more than a non-blocking label suggests. The story's step 6 tells the agent to "Fix every gap the check names before implementing" (`.dev/iterations/iteration-3/stories/926.md:56`). The Medium rows will therefore be acted on, so they must be right.

#### Steelman of Variant 2

**Its strongest argument.** V2 is the only card that audited every source row: all 47 coverage rows plus one row the matrix missed (V2:15-16). It found a genuine inventory gap. `coverage.json:52` (INF-035) quotes only the exclusion sentence of `source.md:41` and drops "Retain the story's quick written workflow, then implement its printed checked plan". V2 also judged that gap correctly as changing no implementation decision, because the plan already says `depth: quick` (plan:5) (V2:12).

**What it gets right.** V2 keeps the executor's scope apart from claim-phase and pull-request duties (V2:26), and the repository supports that split:

- The pull request is a separate step after implementation (`926.md:59-60`).
- The PR body "carries the story's **Decided for this work** block" word for word (`926.md:60`), so the detailed Coder sentence at `source.md:53` reaches the PR whatever the plan says.
- Plan C5 (plan:22) keeps commit, push and PR outside the executor.

On the T1 omissions, V2's reading is closer to the evidence than T1's Medium grade for F1. The #915 no-smoke fact already sits in the preserved observations (`gateway-observations.json:30-31`). V2 also gives a usable recommendation: proceed (V2:29).

#### Steelman of Variant 3

**Its strongest argument.** V3 found the only two plan-text defects with a concrete failure path, and every citation behind them re-reads true.

- **Status cells (V3 row 2).** `MODEL-TIERS.md:98` defines Status "**Tier N** (in use)". The old models' rows still read "**Tier 2, 2b, 3**" at `MODEL-TIERS.md:117-118` and `:174-175`. Plan:47 says only "Preserve dated decisions and old score/price rows as historical". Read literally, that keeps a current-membership claim for the replaced models, against `source.md:19` ("update current membership").
- **Coder proposal content (V3 row 3).** Plan:49 and AC3 (plan:56) name "the owner-filed Coder follow-up proposal" but not the contents `source.md:53` requires: slots, short aliases and model order together; unrelated order and windows unchanged; the #924 decision 10 order. The mechanism is real. `local-gateway-alias-proxy.py:363-366` sorts any model missing from `CCSESSION_MODEL_ORDER` after the listed ones. `README.md:688` shows the order ending in `Qwen3.8-max`. So a slots-only Coder change would move `qwen4-max` in the picker.

**What else it gets right.**

- Its challenges to T1 are grounded. F1 drops to a Note because `gateway-observations.json:30-31` already records the #915 no-smoke fact. F4 is stale because HEAD `d42e1b241` is the merge of PR #941 (issue 922), per the session's git context.
- Its clean checks are better anchored than V1's on two points. The proxy's special cases match response text, not IDs (`local-gateway-alias-proxy.py:419-426`, verified). Mirror byte identity is test-enforced (`tests/commands/test_workflow_command.py:219-220`, verified).
- Its frozen-golden citation is fully correct, although the diff analysis marked `:54` UNVERIFIED. `tests/review/test_review_panel_exclusion.py:24` loads the frozen tiers, and `:54` loads `panel-golden-default-live7.json`, the frozen golden. Both re-read true.
- Its external-window Note (V3:40) is the accurate, narrow version of the A-012 discrepancy (see below).
- Calibration gives it the highest weight: C=0.83, citation grounding 0.90 (`calibration-3.md:12,20`).

#### Key strengths claimed

1. **Exact IDs and casing are checked against the regex and the evidence (V1:22).** `qwen4-max` and `glm-5.4` match `gateway-observations.json:9-10` and `source.md:50`, and pass `_ID` at `models.py:65`. The old-ID locations V1 lists all exist:
   - profiles: `ccsession-models.json:55,63`;
   - show and one-million lists: `:141-142`, `:149`, `:153`;
   - display overrides: `:169`, `:177`;
   - review tiers, names and classes: `review-tiers.default.json:7-9`, `:20`, `:27`.

   No other card checks casing or positions with a citation (C-020).
2. **Cache precedence and the scope of its fix are traced end to end (V1:23, V1:33).**
   - `load()` appends the cache before the bundle and takes `max` (`models.py:233-244`), so an equal-version cache wins. Only V1 also names the remote `_fetch` path (`models.py:260`) and the hosted `DEFAULT_URL` (`:59-61`).
   - Re-reading `_fetch` shows the boundary is sound. It writes into the same cache file `load()` reads (`models.py:283-293` against `:236`) and refuses a rollback (`:284`). So a downloaded predecessor copy is exactly the "valid cache carrying predecessor-version data" that plan AC2 tests (plan:37).
   - V1:23 also says no test pins `2026-11-11.1`; that re-checks clean (Grep of `tests/`: 0 hits).
3. **The golden path and the reflect-profile test are checked (V1:12, V1:26).** `test_review_panel_reflect_profile.py:72` checks class names (`glm` and `qwen` stay, plan:36), not IDs. `:77-89` compare `sha256_json(tiers)` and the default and live7 anthropic-only resolutions against the golden that plan:33 refreshes. So no assertion edit is needed (MF-06).
4. **Alias policy is cited to the exact lines (V1:25).**
   - The negatives that must change are `test_model_alias_policy.py:312-313`, inside `test_unknown_or_native_agent_models_fail` (`:320-321`).
   - `NAMED_IDS` is built from the packaged review tiers (`:54-70`), so the new aliases become accepted automatically.
   - No agent frontmatter names `glm` or `qwen`: every `model:` line is `sonnet`, `opus` or a `claude-gw-tier1b/tier2/tier2b` alias (Grep of `src/superclaude/agents/*.md`).
5. **Review seats and the #935/#941 note are checked (V1:27).** The seat aliases are at `review-tiers.default.json:11-13`, and the gateway note with its issue 915 probe is at `:31`. No other card checks this with a citation (C-021).
6. **Classification is correct on the two points where V3 over-grades.**
   - **Retry text (X-001).** `source.md:21` offers "updating **or** explicit historical dating". Plan:47 picks updating. C4 (plan:21, "Do not claim deployed tiers changed") plus plan:47's own clause ("separate desired package contents from old deployed Coder slots") guard against the false deployed-slot claim V3 fears.
   - **Helper reuse (X-004).** Plan:31 already says "Add the smallest focused ... assertion" inside the existing suites that `source.md:40` names. Nothing directs parallel helpers.
7. **Mechanical versus semantic coverage rests on a verified basis (V1:30).** V1 says Constraint-carried rows are covered. That is mechanically true of the executor: `/sc:implement` puts the plan's `## Constraints` into every task's QA brief and grades a quoted breach as `quoted-constraint-breach` (`~/.claude/skills/sc-implement-protocol/SKILL.md:106`; `refs/qa.md:16,52`). See A-003.

#### Weaknesses identified in Variant 2

1. **Its 48/48 coverage claim has no anchors (V2:16-17, V2:22-26).** None of its reasoning bullets carries a file:line citation. The calibrator scored citation grounding 0.55 and coverage 0.60, and noted that the 27 rows the matcher could not map get "topic-level rather than per-row semantic mapping" (`calibration-2.md:12-13,32`).
2. **It misses MF-02, a real plan-text defect.** It says it "Checked ... the current-documentation boundary" (V2:23), yet the old rows' Status cells still claim current membership (`MODEL-TIERS.md:117-118,174-175`), and plan:47 does not say to change them.
3. **It treats MF-03 as fully carried by the later PR (V2:26).** That is only half true. The PR body does carry `source.md:53` verbatim (`926.md:60`). But the plan builds its own deliverable that "Include[s] the Coder follow-up proposal" (plan:49, AC3 plan:56), and that record is meant as the shared vector source for "#917/#924/#10554" (plan:49; `source.md:47`). As written, nothing stops that record from carrying a slots-only proposal, and the picker-order effect at `local-gateway-alias-proxy.py:363-366` shows the cost.
4. **Its only table row is outside the audited object (S-005).** It is located at `artifacts/coverage.json:52`, the reflect matrix, not the plan. Calling it "Drift" (V2:12,18) uses a plan-deviation category for an audit artifact (C-002).
5. **Its recommendation understates what happens next (V2:29).** "Record the coverage-inventory note without starting a blocking revision cycle" is fine for its own note. But the story's step 6 requires the agent to "Fix every gap the check names before implementing" (`926.md:56`). A merged verdict built on V2's view would hand the agent nothing to fix for MF-02 and MF-03.

#### Weaknesses identified in Variant 3

1. **Row 1 (retry text) is over-graded as Medium Drift (V3:13).**
   - `source.md:21` is a disjunction: the text "needs updating or explicit historical dating". A plan that picks one permitted branch has not drifted.
   - V3's risk is real: `retry.md:162` "because it now holds glm-5.3" describes the deployed `T3Model01` slot, and the slot values come from the Coder environment (`MODEL-TIERS.md:11-14`). But the plan already forbids the false claim. C4 says "Do not claim deployed tiers changed" (plan:21), and plan:47 itself says to "separate desired package contents from old deployed Coder slots".
   - Adding the dating option would change no decision, behaviour, outcome or acceptance check. That makes it at most a wording Note.
2. **Row 4 (reuse existing helpers) is advice classed as Drift (V3:16).** Plan:31 says "Add the smallest focused cross-data consistency assertion" inside the existing suites it lists, which is what `source.md:40` asks ("in existing suites"). Nothing directs parallel helpers. The pinned `test_review_panel_live7.py:100` (`tier3[0] == "glm-5.3"`) is a "package-dependent assertion" that plan:31 already says to update. The calibrator agrees: "row 4 is advice rather than a deviation" (`calibration-3.md:14`).
3. **Its tally contradicts its own rows (X-008, X-009).**
   - Row 4 is "Drift", but the tally says rows 1-3 are the Drift units "plus the row 4 Note", with 24 + 4 = 28 audited units (V3:21-22). Row 4 also cites INF-029 (`source.md:40`), which is not in V3's audited set (V3:20).
   - Row 2 is "Drift", yet V3 says "Strict AC1 would catch it" (V3:14). That concedes the plan's own acceptance criterion (plan:54, "All named current references describe the new pair") carries the requirement. The defect is a plan-internal tension between plan:47 and plan:54, not a divergence from the source. Its severity survives (MF-02 Medium); its category does not.
4. **Its coverage slice omits the core swap (C-003).** The 28 audited units leave out INF-001 to 007, 015, 016, 025 to 030, 032 to 034 and 039 (V3:20), so there is no check of exact casing, positions, cache precedence wording or alias acceptance. V3 never addresses the 20/47 mechanical result (C-004). Its PASS therefore leans on the other cards for the swap itself.
5. **"PASS (with notes)" is not the protocol's binary verdict (V3:9; S-006).** The T1 stub defines the verdict as "binary; FAIL only if a blocking finding exists" (`t1-card.md:10`).

#### Concessions

1. **The unit count contradicts itself (X-007).** "about 20 source requirements" (V1:16) does not match the ranges listed: INF-001..026, 029..035 and 039..042 hold 37 IDs. "all of them" (V1:17) is therefore ambiguous. This is a defect of form, but it lowers the weight of V1's adherence claim (`calibration-1.md:13,33`).
2. **V1 missed MF-02 inside its own claimed range.** INF-008 (`source.md:19`) is in INF-001..026, yet V1 never checked the Status cells at `MODEL-TIERS.md:117-118,174-175`. V3 is right that plan:47 leaves them unaddressed. V1's "all of them" adherent claim is wrong for this unit.
3. **V1 did not audit INF-036/045, so it missed MF-03.** V1:28 checks only that no Coder edit happens. It says nothing about what the proposal must contain (`source.md:47,53`). V3's row 3 stands at Medium.
4. **The window citation is wrong (C-014).** V1:24 attributes "external 850K/900K" to plan lines 20 and 37. Neither line has those figures; a Grep of the plan for `850|900` finds none. The figures come from `source.md:51` and `gateway-observations.json:28`, and the plan only calls them configured policy (plan:55). The substance of V1:24, that the windows are retained as configuration, is true. The pointer is not.
5. **The hit count does not reproduce (C-015).** "56 old-ID hits" in `tests/unit/test_ccsession_tiers.py` (V1:34) is wrong: Grep finds 50 matching lines, and the diff analysis counts 58 occurrences. The point it supports still holds: plan:31 leaves telling package-dependent cases from historical ones to the executor, and the plan:39 run catches misses. The number should be dropped.
6. **Form problems.**
   - V1 uses "No substantive deviation" as a table category, which is not one of the four taxonomy categories (C-002). A row that is not a deviation belongs in a Notes list, not the deviation table.
   - V1 gives no explicit recommendation (C-022).
   - V1 did not re-derive T1's omissions; it said so at V1:30. That is honest, but it left F1, F2 and F4 ungraded by V1.

#### Shared Assumption Responses

| A-NNN | Response | Evidence |
|---|---|---|
| A-001 | ACCEPT | The pre-execution gate is binary and fails only on a Blocking finding: "verdict: PASS # binary; FAIL only if a blocking finding exists" (`t1-card.md:10`). The finding counts keep blocking apart from medium and note (`~/.claude/skills/sc-reflect-protocol/refs/reviewer-spec.md:82`). The executor refuses only plans with blockers (global CLAUDE.md, level 3: "`/sc:implement` refuses a plan that still has blockers"). So V3's three Medium rows still give PASS. |
| A-002 | QUALIFY | A channel for non-blocking findings exists, and it is stronger than the cards assume. Story step 6: "Read both [plan and check result]. Fix every gap the check names before implementing" (`.dev/iterations/iteration-3/stories/926.md:56`). So the merged Medium findings are expected to become plan edits by the story agent before `/sc:implement` (`926.md:57`), not just notes passed along. V2:29 ("without starting a blocking revision cycle") and V3:15 ("PR/Coder issue author reads source.md:53") understate this. Only the formal gate (A-001) is non-blocking. For MF-03 a backstop also exists: the PR body carries the Decided block word for word (`926.md:60`). |
| A-003 | ACCEPT | The plan's Constraints bind the executor's per-task compliance check. `/sc:implement` lists "Global constraints ... `## Constraints`", and a quoted breach is `quoted-constraint-breach` (`~/.claude/skills/sc-implement-protocol/SKILL.md:106`). The QA reviewer's input is "Ti text + AC ids + global constraints" (`refs/qa.md:9,16`), and B4 is "The diff violates a parent `## Constraints` ... item" (`refs/qa.md:52`). Rows carried only by a Constraint, such as INF-044 through C4 (plan:21; `t1-card.md:85`), are therefore enforced. |
| A-005 | ACCEPT | No card needs to name the value, because the plan turns this into a checked outcome. AC2 says "The newer bundled version wins against a valid cache carrying predecessor-version data through the unchanged loader" (plan:37), and AC3 requires a runnable cache-precedence assertion (plan:38). `_version_key` alternates text and digit runs, so types never mix (`models.py:227-230`). A date-dot value such as `2026-11-30.1` beats `2026-11-11.1`, the same pattern as the existing `test_version_order_is_numeric` (`tests/unit/test_ccsession_tiers.py:310-312`). A wrong value would fail the planned test. |
| A-009 | QUALIFY | The assumption is real and untested, but it is out of the plan's scope. The proxy matches the error body only: `_TEXT_ONLY` and `_EFFORT_REJECT` (`local-gateway-alias-proxy.py:422,426`), checked at `:961-972`. A 400 that matches neither is returned as "not a switch error" (`:973`). If `glm-5.4` words its image or effort rejection differently, Tier 3's first model would return a visible 400 instead of moving on. That is a behaviour change, not data loss. The smokes were text-only (`gateway-observations.json:15-16`), and `qwen4-max` replied with thinking content (`:16`). The source rules out routing changes (`source.md:30,41`), so this is not a plan defect. The combined check record should list it among unverified behaviours (plan:49 already separates verified from unverified items). |
| A-011 | QUALIFY | "Safe" overstates it. The decision is owner-accepted with an explicit caveat (`source.md:38,51`; plan C3 plan:20; AC2 plan:55). `_TOO_LARGE` (`local-gateway-alias-proxy.py:415-417,908`) lets only a backup (`position > 0`) move on (`:955-960`). A main-model context error is returned to Claude Code: "main-model context errors never count or switch" (`README.md:647`). An over-limit window therefore fails visibly, with no silent loss. That makes it an accepted, recorded risk, not proven safety. |
| A-012 | QUALIFY | The diff analysis compares two different quantities. `gateway-observations.json:28` is `existing_external_named_model_slot_windows`. `MODEL-TIERS.md:67-68` is the per-model window "used when it is chosen by name": 850K, which agrees with Tier 2's 850K. The Tier-window column (`:75-77`) is the tier-mode session window `T<N>_WINDOW` (`README.md:649`). Tier 2's 500K there comes from Grok, whose own window is 500K (`MODEL-TIERS.md:68,78`). So "Tier 2 is 500K, not 850K" is not a contradiction. The real remaining conflict is narrower, and V3:40 states it: 900K named-slot windows for Tiers 2b/3 against ":68 850K for each model". The authority is the Coder `defaults.sh` (`MODEL-TIERS.md:11-12`), which is not in this repo, so the figures stay UNVERIFIED. The plan carries neither figure (Grep of the plan for `850` or `900`: none), so nothing in the plan rests on them. |

#### Per-Point Positions

| Point | Superior approach | Reason (one line, cite evidence) |
|---|---|---|
| S-001 | EQUAL | The four shared sections come in the same order (V1:7,15,20,32; V2:7,14,20,28; V3:7,18,24,38). Only the name of the reasoning section differs, which affects no conclusion. |
| S-002 | V3 | A separate "## Challenges to T1" with three grounded bullets (V3:32-36) makes each T1 finding traceable. V1:30 and V2:26 fold the topic into one bullet. |
| S-003 | EQUAL | All three use one H1, H2 sections only, and no H3. |
| S-004 | EQUAL | Row count is not quality. V3 has 4 rows, but row 4 is advice (`calibration-3.md:14`). V1 and V2 have fewer rows and miss MF-02 and MF-03. |
| S-005 | V3 | Plan line anchors (V3:13-16, plan:31,47,49,54,56) are the most precise. V2:12 points outside the audited plan. |
| S-006 | V1 | "PASS. Zero blocking, zero Medium, two Notes" (V1:8) follows the binary verdict (`t1-card.md:10`). V3:9 adds the non-standard "(with notes)", and V2:8 mixes the objects it counts. |
| S-007 | V3 | Its tally is tied to INF IDs and rows (V3:20-22). V1:16-17 gives "about 20" against 37 listed IDs (X-007). |
| S-008 | V1 | Nine bold-topic bullets, each with verified file:line citations (V1:22-30). This is the widest cited surface; V2:22-26 has no citations. |
| S-009 | EQUAL | The Notes sections differ in form only (V1:33-35 bullets, V2:29-31 prose, V3:40-42 bullets). Each discloses its limits. |
| C-001 | V3 | By consequence the merged set is 0 Blocking and 2 Medium (MF-02, MF-03; see the grades table). V3's 0/3/1 (V3:9) is closest; V1's 0 Medium (V1:8) misses both. |
| C-002 | EQUAL | All three misuse the vocabulary. V1's "No substantive deviation" is not a taxonomy category (V1:12-13). V2 puts "Drift" on an audit artifact (V2:12). V3 puts "Drift" on row 4 advice and on the AC-carried row 2 (V3:14,16). |
| C-003 | V3 | Its 28 audited units are listed exactly and add up (V3:20; calibration coverage 0.85). V1 contradicts itself (V1:16). V2's 48 has no per-row anchors (`calibration-2.md:13`). |
| C-004 | V1 | It names the basis, "semantically carried rows are covered by Constraints/AC" (V1:30), and that basis is mechanically true (`sc-implement-protocol/SKILL.md:106`; `refs/qa.md:52`). V3 is silent on 20/47. |
| C-005 | V1 | `source.md:21` is a disjunction and plan:47 takes the "updating" branch. C4 (plan:21) and plan:47's separation clause block the false deployed-slot claim, so the point is adherent. V3's Medium (V3:13) is over-graded. |
| C-006 | V3 | The Status cells "**Tier 2, 2b, 3**" (`MODEL-TIERS.md:117-118,174-175`) mean "in use" (`:98`), and plan:47 leaves them unaddressed. This is a real substance gap. |
| C-007 | V3 | Plan:49 and AC3 (plan:56) give no content for the Coder proposal, against `source.md:53`. The picker-order mechanism is at `local-gateway-alias-proxy.py:363-366`, with the order line at `README.md:688`. |
| C-008 | EQUAL | Plan:31 already says "smallest focused ... assertion" in the existing suites (`source.md:40`). V3's advice is useful, but it is not a deviation (`calibration-3.md:14`). The other cards' silence is equally defensible. |
| C-009 | V1 | Only V1 checks the labels against the existing pattern: `ccsession-models.json:59,67,169,177` and `review-tiers.default.json:20` (V1:13). |
| C-010 | EQUAL | They complement each other. V1 checks the reflect-profile assertions (`test_review_panel_reflect_profile.py:72,77-89`). V3 checks that the packaged golden contains no model strings (Grep: 0 glm/qwen hits) and that the frozen golden loads frozen data (`test_review_panel_exclusion.py:24,54`, both verified). |
| C-011 | V2 | It alone finds that `coverage.json:52` leaves out the route sentence of `source.md:41`, and it rightly says the plan already satisfies it (plan:5). |
| C-012 | V3 | Its F1 and F4 challenges are grounded: `gateway-observations.json:30-31`; HEAD `d42e1b241` merged PR #941; the #915 package is in `.dev/tasks/done/` (V3:34-36). |
| C-013 | V1 | It alone names the scope of the `_fetch` path (V1:33; `models.py:260`). The re-read shows `_fetch` writes into the cache `load()` reads (`models.py:283-293`), so the plan:37 test covers the realistic case. |
| C-014 | V3 | It flags the real figure conflict as unverified (V3:40). V1:24 points the figures at plan lines that do not contain them. |
| C-015 | V3 | Every V3 spot-check re-reads true (`calibration-3.md:12`). V1 has one wrong pointer (V1:24) and one count that does not reproduce (V1:34). |
| C-016 | V1 | Exact negative-case lines `test_model_alias_policy.py:312-313` plus the `NAMED_IDS` derivation (`:54-70`), both verified. V3:30 states the derivation without lines. |
| C-017 | V3 | It covers both halves: proxy matching by text (`local-gateway-alias-proxy.py:419-426`, verified) and no agent using a glm/qwen ID (V3:28). V1:25 covers only the agent half. |
| C-018 | V3 | Byte identity is test-enforced (`tests/commands/test_workflow_command.py:219-220`), and Glob finds only one plugin copy of `retry.md` (V3:29). This is stronger than V1:29's "named". |
| C-019 | V1 | Only card to flag the executor-judgment boundary in `test_ccsession_tiers.py` and its pytest backstop (V1:34; plan:31,39). The hit count must be dropped (Grep: 50 lines). |
| C-020 | V1 | Casing is checked against `models.py:65`, `gateway-observations.json:9-10` and `source.md:50` (V1:22). V3 makes no check and V2 gives no citation. |
| C-021 | V1 | It explicitly verifies the seats and the #935/#941 note (V1:27; `review-tiers.default.json:11-13,31`). The others touch it only in passing (V2:23, V3:35). |
| C-022 | V3 | Naming the main risk ("false deployed-slot claims", V3:42) helps the step-6 fix pass (`926.md:56`). V2:29's "proceed" undercuts that step, and V1 gives no recommendation. |
| C-023 | V3 | Unique and verified: `source.md:36-37` uses relative links, Glob finds neither target in the package, and plan:49 copies the evidence to `./artifacts/claim-evidence/`. |
| C-024 | EQUAL | All three disclose what they did not check (V1:33,35; V2:31; V3:42). |
| X-001 | V1 | Adherent. The source allows updating (`source.md:21`), and C4 (plan:21) plus plan:47 prevent the false claim. V3:13's "Drift" ignores the disjunction. |
| X-002 | V3 | Plan:47 "Preserve ... old score/price rows as historical", read literally, keeps "in use" Status cells (`MODEL-TIERS.md:98,117-118,174-175`) against `source.md:19`. |
| X-003 | V3 | Plan:49 and :56 leave the proposal content unspecified (`source.md:47,53`). V1 has no position and V2:26's "later PR" covers only the PR body (`926.md:60`). |
| X-004 | V1 | Plan:31 works inside the existing suites and says "smallest" (`source.md:40`), so the point is adherent. V3:16's Drift is advice (`calibration-3.md:14`). |
| X-005 | V3 | A Note is the right grade. The fact is in `gateway-observations.json:30-31`, which plan:49 preserves byte for byte; only its explicit listing in AC3 (plan:56) is missing. |
| X-006 | V3 | The figures are unsettled and are external Coder configuration (`MODEL-TIERS.md:11-12,68`; `gateway-observations.json:28`). V1:24's "settled" rests on the wrong lines. |
| X-007 | V2 | V2's 48 = 47 + 1 is exact and consistent (V2:15). V1's "about 20" against 37 IDs is the defect this point records. |
| X-008 | V1 | V1's tally (V1:18, all 0) matches its rows (V1:12-13, both non-deviations). V3's row 4 category contradicts its own tally (V3:16,21-22). |
| X-009 | V3 | Graded by consequence, the substance of row 2 stands (plan:47 against AC1 plan:54); only its "Drift" label is wrong. The finding should survive with a corrected category. |

#### Candidate Finding Grades

| ID | Candidate finding | Grade (Blocking/Medium/Note/Not a defect) | Rule basis (Decision/Missing/Safety/substance/form/none) | Evidence |
|---|---|---|---|---|
| MF-01 | Retry text: the plan drops the explicit-dating option (V3 row 1; INF-012) | Note | form | `source.md:21` offers "updating or explicit historical dating", and plan:47 takes "updating", which is permitted. `retry.md:162` ("now holds glm-5.3") describes the deployed `T3Model01` slot (`MODEL-TIERS.md:11-14`). C4 (plan:21, "Do not claim deployed tiers changed") and plan:47's "separate desired package contents from old deployed Coder slots" already block a false update. Naming the dating option would only make compliant wording easier. It changes no decision, behaviour or acceptance check (AC1 plan:54 is unchanged), so this is not Medium. |
| MF-02 | MODEL-TIERS old rows keep their current "Tier 2, 2b, 3" Status cells (V3 row 2; INF-008) | Medium | substance | Status "**Tier N**" means "in use" (`MODEL-TIERS.md:98`). The old rows read "**Tier 2, 2b, 3**" (`:117-118`, `:174-175`). Plan:47 "Preserve ... old score/price rows as historical", read literally, keeps those cells, against `source.md:19` ("update current membership"). The page's own rules also want a removal recorded in section 4 (`:226`; status values `:99`). AC1 (plan:54) already requires "All named current references describe the new pair", so no named decision or acceptance check changes. That makes it a real substance gap in the instruction, not Blocking. Fix: say the old rows' Status cells become non-current (dated or Removed), with a section 4 entry, and the new rows' scores "Not known yet". |
| MF-03 | The plan does not require the Coder follow-up proposal's content: slots, short aliases, model order, #924 decision 10 (V3 row 3; INF-036/045; T1 F2) | Medium | substance | Plan:49 "Include the Coder follow-up proposal" and AC3 (plan:56) "the owner-filed Coder follow-up proposal" give no content. `source.md:53` requires "slots, short aliases and model order together, preserving unrelated order and windows, in the order required by #924 decision 10". The consequence is real: `local-gateway-alias-proxy.py:363-366` sorts unlisted models last, and `README.md:688` holds the order line. It is not Missing: the deliverable is named, the executor files no Coder issue (plan:49), and the PR body carries `source.md:53` word for word (`926.md:60`; C5 plan:22). Fix: copy the three source phrases into AC3. |
| MF-04 | Extend the existing test helpers instead of adding parallel ones (V3 row 4) | Not a defect | none | Plan:31 says "Add the smallest focused ... assertion" inside the listed existing suites, matching `source.md:40` ("in existing suites"). Nothing directs parallel helpers. `test_review_panel_live7.py:100` (`tier3[0] == "glm-5.3"`) is a package-dependent assertion that plan:31 already says to update. `test_ccsession_tiers.py:315-325` can carry the predecessor-cache case. This is executor advice (`calibration-3.md:14`). |
| MF-05 | The new display labels are a plan decision (V1 row 2; T1 F5) | Not a defect | none | The source asks for "current labels" and "display labels" (`source.md:19,40`). Plan:36 picks "GLM 5.4 / Qwen 4 Max", following the existing `ccsession-models.json:59,67,169,177` and `review-tiers.default.json:20` pattern, and both pass `_LABEL` (`models.py:67`). Choosing concrete values inside the source's remit is the plan's job. V1's Note row should become a clean-check bullet. |
| MF-06 | The reflect-profile golden path is used rather than editing its assertions (V1 row 1) | Not a defect | none | `test_review_panel_reflect_profile.py:72` checks class names, and `glm`/`qwen` are kept (plan:36). `:77-89` compare against the packaged golden that plan:33 refreshes through the same helpers. `tests/review` is in the plan:39 run. No old-ID dependence exists, so there is nothing to edit (`source.md:24` only lists the file as relevant). |
| MF-07 | `coverage.json` omits the quick-workflow route instruction (V2 row 1) | Not a defect | none | This is a defect of the reflect audit artifact (`coverage.json:52` quotes only part of `source.md:41`), not of the plan. The plan already satisfies the instruction (`depth: quick`, plan:5). Record it as an audit-inventory remark, not a plan finding. |
| MF-08 | The remote `_fetch` path and a hosted higher-version `models.json` are not covered by the cache-precedence test (V1 note) | Not a defect | none | `_fetch` writes into the same `cache_dir()/models.json` that `load()` reads (`models.py:283-293`, `:236`), so a downloaded predecessor copy is exactly what AC2 tests (plan:37). `DEFAULT_URL` is `master` (`models.py:59-61`) while this work targets `integration` (`926.md:59`), so the hosted copy stays at the predecessor version until release. `_fetch` refuses a rollback below the cache (`:284`). The remaining case needs a separate out-of-scope publish of old IDs at a higher version. |
| MF-09 | The external slot-window figures disagree (`source.md:51` and `gateway-observations.json:28` against `MODEL-TIERS.md:68,75-77`) (V3 note; A-012) | Note | form | The plan carries no figure (Grep of the plan for `850` or `900`: none); it only calls the windows "configured policy" (plan:55). The genuine conflict is narrow: 900K named-slot windows for 2b/3 against `MODEL-TIERS.md:68` "850K for each model". Tier 2's 500K at `:75` is the tier window, a different quantity (`README.md:649`; Grok 500K at `:68,78`). The authority is the Coder defaults (`MODEL-TIERS.md:11-12`), so record the figures as UNVERIFIED external configuration in `model-tier-check.json` and do not copy them into MODEL-TIERS.md as fact. |
| MF-10 | The #915 no-smoke fact is not a required item of `model-tier-check.json` (T1 F1) | Note | form | The fact is preserved: `gateway-observations.json:30-31` ("Neither new model was sent to the gateway in that pilot"), copied byte for byte (plan:49). The check record must point to that file (plan:49), and "No new gateway smoke is required or duplicated" (plan:56). Only an explicit AC3 line is missing, so `source.md:39,52` is satisfied in substance. This is V3's grade (V3:34). |
| MF-11 | The source snapshot's relative links do not resolve inside the package (V3 note) | Note | form | `source.md:36-37` uses relative links to `analysis/...` and `accuracy-check.md`. Glob finds neither in the package. Plan:49 copies the evidence to `./artifacts/claim-evidence/`, and `source.md` must stay unchanged (plan:56). One mapping line in the check record fixes readability; no requirement rests on the links resolving. |
| MF-12 | Sequencing of sibling stories #915/#922/#926 is not in the plan (T1 F4) | Not a defect | none | Already satisfied. HEAD `d42e1b241` is "Merge pull request #941 from IronbellyOrg/clayphi/issue-922" (session git context). #915's content is already merged (`MODEL-TIERS.md:28`; `review-tiers.default.json:31`). Its package is in `.dev/tasks/done/TASK-WF-issueSummary-20261129-023956/` (Glob). #926 runs last, so `source.md:49` "run in sequence" holds without a plan step. |
| MF-13 | Ownership of the combined check and the Decided block is stated two ways (T1 F3) | Not a defect | none | The plan settles the source's two statements (`source.md:39` against `:52`) by giving `model-tier-check.json` to Task 2 (plan:49). Only that task can hold "actual targeted/full-suite/lint/sync outcomes" (plan:56). The Decided-block append is already done: `source.md:43-53` is that appended block, under the heading `926.md:54` prescribes. Neither "both" nor "neither" can happen. |

**Net merged grade by consequence:** 0 Blocking, 2 Medium (MF-02, MF-03), 4 Notes (MF-01, MF-09, MF-10, MF-11) and 7 not plan defects. The verdict is PASS. Because of `926.md:56`, the two Medium fixes should go into plan:47 and AC3 (plan:56) before `/sc:implement`.

<!-- verbatim from rounds/round1-advocate-2.md; headings demoted two levels -->
### Round 1: Variant 2 Advocate (variant-2-original; qa)

#### Position

Variant 2 got the verdict right and the coverage scope right, but its adherence count is too generous.

- **Verdict (keep).** PASS with zero Blocking (V2:8) is correct under the governing rule. No candidate finding meets the Decision, Missing or Safety test. Every source-required behaviour has a plan carrier, and the executor's QA treats the plan's `## Constraints` as binding: a quoted constraint breach is a B4 blocking finding (src/superclaude/skills/sc-implement-protocol/refs/qa.md:16,52; SKILL.md:111).
- **Coverage scope (keep).** V2 is the only card whose audited set spans all 47 matrix rows (V2:15; coverage.json:18-64). It also names the one source instruction the matrix dropped (V2:12; source.md:41 against coverage.json:52). V1 audited about 37 IDs (V1:16; diff X-007) and V3 audited 28 (V3:20).
- **Deviation classification (keep in part).** V2 refused to read the mechanical 20/47 as missing behaviour (V2:25; coverage.json:72-78). It also refused to adopt T1's omission count (V2:26). Both were correct for F1, F3 and F4 and for the label finding T1 F5.
- **Where V2 is wrong (concede).** "Fully adherent audit mappings: 47" (V2:17) is too high.
  - MODEL-TIERS still marks the old pair "**Tier 2, 2b, 3**" in their Status cells (MODEL-TIERS.md:117-118, 174-175). Plan:47 says only "preserve ... old score/price rows as historical". That is a real substance gap (INF-008), so it is Medium.
  - The Coder proposal in `model-tier-check.json` has no required content (plan:49, 56 against source.md:53). That is also Medium. The PR channel still carries the content verbatim (.dev/iterations/iteration-3/stories/926.md:29, plan:22, plan:49).
- **Merged verdict I argue for.** PASS. Zero Blocking. Two Medium: MF-02 and MF-03. Notes: MF-01, MF-07, MF-09, MF-10, MF-11, MF-13. Not defects: MF-04, MF-05, MF-06, MF-08, MF-12.

#### Steelman of Variant 1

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

#### Steelman of Variant 3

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

#### Key strengths claimed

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

#### Weaknesses identified in Variant 1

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

#### Weaknesses identified in Variant 3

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

#### Concessions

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

#### Shared Assumption Responses

| A-NNN | ACCEPT/REJECT/QUALIFY | Evidence |
|---|---|---|
| A-001 | ACCEPT | The pre-execution verdict is binary: "FAIL only if a blocking finding exists" (t1-card.md:10). All three calibrators say a low score is "not an automatic blocking plan defect" (calibration-1:25, calibration-2:23, calibration-3:25). The governing rule for this debate also reserves Blocking for Decision/Missing/Safety. So two Medium findings (MF-02, MF-03) leave the verdict at PASS. |
| A-002 | QUALIFY | A channel exists for some findings but not for all of them. MF-02 reaches the executor through AC1, "All named current references describe the new pair" (plan:54), which the per-task QA compares against (refs/qa.md:15). MF-03's PR content reaches the PR through C5 (plan:22) and plan:49 (story decisions aligned with the PR; 926.md:29 carries it word for word). But no plan line routes the reflect REPORT itself to the executor, so the record-level part of MF-03 and the Notes depend on the merged verdict naming its channel. The REPORT sits in the package artifacts, which C6 always stages (plan:23). |
| A-003 | ACCEPT | The executor binds to plan `## Constraints`. sc-implement-protocol SKILL.md:111 lists `## Constraints` as global constraints. refs/qa.md:16 says every diff is compared to "parent spec constraints (`## Constraints` ...)". refs/qa.md:52 makes `quoted-constraint-breach` a B4 blocking finding. The matcher's exclusion (coverage.json:11) is a keyword-overlap limit, not an enforcement gap. |
| A-005 | ACCEPT | The plan does not leave this as an assumption; it requires a test. Plan:29 says to advance the version "above `2026-11-11.1`", and AC2 (plan:37) and plan:38 require a runnable assertion that the newer bundled version beats a predecessor-version cache through the unchanged loader. `_version_key` (models.py:227-230) splits text from digits so positions never mix types: any later date (for example `2026-11-30`, compared as 30 > 11) or `2026-11-11.2` sorts higher. A wrong pick fails the mandated test rather than shipping silently. |
| A-009 | QUALIFY | The proxy matches error text, not IDs: `_TEXT_ONLY` and `_EFFORT_REJECT` (local-gateway-alias-proxy.py:419-426), and the comments name only GLM 5.3. Nothing verifies that the new models produce the same strings. The only evidence is two tiny text smokes (gateway-observations.json:15-16), and qwen4-max returned `["thinking","text"]` content (:16), so the always-thinking path is plausible for it. If the error string differs, README.md:647 says malformed-request errors "never count or switch", so the request fails visibly instead of failing over. This is runtime residual risk. It is outside the plan's declared scope: no routing code (source.md:30, plan:18, plan:57). It is not a plan defect. |
| A-011 | QUALIFY | Keeping 1,000,000 is an owner-applied decision, not an unstated plan assumption: "Keep existing configured 1,000,000-token ... settings ... without claiming those limits were verified" (source.md:51; plan:20). `_TOO_LARGE` exists (local-gateway-alias-proxy.py:415-417). But README.md:647 says "main-model context errors never count or switch", so an over-limit request fails visibly with no failover. "Safe" therefore means no silent data loss, not "keeps working". AC2 (plan:55) requires the windows to be called configured policy, which is the correct disclosure. |
| A-012 | REJECT | The figures are not settled current values. source.md:51 and gateway-observations.json:28 give Tier 2 850K and Tiers 2b/3 900K. MODEL-TIERS.md:68 gives an 850K per-model window (Grok 500K), and the Tier-window column at :75-77 gives 500K/900K/900K. So the external figures mix a per-model value (Tier 2) with tier values (2b/3). The authoritative Coder `defaults.sh` is not in this repo (source.md:31). No plan line states either figure (Grep of the plan for `850|900`: no match), so the plan is unaffected. The record should not restate them as verified; see MF-09 (Note). |

#### Per-Point Positions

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

#### Candidate Finding Grades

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

<!-- verbatim from rounds/round1-advocate-3.md; headings demoted two levels -->
### Round 1: Variant 3 Advocate (variant-3-original; refactorer)

#### Position

All three cards reach PASS with zero Blocking, and I hold that verdict is right: the workflow changes a plan only for Blocking findings (src/superclaude/skills/sc-workflow-protocol/SKILL.md:95). The real disagreement is whether the merged verdict should say "fully adherent" (V1:17, V2:16) or "PASS with three Medium gaps the executor must see" (V3:9,13-15). I argue for the second.

Why it matters even though the verdict does not change: Medium findings never reach the plan (sc-workflow-protocol/SKILL.md:95), and /sc:implement reads only task text, acceptance-criterion ids and global Constraints (src/superclaude/skills/sc-implement-protocol/SKILL.md:111,135). A gap the merged verdict calls "adherent" is therefore lost for good. V3's three Medium items (retry text dating, MODEL-TIERS Status cells, Coder proposal contents) are the only findings in any card that change what the executor has to write, and the diff analysis verified every citation behind them (diff-analysis.md:35-37, :74-76).

I concede the following in full: row 4 is advice wrongly labelled Drift (X-008); the row 2 "Drift" label overstates the gap, since AC1 partly carries it (X-009); the "(with notes)" verdict wording; and several breadth points where V1 or V2 did checks that V3 did not (S-006, S-008, C-004, C-009, C-011, C-013, C-016, C-019, C-020, C-021, X-004, X-008).

#### Steelman of Variant 1

V1's strongest case is the breadth and precision of its clean checks. It has nine cited topic bullets (V1:22-30). They check the exact IDs and casing against source.md:50 and gateway-observations.json:9-10, and confirm that `qwen4-max` passes the `_ID` regex (src/superclaude/skills/ccsession-tag/models.py:65). They name the exact alias-policy negatives that must change (tests/skills/test_model_alias_policy.py:312-313). They confirm that no agent frontmatter consumes the old IDs, and that the #935/#941 note and the tier5a/5b/5c seats are preserved. V1 is also the only card to name a scope gap in the cache fix: the remote `_fetch` path (models.py:260) and the hosted copy at DEFAULT_URL (models.py:59-61) are not covered by the planned local-cache test (V1:33). It states the mechanical-versus-semantic point correctly: 20/47 measures keyword overlap, not behaviour (V1:30, matching coverage-recomputed.json:4-9). Its display-label Note (V1:13) is correct and matches T1 F5.

Its zero-Medium PASS has one defensible reading. Plan line 47 ("separate desired package contents from old deployed Coder slots"), AC1 (plan:54) and C4 (plan:21, "Do not claim deployed tiers changed") might jointly keep a careful executor out of every trap V3 names. That is V1's best argument, and it is why I grade V3's items Medium, not Blocking.

#### Steelman of Variant 2

V2 claims the widest coverage: all 47 matrix rows plus one more (V2:15). It is also the only card that audits the audit. Its row 1 is verified: coverage.json:52 (INF-035) quotes only the exclusion sentence of source.md:41 and drops "Retain the story's quick written workflow, then implement its printed checked plan", which plan:5 (`depth: quick`) already satisfies. V2 also frames the T1 omissions correctly by scope (V2:26). Claim-phase and PR-phase duties (T1 F3, F4; INF-037, INF-043) belong to the orchestrator and the PR author, not to the plan executor, and the plan defers commit, push and PR work past the executor (plan:22).

Its strongest substantive point is on the Coder proposal: "keeping the story decisions in the later PR carries the detailed Coder coordination requirements" (V2:26). That is partly true. Plan line 49 tells the executor to keep `.dev/iterations/iteration-3/stories/926.md` decisions and the later PR aligned. 926.md:29 and .dev/issues/926/issue-summary.md:53 both carry the full source.md:53 text (slots, short aliases and model order together; unrelated order and windows preserved; #924 decision 10). Its gate advice, "without starting a blocking revision cycle" (V2:29), is correct under sc-workflow-protocol/SKILL.md:95.

#### Key strengths claimed

1. **Retry text (V3:13, INF-012).** retry.md:162 says the first Tier 3 slot "now holds glm-5.3". That slot is a workspace env slot whose value comes from the Coder defaults (MODEL-TIERS.md:11-12), and source.md:53 says those defaults "still name the old models". AC1 (plan:54) requires "All named current references describe the new pair", and plan:47 names retry.md as a current reference to update. C4 (plan:21) forbids claiming deployed tiers changed. Source.md:21 resolves exactly this tension with "updating or explicit historical dating", and plan:47 keeps only "update". The same mixed current-and-dated form appears in README.md:641 ("GLM-5.3 (owner decision of 2026-11-12...)") and review-panel-live7.md:50 ("list supplied by the owner on 2026-11-11"). Plan:47 says both "update current descriptions" and "preserve dated decisions", but gives no rule for a sentence that is both.
2. **Status cells (V3:14, INF-008).** MODEL-TIERS.md:117-118 and :174-175 label Qwen3.8 Max and GLM-5.3 "**Tier 2, 2b, 3**", and :98-100 define that Status as "in use". Plan:47 says only "Preserve ... old score/price rows as historical". It does not say that those rows' Status cells must change. Nor does it require the section-4 removal record the page itself requires (MODEL-TIERS.md:226, "Record every removal or exclusion in section 4"). Source.md:19 requires "update current membership".
3. **Coder proposal contents (V3:15, INF-036/045).** Plan:49 says only "Include the Coder follow-up proposal", and AC3 (plan:56) says only "the owner-filed Coder follow-up proposal". Source.md:53 specifies the contents: slots, short aliases and model order together; unrelated order and windows preserved; the #924 decision 10 order. The failure path is concrete. The proxy sorts any model missing from CCSESSION_MODEL_ORDER after the listed ones (local-gateway-alias-proxy.py:363-366), and the order shown in README.md:688 ends in `Qwen3.8-max`, so a slots-only Coder change drops `qwen4-max` to the end of the picker. T1 F2 independently reaches the same Medium (t1-card.md:104-107).
4. **Citation accuracy.** Every spot-checked V3 citation says what V3 claims (diff-analysis.md:45). V3 has the highest calibrated score of the three cards (calibration-3.md:20, C=0.83; citation grounding 0.90 at :12). I also resolve the one UNVERIFIED mark the diff analysis left (diff-analysis.md:40). tests/review/test_review_panel_exclusion.py:54 loads `panel-golden-default-live7.json`, which source.md:26 lists as frozen. Lines :59 and :64 resolve it with `frozen_tiers`, loaded at :24. So V3:27's ":24,54" citation holds.
5. **T1 challenges grounded in files (V3:34-36).** F1 drops to a Note because gateway-observations.json:30-31 already records the #915 no-smoke fact (confirmed by .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/t3-pilot.md:38), and plan:49 copies that file byte for byte. F4 is stale: HEAD d42e1b241 is the merge of PR #941 (issue 922), and MODEL-TIERS.md:28 already carries the #915 route text.
6. **The only card that flags the contradicted assumption A-012 (V3:40).** It caught the disagreement between MODEL-TIERS.md:68 and the 900K observations that V1 treats as settled through a citation that does not support it (V1:24).
7. **Actionable locations.** Every row points at plan line numbers (V3:13-16; S-005), so a merge editor can turn each finding into a one-line acceptance-criterion amendment.

#### Weaknesses identified in Variant 1

- **Its "all adherent" covers the three verified gaps without examining them.** INF-008 and INF-012 fall inside V1's "INF-001..026" range, and V1 calls them "all of them" adherent (V1:16-17). Yet V1 never cites retry.md:162 or the Status cells at MODEL-TIERS.md:117-118 and :174-175. Its only retry bullet is "Canonical/plugin retry references are named" (V1:29), which checks mirroring, not content. INF-036 and INF-045 fall outside its ranges (V1:16), so V1 has no position on the Coder proposal contents. Its Coder bullet (V1:28) addresses only the ban on editing Coder.
- **Incoherent coverage count (X-007).** It says "about 20 source requirements" but lists ranges holding 37 IDs (V1:16). Its calibrator scored coverage 0.70 for this reason (calibration-1.md:13).
- **A citation that does not support its claim, leading to a wrong conclusion (C-014, X-006).** "Plan lines 20 and 37 retain 1,000,000 and external 850K/900K" (V1:24), but neither line holds those figures (plan:20, :37). Because of this, V1 treats as settled the window figures that A-012 shows are contradicted by MODEL-TIERS.md:68,75-77.
- **Vocabulary outside the taxonomy (C-002).** Its rows are "No substantive deviation" (V1:12-13), which is not one of the four deviation categories its own tally uses (V1:18).
- **An unverified count.** "56 old-ID hits" (V1:34) did not reproduce: Grep finds 50 lines and 58 occurrences (diff-analysis.md:45).

#### Weaknesses identified in Variant 2

- **Its 48/48 rests on no row-level evidence.** "Substantive plan coverage: 48" (V2:16) comes with no file:line in any reasoning bullet (V2:22-26). Its calibrator scored citation grounding 0.55, coverage 0.60 and risk 0.50 (calibration-2.md:12-15), for an overall C of 0.60, the lowest of the three. The three verified gaps (INF-008, INF-012, INF-036/045) lie inside the rows V2 calls covered.
- **"The later PR carries it" does not cover the plan's own deliverable.** AC3 (plan:56) makes "the owner-filed Coder follow-up proposal" a required item of `model-tier-check.json`. That is the record source.md:47 says "915, 917, 924 and 10554 all read". The PR is not that record. The executor reads task text, acceptance criteria and Constraints (sc-implement-protocol/SKILL.md:135). Plan:49 asks it only to keep 926.md "aligned"; it does not ask it to copy the proposal's contents into the record. So V2's carrier reaches the PR author, not the executor who writes the record.
- **Its only row grades an artifact outside the plan (S-005, C-002).** "Audit-mapping Drift" (V2:12) applies a plan-deviation category to coverage.json. The finding is true, but it is audit hygiene, not a plan deviation.
- **Unsupported T1 dispositions.** V2 rejects the T1 omission count (V2:26) without citing a single line. Its F1 reasoning matches V3's, but V3 anchors it at gateway-observations.json:30-31.
- **"Proceed" without a target.** "Record the coverage-inventory note" (V2:29) names no file and no way to check it (calibration-2.md:16).

#### Concessions

- **X-008, row 4 (accepted in full).** Row 4's category "Drift" (V3:16) is wrong. Its cited requirement, source.md:40 (INF-029), is not in V3's listed set (V3:20), and 24 adherent plus 4 Drift already make 28, so row 4 has no audited unit behind it. Plan:31 already names both existing test files and asks for "the smallest focused" assertion. Row 4 is maintainability advice: a Note with no category (calibration-3.md:14,31 calls it pointer-only advice).
- **X-009, row 2's label (accepted in part).** V3 itself says "Strict AC1 would catch it" (V3:14), and AC1 (plan:54) reads "All named current references describe the new pair". AC1 is therefore a partial carrier, and "Drift" overstates the gap. The substance remains: plan:47's "preserve ... rows as historical" can be read as keeping those rows' Status cells, and the plan names no Status value and no section-4 record (MODEL-TIERS.md:98-100, :226). I re-frame it as a Medium ambiguity, not a missing requirement (graded MF-02 below).
- **Narrow slice (C-003).** V3 audited 28 IDs (V3:20). It did not audit INF-001-007, 015-016, 025-030, 032-034 or 039. As a result it never checked ID spelling and casing (C-020), display labels (C-009), the remote-fetch path (C-013) or the exact alias-policy lines (C-016). V1 did those better.
- **Silent on 20/47 (C-004).** V3 graded semantically but never said why the mechanical number does not matter. V1:30 did.
- **Verdict wording (S-006).** "PASS (with notes)" (V3:9) adds a qualifier to a binary verdict (t1-card.md:10). V1's form, "PASS." followed by severity counts, is cleaner.
- **A-012 left ungraded (V3:40).** V3 found the window disagreement but did not grade it or say what the executor should do. Its calibrator marked actionability at 0.75 because the fixes were implied rather than stated (calibration-3.md:16). I supply the grade and the smallest fix in MF-09 below.
- **Evidence limit on F4.** I cannot run git in this round. The F4 "stale" claim rests on two things: the HEAD merge commit for PR #941 (session git context: d42e1b241), and source.md:39,50 describing #935 and #941 as merged. It does not rest on an independent ancestry check.

#### Shared Assumption Responses

| A-NNN | Response | Evidence |
|---|---|---|
| A-001 | ACCEPT | The workflow changes a plan "only by Wave 4R, only for blocking findings", and "findings never change the workflow `status`" (src/superclaude/skills/sc-workflow-protocol/SKILL.md:95). The T1 stub states that the verdict is binary and FAILs only on a blocking finding (t1-card.md:10). So a plan with Medium findings passes, and every card's PASS is consistent with this rule. |
| A-002 | QUALIFY | No automatic channel carries a non-blocking finding to the executor. Wave 4R repairs only blocking findings (sc-workflow-protocol/SKILL.md:95), and /sc:implement reads "Ti text + AC ids + global constraints" (sc-implement-protocol/SKILL.md:135). A Grep of src/superclaude/skills for `reflect-pre` finds no reference in sc-implement-protocol. A Medium finding reaches the executor only if the merged REPORT states it with a fix and a person applies that fix. V3:15's carrier, "the PR author reads source.md:53", holds for the PR phase (926.md:29; issue-summary.md:53; plan:49 "keep ... aligned"), not for the executor. So the merged verdict must list each Medium item with its smallest fix, not fold it into "adherent". |
| A-003 | QUALIFY | Constraints do bind the executor as prohibitions. They are read on every task (sc-implement-protocol/SKILL.md:111,135), and QA checks the diff against them as `quoted-constraint-breach` (src/superclaude/skills/sc-implement-protocol/refs/qa.md:16,52,61). A row whose requirement is a ban is therefore well carried by a Constraint alone (INF-044 on C4, plan:21). A Constraint does not create a positive deliverable, though: QA compares the diff with the task's acceptance criteria for outcomes (refs/qa.md:15). So a row that requires content, such as INF-045's proposal contents, is not carried by C4. That is why V3's row 3 stands despite C4. |
| A-005 | ACCEPT | `_version_key` compares numeric runs as numbers (models.py:227-230), so any later date or a `.2` suffix sorts above "2026-11-11.1" (ccsession-models.json:3). `test_version_order_is_numeric` already pins numeric ordering (tests/unit/test_ccsession_tiers.py:310-312). AC2 (plan:37) requires a test showing that the newer bundled version beats a cache carrying the predecessor version, so a badly chosen string fails that test. The assumption is safe because the plan checks it mechanically. |
| A-009 | QUALIFY | UNVERIFIED, and out of this plan's scope. The proxy matches error-body substrings (local-gateway-alias-proxy.py:422, :426), and its comments name only GLM 5.3 (:419, :423). The qwen4-max smoke returned a `thinking` block (gateway-observations.json:16), so always-thinking behaviour is plausible but its effort-rejection text was never observed. If the strings differ, the request takes generic failure counting and parking rather than "move on, not parked": weaker failover, not misrouting. Source.md:30 and C1 (plan:18) keep routing code unchanged. The right action is to list this as UNVERIFIED in `model-tier-check.json`; it is not a plan defect. |
| A-011 | QUALIFY | `_TOO_LARGE` exists (local-gateway-alias-proxy.py:415-417), but README.md:647 says main-model context errors "never count or switch". A request over a lower real limit would therefore fail rather than fail over, so "safe" overstates the position. Source.md:51 accepts this as a recorded risk, and the plan carries it (C3 plan:20; AC2 plan:55, "configured policy, not verified new backend support"). It is the same exposure the predecessor models had. |
| A-012 | REJECT | The figures are not established as the current values. Source.md:51 and gateway-observations.json:28 give named-model slot windows of 850,000 (Tier 2) and 900,000 (Tiers 2b/3). MODEL-TIERS.md:67-68 gives 850K per model (Grok 500K), and :75-77 give tier windows of 500K/900K/900K. README.md:650 says a named model's window comes from its tier slot. The authoritative Coder defaults (MODEL-TIERS.md:11-12) are not in this repository. Retaining the *existing* windows is still the right decision. Recording these particular figures as verified current values is not (see MF-09). |

#### Per-Point Positions

| Point | Superior approach | Reason (one line, cite evidence) |
|---|---|---|
| S-001 | V3 | Separate "Clean checks" and "Challenges to T1" sections (V3:24,32) keep confirmations apart from disputes, which makes the merge simpler. |
| S-002 | V3 | Its own section with three cited bullets (V3:32-36), against single bullets with no anchors (V1:30, V2:26). |
| S-003 | EQUAL | All three cards use depth 2 with no H3 (diff-analysis.md:19); no difference in quality. |
| S-004 | EQUAL | Row count follows content; the finding sets themselves are judged at C-001. |
| S-005 | V3 | Plan line numbers (V3:13-16) point at the audited object; V1's task names are coarser, and V2 points outside the plan (V2:12, coverage.json:52). |
| S-006 | V1 | "PASS." followed by severity counts (V1:8) keeps the binary verdict (t1-card.md:10); V3's "(with notes)" adds a qualifier (V3:9). |
| S-007 | V3 | An exact count whose ID list sums to 28, with the tally tied to INF IDs and rows (V3:20-22); V1 is internally inconsistent (X-007), V2 gives no row-level basis (calibration-2.md:13). The X-008 flaw is conceded. |
| S-008 | V1 | Nine cited topic bullets (V1:22-30) cover more ground than V3's five (V3:26-30); V2 cites nothing (V2:22-26). |
| S-009 | V3 | Its notes raise a verified contradiction (A-012) and a provenance gap (V3:40-41); V1's remote-fetch note is real but narrower (see MF-08). |
| C-001 | V3 | The only finding set that contains the three verified gaps (diff-analysis.md:35-37); "fully adherent" is contradicted by retry.md:162 and MODEL-TIERS.md:117-118. |
| C-002 | V3 | Uses the taxonomy on real plan deviations (V3:13-15); V1 uses a label outside the taxonomy (V1:12) and V2 applies Drift to an audit artifact (V2:12). The row 4 label is conceded. |
| C-003 | V3 | A declared, countable slice (V3:20); V2's 48 has no row-level evidence and contains verified gaps (calibration-2.md:13,32); V1 contradicts itself (V1:16). |
| C-004 | V1 | States explicitly that 20/47 is keyword overlap (V1:30), consistent with coverage-recomputed.json:4-9; V3 is silent. |
| C-005 | V3 | retry.md:162 "now holds glm-5.3" against source.md:21's dating option and plan:47's update-only wording; the others did not look. |
| C-006 | V3 | MODEL-TIERS.md:117-118 and :174-175 Status cells; plan:47 says nothing about them; V1 and V2 never discuss them. |
| C-007 | V3 | Concrete failure path (local-gateway-alias-proxy.py:363-366; README.md:688) against plan:49/56's bare phrase; matches T1 F2 (t1-card.md:104-107). |
| C-008 | V3 | Verified reuse targets (test_review_panel_live7.py:94-100; test_ccsession_tiers.py:315-325); worth a Note, not a deviation. |
| C-009 | V1 | Cited label check (ccsession-models.json:169,177; V1:13); V3 is silent. |
| C-010 | V3 | Covers both sides: no GLM/Qwen strings in the packaged golden, and the frozen golden loaded at test_review_panel_exclusion.py:54 and run with frozen_tiers (:24, :59, :64). |
| C-011 | V2 | The only card to find that coverage.json:52 omits source.md:41's route sentence; verified. |
| C-012 | V3 | Cited dispositions: F1 at gateway-observations.json:30-31; F4 by the merged PR #941 (HEAD d42e1b241) and MODEL-TIERS.md:28. V2's are uncited and V1 gives none. |
| C-013 | V1 | Adds the remote `_fetch` and DEFAULT_URL caveat (models.py:59-61, :260); V3 covers only local precedence (V3:26). |
| C-014 | V3 | Flags MODEL-TIERS.md:68,75-77 against the observations (V3:40); V1 miscites plan:20,37, which carry no figures. |
| C-015 | V3 | 4 to 9 citations per row, every spot check verified (diff-analysis.md:45); V1 has one bad citation, V2 has no reasoning citations. |
| C-016 | V1 | Names the exact negatives at test_model_alias_policy.py:312-313 and the NAMED_IDS source; V3 is right but less specific (V3:30). |
| C-017 | V3 | Checks the only model-specific runtime code, which matches on response text (local-gateway-alias-proxy.py:419-426); that is the question routing correctness turns on. |
| C-018 | V3 | Verified a single plugin copy plus the byte-identity test (test_workflow_command.py:204-220), not just "named" (V1:29). |
| C-019 | V1 | The only card to name the historical-versus-package-dependent judgment in test_ccsession_tiers.py, backed by the pytest gate (V1:34); its count is unverified. |
| C-020 | V1 | Verified spelling and casing against source.md:50, gateway-observations.json:9-10 and models.py:65; V3 did not check this. |
| C-021 | V1 | Explicit verified check of the #935/#941 note and the seats (V1:27); V3 mentions attribution only in passing (V3:35). |
| C-022 | V3 | Names the residual hazard the executor must avoid, false deployed-slot claims (V3:42); V2's "proceed" names no target (V2:29). |
| C-023 | V3 | The only card to find it; source.md:36-37's relative links do not resolve inside the package (verified by Glob: no accuracy-check.md under the package). |
| C-024 | EQUAL | All three disclose what they left unchecked (V1:33,35; V2:31; V3:42). |
| X-001 | V3 | retry.md:162 describes a deployed slot (MODEL-TIERS.md:11-12; source.md:53), so the update-or-date choice in source.md:21 matters; plan:47 keeps only update. |
| X-002 | V3 | The Status cells (MODEL-TIERS.md:117-118, :174-175) are current membership claims that plan:47 leaves unaddressed; AC1 is only a partial carrier (see X-009). |
| X-003 | V3 | AC3 (plan:56) requires the proposal in the record without the contents source.md:53 specifies; V1 takes no position, and V2's PR carrier misses the record. |
| X-004 | V1 | INF-029 is adherent: plan:31 names the existing suite files; V3's row 4 is advice, not Drift (conceded). |
| X-005 | V3 | A Note, anchored where the fact is kept (gateway-observations.json:30-31, copied byte for byte by plan:49); V2 reaches the same conclusion without citing anything. |
| X-006 | V3 | The figures are unsettled (MODEL-TIERS.md:68,75-77 against source.md:51); V1's "settled" rests on a citation that does not support it (V1:24). |
| X-007 | V3 | V3's count adds up (7+8+1+4+8=28, V3:20); V1's does not (V1:16). |
| X-008 | V2 | V2's tally matches its one row (V2:12,18); V3's row 4 has no audited unit behind it (conceded). |
| X-009 | EQUAL | V3's Drift label overstates the gap given AC1 (plan:54), while V1 and V2 avoid the inconsistency only by never looking at the Status cells; neither approach is better. |

#### Candidate Finding Grades

| ID | Candidate finding | Grade | Rule basis | Evidence |
|---|---|---|---|---|
| MF-01 | Retry text: plan drops the explicit-dating option (V3 row 1; INF-012) | Medium | substance | Source.md:21 allows "updating or explicit historical dating"; plan:47 keeps only "update". retry.md:162 describes a deployed env slot (MODEL-TIERS.md:11-12) that source.md:53 says still holds the old models, while AC1 (plan:54) says current references "describe the new pair". README.md:641 and review-panel-live7.md:50 have the same current-plus-dated form. Not Blocking: plan:47 ("separate desired package contents from old deployed Coder slots") and C4 (plan:21) leave a truthful path open. For example, the retry.md reason is about the model family, and a GLM model is "neither claude- nor gpt-" whatever its version. No acceptance check or decision changes. Smallest fix: restore "update or explicitly date" in plan:47 for sentences that describe deployed slots or dated owner decisions. |
| MF-02 | MODEL-TIERS old rows keep current "Tier 2, 2b, 3" Status cells (V3 row 2; INF-008) | Medium | substance | MODEL-TIERS.md:117-118 and :174-175 say "**Tier 2, 2b, 3**", and :98-100 define that as "in use". Plan:47 preserves the rows "as historical" without saying the Status cells change, and the page rule at :226 (record every removal in section 4) is not named. Source.md:19 requires "update current membership". Not Missing: AC1 (plan:54), "All named current references describe the new pair", partly carries it (concession X-009). Smallest fix: the old rows' Status becomes Removed, with a section-4 reason; the new rows read "Not known yet" (source.md:19). |
| MF-03 | Coder follow-up proposal content (slots, short aliases, model order, #924 decision 10) not required by the plan (V3 row 3; INF-036/045; T1 F2) | Medium | substance | Plan:49 and AC3 (plan:56) name the proposal but not its contents. Source.md:47,53 specify them, and 926.md:29 and issue-summary.md:53 carry them. Failure path: a slots-only change puts `qwen4-max` after every listed model (local-gateway-alias-proxy.py:363-366; README.md:688). Not Blocking-Missing: the deliverable exists, plan:49 keeps 926.md and the PR aligned, and nothing this executor produces turns on the contents, because the consequence lands when the Coder issue is filed. A-002 shows the executor will not see this unless the merged verdict states it. Smallest fix: add the source.md:53 clause to AC3. |
| MF-04 | Extend existing test helpers instead of parallel ones (V3 row 4) | Note | form | Plan:31 already names test_review_panel_live7.py and test_ccsession_tiers.py and asks for "the smallest focused" assertion. Source.md:40 says "Add/adapt ... in existing suites". The helpers exist (test_review_panel_live7.py:94-100, where :100 pins `glm-5.3` and must change anyway; test_ccsession_tiers.py:315-325). No behaviour depends on reuse versus a new helper, and the Drift category is conceded (X-008). |
| MF-05 | New display labels are a plan decision (V1 row 2; T1 F5) | Not a defect | none | Source.md:19 requires "current labels", so the plan has to choose some. AC1 (plan:36) uses "GLM 5.4 / Qwen 4 Max", which follows the existing pattern (ccsession-models.json:169 "Qwen 3.8 Max", :177 "GLM 5.3"). That is a necessary choice consistent with the source. |
| MF-06 | Reflect-profile golden path used rather than editing assertions (V1 row 1) | Not a defect | none | Source.md:24 lists the test as live. Plan:33 refreshes the packaged golden through that test's own path, and plan:39 still runs `tests/review`. Its assertions check class names, not IDs (tests/review/test_review_panel_reflect_profile.py:57-91, per V1:12 and diff-analysis.md:40). |
| MF-07 | coverage.json omits the quick-workflow route instruction (V2 row 1) | Not a defect | none | The defect is in the audit matrix, not the plan: coverage.json:52 quotes only the exclusion sentence of source.md:41. The plan satisfies the omitted instruction (plan:5 `depth: quick`; plan:22, no approval stop). Fixing the matrix is audit hygiene and changes nothing in the plan. |
| MF-08 | Remote _fetch path / hosted higher-version models.json not covered by the cache-precedence test (V1 note) | Not a defect | none | Source.md:17 asks only that an equal-version cache not mask the bundle. DEFAULT_URL is master (models.py:59-61); the hosted copy holds 2026-11-11.1 (ccsession-models.json:3) until release, which is below the bumped bundle, so load() picks the bundle (models.py:233-244). `_fetch` refuses a copy older than the cache (models.py:284). The risk needs a separate master bump that keeps the old IDs, which this plan does not create. It is a scope caveat worth one line in the record, not a plan defect. |
| MF-09 | External slot-window figures disagree (source.md:51 and gateway-observations.json:28 versus MODEL-TIERS.md:68,75-77) (V3 note; A-012) | Medium | substance | AC2 (plan:55) and AC3 (plan:56) require the docs and `model-tier-check.json` to describe the preserved external slot windows, so the executor must pick figures. The two sources disagree: Tier 2 is 850K in one and 500K in the other, and Tiers 2b/3 are 900K in one and 850K per model in the other (also README.md:650). The plan gives no instruction to reconcile them. Not Blocking: the decision, retain the existing windows with maxima UNVERIFIED (source.md:51; C3 plan:20), does not change whatever the true values are. Smallest fix: record each figure with its source and mark the disagreement UNVERIFIED until the Coder defaults are read; do not change MODEL-TIERS window figures in this story. |
| MF-10 | #915 no-smoke fact not a required item of model-tier-check.json (T1 F1) | Note | form | The fact is kept at gateway-observations.json:30-31, which plan:49 copies byte for byte and the record must point to. It is confirmed by t3-pilot.md:38. Source.md:39 ("preserve that historical fact") and :52 ("reuse") are both met. Restating it inside the record is presentational. |
| MF-11 | Source snapshot relative links do not resolve inside the package (V3 note) | Note | form | Source.md:36-37 link to `analysis/...` and `accuracy-check.md` by relative path. Plan:49 copies that evidence to `./artifacts/claim-evidence/` and keeps source.md unchanged (AC3, plan:56). A Glob finds no accuracy-check.md under the package. Only navigation is affected. Fix: one mapping line in the record. |
| MF-12 | Sibling stories #915/#922/#926 sequencing not in the plan (T1 F4) | Not a defect | none | Source.md:49 asks for "one pull request or run in sequence". #922's PR #941 is merged at HEAD d42e1b241, #935 (#915's work) is merged (source.md:39,50), and MODEL-TIERS.md:28 carries the #915 text. #926 therefore already runs last, and PR timing is outside the executor (plan:22). |
| MF-13 | Ownership of the combined check and Decided block stated two ways (T1 F3) | Note | form | Source.md:39 names the orchestrator; source.md:52 has #926 own the final check in its package. Plan:49 gives `model-tier-check.json` to Task 2, the only point at which "actual regression outputs" exist, so that is the only ownership that works. The Decided block is already appended (.dev/issues/926/issue-summary.md:43,53; 926.md:29). No behaviour depends on the wording. |

## Round 2: Rebuttals

<!-- verbatim from rounds/round2-advocate-1.md; headings demoted two levels -->
### Round 2: Variant 1 Rebuttal

#### Response to criticisms

##### From the Variant 2 advocate (round1-advocate-2.md:73-87)

| # | Criticism | Response |
|---|---|---|
| 1 | The count contradicts itself: "about 20" against 37 IDs (X-007; round1-advocate-2.md:75-77) | **Concede in full**, as in my Round 1 Concession 1. V1:16-17 has no definite base. |
| 2 | Coverage hole: INF-027, 028, 036-038 and 043-047 never examined, so "zero Medium" is unsupported for the proposal content (:78-80) | **Concede.** V1 never audited INF-036/045 (V1:16), and V1:28 speaks only to the ban on Coder edits. MF-03 is Medium; I graded it so in Round 1. For the other unexamined rows, the conclusions V1 would have reached still hold. MF-10 is a Note: the fact sits at `gateway-observations.json:30-31`, which plan:49 copies. MF-12 is not a defect: PR #941 is merged at HEAD `d42e1b241`. The gap is one of evidence for those rows, not a wrong verdict. |
| 3 | MF-02 missed inside V1's own range (:81) | **Concede in full.** INF-008 (`source.md:19`) is inside INF-001..026, and the Status cells at `MODEL-TIERS.md:117-118,174-175` were never checked. |
| 4 | The window citation does not support its claim (:82) | **Concede the pointer.** Plan:20 and :37 hold no 850K/900K figures (a Grep of the plan for `850\|900` finds none). What V1:24 argued, that windows are retained as configuration with maxima UNVERIFIED, is exactly plan:20, :37 and :55. |
| 5 | The remote-fetch note is over-cautious (:83-85) | **Partly concede.** V1:33 did not claim a defect; it disclosed an unchecked boundary: "I did not inspect the remote fetch path ... outside this plan's named scope". That is honest scope disclosure (rubric "risk surface"; `calibration-1.md:15` gives risk 0.85). But its last sentence, "The plan's loader-precedence test covers only the local cache", is incomplete. `_fetch` writes into that same cache (`models.py:283-293`, against `load()` at `:236`), so the test covers a fetched predecessor copy too. I already graded MF-08 "Not a defect" in Round 1. |
| 6 | Rows outside the taxonomy (:86) | **Concede.** "No substantive deviation" is not a category (C-002). Those two rows belong in a clean-check list. |
| 7 | Hit count does not reproduce (:87) | **Concede.** Grep finds 50 lines in `tests/unit/test_ccsession_tiers.py`, not 56. The judgement V1:34 draws, that the executor sorts package-dependent from historical cases with the plan:39 pytest run as backstop, does not depend on the number. |

##### From the Variant 3 advocate (round1-advocate-3.md:33-39)

| # | Criticism | Response |
|---|---|---|
| 1 | "All adherent" covers the three verified gaps without examining them; the retry bullet checks mirroring, not content (:35) | **Concede for MF-02 and MF-03.** **Concede the method for retry, not the classification.** V1:29 checked only mirroring, and V3 is the card that read `retry.md:162`; I move C-005 to V3 below. But V1's resulting class, adherent with at most a Note, is still right. `source.md:21` allows "updating or explicit historical dating". Plan:47's own rule for sentences that describe deployed slots, "separate desired package contents from old deployed Coder slots", together with C4 (plan:21), gives a truthful update path. The V3 advocate names one himself: the reason at `retry.md:162` is the model *family*, and "a GLM model is 'neither claude- nor gpt-' whatever its version" (round1-advocate-3.md:122). A truthful path that the plan already permits leaves no substance defect; see MF-01. |
| 2 | The coverage count is incoherent (:36) | **Concede** (same as V2's item 1). |
| 3 | The citation does not support its claim, "leading to a wrong conclusion" that the windows are settled (:37) | **Concede the pointer; reject "wrong conclusion" about the plan.** V1:24's conclusion is that the plan retains windows "as configuration, leaving maxima UNVERIFIED", and the plan does say that (plan:20, :55). The V3 advocate agrees: "Retaining the *existing* windows is still the right decision" (round1-advocate-3.md:69). Where V1 is wrong is in treating the figures 850K and 900K as settled. They are UNVERIFIED external values (`MODEL-TIERS.md:11-12`). But the plan states neither figure, so no plan conclusion rests on them. |
| 4 | Vocabulary outside the taxonomy (:38) | **Concede** (same as V2's item 6). |
| 5 | Unverified count (:39) | **Concede** (same as V2's item 7). |

**Net effect on Variant 1.** Its PASS and zero-Blocking verdict stands; both other advocates agree (round1-advocate-2.md:13; round1-advocate-3.md:5). Its "zero Medium" does not stand. V1's best contribution to the merge is its clean-check surface, which no one disputes. Both other advocates name it as V1's strongest case (round1-advocate-2.md:17-25; round1-advocate-3.md:13): IDs and casing, cache precedence, golden path, alias-policy lines, agent consumers, seats.

#### Updated assessment of other variants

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

#### New evidence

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

#### Shared Assumption Responses (updated)

| A-NNN | ACCEPT/REJECT/QUALIFY | Evidence |
|---|---|---|
| A-001 | ACCEPT | Unchanged, and all three advocates agree. The verdict is binary, FAIL only on a blocking finding (`t1-card.md:10`). The workflow changes a plan "only for blocking findings", and "findings never change the workflow `status`" (`src/superclaude/skills/sc-workflow-protocol/SKILL.md:95`). Two Medium findings therefore leave the verdict at PASS. |
| A-002 | QUALIFY | Sharpened with new evidence. Two channels exist. (1) Automatic: none for non-blocking findings, since Wave 4R repairs blocking findings only (`sc-workflow-protocol/SKILL.md:95`), and `/sc:implement` reads task text, AC ids and constraints, not the reflect report (`sc-implement-protocol/SKILL.md:135`). (2) By hand: the story agent must "Fix every gap the check names before implementing" (`926.md:56`), before step 7 runs `/sc:implement` (`926.md:57`). For MF-03 there is a third, PR-phase backstop: the PR body carries the Decided block (`926.md:60`; `issue-summary.md:53`). So the cards' unstated channel exists, but it works only if the merged verdict names each Medium item with its smallest fix. Neither "proceed with no revision" (V2:29) nor "lost for good" (round1-advocate-3.md:7) is accurate. |
| A-003 | QUALIFY | **(changed from ACCEPT.)** I accept the V3 advocate's refinement (round1-advocate-3.md:65). Constraints are binding *prohibitions*: they are read on every task (`src/superclaude/skills/sc-implement-protocol/SKILL.md:111,135`) and QA checks every diff against them (`refs/qa.md:16`; B4 `quoted-constraint-breach` at `:52`). Outcomes, though, are checked against "that task's AC" (`refs/qa.md:15`). Checking the rows the cards called Constraint-carried: the executor-phase rows (INF-003, 006, 007, 018, 022, 023, 035, 044 per `t1-card.md:67-85`) are prohibitions or preservation rules. The positive Constraint content (C4 "document ... the owner-filed follow-up proposal", plan:21; C5 PR retention, plan:22) is restated in Task 2 (plan:47,49) or falls in the PR phase. So the cards' adherence claims survive the refinement; MF-03 is the one positive item whose content no AC carries. |
| A-005 | ACCEPT | Unchanged; all agree. AC2 and AC3 (plan:37-38) require a runnable cache-precedence test, and `_version_key` alternates text and digit runs (`models.py:227-230`), so a badly chosen string fails that test (`tests/unit/test_ccsession_tiers.py:310-312` shows the pattern). |
| A-009 | QUALIFY | Corrected mechanism. A non-matching 400 is not counted or parked. Counting applies only to `cut_off or status in (408, 429, 500, 502, 503, 504)` (`local-gateway-alias-proxy.py:938`). The two text-matched 400 cases are at `:961-972`, and anything else is returned to the client (`:973`), so the failure is visible and there is no failover. The `qwen4-max` smoke returned thinking content (`gateway-observations.json:16`), so the always-thinking path is plausible. Routing is out of scope (`source.md:30,41`; C1 plan:18). List it as UNVERIFIED in `model-tier-check.json`; it is not a plan defect. |
| A-011 | QUALIFY | Unchanged; all agree. `_TOO_LARGE` lets only a backup move on (`local-gateway-alias-proxy.py:908,955-960`), and "main-model context errors never count or switch" (`README.md:647`). So an over-limit request fails visibly with no silent loss. This is an owner-accepted risk (`source.md:38,51`), carried as configured policy (C3 plan:20; AC2 plan:55). |
| A-012 | QUALIFY | I hold QUALIFY against the other advocates' REJECT, and refine the evidence. The assumption fails only in the narrow sense that the figures are UNVERIFIED (the Coder `defaults.sh` is not in the repo, `MODEL-TIERS.md:11-12`), so I cannot ACCEPT it. The claimed contradiction is mostly a category error, so REJECT overstates it. All three figures in `gateway-observations.json:28` are slot windows (`README.md:650`, "Window from the tier slot that holds that model"). The tier window is a different quantity (`README.md:649`). Tier 2's 850K matches `MODEL-TIERS.md:68`, and Tier 2's 500K tier window (`:75`) comes from Grok's 500K slot (`:68,78`). Tiers 2b/3 at 900K match their tier windows (`:76-77`). Only `:68`'s blanket "850K for each model" disagrees for 2b/3, and that is a pre-existing documentation inaccuracy. "Retained" holds whatever the true values are, because the plan edits no window (plan:20). "Recorded" should mean recorded with their source and marked UNVERIFIED. |

#### Per-Point Positions (updated)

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

#### Candidate Finding Grades (updated)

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

<!-- verbatim from rounds/round2-advocate-2.md; headings demoted two levels -->
### Round 2: Variant 2 Rebuttal

#### Response to criticisms

##### From the Variant 1 advocate, Round 1 (round1-advocate-1.md:67-73)

| # | Criticism | Response |
|---|---|---|
| 1 | The 48/48 coverage claim has no anchors (V2:16-17, 22-26; calibration-2.md:12-13,32) | **Concede the evidence gap.** The scope claim stands: V2 is still the only card whose audited set spans every row of coverage.json:18-64 (diff C-003). My Round 1 added the missing anchors for the points I defend (round1-advocate-2.md:49-71). |
| 2 | It misses MF-02 | **Concede in full**, as in my Round 1 Concession 1. The Status cells at MODEL-TIERS.md:117-118 and 174-175 still say "**Tier 2, 2b, 3**". |
| 3 | MF-03 is "only half" carried by the later PR | **Concede.** The PR half is real: story step 10 says "The body carries the story's **Decided for this work** block" (926.md:60), and 926.md:29 holds the source.md:53 text word for word. The record half is not carried, because AC3 (plan:56) names the proposal with no content. |
| 4 | The only table row is outside the audited object (S-005, C-002) | **Concede.** I also change MF-07 from Note to **Not a defect** (see the grades table). The plan already complies (plan:5), and the defect lies in coverage.json:52, which this verdict does not grade. |
| 5 | The recommendation understates what happens next (926.md:56) | **Concede for the merged finding set.** Story step 6 says "Read both. Fix every gap the check names before implementing" (926.md:56), so "Proceed" with nothing to fix is wrong once MF-02 and MF-03 stand. One part of V2:29 still holds. "Without starting a blocking revision cycle" correctly describes the automatic path: the plan "is changed only by Wave 4R, only for blocking findings" (src/superclaude/skills/sc-workflow-protocol/SKILL.md:95). The fix is a hand edit in step 6, not a Wave 4R cycle. |

##### From the Variant 3 advocate, Round 1 (round1-advocate-3.md:41-47)

| # | Criticism | Response |
|---|---|---|
| 1 | The 48/48 has no row evidence, and the three verified gaps lie inside rows V2 calls covered (INF-008, INF-012, INF-036/045) | **Concede INF-008 and INF-036/045. Contest INF-012.** source.md:21 is a disjunction ("updating or explicit historical dating"), and plan:47 takes the permitted branch. AC1 itself asks for current references "with explicit Coder deployment coordination" (plan:54), which is exactly the wording that makes an update of retry.md:162 truthful (see New evidence 1). The V1 advocate also holds INF-012 adherent, with at most a Note (round2-advocate-1.md:140,154). |
| 2 | "The later PR carries it" does not cover the plan's own deliverable, because the executor reads only "Ti text + AC ids + global constraints" (sc-implement-protocol/SKILL.md:135) | **Concede.** That line is verified, and plan:49 asks only that 926.md and the PR stay "aligned". It does not ask the executor to copy the content into model-tier-check.json. MF-03 stays Medium. |
| 3 | The only row grades an artifact outside the plan | **Concede** (same as V1 advocate item 4). |
| 4 | The T1 dispositions are unsupported | **Concede the missing citations, not the dispositions.** Each disposition in V2:26 matches the grounded one now shared by all three advocates. F1 is a Note: gateway-observations.json:30-31 holds the fact and plan:49 copies that file. F4 is not a defect: HEAD d42e1b241 merges PR #941, and MODEL-TIERS.md:28 has the #915 text. F3 is a Note, and round2-advocate-1.md:166 moved to Note too. |
| 5 | "Proceed" without a target (calibration-2.md:16) | **Concede** (same as V1 advocate item 5). The merged REPORT should name plan:47 for MF-02 and AC3 (plan:56) for MF-03. |

##### From the Variant 1 advocate, Round 2 (round2-advocate-1.md:41-46)

| # | Criticism | Response |
|---|---|---|
| 1 | My A-012 framing ("mix a per-model value (Tier 2) with tier values (2b/3)") misreads which window is which | **Concede.** README.md:740 lists "`T<N>Model0M_WINDOW` (workspace env)" as "each model's own window", and README.md:649 defines the separate tier window `T<N>_WINDOW`. So all three figures in gateway-observations.json:28 (`existing_external_named_model_slot_windows`) are per-slot windows of one kind. Tier 2's 500K at MODEL-TIERS.md:75 is the tier window, a different quantity. The only real conflict is that MODEL-TIERS.md:68's blanket "850K for each model" disagrees with the 900K slots in Tiers 2b/3. My A-012 response moves from REJECT to QUALIFY. My MF-09 grade (Note) is unchanged, and its basis is now stronger. |
| 2 | "Proceed ... with no revision cycle" is weaker than story step 6 requires | **Concede** (same as Round 1 item 5 above). C-022 moves to V3. |

#### Updated assessment of other variants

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

#### New evidence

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

#### Shared Assumption Responses (updated)

| A-NNN | ACCEPT/REJECT/QUALIFY | Evidence |
|---|---|---|
| A-001 | ACCEPT | Unchanged; all three advocates agree. The verdict is binary, "FAIL only if a blocking finding exists" (t1-card.md:10). The plan "is changed only by Wave 4R, only for blocking findings", and "findings never change the workflow `status`" (sc-workflow-protocol/SKILL.md:95). Two Medium findings leave the verdict at PASS. |
| A-002 | QUALIFY | Sharpened. There is no automatic channel for non-blocking findings: Wave 4R handles blocking ones only (sc-workflow-protocol/SKILL.md:95), and `/sc:implement` reads "Ti text + AC ids + global constraints", not the reflect report (sc-implement-protocol/SKILL.md:135). The hand channel is story step 6: "Fix every gap the check names before implementing" (926.md:56), run before `/sc:implement` (926.md:57). MF-03 also has a PR-phase backstop: the PR body carries the Decided block (926.md:60; 926.md:29). So the merged REPORT must state each Medium with its smallest fix: plan:47 for MF-02, AC3 (plan:56) for MF-03. It should mark Notes that need no action. V2:29's "proceed" understated this (conceded). |
| A-003 | QUALIFY | (changed from ACCEPT.) I adopt the V3 advocate's refinement (round1-advocate-3.md:65). Constraints bind as prohibitions: QA compares each diff with "parent spec constraints (`## Constraints` ...)" (refs/qa.md:16), and a breach is B4 `quoted-constraint-breach` (refs/qa.md:52). Outcomes are checked against "that task's AC" (refs/qa.md:15). The constraint-only rows are bans or preservation rules (INF-003, 006, 007, 018, 022, 023, 035, 044 per t1-card.md:67-85), so they stay enforced. The one positive item, the proposal content behind C4's "document ... the owner-filed follow-up proposal" (plan:21), has no content in any AC. That is MF-03. |
| A-005 | ACCEPT | Unchanged; all three agree. Plan:37-38 require a runnable test that the newer bundled version beats a predecessor-version cache. `_version_key` alternates text and digit runs (models.py:227-230), so a badly chosen string fails that test rather than shipping. |
| A-009 | QUALIFY | Unchanged in grade; mechanism confirmed. The proxy matches only error-body text (local-gateway-alias-proxy.py:422,426, checked at :961-972). A 400 that matches neither is not counted, parked or failed over: counting covers only 408/429/5xx or cut-off replies (:938), and the rest is returned (:973). The qwen4-max smoke returned thinking content (gateway-observations.json:16), so the always-thinking path is plausible and unverified. Routing is out of scope (source.md:30; C1 plan:18). The record should list this as UNVERIFIED (plan:49 separates verified from unverified). It is not a plan defect. |
| A-011 | QUALIFY | Unchanged; all three agree. `_TOO_LARGE` lets only a backup move on (local-gateway-alias-proxy.py:955-960), and "main-model context errors never count or switch" (README.md:647). An over-limit request therefore fails visibly, with no silent loss. This is an owner-accepted, recorded risk (source.md:51; C3 plan:20; AC2 plan:55), not proven safety. |
| A-012 | QUALIFY | (changed from REJECT.) Conceded to the V1 advocate (round2-advocate-1.md:45,63-72). Per-slot windows are a separate environment setting, `T<N>Model0M_WINDOW` (README.md:740), apart from the tier window `T<N>_WINDOW` (README.md:739, 649). The figures in gateway-observations.json:28 are slot values. Tier 2's 850K matches MODEL-TIERS.md:68, and the 900K for Tiers 2b/3 matches the tier windows at :76-77. Only :68's blanket "850K for each model" disagrees for 2b/3. The authority, Coder `defaults.sh` (MODEL-TIERS.md:11-12), is not in the repo, so the values stay UNVERIFIED. "Retained" holds whatever the true values are, because the plan edits no window (plan:20) and states no figure. "Recorded" should mean cited to gateway-observations.json:28 and marked UNVERIFIED. |

#### Per-Point Positions (updated)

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

#### Candidate Finding Grades (updated)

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

<!-- verbatim from rounds/round2-advocate-3.md; headings demoted two levels -->
### Round 2: Variant 3 Rebuttal

#### Response to criticisms

##### From the Variant 1 advocate, Round 1 (round1-advocate-1.md:75-86)

| # | Criticism | Response |
|---|---|---|
| 1 | Row 1 (retry text) is over-graded: source.md:21 is a disjunction, and C4 (plan:21) plus plan:47's separation clause already forbid the false deployed claim (:77-80) | **Concede; MF-01 moves to Note.** My Round 1 case rested on a tension: AC1 says "describe the new pair", while C4 forbids deployed claims. I missed the rest of AC1, which I have now re-read: "All named current references describe the new pair and unchanged relative tier positions, **with explicit Coder deployment coordination**" (plan:54). So AC1 itself requires the package/deployed split for a sentence like retry.md:162. The plan already holds the rule the dating option would have supplied. Restoring "or date" changes no decision, behaviour or acceptance check. That is form, not substance. |
| 2 | Row 4 is advice classed as Drift (:81) | **Concede in full**, as in Round 1, and I now go further: MF-04 moves from Note to **Not a defect**. Plan:31's wording ("Add the smallest focused ... assertion" within the named existing suites) has no defect even of form against source.md:40. |
| 3 | The tally contradicts the rows (X-008, X-009) (:82-84) | **Concede X-008.** **Concede the X-009 label, keep the substance.** The V1 advocate's own wording is the right reading: "Its severity survives (MF-02 Medium); its category does not" (:84). |
| 4 | The coverage slice omits the core swap (C-003, C-004) (:85) | **Concede the omission and the silence on 20/47.** I contest one implication only. V3's PASS does not "lean on the other cards" for its own findings: every V3 row is self-contained and verified (diff-analysis.md:45). It does lean on V1 for the clean checks of the swap mechanics, and the merge should take those from V1. |
| 5 | "PASS (with notes)" is not the binary verdict (S-006) (:86) | **Concede**, as in Round 1 (t1-card.md:10). |

##### From the Variant 2 advocate, Round 1 (round1-advocate-2.md:89-104)

| # | Criticism | Response |
|---|---|---|
| 1 | Row 1 over-grades a permitted choice (X-001) (:91-95) | **Concede**; same as V1 item 1. AC1's "explicit Coder deployment coordination" (plan:54) settles it. |
| 2 | Row 4 is advice filed as Drift (X-008) (:96-98) | **Concede**; same as V1 item 2. |
| 3 | Narrow coverage (C-003) (:99) | **Concede the 28-of-47 scope** (V3:20). See V1 item 4 for the one point I contest. |
| 4 | One unverified citation, test_review_panel_exclusion.py:54 (C-010) (:100) | **Reject; now resolved in V3's favour.** :54 loads `panel-golden-default-live7.json`, the golden source.md:26 lists as frozen, and :59 and :64 resolve it with `frozen_tiers`, loaded at :24 (re-read). The V2 advocate withdrew this criticism (round2-advocate-2.md:75,111), and the V1 advocate agrees (round2-advocate-1.md:125). |
| 5 | No word on the mechanical number (C-004) (:101) | **Concede.** |
| 6 | Partial window flag: V3 misses Tier 2's 500K tier window (A-012) (:102-104) | **Reject as a criticism of the card; it applies to my Round 1 statement instead.** V3:40 compares only the per-model 850K at MODEL-TIERS.md:68 with the 900K slot windows of Tiers 2b/3, and that narrow framing is the correct one. The Tier 2 tier window of 500K is a different quantity: README.md:739 defines `T<N>_WINDOW` and README.md:740 defines the per-slot `T<N>Model0M_WINDOW` (re-read). Leaving it out was right. The V2 advocate has since conceded this (round2-advocate-2.md:29). It was my Round 1 advocate statement, not the card, that widened the conflict to Tier 2 (see the next table). |

##### From the Variant 1 advocate, Round 2 (round2-advocate-1.md:48-54)

| # | Criticism | Response |
|---|---|---|
| 1 | A-002: "lost for good" (round1-advocate-3.md:7) is wrong, because story step 6 is a hand channel | **Concede the overstatement.** Re-read: "Read both. Fix every gap the check names before implementing" (.dev/iterations/iteration-3/stories/926.md:56), run before `/sc:implement` (:57). My conclusion survives unchanged: the hand channel works only if the merged REPORT names each Medium item with its fix, and the V1 advocate agrees (round2-advocate-1.md:52). |
| 2 | A-009: a non-matching 400 is not counted or parked (round1-advocate-3.md:67) | **Concede; my mechanism was wrong.** Re-read: counting applies only to `cut_off or status in (408, 429, 500, 502, 503, 504)` (local-gateway-alias-proxy.py:938). Any other 400 is logged as `kind=request` (:950-952) and returned with `# not a switch error` (:973). The consequence is a visible failure with no failover, not parking. The grade (QUALIFY, not a plan defect) is unchanged. The error was in my advocate statement, not in card V3 (V3:28 makes no claim about it). |
| 3 | MF-09 at Medium compares a slot window with a tier window (round1-advocate-3.md:130) | **Concede; MF-09 moves to Note.** README.md:740 makes per-slot windows their own setting. gateway-observations.json:28 is keyed `existing_external_named_model_slot_windows`. Tier 2's 850K agrees with MODEL-TIERS.md:68, and the 900K for 2b/3 matches the tier windows at :76-77. The only line in conflict is MODEL-TIERS.md:68's blanket "850K for each model" against the 900K slots in 2b/3: a pre-existing documentation inaccuracy that this plan neither edits nor relies on. AC2 (plan:55) asks only for "configured policy", and AC3 (plan:56) for "preserved configured windows with maximum support UNVERIFIED". Neither needs reconciled figures. |
| 4 | MF-01 stays a Note because the V3 advocate's own family-based wording shows a truthful path (round2-advocate-1.md:51) | **Concede**; same as V1 Round 1 item 1. |

##### From the Variant 2 advocate, Round 2 (round2-advocate-2.md:49-55)

| # | Criticism | Response |
|---|---|---|
| 1 | MF-01 at Medium is contested: AC1's "explicit Coder deployment coordination" already directs the split (:53; New evidence 1 at :59-63) | **Concede.** This is the evidence that moved me (plan:54, re-read). |
| 2 | MF-09 at Medium compares a slot window with a tier window (:54) | **Concede**; same as V1 Round 2 item 3. |
| 3 | A-009 mechanism error (:55) | **Concede**; same as V1 Round 2 item 2. |

**Net effect on Variant 3.** Its two strongest rows, row 2 (Status cells) and row 3 (Coder proposal contents), stand as Medium, and both other advocates now agree (round2-advocate-1.md:155-156; round2-advocate-2.md:141-142). Row 1 drops to a Note and row 4 to not a defect. V3's card text survives the rebuttals better than my Round 1 statement did: the window framing (V3:40) and the frozen-golden citation (V3:27) were both right, while the A-009 and MF-09 errors were in my advocacy, not in the card.

#### Updated assessment of other variants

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

#### New evidence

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

#### Shared Assumption Responses (updated)

| A-NNN | ACCEPT/REJECT/QUALIFY | Evidence |
|---|---|---|
| A-001 | ACCEPT | Unchanged, and all three advocates agree. The verdict is binary, "FAIL only if a blocking finding exists" (t1-card.md:10). The plan "is changed only by Wave 4R, only for blocking findings" (src/superclaude/skills/sc-workflow-protocol/SKILL.md:95). Two Medium findings leave the verdict at PASS. |
| A-002 | QUALIFY | Grade unchanged; Round 1 overstatement withdrawn. There is no automatic channel: Wave 4R handles blocking findings only (sc-workflow-protocol/SKILL.md:95), and `/sc:implement` reads "Ti text + AC ids + global constraints" (sc-implement-protocol/SKILL.md:135). The hand channel is story step 6, "Fix every gap the check names before implementing" (926.md:56), which runs before step 7 (926.md:57). MF-03 also has a PR-phase backstop (926.md:60). "Lost for good" (round1-advocate-3.md:7) was wrong. The consequence still holds: the merged REPORT must state each Medium item with its smallest fix, plan:47 for MF-02 and AC3 (plan:56) for MF-03, and mark the Notes that need no action. |
| A-003 | QUALIFY | Unchanged; the other two advocates have now adopted it (round2-advocate-1.md:97; round2-advocate-2.md:83). Constraints bind as prohibitions: they are read on every task (sc-implement-protocol/SKILL.md:111,135), and a breach is B4 `quoted-constraint-breach` (refs/qa.md:16,52). Outcomes are checked against "that task's AC" (refs/qa.md:15). The Constraint-only rows are bans or preservation rules, so they stay enforced. The proposal content behind C4 (plan:21) is the one positive item with no acceptance criterion, which is MF-03. |
| A-005 | ACCEPT | Unchanged; all three advocates agree. Plan:37-38 require a runnable test that the newer bundled version beats a predecessor-version cache. `_version_key` alternates text and digit runs (models.py:227-230), so a badly chosen string fails that test (tests/unit/test_ccsession_tiers.py:310-312 shows the pattern). |
| A-009 | QUALIFY | Grade unchanged; mechanism corrected. A 400 that matches neither `_TEXT_ONLY` nor `_EFFORT_REJECT` is not counted, parked or failed over. Counting applies only to 408/429/5xx or cut-off replies (local-gateway-alias-proxy.py:938); the matched cases are at :961-972, and the rest is returned at :973, a visible failure. The qwen4-max smoke returned thinking content (gateway-observations.json:16), so the always-thinking path is plausible and unverified. Routing is out of scope (source.md:30; C1 plan:18). List it as UNVERIFIED in `model-tier-check.json`; it is not a plan defect. |
| A-011 | QUALIFY | Unchanged; all three advocates agree. `_TOO_LARGE` lets only a backup move on (local-gateway-alias-proxy.py:955-960), and "main-model context errors never count or switch" (README.md:647). An over-limit request therefore fails visibly. That is an owner-accepted, recorded risk (source.md:51; C3 plan:20; AC2 plan:55), not proven safety. |
| A-012 | QUALIFY | (changed from REJECT.) Per-slot windows are their own setting, `T<N>Model0M_WINDOW` (README.md:740), separate from the tier window `T<N>_WINDOW` (README.md:739, :649). gateway-observations.json:28 records slot values: Tier 2's 850K agrees with MODEL-TIERS.md:68, and the 900K for 2b/3 matches the tier windows at :76-77. Only :68's blanket "850K for each model" disagrees for 2b/3, a pre-existing documentation gap. The authority, Coder `defaults.sh` (MODEL-TIERS.md:11-12), is not in the repo, so the values stay UNVERIFIED and I cannot ACCEPT. "Retained" holds whatever the true values are, because the plan edits no window (plan:20) and states no figure. "Recorded" should mean cited to gateway-observations.json:28 and marked UNVERIFIED. |

#### Per-Point Positions (updated)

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

#### Candidate Finding Grades (updated)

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

## Round 2 Forced Round: Taxonomy Level L3

Forced round triggered: L3 has zero coverage (AC-AD5-1). Mechanical auto-tagging of the 49 debated points (signal-term scan, L3 > L2 > L1, fallback L2) gave L1 = 1 (S-006), L2 = 48, L3 = 0, so the taxonomy gate blocked convergence after Round 2. The forced round ran in two parallel phases with the same three advocates: F1, each advocate proposed 1 to 3 L3 issues from the diff analysis (8 proposed: L3-V1-1..3, L3-V2-1..3, L3-V3-1..2); F2, each advocate took a position (best card handling and consequence grade) on all 8. The 8 L3 points join the per-point tracking below.

<!-- verbatim from rounds/forced-l3-advocate-1.md; headings demoted two levels -->
### Forced Round L3: Variant 1 Advocate

#### Proposed L3 issues

| ID | L3 issue (one sentence) | Derived from (diff point IDs) | Which card handled it best (V1/V2/V3/EQUAL/NONE) | Is it a plan defect? Grade (Blocking/Medium/Note/Not a defect) with rule basis | Evidence (file:line) |
|---|---|---|---|---|---|
| L3-V1-1 | The loader's state machine has three guards the version bump must clear. The new bundled version must pass the `_NAME` validation rule; if it fails, `validate()` rejects the whole bundle and `load()` silently falls back to the old cache or the built-in minimum. It must sort strictly above `2026-11-11.1`, because a tie goes to the cache. `_fetch`'s rollback guard compares a download only with the cache, never with the bundle. | C-013, A-004, A-005, A-006 | V1 | Not a defect (none). The existing `models.validate(BUNDLED) == ""` assertion catches an invalid string. The precedence test the plan requires, "The newer bundled version wins against a valid cache carrying predecessor-version data through the unchanged loader" (plan:37-38), catches a tie or missing bump, provided it uses the real `BUNDLED` (AC2's wording requires that). Cache writes are atomic, so a concurrent read sees one whole file. No decision, behaviour or acceptance check would change. | `_NAME` regex `models.py:66` applied at `:153-154`; `_read` returns None on invalid data `:224`; bundle dropped, fallback `:239-243`; tie to the cache, cache appended first then `max` `:236-244`; rollback guard against the cache only `:283-287`; atomic `mkstemp` and `os.replace` `:288-293`; daemon thread with `join(wait)` `:306-308`; existing guard `tests/unit/test_ccsession_tiers.py:328-330`; existing monkeypatched precedence test `:315-325`; plan:29,37-38 |
| L3-V1-2 | Between merge and the owner-filed Coder change, the package and the deployed slots disagree (A-010). In that window a named launch or request for `glm-5.4` or `qwen4-max` behaves differently from the predecessor's. Its window falls through the slot lookup to the package 1M list (1,000,000, maxima UNVERIFIED), not the 850K/900K slot window the old model got. It has no tier fallback. The alias-policy rule already accepts its `claude-gw-` ID. | A-010, A-011, A-012, C-016, C-017, X-006 | NONE (V3:13,42 come closest but cover false claims in documentation only; V1:25 and V3:28 show that no agent file consumes these IDs today, which is what keeps the effect contained) | Note (form). This follows from source decisions the plan carries. Retaining 1M picker membership comes from `source.md:51` and plan:20,37. Coordination only comes from `source.md:53` and C4 plan:21. Accepting the maintained aliases comes from `source.md:23,40` and plan:38. No production agent migration comes from `source.md:41`. No named decision, behaviour or acceptance check rests on stating it. But `model-tier-check.json` (plan:49) and the "separate desired package contents from old deployed Coder slots" text (plan:47) should name this window, so readers of #916, #924 and #10554 do not mistake package acceptance for deployed support. | Window lookup: slots first, then `one_million_context`, then 200K (`models.py:737-745`); `README.md:650`. Named requests in no allowed tier get plain forwarding with no fallback (`MODEL-TIERS.md:37-42`; `README.md:657-658`). Shim aliases: tier models first, then every gateway model in gateway order (`local-gateway-alias-proxy.py:340-347`; `models.py:361-378`). Policy rule: `NAMED_IDS` comes from the packaged tiers (`tests/skills/test_model_alias_policy.py:54-70`). Deployed Coder slots still old (`source.md:53`). Raw catalog lists both new IDs (`gateway-observations.json:9`). Named-ID follow-up #916 (`.dev/iterations/iteration-3/stories/926.md:41`). UNVERIFIED: whether any of the 89 catalog IDs sanitizes to the same alias, which would make the gap-window alias depend on gateway order (`models.py:338,372-375`). |
| L3-V1-3 | The swap must keep several parallel lists in step: profiles, `picker.show`, `picker.one_million_context` and `display_overrides` in `ccsession-models.json`, and `aliases`, `names`, `classes` and the semver `version` in `review-tiers.default.json`. Missing any one either changes behaviour without an error or trips a validation guard. | C-016, C-020, C-010, C-018, A-013 | V1 (V1:22 lists every one of these locations; V3:16 names the slot-count helper) | Not a defect (none). AC1 (plan:36) names every list. AC3 (plan:38) requires "Runnable focused assertions cover cross-data agreement ... retained windows". The AC4 run (plan:39) runs every existing guard. A missed list therefore fails a mandated check rather than shipping. | Shown models need the gateway to list them (`local-gateway-alias-proxy.py:368-369`). The `[1m]` suffix is decided by `one_million_context` membership; without it Claude Code assumes 200K (`local-gateway-alias-proxy.py:377-381`; `models.py:110`). Display label falls back to `pretty()` (`local-gateway-alias-proxy.py:375-376`). Class-map invariant `ids <= set(classes)` (`tests/review/test_review_panel_reflect_profile.py:59-67`) and `validate_tiers == []` (`:58`). Semver rule (`src/superclaude/cli/review/panel.py:29,265-266`). Slot-count guard and `tier3[0]` pin (`tests/review/test_review_panel_live7.py:94-100`). Old-ID locations `ccsession-models.json:55,63,141-142,149,153,169,177`; `review-tiers.default.json:7-9,20,27`. |

#### Argument

##### Steelman of the other cards' handling

**Variant 3**

- It covered the tie half of L3-V1-1 accurately and briefly: "models.py:233-244 adds cache first and max returns the first equal item. The version bump addresses equal-version cache precedence" (V3:26).
- It named the cross-data guard most likely to trip in L3-V1-3: `_assert_tiers_match_ccsession_slots` with its `tier3[0] == "glm-5.3"` pin (V3:16; `test_review_panel_live7.py:94-100`).
- It is the only card that framed the package/deployed split as the story's main risk: "avoiding false deployed-slot claims" (V3:42; V3:13). That is the documentation half of L3-V1-2.
- It also checked the only model-specific runtime guards, the text-matched 400 rules (V3:28; `local-gateway-alias-proxy.py:419-426`). Those are the guards A-009 turns on.

**Variant 2**

- It listed "stable environment slots, retained windows, cache-version advancement, maintained-alias tests" among its checks (V2:22). It was the only card to say out loud that "Runtime correctness, deployment changes and backend context limits remain outside this pre-execution review" (V2:31).
- That is an honest boundary. L3-V1-2 sits exactly on it.

##### Why Variant 1's handling is best on L3-V1-1 and L3-V1-3

1. **L3-V1-1, loader guards.**
   - V1 is the only card that traced both state paths into the cache: `load()` (V1:23; `models.py:233-244`) and `_fetch` (V1:33; `models.py:260`).
   - The re-read shows how they interact. `_fetch` downloads into the same file `load()` reads (`models.py:283-293` against `:236`). Its rollback guard compares only with the cache (`:284`), and `DEFAULT_URL` is `master` (`:59-61`). So before release, the hosted copy stays at `2026-11-11.1`, a strictly lower version than the new bundle, and the bundle wins.
   - The one guard no card named is the boundary rule on the version string itself. `_NAME` is `^[A-Za-z0-9._-]{1,32}$` (`models.py:66`), applied at `:153-154`. A value such as `2026-11-30.1+glm` would make `validate()` reject the whole bundle (`:224`), and `load()` would silently serve the cached old data (`:239-244`).
   - That failure is already guarded. `test_old_picker_keys_are_rejected` asserts `models.validate(data) == ""` on the real `BUNDLED` (`tests/unit/test_ccsession_tiers.py:328-330`), and AC2 requires the real bundled version to win against a predecessor cache (plan:37).
   - One precision for the merged REPORT, with no action required: the existing precedence test swaps `BUNDLED` for a temporary file (`:321`), so a copy of it would not prove the real bump. AC2's words "The newer bundled version wins" already require the real file.
   - The concurrency path is safe. `refresh()` runs `_fetch` in a daemon thread with a timeout (`models.py:306-308`), and each file is swapped in whole by `os.replace` (`:289-293`), so a racing `load()` sees either the old file or the new one, never a torn one.
   - Grade: **Not a defect**.
2. **L3-V1-3, parallel-list invariants.**
   - V1:22 is the only card line that lists every place the swap must reach: "profiles, show/large-context lists and display overrides, and review tiers/names/classes". Each is a separate piece of state with its own guard or silent effect.
   - Missing `one_million_context` drops the `[1m]` suffix, and Claude Code then assumes 200K (`local-gateway-alias-proxy.py:377-381`; `models.py:110`). No error is raised; the session just compacts early.
   - Missing a `classes` key breaks the class-map invariant (`test_review_panel_reflect_profile.py:59-67`).
   - A non-semver review version fails `validate_tiers` (`panel.py:29,265-266`), which `:58` asserts.
   - Missing the `tier3[0]` pin update fails `test_review_panel_live7.py:100`.
   - The plan names every list in AC1 (plan:36), requires a cross-data assertion (plan:38) and runs every guard (plan:39). So the risk of silent behaviour change exists only outside the plan.
   - Grade: **Not a defect**. V1 handled it best because it established the full set of states that must move together.

##### L3-V1-2, the transition window: an honest gap in every card, including V1

- No card describes what runtime does between merge and the Coder change. V1:28 covers only "Coder edits are forbidden". V3:13 and V3:42 cover only false documentation claims. V2:31 places runtime outside its review.
- The code shows three concrete changes in that window, each a state or guard effect:
  1. **Window.** `model_window` checks the deployed slots first, then the package `one_million_context` list, then 200K (`models.py:737-745`; `README.md:650`). A named `qwen4-max` launch in tier mode therefore gets 1,000,000, where `Qwen3.8-max` got its slot window (850K in Tier 2 per `gateway-observations.json:28`). The 1M maximum is UNVERIFIED (`source.md:38`). The failure mode is a visible error, because "main-model context errors never count or switch" (`README.md:647`; A-011).
  2. **Fallback.** A named request in no allowed tier "reaches ordinary forwarding with no local tier fallback" (`MODEL-TIERS.md:39-41`; `README.md:657-658`). So the new IDs lose tier failover in the gap, while the old IDs keep it.
  3. **Policy guard against routing state.** The repository rule builds `NAMED_IDS` from the packaged tiers (`test_model_alias_policy.py:54-70`), so `claude-gw-glm-5.4` becomes a valid agent `model:` value at merge. The shim aliases every gateway model, so the ID routes (`local-gateway-alias-proxy.py:344-347`; `gateway-observations.json:9`). But it gets a stable, order-independent alias and tier fallback only once it is in a deployed tier (`:342-343`; `models.py:364-366`).
- **Why it is a Note, not Medium.** Each behaviour follows from a source decision the plan carries faithfully:
  - Retaining the 1M picker settings: `source.md:51`; plan:20,37.
  - Coordination only: `source.md:53`; C4 plan:21.
  - Accepting the maintained aliases: `source.md:23,40`; plan:38.
  - No production agent migration: `source.md:41`.
  - No agent consumes these IDs today. Every `model:` line in `src/superclaude/agents/` is `sonnet`, `opus` or a `claude-gw-tier*` alias (V1:25; V3:28).
- So stating the window changes no named decision, behaviour or acceptance check, and nothing is lost or exposed. The defect is one of form only: the record and the package/deployed paragraph (plan:47,49) should name the window.
- **Smallest fix.** Add to `model-tier-check.json` one line: "Until the owner-filed Coder change lands, named `glm-5.4`/`qwen4-max` launches use the package 1M list window and have no tier fallback; the alias policy already accepts their `claude-gw-` IDs." #916 (`926.md:41`) is the follow-up that cares about named IDs in agent files.
- **Not graded.** Whether any of the 89 raw catalog IDs sanitizes to the same alias as a new ID is UNVERIFIED (`models.py:338` lowercases; `:372-375` adds `-2` in order). The catalog is not in the repo, so I do not grade it.

##### Concession

L3-V1-2 is a coverage miss for V1 as much as for the other cards. V1:33 looked at the fetch boundary but not the deployed/package boundary at runtime. V1:24 treated the windows as settled configuration without asking which window a named new ID actually gets before the Coder change.

<!-- verbatim from rounds/forced-l3-advocate-2.md; headings demoted two levels -->
### Forced Round L3: Variant 2 Advocate

#### Proposed L3 issues

| ID | L3 issue (one sentence) | Derived from (diff point IDs) | Which card handled it best (V1/V2/V3/EQUAL/NONE) | Is it a plan defect? Grade (Blocking/Medium/Note/Not a defect) with rule basis | Evidence (file:line) |
|---|---|---|---|---|---|
| L3-V2-1 | Between merge and the owner-filed Coder change, the two new IDs are "maintained" at test time but have no tier failover at run time. The test-time guard builds `NAMED_IDS` from the packaged review tiers. At run time, failover state is built from the deployed env slots, which still hold the old IDs. So `claude-gw-glm-5.4` and `claude-gw-qwen4-max` pass the policy guard, yet in tier mode they route with no failover and get the no-tier window rule. | C-016, C-017, A-010, A-013, A-012; plan Constraint C4 | NONE (V3 comes closest: it names "false deployed-slot claims" as the main risk, V3:42) | **Note**, form. Correcting the plan text changes no decision, behaviour or acceptance check. The source accepts the interim state (source.md:53), and the general rule is already documented (MODEL-TIERS.md:39-41). No agent file pins either ID today. The fix is one sentence in the record or docs. | Test-time guard: `NAMED_IDS` from review-tiers.default.json via `assign_aliases` (tests/skills/test_model_alias_policy.py:54-70). Run-time tiers: `tier_access(data, tenv)` env-derived (local-gateway-alias-proxy.py:228-233). `named_fallback` returns None when no tier holds the model (:443-451). Every gateway model still gets an alias, so routing works (:330-347). "A model in no allowed tier reaches ordinary forwarding with no local tier fallback" (MODEL-TIERS.md:39-41). A no-tier `--model` window is 1M only if on `one_million_context`, else 200K (README.md:650). Coder defaults "still name the old models" (source.md:53). Plan: AC1 "explicit Coder deployment coordination" (plan:54); AC2 "direct-response versus agent-file/backend-attribution limits" (plan:55). |
| L3-V2-2 | Version precedence works like a small state machine with two silent fallbacks. A bundle that fails `validate()` is dropped without an error, so `load()` falls back to the cache. An equal-version cache beats the bundle. So an invalid or equal-version bundle would leave the old IDs live with no error. | C-013, A-004, A-005, A-006; plan Task 1 version/cache mechanics | V1 (V1:23,33), the only card that traced `load()` and named `_fetch` | **Not a defect**, none. Both fallbacks are guarded by tests the plan already requires. Plan:37-38 require that the newer bundle beats a predecessor-version cache. That test fails if the bundle is invalid (cache wins) or not strictly newer (cache wins the tie). An existing test asserts the bundled file validates, and plan:39 runs it. | `_read` returns None for invalid data (models.py:217-224). `load()` puts the cache first, then the bundle, then takes `max` with first-wins ties (:233-244), and falls back to `_MINIMAL` only when neither exists (:242-243). `validate()` checks the ID and label guards (`_ID` :65, `_LABEL` :67; checks :147-214). `_fetch` refuses a copy older than the cache (:283-287). Existing guards: `assert models.validate(data) == ""` on BUNDLED (tests/unit/test_ccsession_tiers.py:328-330) and the precedence pattern (:315-325). Plan: "Advance the bundled model-data version above `2026-11-11.1`" (plan:29); targeted run includes tests/unit/test_ccsession_tiers.py (plan:39). |
| L3-V2-3 | Picker aliases depend on order and on collisions. Two models whose names sanitize to the same alias get `-2`, `-3` suffixes in first-seen order, with tier models named first. An in-place swap therefore keeps the "aliases preserved" invariant only if no new ID collides with another gateway model's alias. | C-016, C-020, A-013 | V1 (exact-ID and casing check, V1:22; alias-policy lines, V1:25) | **Not a defect**, none. The old and new names sanitize differently: `glm-5.3` and `glm-5.4` give different aliases, and so do `qwen3.8-max` and `qwen4-max`. The raw catalog lists the old and new Qwen side by side without clash. AC1 requires aliases to be preserved, and AC3 requires alias coverage through the targeted run. Residual: the full 89-entry catalog is not in the repo, so an exotic collision there is UNVERIFIED. It could only suffix a non-tier model, because tier models are named first. | `gateway_alias` lowercases and replaces non-alphanumerics with "-" (models.py:336-338). `assign_aliases` adds collision suffixes in order (:361-378). Tier models are named first, "so their picker ids never depend on the gateway's list order" (local-gateway-alias-proxy.py:342-346). The catalog contains `glm-5.4`, `qwen4-max` and old `Qwen3.8-max` (source.md:38; gateway-observations.json:8-10). Plan: "aliases ... are preserved" (plan:36); "aliases/curation with both old and new catalog IDs" (plan:38). |

#### Argument

**Steelman: what the other cards got right at this level.**

- **V1 handled the cache, version and validation state well.**
  - It traced `load()`: cache first, then bundle, then `max`, so an equal-version cache wins (V1:23; models.py:233-244).
  - It named the `_fetch` path and the hosted copy as a boundary (V1:33; models.py:59-61, :260).
  - It checked that `qwen4-max` passes the `_ID` guard (V1:22; models.py:65).
  - It pinned the alias-policy negatives that flip when the data changes (V1:25; test_model_alias_policy.py:312-313).
  - Every one of those mechanics re-reads true. V1 is the best card for L3-V2-2 and L3-V2-3.
- **V3 handled the state that runtime guards turn on.**
  - It confirmed that the proxy's special 400 guards match on response text, not model IDs (V3:28; local-gateway-alias-proxy.py:419-426).
  - It traced the ordering invariant: a model missing from `CCSESSION_MODEL_ORDER` sorts last (V3:15; :363-366).
  - It named the package-versus-deployed split as the main risk (V3:42), which is the hinge of L3-V2-1.
- **V2 handled almost none of this.** It listed "cache-version advancement", "maintained-alias tests" and "retained windows" as checked, with no trace (V2:22). It put runtime explicitly out of scope (V2:31). On L3, V2 is the weakest card, and I say so.

**L3-V2-1 is the one real state-transition gap, and it is a Note.**

1. **The guard and the runtime read different state.**
   - The maintained-ID guard is computed from package data. `NAMED_IDS` is `assign_aliases` over the models in review-tiers.default.json (test_model_alias_policy.py:54-70). So after the swap the policy test accepts `claude-gw-glm-5.4` and `claude-gw-qwen4-max`, as plan:38 intends.
   - Runtime tier membership is computed from the deployed env. `curation()` builds `tiers` from `tier_access(data, tenv)` (local-gateway-alias-proxy.py:228-233), and tier slots name env variables, not models (source.md:17).
   - The Coder defaults "still name the old models" (source.md:53).
2. **What the interim state does.**
   - `named_fallback("glm-5.4")` finds no tier and returns None (:443-451).
   - The request still routes, because "Every gateway model gets an alias" (:332-334).
   - It goes through ordinary forwarding with no tier failover (MODEL-TIERS.md:39-41).
   - Its window falls to the no-tier rule: 1M if on `one_million_context`, else 200K (README.md:650). Plan:37 keeps the large-context membership in place, so the new IDs get the 1M rule.
   - So nothing breaks, and no data is lost or exposed. A named new ID just has weaker failover until the Coder change lands.
3. **Grade by consequence: Note, form.**
   - The interim state is accepted by the source (source.md:53) and is already covered by A-010 (STATED in V1:28 and V3:13).
   - The general rule is already documented (MODEL-TIERS.md:39-41).
   - No agent file pins either new ID (agents use sonnet/opus or `claude-gw-tier*`; round1-advocate-1.md:60).
   - The plan already demands "explicit Coder deployment coordination" (plan:54) and the "direct-response versus agent-file/backend-attribution limits" (plan:55).
   - Correcting the plan would add one sentence: "new named IDs have no tier failover until the Coder slots change". That changes no decision, behaviour or acceptance check, so it is not Blocking and not Medium.
   - Suggested home: the unverified-behaviours list in `model-tier-check.json` (plan:49), next to A-009.

**L3-V2-2: the silent fallbacks are real, and the plan's own tests already guard them.**

- **Two silent transitions exist.**
  - `_read` returns None for a file that fails `validate()` (models.py:217-224), so a malformed bundle quietly yields to the cache (:236-244).
  - A tie keeps the cache (`max` returns the first maximal item, :244).
- **Either one would keep the old IDs live with no error.** But plan:37-38 require a runnable test that "the newer bundled version wins against a valid cache carrying predecessor-version data". That test fails in both failure states.
  - An existing test also asserts that the bundled file validates (tests/unit/test_ccsession_tiers.py:328-330).
  - Plan:39's targeted run includes that file.
- **The new labels "GLM 5.4" / "Qwen 4 Max" (plan:36) pass `_LABEL`** (models.py:67: no control characters, backtick, `$` or backslash, at most 80 characters).
- **Grade: Not a defect.**
- **Hosted-copy edge.** The hosted copy is master (models.py:59-61), and this work targets `integration` (.dev/iterations/iteration-3/stories/926.md:59).
  - Before release, master still has `2026-11-11.1`, so the bumped bundle wins.
  - After release, the versions are equal and the content is identical, so a cache tie is harmless.
  - Equal versions with *different* content would need a separate unbumped master edit, which is outside this plan (A-006, V1:33).

**L3-V2-3: the alias-collision guard holds for this swap.**

- `assign_aliases` suffixes names that sanitize alike, in first-seen order (models.py:361-378). Tier models are named first (local-gateway-alias-proxy.py:342-346).
- The old and new IDs sanitize differently: `claude-gw-glm-5.3` versus `claude-gw-glm-5.4`, and `claude-gw-qwen3.8-max` versus `claude-gw-qwen4-max` (models.py:336-338). The catalog lists old and new Qwen together (source.md:38).
- AC1 requires aliases to be preserved (plan:36), and AC3 requires curation coverage with both old and new IDs (plan:38). So the invariant is checked.
- **Grade: Not a defect.** The only residual is a collision inside the 89-entry catalog, which is not in this repo, so it is UNVERIFIED. It could only push a non-tier model to a `-2` suffix.

**Net effect on the merged verdict.** L3 adds one Note (L3-V2-1) and confirms two clean checks (L3-V2-2, L3-V2-3). The merged grade stays PASS: 0 Blocking, 2 Medium (MF-02, MF-03). The Notes rise from 5 to 6 if the merge adopts L3-V2-1.

<!-- verbatim from rounds/forced-l3-advocate-3.md; headings demoted two levels -->
### Forced Round L3: Variant 3 Advocate

#### Proposed L3 issues

| ID | L3 issue (one sentence) | Derived from (diff point IDs) | Which card handled it best | Is it a plan defect? Grade with rule basis | Evidence (file:line) |
|---|---|---|---|---|---|
| L3-V3-1 | Between this merge and the owner-filed Coder change, the package names `glm-5.4`/`qwen4-max` while the deployed env slots still hold the old IDs; that breaks the rule "a maintained named ID belongs to a deployed tier", so named requests for the new IDs get no tier failover and the 1M fallback window, while the planned tests check only the package's internal consistency and cannot see the mismatch. | A-010, A-011, C-016, C-017, X-003 (MF-03) | V3, partially: it alone made the package-versus-deployed split the main risk (V3:13, V3:42) and checked the NAMED_IDS source and agent consumers (V3:28, V3:30). No card traced the runtime state during the gap. | Note (form). Source.md:47,53 accept the gap (A-010), the behaviour is existing and documented (MODEL-TIERS.md:37-42), and no current consumer names the new IDs. AC1 "explicit Coder deployment coordination" (plan:54) and AC2's attribution limits (plan:55) carry it. Smallest fix: one line in `model-tier-check.json` describing the interim routing and window. | `named_fallback` looks for the requested model only among the env-slot tiers (local-gateway-alias-proxy.py:440-451, tiers from :228-233). If none is found the request is plainly forwarded (:706-711; README.md:657-658). `model_window` uses a slot window when an env slot holds the model (models.py:737-742), else the 1M list (:743-744). NAMED_IDS is built from the packaged review tiers only (tests/skills/test_model_alias_policy.py:54-70). The cross-data test checks slot counts, not members (tests/review/test_review_panel_live7.py:94-100). Tiers take effect only in the Coder env (MODEL-TIERS.md:11-14). The review panel picks "gateway" from `T3Model01` (src/superclaude/cli/review/panel.py:512) but resolves seats from the packaged lists (:533-540). |
| L3-V3-2 | The cache/version guard holds only while the bundled version is strictly above every copy the cache can receive. `_fetch` writes the cache from `CCSESSION_MODELS_URL` or `DEFAULT_URL` (master) and refuses only copies older than the *cache*, never ones older than the bundle; `load()` breaks ties in favour of the cache. | C-013, A-004, A-005, A-006 (MF-08) | V1: it traced `load()` and named the remote boundary (V1:23, V1:33). | Not a defect (none). Before release, master holds 2026-11-11.1 (ccsession-models.json:3), below any bump the plan requires (plan:29), so the bundle wins. After release, master equals the bundle, so the cache wins the tie with identical content. AC2 (plan:37) tests the strict-greater move from the predecessor cache. Equal-version masking can return only if a later change edits the data without bumping the version, which is outside this plan. | load() cache-first max (models.py:233-244); `_version_key` (:227-230); fetch URL (:303; README.md:830); DEFAULT_URL master (:59-61); rollback guard (:284); cache write (:288-293). |

#### Argument

##### Steelman of the other cards' handling

- **V1 is the strongest card at the state level on the cache.** It traced the version state machine: `load()` adds the cache before the bundle and takes `max`, so an equal-version cache wins (V1:23; models.py:233-244). It is also the only card that named the boundary the local test does not cover, the remote `_fetch` path (V1:33; models.py:260). Its agent-consumer check, "Old-ID aliases have no agent-frontmatter consumers; workers pin tiers" (V1:25), is the fact that keeps L3-V3-1 at Note: today no agent file names a GLM or Qwen ID, so nothing routes through the gap. The V1 and V2 advocates' Round 2 traces of the error-state transitions are also genuine L3 work, and correct:
  - a 400 that matches neither text-matched case is returned to the caller (local-gateway-alias-proxy.py:938, :973);
  - only a backup moves on when a request is too large (:955-960).
- **V2 is honest about scope.** It checked "stable environment slots" and "cache-version advancement" (V2:22) and declared runtime and deployment state out of scope (V2:31). For a pre-execution plan review that is defensible: the plan forbids routing changes (C1, plan:18) and deployed claims (C4, plan:21), so runtime state between merge and deployment is mostly not the executor's to change.

##### L3-V3-1: the package/deployed transition state

- **The state.** After merge, the package's profiles, picker lists, display overrides and review tiers name `glm-5.4` and `qwen4-max` (plan:36). The deployed tier members still come from env slots, which the owner-filed Coder change will update later (MODEL-TIERS.md:11-14; source.md:53, "This checkout's Coder defaults still name the old models"). Source.md:17 says why the two can differ: "Tier definitions use stable environment slot names, not hardcoded model members."
- **The invariant that fails during the gap.** The rule is "a maintained named ID routes with tier failover".
  - The alias-policy test treats IDs as maintained if they appear in the packaged review tiers (test_model_alias_policy.py:54-70).
  - The shim's `named_fallback`, however, looks only at the env-slot tiers (local-gateway-alias-proxy.py:440-451, tiers from `curation()` at :228-233). For `glm-5.4` it returns `None`, and the request is plainly forwarded (:706-711), which README.md:657-658 documents as "plain forwarding with no fallback".
  - The window boundary also moves. `model_window("glm-5.4")` finds no slot (models.py:737-742) and returns the 1M list value (:743-744). Once the Coder slots change, the same call returns the slot window (900K for the Tier 2b/3 slots, per gateway-observations.json:28, UNVERIFIED). Neither value is a verified maximum (source.md:51).
- **The gate cannot see it.** Every planned test checks package-internal agreement. The existing cross-data helper compares only list lengths against `models_env` slot *names* (test_review_panel_live7.py:96-98), because the package holds no deployed members. So a green test run says nothing about the deployed state. AC3 already labels these checks "static agreement/ordering/history checks" (plan:56), which is the right label.
- **The gap also has an end.** It closes only when the Coder change lands. That change must update the slots, short aliases and `CCSESSION_MODEL_ORDER` together, or `qwen4-max` sorts after every listed model (local-gateway-alias-proxy.py:363-366; README.md:688). This is the L3 reason MF-03 is Medium: the proposal's contents decide whether the end state of the transition is correct.
- **Why Note and not Medium.**
  - The source chose this order deliberately: the swap lands first, with Coder as coordination only (source.md:47,53; A-010).
  - The mechanisms are existing documented behaviour (MODEL-TIERS.md:37-42).
  - No current consumer requests the new named IDs (V1:25; V3:28).
  - AC1's "explicit Coder deployment coordination" (plan:54) and AC2's "direct-response versus agent-file/backend-attribution limits" (plan:55) already make the executor describe the split.
  - Correcting the plan would add one record sentence and change no decision, behaviour or acceptance check.
  - Smallest fix, optional: `model-tier-check.json` says that until the Coder change, the new IDs are outside every deployed tier, named requests get no tier failover, and `--model` uses the 1M list window.
- **Unverified edge.** The review panel switches to "gateway" when `T3Model01` is set (panel.py:512) and resolves seats from the packaged lists (panel.py:533-540). During the gap, review tier 3 will therefore name `glm-5.4` while ccsession Tier 3 serves `glm-5.3`. I did not trace how a resolved literal ID is launched, so whether that seat loses shim failover is UNVERIFIED. It does not raise the grade.

##### L3-V3-2: the cache/version guard

- The guard holds if the bundled version stays strictly above every copy the cache can receive. Only `_fetch` writes the cache (models.py:288-293), from `CCSESSION_MODELS_URL` or `DEFAULT_URL` (:303; README.md:830). DEFAULT_URL is master (:59-61), and `_fetch`'s rollback check compares only with the cache (:284).
- The states:
  - Before release, master holds 2026-11-11.1 (ccsession-models.json:3 at HEAD), so the bundle bump required by plan:29 wins in `load()` (models.py:233-244).
  - After release, master equals the bundle, so the cache wins the tie with identical bytes.
  - `_version_key` alternates text and digit runs (:227-230), so any later date or `.N` suffix compares cleanly. AC2 (plan:37) tests the predecessor-to-new transition.
- Not a defect. The only failure path is a later edit that keeps the version, which is outside this plan. V1 handled this best (C-013).

##### Net

The L3 pass adds no Blocking or Medium finding. It confirms MF-03's Medium on state grounds, because the Coder proposal's contents decide whether the transition ends correctly. It adds one optional record-wording Note (L3-V3-1). It finds the cache guard sound (L3-V3-2, not a defect). The merged grade stays 0 Blocking, 2 Medium (MF-02, MF-03). L3-V3-1 joins the other record-wording Notes.

<!-- verbatim from rounds/forced-l3-positions-advocate-1.md; headings demoted two levels -->
### Forced Round L3 Positions: Variant 1 Advocate

#### Positions

| ID | Best card handling (V1/V2/V3/EQUAL/NONE) | Grade (Blocking/Medium/Note/Not a defect) | Rule basis | Evidence (file:line) |
|---|---|---|---|---|
| L3-V1-1 | V1 | Not a defect | none | Same mechanism as L3-V2-2 and L3-V3-2; merge the three into one item. `_NAME` guard `models.py:66,153-154`. Invalid bundle dropped silently: `_read` returns None at `:224`, fallback at `:239-243`. Tie goes to the cache `:236-244`. Rollback guard against the cache only `:283-287`. Atomic writes `:288-293`. Guarded by `tests/unit/test_ccsession_tiers.py:328-330` (`validate(BUNDLED) == ""`) and AC2 plan:37-38 (the real bundled version must beat a predecessor cache). V1 is the only card that traced `load()` and `_fetch` (V1:23,33). |
| L3-V1-2 | NONE | Note | form | Same mechanism as L3-V2-1 and L3-V3-1; merge the three into one item. The policy rule reads package state: `NAMED_IDS` from packaged tiers (`tests/skills/test_model_alias_policy.py:54-70`). The runtime reads deployed state: tiers come from `tier_access(data, tenv)` (`local-gateway-alias-proxy.py:228-233`). `named_fallback` returns None when no tier holds the model (`:443-451`), and the request is then forwarded plainly (`:706-711`; `README.md:657-658`). Window: slot first, then the 1M list (`models.py:737-745`). Coder slots are still old (`source.md:53`). The gap is accepted by the source (`source.md:47,53`). No consumer today (V1:25; V3:28). Closest card: V3 (V3:13,42), for documentation only. |
| L3-V1-3 | V1 | Not a defect | none | Unique; it overlaps L3-V2-3 only on the alias list. The swap touches parallel lists: `ccsession-models.json:55,63,141-142,149,153,169,177` and `review-tiers.default.json:7-9,20,27`. Without `one_million_context` the `[1m]` suffix is lost and Claude Code assumes 200K (`local-gateway-alias-proxy.py:377-381`; `models.py:110`). Other guards: class-map invariant (`test_review_panel_reflect_profile.py:59-67`), semver (`panel.py:29,265-266`), slot-count guard and `tier3[0]` pin (`test_review_panel_live7.py:94-100`). Every list is named in AC1 (plan:36), with a cross-data assertion in AC3 (plan:38) and the run in AC4 (plan:39). V1:22 is the only card line that lists every location. |
| L3-V2-1 | NONE | Note | form | Duplicate of L3-V1-2 and L3-V3-1. V2's citations re-read true: `local-gateway-alias-proxy.py:228-233,443-451`; `MODEL-TIERS.md:39-41`; `README.md:650`. Its fix goes in `model-tier-check.json` (plan:49), beside A-009, which is the same home I proposed. |
| L3-V2-2 | V1 | Not a defect | none | Duplicate of L3-V1-1 and L3-V3-2. V2 adds the label boundary: "GLM 5.4" and "Qwen 4 Max" pass `_LABEL` (`models.py:67`; checked at `:178-181` for profiles and `:209-212` for overrides). Hosted-copy states: `DEFAULT_URL` is master (`models.py:59-61`), and the work targets integration (`926.md:59`). |
| L3-V2-3 | V1 | Not a defect | none | Related to the UNVERIFIED sub-point of L3-V1-2. `gateway_alias` lowercases (`models.py:336-338`), and `assign_aliases` adds suffixes in order (`:361-378`). Tier models are named first (`local-gateway-alias-proxy.py:342-346`). Old and new names sanitize differently (`claude-gw-glm-5.3` against `-5.4`; `claude-gw-qwen3.8-max` against `qwen4-max`). One correction: V2's residual says a collision "could only suffix a non-tier model". During the gap (L3-V1-2) the new IDs *are* non-tier models, because deployed slots still hold the old ones (`source.md:53`). So an earlier sanitize-alike catalog ID would give `qwen4-max` the `-2`. That is UNVERIFIED: the 89-entry catalog is not in the repo. There is no consumer (V1:25), so the grade does not change. |
| L3-V3-1 | NONE | Note | form | Duplicate of L3-V1-2 and L3-V2-1. V3 adds two true points. First, the planned tests see only package state: `test_review_panel_live7.py:96-98` compares lengths against slot *names*, and AC3 calls these "static agreement/ordering/history checks" (plan:56). Second, a review-panel edge: `gateway` is selected when `T3Model01` is set (`panel.py:512-513`), and seats resolve from the packaged lists (`:540`). The resolution records both the tier `alias` and the literal `model` (`panel.py:691,694`), and the gateway environment has no launch map (`review-tiers.default.json:34`), so `launch` is None (`panel.py:699`). Any requested-versus-served gap there falls under the existing rule "record requested and observed served IDs separately" and eval INVALID (`review-tiers.default.json:31`; `MODEL-TIERS.md:44-46`). How the resolved seat is dispatched is UNVERIFIED and does not change the grade. |
| L3-V3-2 | V1 | Not a defect | none | Duplicate of L3-V1-1 and L3-V2-2. V3 adds the override URL: `CCSESSION_MODELS_URL` (`models.py:303`; `README.md:830`). A user pointing it at an older-version copy cannot mask the bundle once the bump is strictly greater, because `load()` takes the max (`:244`). Pointing it at a higher-version copy with old IDs is a deliberate user override, outside the plan. |

#### Argument

**The eight proposals are three distinct issues plus one related check.**

| Cluster | IDs | Agreed grade | Best card |
|---|---|---|---|
| A. Loader and version state machine | L3-V1-1, L3-V2-2, L3-V3-2 | Not a defect (all three advocates) | V1 (all three advocates) |
| B. The package/deployed transition window | L3-V1-2, L3-V2-1, L3-V3-1 | Note, form (all three advocates) | NONE, with V3 closest (V2's advocate says NONE; V3's says "V3, partially") |
| C. Parallel-list invariants | L3-V1-3 | Not a defect | V1 |
| C'. Alias-collision guard | L3-V2-3 | Not a defect | V1 |

The merge should record A and B once each, not three times. That avoids inflating the Note count: B adds exactly one Note to the merged verdict, not three.

**Steelman of the other proposals.**

- **L3-V2-1** is the cleanest statement of cluster B. It says in one sentence that the guard (test time) and the runtime (env-derived tiers) read different state. Its cites to `tier_access` and `named_fallback` (`local-gateway-alias-proxy.py:228-233,443-451`) are more exact than mine; I cited only the alias map and `MODEL-TIERS.md`. Its suggested home for the fix, the unverified-behaviours list in `model-tier-check.json` beside A-009, is the right one.
- **L3-V3-1** adds the two strongest extensions in the round.
  - The planned gate cannot see deployed state at all. `test_review_panel_live7.py:96-98` compares list lengths against slot *names*, and AC3 calls the checks "static" (plan:56). So a green run must not be reported as deployed agreement.
  - The end of the transition depends on the content of the Coder proposal (`local-gateway-alias-proxy.py:363-366`; `README.md:688`). That ties MF-03's Medium to a state mechanism and strengthens it. I agree.
- **L3-V2-2** adds the `_LABEL` boundary for the new labels (`models.py:67`), which my L3-V1-1 left out.
- **L3-V3-2** adds the `CCSESSION_MODELS_URL` override (`models.py:303`; `README.md:830`).

**Where I differ.**

1. **L3-V2-3's residual is slightly wrong.** "It could only push a non-tier model to a `-2` suffix" is true. But during cluster B's window the new IDs are themselves non-tier models, because the deployed slots still hold `glm-5.3`/`Qwen3.8-max` (`source.md:53`). `assign_aliases` names env-tier models first and then catalog models in gateway order (`local-gateway-alias-proxy.py:344-346`; `models.py:369-377`). So if the raw catalog had an earlier ID that sanitizes to `qwen4-max` (lowercasing at `models.py:338`), the real `qwen4-max` would get `claude-gw-qwen4-max-2` at runtime. Meanwhile the policy test's `NAMED_IDS`, built from package tiers alone, would still say `claude-gw-qwen4-max` (`test_model_alias_policy.py:66-70`). The precondition is UNVERIFIED, since the catalog is not in the repo, and no agent consumes the ID (V1:25). So the grade stays Not a defect. The merged record should not repeat "only a non-tier model" as if that excluded the new IDs.
2. **On the best card for cluster B: NONE, not V3.** V3:13 and V3:42 frame the split as a risk of false *documentation* claims. No card traced any runtime state in the window: window lookup (`models.py:737-745`), no tier failover (`local-gateway-alias-proxy.py:443-451,706-711`), or the alias-policy rule reading package state. V1:25 and V3:28 both supplied the fact that keeps it at Note: no agent file names a GLM or Qwen ID. That is a draw between V1 and V3 on containment, and nobody on the mechanism.
3. **L3-V3-1's review-panel edge does not raise the grade.** The resolution keeps the tier `alias` and the literal `model` side by side (`panel.py:691,694`). The gateway environment has an empty launch map, so `launch` is None (`review-tiers.default.json:34`; `panel.py:699`). Any requested-versus-served mismatch during the window is already governed by the gateway note: "record requested and observed served IDs separately", with eval scoring INVALID for substituted or unknown served identity (`review-tiers.default.json:31`; `MODEL-TIERS.md:44-46`). That rule turns a possible mismatch into a recorded attribution result, not silent corruption. UNVERIFIED (how the seat is dispatched) is the right label.

**Grading by the governing rule.**

- **Cluster B: Note, form.** Every behaviour in the window follows from source decisions the plan carries:
  - Coordination-only Coder: `source.md:53`; C4 plan:21.
  - Retained 1M picker membership: `source.md:51`; plan:20,37.
  - Accepted maintained aliases: `source.md:23,40`; plan:38.
  - No production agent migration: `source.md:41`.

  Naming the window changes no decision, behaviour or acceptance check, and nothing is lost or exposed: failures are visible (`README.md:647,657-658`). Smallest merged fix: one line in `model-tier-check.json` (plan:49). Until the Coder change lands, the new IDs sit in no deployed tier, so named requests get no tier failover and `--model` uses the 1M list window. The planned checks are static package checks only.
- **Clusters A, C and C': Not a defect.** Each failure state trips a guard the plan already runs: `test_ccsession_tiers.py:328-330`; AC2 plan:37; `test_review_panel_reflect_profile.py:58-67`; `test_review_panel_live7.py:94-100`; the plan:39 run.

**Net effect on the merged verdict.** It is unchanged: PASS, 0 Blocking, 2 Medium (MF-02, MF-03). Cluster B adds one Note, and its state mechanism reinforces MF-03.

<!-- verbatim from rounds/forced-l3-positions-advocate-2.md; headings demoted two levels -->
### Forced Round L3 Positions: Variant 2 Advocate

#### Positions

| ID | Best card handling (V1/V2/V3/EQUAL/NONE) | Grade (Blocking/Medium/Note/Not a defect) | Rule basis | Evidence (file:line) |
|---|---|---|---|---|
| L3-V1-1 | V1 | Not a defect | none | Duplicate of L3-V2-2 and L3-V3-2. It adds one real guard the other two do not name: the version-string rule `_NAME` (models.py:66), applied at :153-154. A bad string makes `_read` drop the bundle (:224), and `load()` then silently serves the cache (:236-244). Existing guard: `assert models.validate(data) == ""` on the real BUNDLED (tests/unit/test_ccsession_tiers.py:328-330), which plan:39 runs. The tie and missing-bump cases are caught by AC2's "The newer bundled version wins" (plan:37). The existing precedence test monkeypatches BUNDLED (:321), so the new test must use the real file; AC2's wording requires that. Concurrency is safe: `os.replace` swaps whole files (models.py:288-293), and `_fetch` runs in a daemon thread with `join(wait)` (:306-308). |
| L3-V1-2 | NONE | Note | form | Same mechanism as L3-V2-1 and L3-V3-1. Sharpest statement of the window change: `model_window` takes the deployed slot first (models.py:737-742), then the package 1M list (:743-744). So a named `qwen4-max` gets 1,000,000 in the gap, where `Qwen3.8-max` got its slot window (gateway-observations.json:28; UNVERIFIED). No tier failover: `named_fallback` returns None (local-gateway-alias-proxy.py:443-451), then plain proxying (:706-711). The policy guard already accepts the new IDs (tests/skills/test_model_alias_policy.py:54-70). No agent consumes them today. #916 is the owner's follow-up for stale named IDs (.dev/iterations/iteration-3/stories/926.md:41). The plan carries the source decisions (source.md:51,53; plan:20,21,37), so stating the gap changes no decision or check. |
| L3-V1-3 | V1 | Not a defect | none | Distinct issue. Every parallel list is named in AC1 (plan:36). Missing `one_million_context` silently drops `[1m]` (local-gateway-alias-proxy.py:377-381), and Claude Code then assumes 200K (`DEFAULT_WINDOW`, models.py:110). `show` needs the gateway to list the model (proxy:368-369). The existing cross-data helper checks counts and two pins only (tests/review/test_review_panel_live7.py:96-100), not members. That is why plan:31 and :38 require a new "cross-data consistency assertion, with current labels/classes/order", and why the plan:39 run gates it. A missed list fails a mandated check, so it does not ship. |
| L3-V2-1 | NONE | Note | form | Duplicate of L3-V1-2 and L3-V3-1; I withdraw it as a separate item in favour of one merged Note. The policy test builds IDs from package tiers (test_model_alias_policy.py:54-70), while runtime tiers come from env slots (local-gateway-alias-proxy.py:228-233). The documented rule (MODEL-TIERS.md:39-41) and the source's accepted interim (source.md:53) keep it at form only. |
| L3-V2-2 | V1 | Not a defect | none | Duplicate of L3-V1-1 and L3-V3-2. L3-V1-1 is the most complete version, because it adds the `_NAME` guard and the atomic-write and threading facts. Mine missed the `_NAME` rule (conceded). The silent-fallback state (models.py:217-224, :236-244) is guarded by tests/unit/test_ccsession_tiers.py:328-330 and plan:37-38. |
| L3-V2-3 | V1 | Not a defect | none | Distinct from the others; it overlaps only L3-V1-2's UNVERIFIED collision remark. `gateway_alias` lowercases and dashes the name (models.py:336-338). `assign_aliases` adds `-2`, `-3` in first-seen order (:361-378), with tier models named first (local-gateway-alias-proxy.py:342-346). Old and new IDs sanitize to different aliases, and the catalog lists both Qwen IDs (source.md:38; gateway-observations.json:9-10). AC1 and AC3 check alias preservation and curation with old and new IDs (plan:36,38). The full 89-entry catalog is UNVERIFIED; any collision there could only suffix a non-tier model. |
| L3-V3-1 | NONE | Note | form | Duplicate of L3-V1-2 and L3-V2-1. It adds two verified points. First, the gate cannot see the mismatch: the live7 helper compares slot counts, not members (tests/review/test_review_panel_live7.py:96-98), and AC3 already calls these "static agreement/ordering/history checks" (plan:56). Second, it ties the gap's end state to MF-03 (local-gateway-alias-proxy.py:363-366; README.md:688). Review-seat edge, verified this round: `select_env` returns "gateway" when `T3Model01` is set (src/superclaude/cli/review/panel.py:512), and the gateway environment has `"available": "all"` (review-tiers.default.json:32). So seat resolution picks `glm-5.4` with no availability filter. Launch is `{}` (:34) under a stated "headless hold" (:31), so whether a resolved seat is dispatched in the gap is UNVERIFIED. The grade does not rise. |
| L3-V3-2 | V1 | Not a defect | none | Duplicate of L3-V1-1 and L3-V2-2. The state table is correct. Before release, master is `2026-11-11.1` (models.py:59-61; ccsession-models.json:3), so the bumped bundle wins (models.py:233-244). After release the versions are equal and the bytes identical. The rollback guard compares against the cache only (:284). Equal-version masking needs a later unbumped edit, which is out of scope. |

#### Argument

**Steelman of each proposal set.**

- **V1's three proposals are the most complete.**
  - L3-V1-1 found the one guard nobody else named: the version-string rule `_NAME` (models.py:66, :153-154). It also checked atomic cache writes (models.py:288-293).
  - L3-V1-2 states the exact window change in the gap. A named launch gets the 1M list, where the predecessor got its slot window (models.py:737-745).
  - L3-V1-3 is the only proposal that lists every parallel structure that must move together, and shows that each one fails loudly or quietly (local-gateway-alias-proxy.py:368-381; tests/review/test_review_panel_live7.py:94-100).
- **V3's two proposals add the strongest framing of the transition.**
  - A green run cannot detect the package/deployed mismatch, because the cross-data helper compares only slot counts (test_review_panel_live7.py:96-98).
  - The gap closes correctly only if the Coder proposal carries the model order. That is the state-level reason MF-03 is Medium (local-gateway-alias-proxy.py:363-366).
- **My own three proposals add nothing the other two sets lack** except the alias-collision check (L3-V2-3). I concede that L3-V2-2 is a weaker copy of L3-V1-1, because it misses the `_NAME` guard.

**Consolidation.** The eight IDs describe four mechanisms. The merge should record one row per mechanism:

1. **Package/deployed transition gap** (L3-V1-2 = L3-V2-1 = L3-V3-1). **Note**, form.
   - All three advocates grade it Note on the same evidence:
     - the source accepts the interim state (source.md:53; A-010);
     - the rule is already documented (MODEL-TIERS.md:39-41);
     - no agent consumes the new IDs;
     - AC1 and AC2 already require the package/deployed split and the attribution limits (plan:54-55).
   - Writing it down changes no decision, behaviour or acceptance check, and nothing is lost or exposed. A named request fails over less well, but it still routes (local-gateway-alias-proxy.py:332-334, :706-711).
   - Merged wording, combining all three: "Until the owner-filed Coder change lands, named `glm-5.4` and `qwen4-max` are in no deployed tier. Named requests have no tier failover. `--model` uses the package 1M-list window rather than a slot window. The alias policy already accepts their `claude-gw-` IDs. The static checks cannot detect this. Gateway review seats may resolve to the new IDs (UNVERIFIED dispatch)."
   - Home: the unverified list in `model-tier-check.json` (plan:49).
2. **Loader/version guards** (L3-V1-1 = L3-V2-2 = L3-V3-2). **Not a defect**.
   - Each silent fallback (invalid bundle at models.py:224; cache tie at :244) is caught by a check the plan requires (tests/unit/test_ccsession_tiers.py:328-330; plan:37-39).
   - One precision worth keeping, no action needed: the new precedence test must exercise the real BUNDLED, not the monkeypatched copy that the existing test uses (:321). AC2's wording, "The newer bundled version wins" (plan:37), already says so.
3. **Parallel-list invariants** (L3-V1-3). **Not a defect**. AC1 names each list (plan:36), plan:31 and :38 require a new member-level cross-data assertion, and plan:39 runs the gate.
4. **Alias collisions** (L3-V2-3). **Not a defect**.
   - The old and new IDs sanitize differently (models.py:336-338).
   - Tier models are named first (local-gateway-alias-proxy.py:342-346), so a collision elsewhere in the catalog can only suffix a non-tier model. The full catalog is UNVERIFIED.

**Why nothing here rises to Medium.**

- The governing rule calls for Medium only when there is a real substance defect in the plan.
- For the transition gap, the plan already carries every source decision that creates it:
  - retained 1M membership (source.md:51; plan:20, :37);
  - coordination only (source.md:53; plan:21);
  - accepted maintained aliases (source.md:23,40; plan:38);
  - no production agent migration (source.md:41).
- The owner has already filed the follow-up for stale named IDs in agent files: #916 (.dev/iterations/iteration-3/stories/926.md:41).
- The only gap is that the record does not name the interim behaviour. That is form.

**Concession.**

- V2's card handled none of these mechanisms. "Cache-version advancement", "maintained-alias tests" and "retained windows" were listed without a trace (V2:22), and runtime was declared out of scope (V2:31).
- On L3, V1 is the best card for three of the four mechanisms. For the fourth, the transition gap, no card handled it, and V3 came closest (V3:13,42).

**Net effect.** The merged verdict is unchanged: PASS; 0 Blocking; 2 Medium (MF-02, MF-03). Adding one consolidated L3 transition Note brings the Notes to 6.

<!-- verbatim from rounds/forced-l3-positions-advocate-3.md; headings demoted two levels -->
### Forced Round L3 Positions: Variant 3 Advocate

#### Positions

| ID | Best card handling | Grade | Rule basis | Evidence (file:line) |
|---|---|---|---|---|
| L3-V1-1 | V1 | Not a defect | none | Duplicate of L3-V2-2 and L3-V3-2, the loader/version state machine. Two of its three guards are verified: a tie goes to the cache, because the cache is appended first and `max` keeps the first (models.py:236-244); the rollback check compares only with the cache (:284). Its third guard is one my L3-V3-2 omitted, and it is verified too: the version string must match `_NAME` (models.py:66, applied at :153-154), or `_read` drops the bundle (:224) and `load()` falls back to the cache (:239-244). That failure is already caught: `assert models.validate(data) == ""` runs on the real BUNDLED (tests/unit/test_ccsession_tiers.py:328-330), inside the plan:39 run. V1's precision point also holds: the existing precedence test swaps BUNDLED for a temp file (:321), so AC2's "the newer bundled version wins" (plan:37) must be tested against the real file. Writes are atomic (models.py:288-293), and the fetch runs in a timed thread (:306-308). |
| L3-V1-2 | NONE | Note | form | Duplicate of L3-V2-1 and L3-V3-1, the package/deployed gap. Verified: `model_window` checks slots, then the 1M list, then 200K (models.py:737-745); `named_fallback` looks only at the env-slot tiers (local-gateway-alias-proxy.py:228-233, :440-451), and plain forwarding follows (:706-711; MODEL-TIERS.md:39-41); NAMED_IDS comes from the packaged tiers (tests/skills/test_model_alias_policy.py:54-70). No card traced the runtime side. V3:13,42 cover only the documentation side, so I concede NONE rather than my earlier "V3, partially". It is a Note because the source accepts the gap (source.md:53), no agent names the IDs (V1:25; V3:28), and AC1/AC2 (plan:54-55) carry the coordination text. One record sentence fixes it. |
| L3-V1-3 | V1 | Not a defect | none | Verified: the `show` filter by gateway listing (local-gateway-alias-proxy.py:368-369), the `[1m]` suffix from one-million membership (:377-381), the `pretty()` label fallback (:375-376), the class-map invariant `ids <= set(classes)` (tests/review/test_review_panel_reflect_profile.py:58-67), the semver rule (src/superclaude/cli/review/panel.py:29, :265) and the slot-count and `tier3[0]` pin (tests/review/test_review_panel_live7.py:94-100). New evidence: no hidden extra list. The gateway environment's `available` is `"all"` (review-tiers.default.json:32), and the anthropic-only list holds only Claude IDs (:38), so the lists V1:22 names are the complete set: aliases :7-9, names :20, classes :27. AC1 names them (plan:36), AC3 requires cross-data assertions (plan:38), and plan:39 runs every guard. |
| L3-V2-1 | NONE | Note | form | Duplicate of L3-V1-2 and L3-V3-1; same mechanism and evidence. Merge all three as one Note. |
| L3-V2-2 | V1 | Not a defect | none | Duplicate of L3-V1-1 and L3-V3-2. Its silent fallbacks are verified: an invalid bundle is dropped (models.py:217-224), and a tie goes to the cache (:244). Both are caught by the precedence test plan:37-38 requires and by the validation assertion at tests/unit/test_ccsession_tiers.py:328-330. |
| L3-V2-3 | V1 | Not a defect | none | Verified: `gateway_alias` lowercases and replaces every character other than letters, digits and dots with "-" (models.py:336-338), and `assign_aliases` adds suffixes in order (:361-378), with tier models named first (local-gateway-alias-proxy.py:342-346). Old and new IDs map to different aliases. One correction to its residual: "It could only suffix a non-tier model" is true after the Coder change, but during the gap the new IDs *are* non-tier models at run time, and they are named in gateway order (:344-345). A catalog collision would therefore suffix exactly them, and the run-time alias could differ from the test's NAMED_IDS, which is computed without the catalog (tests/skills/test_model_alias_policy.py:66-70). This overlaps L3-V1-2's ungraded note. The 89-entry catalog is not in the repo, so this is UNVERIFIED and not graded upward. |
| L3-V3-1 | NONE | Note | form | My own proposal. Duplicate of L3-V1-2 and L3-V2-1. I concede that the best handling is NONE, not V3: no card traced the run-time path. New support for its unverified edge: the review panel's gateway environment has `available: "all"` (review-tiers.default.json:32) and is chosen when `T3Model01` is set (panel.py:512), so in the gap review tier 3 resolves `glm-5.4` while ccsession Tier 3 serves `glm-5.3`. How a resolved seat is launched remains UNVERIFIED. |
| L3-V3-2 | V1 | Not a defect | none | My own proposal. Duplicate of L3-V1-1 and L3-V2-2. L3-V1-1 is the most complete of the three, because it adds the `_NAME` version guard (models.py:66, :153-154). |

#### Argument

**Steelman of the other proposals.** L3-V1-1 is the best of the three loader proposals. It found a guard that both L3-V2-2 and my L3-V3-2 missed: the version string must pass `_NAME` (models.py:66, :153-154), or the whole bundle is silently dropped (models.py:224, :239-244). It also showed that the plan already catches this through an existing assertion on the real file (tests/unit/test_ccsession_tiers.py:328-330). Its point that the existing precedence test monkeypatches BUNDLED (:321) is a real precision for the merged REPORT. L3-V1-3 is the only proposal about invariants across parallel lists, and every guard it names re-reads true. L3-V2-1 states the gap more compactly than my L3-V3-1. L3-V2-3 is the only proposal that checks the alias-collision guard directly.

**Eight IDs, four mechanisms.**

1. **The package/deployed gap (L3-V1-2 = L3-V2-1 = L3-V3-1): one Note, form.** All three describe the same mechanism. The window lookup goes from slot to 1M list to 200K (models.py:737-745). Failover uses only the env-slot tiers (local-gateway-alias-proxy.py:228-233, :440-451), so a new ID gets plain forwarding (:706-711). The policy guard draws on package data alone (tests/skills/test_model_alias_policy.py:54-70). It is a Note because:
   - the source accepts the gap (source.md:47,53);
   - the behaviour is already documented (MODEL-TIERS.md:39-41);
   - no agent names the new IDs (V1:25; V3:28);
   - AC1 "explicit Coder deployment coordination" (plan:54) and AC2's attribution limits (plan:55) already make the executor describe the split.

   Correcting the plan adds one record sentence and changes no decision, behaviour or acceptance check. Best handling is NONE: I concede the "V3, partially" I proposed, because V3:13,42 cover only the documentation half.
2. **Loader and version guards (L3-V1-1 = L3-V2-2 = L3-V3-2): not a defect.** There are three guards:
   - `_NAME` on the version string (models.py:153-154);
   - a tie goes to the cache (models.py:236-244);
   - the rollback check compares only with the cache (models.py:284).

   All three are covered by the existing validation assertion (tests/unit/test_ccsession_tiers.py:328-330) and the AC2 precedence test (plan:37-38), both inside the plan:39 run. Best: V1 (V1:23,33).
3. **Parallel lists (L3-V1-3): not a defect.** The set of lists is complete. Gateway `available` is `"all"` and anthropic-only names no GLM or Qwen ID (review-tiers.default.json:32, :38), so no hidden list needs the swap. Every list is named in AC1 (plan:36) and guarded by a mandated test (plan:38-39). Best: V1 (V1:22).
4. **Alias collisions (L3-V2-3): not a defect, with one corrected residual.** The old and new IDs sanitize to different aliases (models.py:336-338). L3-V2-3's claim that a collision "could only suffix a non-tier model" misses that during the gap the new IDs are run-time non-tier models, named in gateway order (local-gateway-alias-proxy.py:344-345). So a collision there would move exactly their alias away from the test's NAMED_IDS (tests/skills/test_model_alias_policy.py:66-70). That is the same UNVERIFIED residual L3-V1-2 flagged and left ungraded. The catalog is not in the repo, so I do not grade it upward. If the merge wants it recorded, the smallest place is the same gap sentence as mechanism 1: "aliases verified against fake catalogs only".

**Concessions.**

- My L3-V3-1 "best card: V3, partially" becomes NONE.
- My L3-V3-2 is the least complete of the three loader proposals, because it lacks the `_NAME` guard.

**Net.** The forced L3 pass adds one Note to the merged verdict: the package/deployed gap, recorded once in `model-tier-check.json`. It confirms three clean checks. The verdict stays PASS with 0 Blocking and 2 Medium (MF-02, MF-03). L3 supports MF-03, because the Coder proposal's contents (slots, short aliases and `CCSESSION_MODEL_ORDER` together) decide whether the gap closes with `qwen4-max` in its right picker position (local-gateway-alias-proxy.py:363-366; README.md:688).

## Round 3: Final Arguments (if applicable)

Round 3 skipped: depth=standard (Round 3 runs only at depth deep with convergence below threshold).

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|-----------------|
| S-001 | L2 | EQUAL (no card better) | 90% | R1 EQUAL/EQUAL/V3; R2 EQUAL/EQUAL/EQUAL (3/3). Advocate 1 (R2): The shared sections come in the same order (V1:7-32, V2:7-28, V3:7-38). V3's extra section is handled at S-002, so it is not counted twice here. |
| S-002 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): Its own "Challenges to T1" section with three cited bullets (V3:32-36); all three advocates agree. |
| S-003 | L2 | EQUAL (no card better) | 95% | R1 EQUAL/EQUAL/EQUAL; R2 EQUAL/EQUAL/EQUAL (3/3). Advocate 1 (R2): All three use depth 2 with no H3. |
| S-004 | L2 | EQUAL (no card better) | 90% | R1 EQUAL/V3/EQUAL; R2 EQUAL/EQUAL/EQUAL (3/3). Advocate 1 (R2): Row count follows content; the finding sets are judged at C-001 (agrees with round1-advocate-3.md:78). |
| S-005 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): Plan line anchors (V3:13-16) point at the audited object; all three advocates agree. |
| S-006 | L1 | Variant 1 | 90% | R1 V1/V3/V1; R2 V1/V1/V1 (3/3). Advocate 1 (R2): "PASS." followed by severity counts (V1:8) keeps the binary verdict (`t1-card.md:10`). The V3 advocate concedes this (round1-advocate-3.md:55). |
| S-007 | L2 | Variant 3 | 90% | R1 V3/V2/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): An exact, summable unit list tied to rows (V3:20-22). V1 contradicts itself (X-007), and V2 has no per-row basis (`calibration-2.md:13`). |
| S-008 | L2 | Variant 1 | 90% | R1 V1/V3/V1; R2 V1/V1/V1 (3/3). Advocate 1 (R2): Nine verified, cited topic bullets (V1:22-30) cover the most ground; the V3 advocate agrees (round1-advocate-3.md:82). |
| S-009 | L2 | Variant 3 | 90% | R1 EQUAL/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): V3's two notes each carry a verified item that survives as a merged Note (MF-09, MF-11; V3:40-41). V1's notes carry a non-reproducing count (V1:34) and a fetch caveat that turned out not to be a gap (MF-08). |
| C-001 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): The merged set is 2 Medium (MF-02, MF-03), and both are in V3's set (V3:14-15); V1 and V2 have none. |
| C-002 | L2 | EQUAL (no card better) | 90% | R1 EQUAL/V3/V3; R2 EQUAL/EQUAL/EQUAL (3/3). Advocate 1 (R2): All three misuse the taxonomy: V1 uses a label outside it (V1:12-13), V2 applies Drift to an audit artifact (V2:12), and V3 applies Drift to advice and to an AC-carried row (V3:14,16; conceded at round1-advocate-3.md:51-52). |
| C-003 | L2 | Variant 3 | 80% | R1 V3/V2/V3; R2 V3/V2/V3 (2/3). Advocate 1 (R2): A declared slice that adds up (V3:20). V2's 48 has no anchors and contains MF-02 and MF-03 (conceded at round1-advocate-2.md:10-12). |
| C-004 | L2 | Variant 1 | 80% | R1 V1/V2/V1; R2 V1/V2/V1 (2/3). Advocate 1 (R2): It states the basis for semantic coverage (V1:30), which the mechanism supports (`sc-implement-protocol/SKILL.md:111`; `refs/qa.md:16,52`). The V3 advocate agrees (round1-advocate-3.md:87). |
| C-005 | L2 | Variant 3 | 90% | R1 V1/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): V3 is the only card that read the sentence (`retry.md:162`; V3:13). V1:29 checked only mirroring (round1-advocate-3.md:35). The grade is still a Note, not Medium: see X-001 and MF-01. |
| C-006 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): The Status cells (`MODEL-TIERS.md:117-118,174-175`) are left unaddressed by plan:47; all three advocates agree. |
| C-007 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): AC3 (plan:56) has no content, against `source.md:53`; the failure path is at `local-gateway-alias-proxy.py:363-366`. All three advocates agree. |
| C-008 | L2 | EQUAL (no card better) | 90% | R1 EQUAL/V2/V3; R2 EQUAL/EQUAL/EQUAL (3/3). Advocate 1 (R2): Plan:31 already targets the existing suites (`source.md:40`). V3's reuse pointers are useful executor advice, not a plan defect; raising nothing is equally defensible. |
| C-009 | L2 | Variant 1 | 95% | R1 V1/V1/V1; R2 V1/V1/V1 (3/3). Advocate 1 (R2): It alone gives a cited label check (V1:13; `ccsession-models.json:169,177`); the advocates agree. |
| C-010 | L2 | EQUAL (no card better) | 90% | R1 EQUAL/V1/V3; R2 EQUAL/EQUAL/EQUAL (3/3). Advocate 1 (R2): They complement each other: V1 covers the reflect-profile assertions (`test_review_panel_reflect_profile.py:72,77-89`), and V3 covers both goldens. V3's `:54` is verified (`test_review_panel_exclusion.py:54` loads ... |
| C-011 | L2 | Variant 2 | 95% | R1 V2/V2/V2; R2 V2/V2/V2 (3/3). Advocate 1 (R2): It alone found that `coverage.json:52` drops the route sentence of `source.md:41`; all three advocates agree. |
| C-012 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): Cited dispositions for F1 and F4 (`gateway-observations.json:30-31`; HEAD `d42e1b241`); the advocates agree. |
| C-013 | L2 | Variant 1 | 95% | R1 V1/V1/V1; R2 V1/V1/V1 (3/3). Advocate 1 (R2): The widest cited precedence trace plus the `_fetch` boundary (`models.py:233-244,260`); the advocates agree, and the boundary resolves as not a defect (`models.py:283-293`). |
| C-014 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): It flags the figure conflict as unverified (V3:40), and its narrow 2b/3 framing is the accurate one (`README.md:650`; `MODEL-TIERS.md:68,76-77`). V1:24 miscites. |
| C-015 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): Every spot-check matches (`calibration-3.md:12`). V1 has one bad pointer and one bad count. |
| C-016 | L2 | Variant 1 | 95% | R1 V1/V1/V1; R2 V1/V1/V1 (3/3). Advocate 1 (R2): Exact negative lines `test_model_alias_policy.py:312-313` and the `NAMED_IDS` source (`:54-70`); the advocates agree. |
| C-017 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): It checks the model-specific runtime code (`local-gateway-alias-proxy.py:419-426`) as well as agent consumers; the advocates agree. |
| C-018 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): Byte-identity test plus the single plugin copy (`test_workflow_command.py:219-220`); the advocates agree. |
| C-019 | L2 | Variant 1 | 95% | R1 V1/V1/V1; R2 V1/V1/V1 (3/3). Advocate 1 (R2): It alone names the executor-judgment boundary with a pytest backstop (V1:34; plan:31,39). The number must be dropped. |
| C-020 | L2 | Variant 1 | 95% | R1 V1/V1/V1; R2 V1/V1/V1 (3/3). Advocate 1 (R2): It checks casing against `models.py:65` and `gateway-observations.json:9-10`; the advocates agree. |
| C-021 | L2 | Variant 1 | 95% | R1 V1/V1/V1; R2 V1/V1/V1 (3/3). Advocate 1 (R2): It explicitly verifies the seats and the #935/#941 note (`review-tiers.default.json:11-13,31`); the advocates agree. |
| C-022 | L2 | Variant 3 | 90% | R1 V3/V2/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): Naming the residual hazard (V3:42) serves the step-6 fix pass (`926.md:56`). V2's "proceed with no revision cycle" (V2:29) runs against that step. |
| C-023 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): Unique and verified (`source.md:36-37`; Glob finds no target in the package). |
| C-024 | L2 | EQUAL (no card better) | 90% | R1 EQUAL/V2/EQUAL; R2 EQUAL/EQUAL/EQUAL (3/3). Advocate 1 (R2): All three disclose what they left unchecked (V1:33,35; V2:31; V3:42). |
| X-001 | L2 | Variant 1 | 80% | R1 V1/V2/V3; R2 V1/V2/V1 (2/3). Advocate 1 (R2): Adherent, with the residue at most a Note (V2 ties; the V2 advocate agrees at round1-advocate-2.md:174). `source.md:21` is a disjunction, and plan:47's separation clause plus C4 (plan:21) permit the truthful family-based wording (New ... |
| X-002 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): Plan:47 leaves current "in use" Status cells (`MODEL-TIERS.md:98,117-118,174-175`) against `source.md:19`; all three advocates agree. |
| X-003 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): The record's proposal has no content (plan:56 against `source.md:53`); the PR backstop covers only the PR (`926.md:60`). All three advocates agree. |
| X-004 | L2 | Variant 1 | 80% | R1 V1/V2/V1; R2 V1/V2/V1 (2/3). Advocate 1 (R2): Adherent (V2 ties): plan:31 places the checks in the existing suites. The V3 advocate concedes (round1-advocate-3.md:111). |
| X-005 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): Note, anchored at `gateway-observations.json:30-31`; all three advocates agree. |
| X-006 | L2 | Variant 3 | 95% | R1 V3/V3/V3; R2 V3/V3/V3 (3/3). Advocate 1 (R2): The figures are unsettled. V3 identifies the narrow real conflict (2b/3 against `MODEL-TIERS.md:68`), and V1:24 miscites. |
| X-007 | L2 | Variant 2 | 80% | R1 V2/V2/V3; R2 V2/V2/V3 (2/3). Advocate 1 (R2): 48 = 47 + 1 is consistent (V2:15). V1's count is the defect this point records (conceded). |
| X-008 | L2 | Variant 2 | 80% | R1 V1/V2/V2; R2 V1/V2/V2 (2/3). Advocate 2 (R2): V2's tally matches its one row (V2:12,18), as does V1's (tie). V3's row 4 has no unit (conceded). |
| X-009 | L2 | Variant 3 | 90% | R1 V3/V3/EQUAL; R2 V3/V3/V3 (3/3). Advocate 1 (R2): Graded by consequence, row 2's substance survives (plan:47 against AC1 plan:54) and only the label is wrong; the V2 advocate agrees (round1-advocate-2.md:182). |
| L3-V1-1 | L3 | Variant 1 | 95% | Forced round F2 V1/V1/V1 (3/3); grade Not a defect/Not a defect/Not a defect. Advocate 1: Same mechanism as L3-V2-2 and L3-V3-2; merge the three into one item. `_NAME` guard `models.py:66,153-154`. Invalid bundle dropped silently: `_read` returns None at `:224`, fallback at `:239-243`. Tie goes to the cache `:236-244`. Rollback ... |
| L3-V1-2 | L3 | NONE (no card handled it) | 95% | Forced round F2 NONE/NONE/NONE (3/3); grade Note/Note/Note. Advocate 1: Same mechanism as L3-V2-1 and L3-V3-1; merge the three into one item. The policy rule reads package state: `NAMED_IDS` from packaged tiers (`tests/skills/test_model_alias_policy.py:54-70`). The runtime reads deployed state: tiers come from ... |
| L3-V1-3 | L3 | Variant 1 | 95% | Forced round F2 V1/V1/V1 (3/3); grade Not a defect/Not a defect/Not a defect. Advocate 1: Unique; it overlaps L3-V2-3 only on the alias list. The swap touches parallel lists: `ccsession-models.json:55,63,141-142,149,153,169,177` and `review-tiers.default.json:7-9,20,27`. Without `one_million_context` the `[1m]` suffix is lost ... |
| L3-V2-1 | L3 | NONE (no card handled it) | 95% | Forced round F2 NONE/NONE/NONE (3/3); grade Note/Note/Note. Advocate 1: Duplicate of L3-V1-2 and L3-V3-1. V2's citations re-read true: `local-gateway-alias-proxy.py:228-233,443-451`; `MODEL-TIERS.md:39-41`; `README.md:650`. Its fix goes in `model-tier-check.json` (plan:49), beside A-009, which is the same home ... |
| L3-V2-2 | L3 | Variant 1 | 95% | Forced round F2 V1/V1/V1 (3/3); grade Not a defect/Not a defect/Not a defect. Advocate 1: Duplicate of L3-V1-1 and L3-V3-2. V2 adds the label boundary: "GLM 5.4" and "Qwen 4 Max" pass `_LABEL` (`models.py:67`; checked at `:178-181` for profiles and `:209-212` for overrides). Hosted-copy states: `DEFAULT_URL` is master ... |
| L3-V2-3 | L3 | Variant 1 | 95% | Forced round F2 V1/V1/V1 (3/3); grade Not a defect/Not a defect/Not a defect. Advocate 1: Related to the UNVERIFIED sub-point of L3-V1-2. `gateway_alias` lowercases (`models.py:336-338`), and `assign_aliases` adds suffixes in order (`:361-378`). Tier models are named first (`local-gateway-alias-proxy.py:342-346`). Old and new ... |
| L3-V3-1 | L3 | NONE (no card handled it) | 95% | Forced round F2 NONE/NONE/NONE (3/3); grade Note/Note/Note. Advocate 1: Duplicate of L3-V1-2 and L3-V2-1. V3 adds two true points. First, the planned tests see only package state: `test_review_panel_live7.py:96-98` compares lengths against slot *names*, and AC3 calls these "static agreement/ordering/history ... |
| L3-V3-2 | L3 | Variant 1 | 95% | Forced round F2 V1/V1/V1 (3/3); grade Not a defect/Not a defect/Not a defect. Advocate 1: Duplicate of L3-V1-1 and L3-V2-2. V3 adds the override URL: `CCSESSION_MODELS_URL` (`models.py:303`; `README.md:830`). A user pointing it at an older-version copy cannot mask the bundle once the bump is strictly greater, because `load()` ... |

Confidence rule (deterministic, applied to the Round 2 or forced-round F2 votes): unanimous and unchanged from Round 1 = 95%; unanimous after a Round 1 change = 90%; 2 of 3 majority = 70%, raised to 80% when a majority voter backs a variant other than its own (a concession); no majority = 50% (unresolved). Forced-round L3 points had one position round, so unanimous = 95%. "Advocate N (R2)" names the first majority voter in input order; its own Round 2 reason cell is quoted, shortened with "..." where marked. "Variant N" in the Winner column means that card's approach to the point was judged superior; it is not a judgment that the card is right overall.

### Shared Assumption Outcomes

| Point | Level | Round 1 (V1 / V2 / V3 advocates) | Round 2 (V1 / V2 / V3 advocates) | Agreed | Outcome |
|-------|-------|----------------------------------|----------------------------------|--------|---------|
| A-001 | L2 | ACCEPT / ACCEPT / ACCEPT | ACCEPT / ACCEPT / ACCEPT | yes (3/3) | ACCEPT |
| A-002 | L2 | QUALIFY / QUALIFY / QUALIFY | QUALIFY / QUALIFY / QUALIFY | yes (3/3) | QUALIFY |
| A-003 | L2 | ACCEPT / ACCEPT / QUALIFY | QUALIFY / QUALIFY / QUALIFY | yes (3/3) | QUALIFY |
| A-005 | L2 | ACCEPT / ACCEPT / ACCEPT | ACCEPT / ACCEPT / ACCEPT | yes (3/3) | ACCEPT |
| A-009 | L2 | QUALIFY / QUALIFY / QUALIFY | QUALIFY / QUALIFY / QUALIFY | yes (3/3) | QUALIFY |
| A-011 | L2 | QUALIFY / QUALIFY / QUALIFY | QUALIFY / QUALIFY / QUALIFY | yes (3/3) | QUALIFY |
| A-012 (CONTRADICTED, flagged for debate) | L2 | QUALIFY / REJECT / REJECT | QUALIFY / QUALIFY / QUALIFY | yes (3/3) | QUALIFY |

Agreement on a shared-assumption point means at least 2 of 3 advocates gave the same ACCEPT / REJECT / QUALIFY response. The conditions each QUALIFY attaches are in the advocates' "Shared Assumption Responses" sections above. No advocate omitted any A-NNN point in either round ([OMISSION] count 0).

### Candidate Finding Grades (debate positions)

| ID | Round 1 (V1 / V2 / V3 advocates) | Round 2 (V1 / V2 / V3 advocates) | Majority grade | Agreed |
|----|----------------------------------|----------------------------------|----------------|--------|
| MF-01 retry text dating option | Note / Note / Medium | Note / Note / Note | Note | yes (3/3) |
| MF-02 MODEL-TIERS current Status cells | Medium / Medium / Medium | Medium / Medium / Medium | Medium | yes (3/3) |
| MF-03 Coder proposal content | Medium / Medium / Medium | Medium / Medium / Medium | Medium | yes (3/3) |
| MF-04 reuse existing test helpers | Not a defect / Not a defect / Note | Not a defect / Not a defect / Not a defect | Not a defect | yes (3/3) |
| MF-05 display labels | Not a defect / Not a defect / Not a defect | Not a defect / Not a defect / Not a defect | Not a defect | yes (3/3) |
| MF-06 reflect-profile golden path | Not a defect / Not a defect / Not a defect | Not a defect / Not a defect / Not a defect | Not a defect | yes (3/3) |
| MF-07 coverage.json route instruction | Not a defect / Note / Not a defect | Not a defect / Not a defect / Not a defect | Not a defect | yes (3/3) |
| MF-08 remote fetch path | Not a defect / Not a defect / Not a defect | Not a defect / Not a defect / Not a defect | Not a defect | yes (3/3) |
| MF-09 external window figures | Note / Note / Medium | Note / Note / Note | Note | yes (3/3) |
| MF-10 #915 no-smoke fact | Note / Note / Note | Note / Note / Note | Note | yes (3/3) |
| MF-11 source snapshot links | Note / Note / Note | Note / Note / Note | Note | yes (3/3) |
| MF-12 sibling sequencing | Not a defect / Not a defect / Not a defect | Not a defect / Not a defect / Not a defect | Not a defect | yes (3/3) |
| MF-13 ownership of combined check | Not a defect / Note / Note | Note / Note / Note | Note | yes (3/3) |

Forced-round L3 grades (one position round): the package-versus-deployed-slot gap (L3-V1-2 = L3-V2-1 = L3-V3-1, declared duplicates of one mechanism) is Note 3/3; the loader version-precedence guards (L3-V1-1 = L3-V2-2 = L3-V3-2, declared duplicates), the parallel-list consistency (L3-V1-3) and the alias-collision ordering (L3-V2-3) are Not a defect 3/3. These are advocate positions; the invariant probe below tests them independently.

## Convergence Assessment
- Points resolved: 57 of 57
- Alignment: 100% (unanimous on 51 points; 2 of 3 majority on 6: C-003, C-004, X-001, X-004, X-007, X-008)
- Threshold: 80%
- Taxonomy coverage gate: after Round 2, BLOCKED_BY_TAXONOMY (L3 had 0 points). Forced round triggered: L3 has zero coverage (AC-AD5-1). After the forced round: L1 = 1, L2 = 48, L3 = 8 points addressed; gate passes.
- Invariant probe gate: passes. invariant-probe.md has 16 findings (9 ADDRESSED, 7 UNADDRESSED); HIGH + UNADDRESSED = 0, so nothing blocks.
  WARNING: 3 MEDIUM-severity UNADDRESSED invariant(s) detected. Items: INV-010, INV-011, INV-014. These items do not block convergence but should be reviewed. LOW UNADDRESSED (no action required by the gate): INV-004, INV-005, INV-006, INV-008.
- Status: CONVERGED
- Unresolved points: none. Majority points keep a recorded dissent: C-003, C-004, X-001 and X-004 (Variant 2's advocate dissents), X-007 (Variant 3's advocate dissents), X-008 (Variant 1's advocate dissents).
- Omissions: 0 [OMISSION] flags (every advocate answered every A-NNN point in both rounds).
- Oscillation: none. C-002, A-003 and A-012 changed winner between Round 1 and Round 2 but ended agreed, so no point flipped without resolving.
- Caution for consumers: agreement here is agreement among three advocates run on one default model; it measures which card handled each point best, not whether the plan is correct. The three MEDIUM probe warnings were raised by the independent fault-finder, not by any card or advocate.

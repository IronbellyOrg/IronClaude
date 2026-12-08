# Round 1: Variant 1 Advocate (variant-1-original; analyzer)

## Position

The merged verdict should be **PASS, zero Blocking**. All three cards agree on that (V1:8, V2:8, V3:9), and nothing I re-read changes it. V1 is the best-grounded card on the core swap mechanics: exact IDs and casing, cache precedence and the remote-fetch boundary, golden generation, alias policy, agent consumers, review seats and the live/historical boundary (V1:22-29). Every one of those claims re-reads true. V1 also classifies two contested points correctly where V3 over-grades them. The retry text (X-001) satisfies a source disjunction, and helper reuse (X-004) is advice, not drift.

V1 is not complete. Inside its own claimed range it misses the MODEL-TIERS Status cells (MF-02). It never audited the Coder proposal content (MF-03), so its "all of them" adherent claim (V1:17) is too strong. Grading every candidate by consequence, the merged result should carry **2 Medium**:

- MF-02: old-model Status cells.
- MF-03: Coder proposal content.

It should also carry **4 Notes**: MF-01, MF-09, MF-10 and MF-11. The other seven candidates are not plan defects.

This matters more than a non-blocking label suggests. The story's step 6 tells the agent to "Fix every gap the check names before implementing" (`.dev/iterations/iteration-3/stories/926.md:56`). The Medium rows will therefore be acted on, so they must be right.

## Steelman of Variant 2

**Its strongest argument.** V2 is the only card that audited every source row: all 47 coverage rows plus one row the matrix missed (V2:15-16). It found a genuine inventory gap. `coverage.json:52` (INF-035) quotes only the exclusion sentence of `source.md:41` and drops "Retain the story's quick written workflow, then implement its printed checked plan". V2 also judged that gap correctly as changing no implementation decision, because the plan already says `depth: quick` (plan:5) (V2:12).

**What it gets right.** V2 keeps the executor's scope apart from claim-phase and pull-request duties (V2:26), and the repository supports that split:

- The pull request is a separate step after implementation (`926.md:59-60`).
- The PR body "carries the story's **Decided for this work** block" word for word (`926.md:60`), so the detailed Coder sentence at `source.md:53` reaches the PR whatever the plan says.
- Plan C5 (plan:22) keeps commit, push and PR outside the executor.

On the T1 omissions, V2's reading is closer to the evidence than T1's Medium grade for F1. The #915 no-smoke fact already sits in the preserved observations (`gateway-observations.json:30-31`). V2 also gives a usable recommendation: proceed (V2:29).

## Steelman of Variant 3

**Its strongest argument.** V3 found the only two plan-text defects with a concrete failure path, and every citation behind them re-reads true.

- **Status cells (V3 row 2).** `MODEL-TIERS.md:98` defines Status "**Tier N** (in use)". The old models' rows still read "**Tier 2, 2b, 3**" at `MODEL-TIERS.md:117-118` and `:174-175`. Plan:47 says only "Preserve dated decisions and old score/price rows as historical". Read literally, that keeps a current-membership claim for the replaced models, against `source.md:19` ("update current membership").
- **Coder proposal content (V3 row 3).** Plan:49 and AC3 (plan:56) name "the owner-filed Coder follow-up proposal" but not the contents `source.md:53` requires: slots, short aliases and model order together; unrelated order and windows unchanged; the #924 decision 10 order. The mechanism is real. `local-gateway-alias-proxy.py:363-366` sorts any model missing from `CCSESSION_MODEL_ORDER` after the listed ones. `README.md:688` shows the order ending in `Qwen3.8-max`. So a slots-only Coder change would move `qwen4-max` in the picker.

**What else it gets right.**

- Its challenges to T1 are grounded. F1 drops to a Note because `gateway-observations.json:30-31` already records the #915 no-smoke fact. F4 is stale because HEAD `d42e1b241` is the merge of PR #941 (issue 922), per the session's git context.
- Its clean checks are better anchored than V1's on two points. The proxy's special cases match response text, not IDs (`local-gateway-alias-proxy.py:419-426`, verified). Mirror byte identity is test-enforced (`tests/commands/test_workflow_command.py:219-220`, verified).
- Its frozen-golden citation is fully correct, although the diff analysis marked `:54` UNVERIFIED. `tests/review/test_review_panel_exclusion.py:24` loads the frozen tiers, and `:54` loads `panel-golden-default-live7.json`, the frozen golden. Both re-read true.
- Its external-window Note (V3:40) is the accurate, narrow version of the A-012 discrepancy (see below).
- Calibration gives it the highest weight: C=0.83, citation grounding 0.90 (`calibration-3.md:12,20`).

## Key strengths claimed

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

## Weaknesses identified in Variant 2

1. **Its 48/48 coverage claim has no anchors (V2:16-17, V2:22-26).** None of its reasoning bullets carries a file:line citation. The calibrator scored citation grounding 0.55 and coverage 0.60, and noted that the 27 rows the matcher could not map get "topic-level rather than per-row semantic mapping" (`calibration-2.md:12-13,32`).
2. **It misses MF-02, a real plan-text defect.** It says it "Checked ... the current-documentation boundary" (V2:23), yet the old rows' Status cells still claim current membership (`MODEL-TIERS.md:117-118,174-175`), and plan:47 does not say to change them.
3. **It treats MF-03 as fully carried by the later PR (V2:26).** That is only half true. The PR body does carry `source.md:53` verbatim (`926.md:60`). But the plan builds its own deliverable that "Include[s] the Coder follow-up proposal" (plan:49, AC3 plan:56), and that record is meant as the shared vector source for "#917/#924/#10554" (plan:49; `source.md:47`). As written, nothing stops that record from carrying a slots-only proposal, and the picker-order effect at `local-gateway-alias-proxy.py:363-366` shows the cost.
4. **Its only table row is outside the audited object (S-005).** It is located at `artifacts/coverage.json:52`, the reflect matrix, not the plan. Calling it "Drift" (V2:12,18) uses a plan-deviation category for an audit artifact (C-002).
5. **Its recommendation understates what happens next (V2:29).** "Record the coverage-inventory note without starting a blocking revision cycle" is fine for its own note. But the story's step 6 requires the agent to "Fix every gap the check names before implementing" (`926.md:56`). A merged verdict built on V2's view would hand the agent nothing to fix for MF-02 and MF-03.

## Weaknesses identified in Variant 3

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

## Concessions

1. **The unit count contradicts itself (X-007).** "about 20 source requirements" (V1:16) does not match the ranges listed: INF-001..026, 029..035 and 039..042 hold 37 IDs. "all of them" (V1:17) is therefore ambiguous. This is a defect of form, but it lowers the weight of V1's adherence claim (`calibration-1.md:13,33`).
2. **V1 missed MF-02 inside its own claimed range.** INF-008 (`source.md:19`) is in INF-001..026, yet V1 never checked the Status cells at `MODEL-TIERS.md:117-118,174-175`. V3 is right that plan:47 leaves them unaddressed. V1's "all of them" adherent claim is wrong for this unit.
3. **V1 did not audit INF-036/045, so it missed MF-03.** V1:28 checks only that no Coder edit happens. It says nothing about what the proposal must contain (`source.md:47,53`). V3's row 3 stands at Medium.
4. **The window citation is wrong (C-014).** V1:24 attributes "external 850K/900K" to plan lines 20 and 37. Neither line has those figures; a Grep of the plan for `850|900` finds none. The figures come from `source.md:51` and `gateway-observations.json:28`, and the plan only calls them configured policy (plan:55). The substance of V1:24, that the windows are retained as configuration, is true. The pointer is not.
5. **The hit count does not reproduce (C-015).** "56 old-ID hits" in `tests/unit/test_ccsession_tiers.py` (V1:34) is wrong: Grep finds 50 matching lines, and the diff analysis counts 58 occurrences. The point it supports still holds: plan:31 leaves telling package-dependent cases from historical ones to the executor, and the plan:39 run catches misses. The number should be dropped.
6. **Form problems.**
   - V1 uses "No substantive deviation" as a table category, which is not one of the four taxonomy categories (C-002). A row that is not a deviation belongs in a Notes list, not the deviation table.
   - V1 gives no explicit recommendation (C-022).
   - V1 did not re-derive T1's omissions; it said so at V1:30. That is honest, but it left F1, F2 and F4 ungraded by V1.

## Shared Assumption Responses

| A-NNN | Response | Evidence |
|---|---|---|
| A-001 | ACCEPT | The pre-execution gate is binary and fails only on a Blocking finding: "verdict: PASS # binary; FAIL only if a blocking finding exists" (`t1-card.md:10`). The finding counts keep blocking apart from medium and note (`~/.claude/skills/sc-reflect-protocol/refs/reviewer-spec.md:82`). The executor refuses only plans with blockers (global CLAUDE.md, level 3: "`/sc:implement` refuses a plan that still has blockers"). So V3's three Medium rows still give PASS. |
| A-002 | QUALIFY | A channel for non-blocking findings exists, and it is stronger than the cards assume. Story step 6: "Read both [plan and check result]. Fix every gap the check names before implementing" (`.dev/iterations/iteration-3/stories/926.md:56`). So the merged Medium findings are expected to become plan edits by the story agent before `/sc:implement` (`926.md:57`), not just notes passed along. V2:29 ("without starting a blocking revision cycle") and V3:15 ("PR/Coder issue author reads source.md:53") understate this. Only the formal gate (A-001) is non-blocking. For MF-03 a backstop also exists: the PR body carries the Decided block word for word (`926.md:60`). |
| A-003 | ACCEPT | The plan's Constraints bind the executor's per-task compliance check. `/sc:implement` lists "Global constraints ... `## Constraints`", and a quoted breach is `quoted-constraint-breach` (`~/.claude/skills/sc-implement-protocol/SKILL.md:106`). The QA reviewer's input is "Ti text + AC ids + global constraints" (`refs/qa.md:9,16`), and B4 is "The diff violates a parent `## Constraints` ... item" (`refs/qa.md:52`). Rows carried only by a Constraint, such as INF-044 through C4 (plan:21; `t1-card.md:85`), are therefore enforced. |
| A-005 | ACCEPT | No card needs to name the value, because the plan turns this into a checked outcome. AC2 says "The newer bundled version wins against a valid cache carrying predecessor-version data through the unchanged loader" (plan:37), and AC3 requires a runnable cache-precedence assertion (plan:38). `_version_key` alternates text and digit runs, so types never mix (`models.py:227-230`). A date-dot value such as `2026-11-30.1` beats `2026-11-11.1`, the same pattern as the existing `test_version_order_is_numeric` (`tests/unit/test_ccsession_tiers.py:310-312`). A wrong value would fail the planned test. |
| A-009 | QUALIFY | The assumption is real and untested, but it is out of the plan's scope. The proxy matches the error body only: `_TEXT_ONLY` and `_EFFORT_REJECT` (`local-gateway-alias-proxy.py:422,426`), checked at `:961-972`. A 400 that matches neither is returned as "not a switch error" (`:973`). If `glm-5.4` words its image or effort rejection differently, Tier 3's first model would return a visible 400 instead of moving on. That is a behaviour change, not data loss. The smokes were text-only (`gateway-observations.json:15-16`), and `qwen4-max` replied with thinking content (`:16`). The source rules out routing changes (`source.md:30,41`), so this is not a plan defect. The combined check record should list it among unverified behaviours (plan:49 already separates verified from unverified items). |
| A-011 | QUALIFY | "Safe" overstates it. The decision is owner-accepted with an explicit caveat (`source.md:38,51`; plan C3 plan:20; AC2 plan:55). `_TOO_LARGE` (`local-gateway-alias-proxy.py:415-417,908`) lets only a backup (`position > 0`) move on (`:955-960`). A main-model context error is returned to Claude Code: "main-model context errors never count or switch" (`README.md:647`). An over-limit window therefore fails visibly, with no silent loss. That makes it an accepted, recorded risk, not proven safety. |
| A-012 | QUALIFY | The diff analysis compares two different quantities. `gateway-observations.json:28` is `existing_external_named_model_slot_windows`. `MODEL-TIERS.md:67-68` is the per-model window "used when it is chosen by name": 850K, which agrees with Tier 2's 850K. The Tier-window column (`:75-77`) is the tier-mode session window `T<N>_WINDOW` (`README.md:649`). Tier 2's 500K there comes from Grok, whose own window is 500K (`MODEL-TIERS.md:68,78`). So "Tier 2 is 500K, not 850K" is not a contradiction. The real remaining conflict is narrower, and V3:40 states it: 900K named-slot windows for Tiers 2b/3 against ":68 850K for each model". The authority is the Coder `defaults.sh` (`MODEL-TIERS.md:11-12`), which is not in this repo, so the figures stay UNVERIFIED. The plan carries neither figure (Grep of the plan for `850` or `900`: none), so nothing in the plan rests on them. |

## Per-Point Positions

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

## Candidate Finding Grades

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

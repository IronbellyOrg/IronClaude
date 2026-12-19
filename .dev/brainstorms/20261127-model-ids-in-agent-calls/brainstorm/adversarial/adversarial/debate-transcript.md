# Adversarial Debate Transcript

Topic: how agent calls and agent files can accept ccsession model ids (tier ids like `claude-gw-tier2`, named ids like `claude-gw-<model>`) as well as the Claude Code aliases, and how to refactor the agents afterwards. Parent issue 915 (let agent calls accept ids), sub-issue 916 (refactor the 50 agents).

Folder (AD): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/

Legend: V1 = `AD/variant-1-sonnet-architect.md`, V2 = `AD/variant-2-haiku-refactorer.md`, V3 = `AD/variant-3-sonnet-qa.md`. Diff point ids come from `AD/diff-analysis.md`: S = structural, C = content, X = contradiction, A = shared assumption. Taxonomy levels: L1 surface (wording, layout, counts), L2 structural (component choice, order of work, scope), L3 state mechanics (state, guard, boundary, invariant, validation rule). INV-nnn ids come from `AD/invariant-probe.md`. "Proxy" is the ccsession gateway proxy that serves and fails over model requests.

## Metadata
- Depth: deep
- Rounds completed: Round 1 (advocate statements), Round 2 (rebuttals and updated positions), Round 2.5 (invariant probe, resolved by the orchestrator)
- Round 3: skipped. Convergence after Round 2 was 70 of 79 = 0.886, which is at or above the 0.75 threshold, and all three taxonomy levels (L1, L2, L3) had already been debated, so no round was forced (arithmetic in `AD/rounds/invariant-resolution.md`)
- Convergence achieved: 88.6%
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (V1 sonnet architect, V2 haiku refactorer, V3 sonnet QA)
- Diff points debated: 79 (S 9, C 34, X 16, A 20). The 26 unique contributions (U-001 to U-026) are discussed inside the arguments but are not scored rows.

## Round 1: Advocate Statements

Full statements: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/rounds/round1-advocate-1.md`, `.../rounds/round1-advocate-2.md`, `.../rounds/round1-advocate-3.md`. Each advocate also answered every shared assumption (A-001 to A-020) and gave a position row for every S, C and X point; those rows feed the Scoring Matrix below.

### Variant 1 Advocate (V1, sonnet:architect)
**Position**: V1 is the best base for long-run structure (one resolver, a `route` field, one place to change a model, tests that police the tests), but it needs fixes. Best result is a MERGE: V1's single resolver and mutation tests, V3's computed id list and edge-case table, V2's evidence honesty, stop-on-substitution rule and owner-first order.

**Steelman of V2**: the repo already has what the pilot needs (`ClaudeProcess` adds `--model <id>` at `process.py:163-164` and copies the parent environment); no third list; owner approval before widening the test; honest about the early-slice `served model=` evidence; stop on substitution; Decide-judge readiness gate; caller overrides defeat frontmatter ids (FR-034).
**Steelman of V3**: a requirement that cannot be tested is not a requirement; every FR has an `Accept:` line; edge-case table; computed id list; names the outside-ccsession regression; FR-052 (named-id pass before adopting a route).

**Key strengths claimed (V1)**:
1. One entry point for every caller. `E-TIER-UNAVAILABLE` exists only as prose: grep finds 9 hits in 4 Markdown files and none in Python.
2. A `route` field as the extension point (route table is unsettled).
3. Reversible steps with one stated revert each.
4. Tests that police the tests (N8 mutation test, N7 every agent has an entry).
5. Never-Opus as a mechanical check (N5).
6. Worked fallback for Sonnet 5.5: tier1b first, so fallbacks are gpt-6.1-sol then muse-wonder-full-1.0, not Opus.
7. Option R (render ids at install), claimed only as a candidate.
8. Evidence marks PROVEN, CITED, UNVERIFIED, each tied to a test or an owner question.
9. Cheap-first mechanism test order with a stop gate.

**Weaknesses identified in V2**: no seam for later model changes; bundled FRs (FR-019, FR-023); no per-item acceptance or test names; does not say which maintained list wins; judge-only pilot cannot separate roles; Opus guard is prose only.
**Weaknesses identified in V3**: widens the policy test before the owner mandate (X-001); labels a list hit SERVED with zero model calls (X-004); FR-061 cannot be met (X-006); Opus set empty versus seeded (X-013); silent "no change" for the 33 agents (X-008); `claude-gw-glm-5.3` as test model; shared-log join with no isolation; proposed test folders may not exist.

**Concessions**: 14. Third list (X-002), order (X-001), the "2 percent" claim (X-010), fourth `fable` slot (X-009), counting the `TIER ... answered` line as served evidence (X-016), glm as test model, N5 misses `claude-gw-tier1a` (A-018), the undefined panel cell (A-016), NFR-002 too firm (X-003), production warning mode (U-005), no word on outside-ccsession (C-031), too many artifacts for a first eval, judge-only is cheaper (C-008), Option R unproven.

### Variant 2 Advocate (V2, haiku:refactorer)
**Position**: use V2's existing-process route, owner-approval order and fail-closed evidence rules as the backbone; add V3's sharper acceptance tests and deployment warning; keep V1's failure-testing and route record. No new catalog, role map or resolver product.

**Steelman of V1**: humans, skills and Python callers should ask one shared interface; P1 to P5, N1 to N8 and Option R name the real maintenance cost.
**Steelman of V3**: selection is not finished until wrong ids, precedence, effort, unavailable service and deployment outside the gateway have observable outcomes.

**Key strengths claimed (V2)**:
1. Reuse before another registry (FR-010, FR-025).
2. Do not score evidence that cannot identify the request (FR-008, FR-009).
3. Stop rather than quietly compare a substitute (FR-019, FR-020).
4. Approval before relaxing policy (section 2 step 4).
5. Answer one affordable question first (FR-022 to FR-024).
6. Migration includes effective callers, not just file edits (FR-034, FR-035).
7. Keep unrelated launch contracts stable (FR-026) and keep process permission controls (FR-025).

**Weaknesses identified in V1**: new catalog duplicates an existing authority; emergency timestamp slice can falsely validate a run; fourth `fable` slot and "2 percent" are wrong; N5 misses tier1a. **In V3**: calls discovery proof; widens before mandate; FR-061 overpromises; undefined five-role-to-three-seat cell; string-based Opus guard misses tier1a.

**Concessions**: 8. Bundled FR-019 and FR-023, not a full role comparison, underspecified human-facing interface and deployment compatibility, evidence gate needs implementation detail (log rotation, same-second requests), error contract is only prose today, prefer V3's frontmatter-only rule, keep checks stricter unless a consumer needs relaxation, no forced failing model.

### Variant 3 Advocate (V3, sonnet:qa)
**Position**: V3 is strongest on what can be checked (every requirement has a test or command, the id edge cases are tabled, and it alone names the outside-ccsession regression). It is weaker than V2 on sequencing and on what a preflight can prove; both conceded.

**Steelman of V1**: ids drift (three tier changes in two months), so one data file with `checked_on`, a digest in every record, a route field and a mutation test is the cheapest guard; strict versus production mode is a real distinction.
**Steelman of V2**: the repo already has a launcher, model data and an alias generator; owner approval before widening; sees the evidence limits (early 8192-byte slice, TIER line is the proxy's own choice); checks caller overrides; gates the pilot on a runnable Decide judge.

**Key strengths claimed (V3)**: (1) `Accept:` line on every FR; (2) complete policy-test impact table with test names and line numbers; (3) id edge-case table (collision suffix, `[1m]`, lowercase Qwen, empty or quoted value); (4) computed maintained list; (5) names the outside-ccsession regression (FR-060); (6) offline test inventory reusing `shim` and `StandInGateway`; (7) effort-rejection handling; (8) FR-052 named-id adoption gate; (9) canary migration with per-step revert.

**Weaknesses identified in V1**: hand-kept catalog duplicates data; NFR-002 blocks the one change that closes the attribution gap; "2 percent" wrong; fourth slot unsupported; step 2 widens before D1; counts the TIER line. **In V2**: no mechanical never-Opus check; no id edge-case tests; bundled FRs with no pass condition; no test names; no design answer to non-ccsession use; no stub-gateway test pattern.

**Concessions**: 11. X-001, X-004, X-006, X-013, X-014, X-015 (test aimed at frontmatter that nothing reads), A-010 (caller overrides), A-018 (tier1a), glm as test model, FR numbering gaps, no Decide-judge gate.

## Round 2: Rebuttals

Full statements: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/rounds/round2-advocate-1.md`, `.../rounds/round2-advocate-2.md`, `.../rounds/round2-advocate-3.md`. Each ends with an updated-position table; those tables are the "final positions" used in the Scoring Matrix.

### Variant 1 Rebuttal (advocate 1)
Answered 15 criticisms: conceded 14 and kept three ideas (a single code home for the stop rule, the T-gate order, N8). **Position changes**: dropped `model-catalog.json`, the role map and the three CLI verbs (C-020 now "one function `preflight_models` in the dispatch layer", V3-shaped); accepted owner approval before widening (X-001, confidence 95); computed id list with a drift check (X-002, C-010); evals stop on non-served or substituted answers, production left to the owner (X-005); dropped the panel cell (C-008); only `served model=` counts as backend evidence (C-025); outside-ccsession breakage is a High migration gate (C-031); all 50 agents get an explicit outcome (X-008, lighter record); Option R moved to "later". Rated V2 "the best backbone for 915", V3 "the best test and acceptance layer", V1 "a source of ideas".
**New evidence**: `process.py:150-154` shows the default profile adds `--dangerously-skip-permissions` and `--tools default` (V2's restricted-profile rule is right); `reflect/panel.py:72`, not `:153`, holds `_REFLECT_LAUNCH`; `gateway_alias` and `is_native_model` live in the ccsession skill folder, tests import them by `sys.path` but no `cli` file does (runtime locator is a first task); `StandInGateway` (`tests/unit/test_ccsession_tiers.py:745`) and `shim` (`:883`) exist.
**Kept as disagreement**: byte-offset join on a dedicated log is acceptable (A-005, A-006 QUALIFY, not REJECT).

### Variant 2 Rebuttal (advocate 2)
Conceded the maintenance cost of static ids, bundled FRs, missing acceptance structure, underspecified id authority, the judge-only limitation, prose-only never-Opus, outside-ccsession design, stub-gateway tests and the missing error contract. **New verified evidence**: (1) the picker listing is neither necessary nor sufficient proof of service, because `transform_models` (proxy lines 327 to 387) builds an alias for hidden models too, so V2's own FR-018 unconditional stop on absence from the listing is withdrawn; (2) `assign_aliases` (`models.py` lines 361 to 378) is ordered with collision suffixes, so `gateway_alias` alone does not reproduce the runtime mapping; (3) a dedicated log still rotates at 5 MiB, can drop writes silently (`except OSError: pass`), and one message can reach 8192 characters, so "7,000 bytes per call" is not a bound; (4) the reviewer-profile test proves two options are omitted, not that writes are denied.
**Rulings**: A-005 and A-006 REJECT (kept strict); A-013 QUALIFY; X-002 MERGE with ordered aliases and a scoped drift check. Skipped deliberately: all live calls.

### Variant 3 Rebuttal (advocate 3)
Answered 17 criticisms: conceded 15 and withdrew the `awk` clock-string join, the FR-050 CI schema snapshot, FR-061, and the `count_model_aliases` test. **Position changes**: four judge-swap configurations (V2's), drop C1 and C2 for the first pilot, one crosswalk for the status names (S-006), park-wait rule with replacements capped at two (X-011), pilot ids for route tests with the named-id gate FR-052 kept. **New evidence**: a fresh proxy self-heals a cold alias map (`proxy:686-696`); hidden models route; `reviewer_profile=True` appears only in reflect code (`reflect/ensemble.py:548`, `reflect/runner.py:564`); precedent for a runtime path locator exists (`cli/doctor.py:59`, `cli/install_ccsession.py:13`); proxy log writes are best effort.
**Eight remaining disagreements** listed in section 7 of the file: byte-range join (A-005, A-006, C-024), runtime id mapping (X-002, C-010), outside-ccsession breakage (A-013, C-031), default scope for 916 batches (X-008), where the production substitution rule lives (X-005, D4), Option R, how much the reviewer-profile flag proves (C-001), and whether C1 or the default panel is in the first pilot (C-008).

## Round 2.5: Invariant Probe

Full text: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/invariant-probe.md`. An independent fault-finder (not an advocate) tested the emerging consensus against the code. No live model call was made.

- Findings: 31 across six categories (state variables 3, guard conditions 5, count divergence 5, collection boundaries 7, interaction effects 5, sufficiency challenge 6).
- ADDRESSED in the Round 2 positions: 8 (INV-004, 007, 017, 018, 021, 024, 025, 031). UNADDRESSED: 23.
- UNADDRESSED by severity: HIGH 4 (INV-001, 014, 026, 027), MEDIUM 14 (INV-002, 003, 005, 008, 009, 010, 011, 012, 016, 022, 023, 028, 029, 030), LOW 5 (INV-006, 013, 015, 019, 020).
- Gate rule: HIGH + UNADDRESSED items block convergence until addressed or accepted as risk. The orchestrator did not reopen debate. It converted the four HIGH items into mandatory requirements that the refactor plan and the merged spec must carry (`AD/rounds/invariant-resolution.md`). None of the four reverses a settled Round 2 point.

| ID | What the fault-finder found | Resolution carried into the merge | Type |
|---|---|---|---|
| INV-001 | The byte-range join can read the log size before the proxy has written the `RESPONSE backend served model=` line (it is written after the reply is forwarded), so a line lands in the next cell and a false `E-TIER-UNAVAILABLE` or a wrong SERVED results | Before reading the log size after a call, wait until the proxy health reply (`/__ccsession_shim`) shows `active` = 0 (proxy lines 620-629, 651); a missing log file counts as size 0; a call whose range has no `served model=` line after the settle is UNKNOWN, never SUBSTITUTED | new requirement |
| INV-014 | "Computed from ccsession data" has no CI-visible tier membership: `ccsession-models.json` holds only slot names, and `muse-ember-1.0` is not in the bundled file | The maintained id list is the existing `src/superclaude/cli/review/data/review-tiers.default.json` (CI-visible, already allow-listed), not a new file. Runtime check is the live picker list plus the smoke call. Say plainly that tier membership by model name is not in `ccsession-models.json` and that `muse-ember-1.0` sits there only as review seat tier5c. Whether Ember has a real proxy tier is an owner and Coder question, UNVERIFIED | new requirement + open question |
| INV-026 | Route (d) plus four models does not deliver the owner's "broad evals across all models in Tiers 1 to 4" (13 models; Opus excluded by the standing rule) | The four-model pilot is named STAGE ONE. Expansion rule: add a model only after it passes the smoke call at its real effort. GLM-5.3 (effort rejection), Grok 4.7 (500K window) and text-only cases are the first widening cells; Opus appears only as an explicit owner-named cell. The merged spec says plainly that 13 models cannot be reached by stage one | wording + requirement |
| INV-027 | Preflight plus smoke does not guarantee requested equals served in production: a named id is never a pin, so after 916 a migrated agent can be answered by a sibling model with no record | Eval-chosen ids are not a production guarantee. 916 batches wait for owner decision D4 (what production does on substitution) or ship with a served-model check. Until D4 is decided, migrated agents keep alias behavior where failover must not change the model | gate on 916 |

Result: the four HIGH items are acknowledged and converted into requirements. They stay marked UNVERIFIED where they depend on a live run that was not made. The 19 MEDIUM and LOW UNADDRESSED items are not blocking under the gate rule and were not resolved by the orchestrator; they should travel into the refactor plan as open risks (notably INV-002 park and count state between cells, INV-003 tier data changing mid-pilot, INV-005 route (d) has no effort setting, INV-008 who starts the dedicated proxy, INV-012 how many `served model=` lines one call makes, INV-029 the frontmatter test must run inside a ccsession session).

## Scoring Matrix

How rows were decided: each row uses the final Round 2 updated positions of the three advocates (the tables at the end of the three Round 2 files). Where a point was not restated in Round 2, the Round 1 position stands (no advocate changed it). "MERGE" names the components that survive. For the base-selection tiebreaker each row has one primary winner (the sole winner, or the main supplier of the headline rule in a MERGE); the full list per row is in `AD/base-selection.md`, section "Tiebreaker". For the A rows the winner column gives the ruling (ACCEPT, QUALIFY or REJECT) of the shared assumption. Confidence: all agree 90 to 99; majority 60 to 89; split 50; 100 is never used (no row had every party conceding every element).

| Point | Level | Winner | Confidence | Evidence summary |
|---|---|---|---|---|
| S-001 | L1 | MERGE: V3 glossary + V2 bounded-decision opening + V1 evidence marks | 75 | R1: A1 V1+V3 (60), A2 V2+V3 (94), A3 V3 (55). Every advocate keeps V3's plain-words glossary; wording only, no Round 2 change |
| S-002 | L2 | V3: an `Accept:` line on every FR, with continuous numbering | 90 | A1 V3 (75), A2 V2+V3 (95), A3 V3 (80); A3 R2 renumbers continuously and concedes the gaps |
| S-003 | L2 | V3: one rule per FR | 95 | A2 R2 conceded bundled FR-019 and FR-023 and will split them; A1 and A3 agree |
| S-004 | L2 | V2: reuse existing dispatch plus one shared function; no catalog, role map or CLI verbs | 97 | A1 R2 conceded catalog, role map and verbs (answers 1 and 13); A3 R2 "no new catalog, no role map, no CLI verbs"; A2 97 |
| S-005 | L2 | MERGE: V3 test inventory and edge cases + V1 T-gate order | 90 | A1 R2 adopts V3's offline inventory; A3 R2 keeps V1's gate order; A2 R1 MERGE V1+V3 (95) |
| S-006 | L3 | MERGE: V1 service classes (SERVED, SUBSTITUTED, UNSERVED, UNKNOWN) + V3 discovery reasons (LISTED, NO_ACCESS) + V2 row reasons, with one crosswalk | 80 | A3 R2 settlement drops AMBIGUOUS and keeps EFFORT_REJECTED as a row reason; A1 R1 (65) and A2 R1 (90) both want one vocabulary with a crosswalk |
| S-007 | L1 | MERGE: V1 marks tied to a test or owner question + V3 consolidated UNVERIFIED list | 78 | A1 MERGE (60), A2 V1 (93), A3 MERGE (65); all want each unknown tied to a test or question |
| S-008 | L2 | MERGE: V1 "Not built yet" list + merged owner decisions of all three | 80 | A2 MERGE V1+V2 (95), A1 V1 (65), A3 V1+V3 (65); Decide stays outside both issues (V2) |
| S-009 | L1 | MERGE: V3 "Done when" split + V1 dependency sentence | 75 | A1 MERGE V1+V3 (60), A2 V2+V3 (92), A3 V3 (60) |
| C-001 | L2 | MERGE: route (d), one `claude --model <id>` child per role through `ClaudeProcess`; restricted reviewer profile where no tools are needed; a negative write test | 75 | Route is unanimous (A1 95, A2 98, A3 95). The proof level is disputed: A1 R2 says the profile flag leaves no write tools, A2 and A3 say the flag only removes two arguments (`process.py:150-154`) and a negative write test is needed. Listed as unresolved |
| C-002 | L2 | MERGE: V2 use-case rules with no automatic route fallback + V1/V3 order of fallbacks | 78 | R1: A1 MERGE (70), A2 V2 (95), A3 MERGE (70); silent route switching after an availability failure would hide substitution |
| C-003 | L2 | V2: only `sonnet` and `haiku` are remapped; `opus` unused; no fourth slot | 96 | All three R1 rows V2 or concede (A1 85, A2 97, A3 80); only three `ANTHROPIC_DEFAULT_*` variables exist (X-009 conceded) |
| C-004 | L2 | MERGE: route (a) stays closed; V1 one-line recheck on a changed `claude --version` + V2 recorded-build trigger; no CI schema snapshot | 92 | R2: A1 80, A2 96, A3 85 (A3 withdrew FR-050 snapshot because reading the schema offline is UNVERIFIED) |
| C-005 | L2 | MERGE: V2 static ids in caller-complete batches + V3 gateway-pipeline agents first; Option R (V1) deferred | 85 | R2: A1 70, A2 defers installer rendering, A3 keeps Option R out of 915 and the first 916 batches |
| C-006 | L2 | MERGE: V2 pilot ids for route tests + V3 FR-052 named-id gate | 95 | A1 85 (conceded glm), A2 96, A3 conceded (answer 9); a glm pass says nothing about the four pilot models |
| C-007 | L1 | MERGE: the same four models in all variants, spelled as the runtime picker shows them; no Opus; Ember miss stops and recosts to three | 96 | R2: A1 90, A2 95, A3 92; V2 runtime-spelling caveat and V3 18-run recompute adopted |
| C-008 | L2 | V2: C0 all-Sonnet baseline plus three judge swaps | 95 | R2: A1 80 (dropped panel cell), A3 80 (dropped C1 and C2), A2 91; the five-role default-panel cell is undefined (A-016) |
| C-009 | L1 | MERGE: V2 12 attempts and conditional call count + V3 30-run plan guard | 90 | R1: A1 70, A2 96, A3 70; the 30-calls-per-run figure is measured after the first cell (A-014) |
| C-010 | L2 | MERGE: V3 computed list (no catalog) + V2 ordered alias assignment (`assign_aliases`) | 70 | R2: A1 V3 (85), A2 MERGE (99), A3 MERGE (85). Agree on "no third list"; dispute on how runtime ids are mapped (A3: live picker list, A2: ordered assignment plus effective data). Listed as unresolved. INV-014 fixes the data source |
| C-011 | L3 | MERGE: V3 allowed-when-present rule (reject `[1m]`, empty) + V2 approved surfaces + V1 exact worker pins; takes effect only after owner approval | 88 | R1: A1 MERGE (70), A2 MERGE V2+V3 (94), A3 V3 (85) |
| C-012 | L3 | MERGE: V3 model-line-only tier-text rule + V2 approved-file boundary | 88 | A1 V3 (70), A2 MERGE (95), A3 V3 (70); a body mention must still fail |
| C-013 | L3 | MERGE: V2 keep check 3, change check 4 explicitly only where an approved native-id example is needed + V3 note | 90 | A1 V2 (70), A2 MERGE (91), A3 MERGE (75); X-012 conceded |
| C-014 | L3 | MERGE: V3 eight-digit `DATED_ID` regex + V2 permit approved undated native ids + V1 D4 owner question | 90 | A1 MERGE (75), A2 MERGE (97), A3 V3 (80); `claude-sonnet-5-5` passes, `claude-sonnet-4-5-20250929` fails |
| C-015 | L3 | MERGE: V1 N5 computed from resolved tier membership (including `claude-gw-tier1a` and the `opus` alias) + V3 deny set with a labelled legacy baseline + V2 prose rule | 92 | R2: A1 80, A2 conceded a mechanical check, A3 85; A-018 REJECT means string checks are not enough |
| C-016 | L3 | MERGE: V3 fallback-drift test (computed) + V2 negative fixtures + V1 N8 mutation test | 82 | R1: A1 MERGE (70), A2 MERGE (94), A3 V3 (75); V1's N2, N4 and N7 died with the catalog and role map |
| C-017 | L2 | V3: review of all eleven policy tests with what moves and what stays | 95 | A1 V3 (75), A2 V3 (96), A3 V3 (80) |
| C-018 | L3 | MERGE: V2 order (owner approval first, then narrow acceptance) + V1 additive steps first + V3 small reversible steps | 95 | R2: A1 95, A2 99, A3 97 (X-001 conceded by A1 and A3) |
| C-019 | L2 | MERGE: V3 canary then families + V2 pins as controls and caller-override inventory | 80 | R1: A1 V3 (65), A2 MERGE (92), A3 MERGE (65); V1 batch A (opus agents) first rejected |
| C-020 | L2 | MERGE: V3 one function `preflight_models` + V2 dispatch boundary (no frontmatter parser in `ClaudeProcess`) + V1 one code home for `E-TIER-UNAVAILABLE`; no CLI verbs | 90 | R2: A1 80, A2 96, A3 90; grep shows no Python emits the code today, so this is new code; runtime locator for `models.py` is a first task (UNVERIFIED) |
| C-021 | L3 | MERGE: V2 discovery is not proof; smoke plus per-call served evidence; a hidden picker entry is not unavailability | 95 | R2: A1 90, A2 99, A3 92; `transform_models` builds aliases for hidden models |
| C-022 | L3 | V2: on non-served, substituted or unknown answer, stop new scoring with `E-TIER-UNAVAILABLE`, keep the invalid row, no alias rescue | 95 | R2: A1 80, A2 99, A3 85 (both conceded); production behavior is owner decision D4 |
| C-023 | L2 | MERGE: V2 unknown is never filled with the request value + V3 row fields (effort, repeat, status) + V1 run id and route | 90 | R1: A1 70, A2 95, A3 70 |
| C-024 | L3 | MERGE: dedicated proxy and log, serialized calls, byte-range join (V1 T8, V3) + V2 stop scoring and add correlation if isolation fails; INV-001 settle step added | 62 | R2: A1 QUALIFY, A3 QUALIFY (75), A2 REJECT (98). Dispute: whether a size and line-count check counts as detecting loss. Listed as unresolved |
| C-025 | L3 | V2: only the `served model=` line is backend evidence | 95 | R2: A1 90 (conceded X-016), A3 92; the `TIER ... answered` line is the proxy's own choice |
| C-026 | L3 | MERGE: V2 cap of two replacements and separate counts + V3 statuses | 88 | R1: A1 70, A2 96, A3 65; park-wait rule agreed (X-011) |
| C-027 | L3 | MERGE: V3 effort constant and smoke at configured effort + V2 preserve effort settings + V1 smoke calls | 82 | R1: A1 65, A2 94, A3 70; INV-005 notes route (d) has no effort setting yet |
| C-028 | L2 | V2: inventory of 50 agents (12 + 2 + 3 + 33) with an explicit outcome for each, plus the skill and mirror | 85 | R2: A1 80, A2 97, A3 85 |
| C-029 | L2 | MERGE: union of the three owner-decision lists (V1 D1 to D7, V2 five, V3 D1 to D6) | 92 | A1 80, A2 95, A3 60 (R1); each list found a distinct decision |
| C-030 | L2 | V2: a checked Sonnet option pending owner approval and role smoke check; do not silently keep Opus through a `tier1a` replacement | 88 | R1: A1 V2 (70), A2 V2 (95), A3 MERGE (70) |
| C-031 | L2 | V3: outside-ccsession breakage is a migration gate (FR-060), with V2 wording: keep portable alias or inherit behavior until the owner approves a narrower environment | 70 | R2: A2 98 and A3 90 want portable behavior preserved; A1 (90) would let a documented failure count as handled. Listed as unresolved |
| C-032 | L2 | MERGE: V2 split (915 support and evidence, 916 caller-aware migration, Decide outside both) + V3 done-when + V1 dependency sentence | 88 | R1: A1 65, A2 96, A3 65; canary moved to 916 (X-014) |
| C-033 | L1 | V2: 915 does not promise a change to the native Agent schema | 95 | A1 80, A2 98, A3 85 |
| C-034 | L2 | V2: keep gateway dispatch separate from reflect's alias-only launch validation | 95 | A1 80, A2 97, A3 85; verified spot is `reflect/panel.py:72` |

| X-001 | L3 | V2: owner approval in chat before the policy test is widened; only additive work (tests that change no verdict, the log parser, the function) may come first | 99 | R2: A1 95 (conceded), A2 99, A3 97 (conceded); all three corrected their order. Every party conceded |
| X-002 | L2 | MERGE: V3 no catalog file; names computed with ordered assignment (`assign_aliases`) from `review-tiers.default.json` (INV-014), V2 scoped drift check; runtime ids from the live picker list | 70 | R2: A1 85, A2 98, A3 85. Agree on no third list; dispute on runtime mapping (whole-file comparison versus live listing). Listed as unresolved |
| X-003 | L3 | MERGE: V2 no proxy change in 915 by default, add request correlation if isolation fails + V3 `REQUEST` log line as a separate later issue | 88 | R1: A1 MERGE (70), A2 V2 (96), A3 MERGE (70); A1 R2 conceded NFR-002 as a default only |
| X-004 | L3 | MERGE: V2 and V1 a list gives LISTED, never SERVED; V2 an unlisted model is not unserved either; SERVED needs a smoke call whose `served model=` line matches plus evidence on every scored call | 96 | R2: A1 90, A2 99, A3 92 (conceded; dropped NOT_ON_LIST as a stop reason) |
| X-005 | L3 | V2: for evals, stop new scoring on unserved, substituted or unknown answers; production substitution is owner decision D4 | 95 | R2: A1 80 (dropped production warning mode), A2 99, A3 88 (dropped "carry on") |
| X-006 | L3 | V2: drop V3 FR-061; the judge pilot gives judge evidence only; an agent moves after a role smoke check plus the owner decision | 97 | R2: A1 90, A2 98, A3 95 (conceded) |
| X-007 | L2 | MERGE: V2 and V3 move the two opus agents only after owner decision and role smoke check; V1 batch A first is rejected | 90 | R1: A1 V3 (65), A2 V2 (91), A3 V3 (70) |
| X-008 | L2 | V2: all 50 agents get an explicit outcome (migrated, or kept inherited with owner approval recorded); first batches edit the 17 model-bearing agents plus skill and mirror | 70 | R2: A1 80 (lighter record, exceptions in the issue), A2 99, A3 85. Dispute: whether approval for the 33 is asked before or after the first batches ship; INV-010 notes a test cannot read an issue. Listed as unresolved |
| X-009 | L2 | V2: three alias variables exist; the pilot uses two | 99 | R1: A1 85 (conceded), A2 97, A3 85; verified at `reflect/runner.py:41-43`. Every party conceded |
| X-010 | L1 | MERGE: V3 and V2 correct arithmetic; V1's "about 2 percent" withdrawn (744 of 1,170 is 64 percent) | 99 | A1 R2 95 (conceded), A2 and A3 agree; arithmetic verified |
| X-011 | L3 | MERGE: V2 cap of two replacements + wait until the log shows no park + V1 record of parks | 85 | R2: A1 70, A3 75; A2 R1 96 (no immediate park-loop retries). A park lasts 5 to 60 minutes |
| X-012 | L3 | V2: change check 4 explicitly where an approved native-id Markdown example is needed | 97 | R1: A1 80, A2 98, A3 conceded (answer 16) |
| X-013 | L3 | MERGE: V3 seeded set (two known opus agents) labelled a legacy regression baseline, not an approval (V2 wording) | 93 | R1: A1 V3 (85), A2 MERGE (94), A3 conceded (answer 4) |
| X-014 | L2 | MERGE: V2 production canary wholly in 916, 915 uses temporary fixtures + V1 FR-007 (915 touches no agent file) | 96 | R2: A1 80, A2 99, A3 95 |
| X-015 | L3 | MERGE: V2 route (b) env remaps are the real exposure (FR-027); V3 frontmatter test deleted | 90 | R1: A1 MERGE (60), A2 MERGE (94), A3 conceded (answer 6); `count_model_aliases` counts environment variables only |
| X-016 | L3 | V2: only the `RESPONSE backend served model=` line is backend evidence | 98 | R2: A1 90 (conceded), A3 92; every party conceded |
| A-001 | L2 | QUALIFY: route (d) is the smallest candidate, adopted only after a named-id pass on the pilot ids (V3 FR-052, V2 smoke) | 92 | All three QUALIFY in R1 and R2 |
| A-002 | L2 | REJECT: a `claude-gw-glm-5.3` pass says nothing about the four pilot models (V2's choice of pilot ids) | 98 | All three REJECT |
| A-003 | L3 | QUALIFY: the child inherits the environment, but the effective base URL and exports are checked with one test (V2) | 85 | R2: A1 ACCEPT with one test, A2 QUALIFY, A3 QUALIFY (`process.py:178-182` applies overrides last) |
| A-004 | L3 | QUALIFY: holds only with a dedicated proxy and log or a run-alone rule; otherwise stop scoring | 90 | A1, A2, A3 all QUALIFY |
| A-005 | L3 | QUALIFY (V1 and V3): join by byte range on a dedicated, serialized log, never by clock strings; V2 REJECT holds for timestamps | 65 | R2: A1 QUALIFY, A3 QUALIFY (72), A2 REJECT. Log time is to the second. Listed as unresolved |
| A-006 | L3 | QUALIFY (V3): detect rotation by a size drop, cross-check the `served model=` line count, mark UNKNOWN on any failure | 65 | R2: A1 QUALIFY, A3 QUALIFY (72), A2 REJECT (rotation at 5 MiB, silent write failure). Listed as unresolved |
| A-007 | L3 | QUALIFY: tested identity mapping; a native id or a `-2` suffix id with no known served form is UNKNOWN, never VALID (V2) | 92 | All three QUALIFY (INV-016: the first smoke output defines the accepted spelling) |
| A-008 | L3 | QUALIFY: a missing `served model=` line is UNKNOWN and unscored; it has a second cause (no model field in the first 8192 bytes) (V2 point) | 92 | R2: A1 QUALIFY (moved from ACCEPT), A2 QUALIFY, A3 QUALIFY |
| A-009 | L2 | QUALIFY: named-frontmatter test with a bad-id control (V1 T2) | 92 | All three QUALIFY; INV-029 says the probe must run inside a ccsession session |
| A-010 | L3 | QUALIFY: frontmatter is effective only if no caller overrides it; inventory callers before each batch (V2 FR-034) | 95 | R2: A1, A2, A3 all QUALIFY |
| A-011 | L3 | ACCEPT: owner confirmation of the partial reversal of the 2026-11-05 decision is required | 98 | All three ACCEPT |
| A-012 | L3 | ACCEPT as a requirement: owner approval precedes widening (V2 order) | 99 | All three ACCEPT; V1 and V3 text broke it and corrected it |
| A-013 | L2 | QUALIFY (V3 risk, V2 wording): keep portable alias or inherit on general agents until the owner approves a narrower environment; each migrated agent states its outside behavior | 70 | R2: A2 QUALIFY, A3 QUALIFY (moved from ACCEPT), A1 ACCEPT. Listed as unresolved |
| A-014 | L1 | QUALIFY: 30 calls per run is measured after the first cell; retries counted separately (V2) | 92 | All three QUALIFY |
| A-015 | L2 | QUALIFY: gate the pilot on a runnable Decide judge with frozen prompts; do not build Decide under 915 (V2 FR-022) | 96 | R2: A1 moved REJECT to QUALIFY; A2 and A3 QUALIFY |
| A-016 | L3 | REJECT: five roles do not map to three seats; drop the default-panel cell (V2 fixed baseline) | 98 | All three REJECT |
| A-017 | L2 | QUALIFY: the first smoke call settles Ember; a miss stops and recosts to three models (V3 stop rule, V2) | 92 | R2: A1 moved ACCEPT to QUALIFY; A2 and A3 QUALIFY; INV-014 open question for the owner |
| A-018 | L3 | REJECT: never-Opus cannot be enforced by id strings; resolve alias and tier start and fallback candidates (including `claude-gw-tier1a`) | 97 | All three REJECT in R2; A3 moved from ACCEPT |
| A-019 | L2 | QUALIFY: a Sonnet replacement needs a role smoke check and an owner decision (V2) | 95 | All three QUALIFY |
| A-020 | L3 | REJECT: `E-TIER-UNAVAILABLE` is prose today (9 hits, 4 Markdown files, no Python); a tested function, exit code and fixed message are required (V1 one code home, V2 and V3 structured result) | 97 | All three REJECT after grep check |

## Convergence Assessment
- Points resolved: 70 of 79
- Alignment: 88.6%
- Threshold: 75%
- Status: CONVERGED
- Taxonomy coverage: L1 8 of 8 resolved (0 unresolved), L2 29 of 35 resolved (6 unresolved), L3 33 of 36 resolved (3 unresolved). All three levels were debated. The L3 rows include the proxy park and failure counts, the byte-range log join and the policy-test invariants, so the forced extra round for L3 coverage was not needed.
- Invariant gate: the probe's 4 HIGH + UNADDRESSED items (INV-001, 014, 026, 027) were converted into mandatory requirements in `AD/rounds/invariant-resolution.md` (section "Round 2.5: Invariant Probe" above). Result: PASS with conditions. The conditions are that the merged spec carries those four requirements and keeps the live-run parts marked UNVERIFIED. The 19 MEDIUM and LOW items stay open risks, not gate blockers.
- Unresolved points (9, counted conservatively by the orchestrator): C-024 (log join), A-005 and A-006 (byte-range join and rotation), X-002 and C-010 (runtime id mapping), A-013 and C-031 (outside-ccsession breakage), X-008 (916 default scope), C-001 (how much the reviewer-profile flag proves). Every one has a confidence of 75 or below in the matrix. None changes the choice of route, the four models or the migration order; each is a wording or condition inside a settled design.
- Round 3 was skipped because 0.886 is above the 0.75 threshold.


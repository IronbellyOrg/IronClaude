# Round 1 advocate: Variant 3 (sonnet, QA persona)

Files: variant-3-sonnet-qa.md (V3), variant-1-sonnet-architect.md (V1), variant-2-haiku-refactorer.md (V2), diff-analysis.md. Facts checked against enrichment/ (codebase-context.md, failover-research.md) and a grep of `src` for `E-TIER-UNAVAILABLE`.

## Position summary

V3 is the strongest on what can be checked: every requirement carries a test or command, the id edge cases are tabled, and it alone names the real regression risk (installed agents that run outside a ccsession workspace). It is weaker than V2 on sequencing (owner approval before widening the policy test) and on what a preflight can prove, and I concede those points below.

## Steelman

### V1 (architect)
Strongest version: ids drift (three tier changes in two months, V1 section 11), so one data file with `checked_on`, a digest in every run record, a `route` field as the extension point, and a mutation test over the tests themselves (N8) is the cheapest way to stop ids spreading into prose and code. N7 (every one of the 50 agents has an entry) stops the map rotting. Strict versus production mode (FR-003, FR-011) is a real distinction: an eval must invalidate a substituted row, but a production agent is meant to fail over. V1 also computes the Sonnet 5.5 fallback (tier1b first, so gpt-6.1-sol then muse-wonder-full-1.0, not Opus; section 2.2) and sets a gate in the mechanism order (stop if T2 and T4 both fail, section 7). What it gets right: Option R (render ids at install, section 8.3) is the only design where a model change is one edit.

### V2 (refactorer)
Strongest version: the repo already has a launcher (`ClaudeProcess`, process.py:164 `--model`), model data (ccsession-models.json) and an alias generator (`gateway_alias`). A new catalog plus role map plus resolver is a third and fourth list to keep in step. V2 sequences owner approval before the policy test is widened (section 2, step 4), which is the only order that respects the 2026-11-05 decision. It sees evidence limits the others miss: the `served model=` id comes from the first 8192 bytes, the TIER line is the proxy's own choice (failover-research.md line 57), and a timestamp join fails under concurrency (FR-009). It checks caller overrides (FR-034), which defeat a frontmatter id (codebase-context.md line 105). It also gates the pilot on a runnable Decide judge (FR-022) and keeps reflect's alias-only launch contract untouched (FR-026). What it gets right: smaller pilot (12 attempts, judge only) and honest wording of what is unproven.

## Strengths claimed

1. Acceptance line on every FR (V3 sections 1 to 6: "Accept:" with a command or test name). V1 and V2 have none per item (diff S-002), so a reviewer cannot tell when a V1/V2 requirement is done.
2. Complete policy-test impact table with real test names and line numbers, including tests the others skip (audit-scanner pin at 199, reflect default at 176, mapping doc at 231; V3 section 2.1). Diff C-017 confirms this coverage is the widest.
3. Id edge-case table (V3 2.4): collision suffix `-2`, `[1m]`, lowercased `Qwen3.8-max`, id in no tier, Opus id, empty or quoted value, `inherit`. V1 and V2 have no such table (U-018). Each is a regression that a widened rule can silently admit.
4. Computed maintained list from `review-tiers.default.json` via `gateway_alias` (FR-010). Enrichment shows two lists already exist (the proxy reads ccsession-models.json, the engine reads the review tier file; failover-research.md and codebase-context.md section 5), so V1's catalog is a third. V3 plus FR-012 (compare both and report a difference) is the least drift-prone option.
5. Names the outside-ccsession regression (V3 6.2, FR-060): the project CLAUDE.md says installed primitives "run in OTHER projects", and tiers.md stops an unserved pin with `E-TIER-UNAVAILABLE`. V1 never mentions it (A-013). This is the highest-impact regression in the whole task.
6. Offline test inventory that reuses the existing `shim` fixture and `StandInGateway` (V3 section 8, U-019), with neighbour tests that must stay green. Nothing needs a live gateway in CI (NFR-005 marks live tests).
7. Effort handling: EFFORT_REJECTED statuses, an `effort:` line invariant, and the reject phrase as one constant (U-020). The proxy matches reply text (`_EFFORT_REJECT`), so a wording change silently disables skipping.
8. FR-052: a route is adopted only after a pass with a named id. Tier-id precedent exists only for the three pins, so a pass with a tier id proves nothing about named ids (U-022).
9. Migration order with a one-agent canary and a per-step revert, plus a one-line run command after every step (V3 2.6).

## Weaknesses identified in other variants

1. V1 (diff X-002, C-010): a hand-kept `model-catalog.json` duplicates data already in ccsession-models.json and the review tier file. FR-001 copies `expected_fallback` out of ccsession-models.json at a point in time, so the copy can be stale by design.
2. V1 NFR-002 "No requirement here changes the proxy" blocks the one change that closes the attribution gap: a named-id request writes no requested-name line (failover-research.md section d; V3 FR-004). V1 relies on a second proxy port (T8) that is UNVERIFIED.
3. V1 section 5.3 says the plan "is about 2 percent" of the 39-run pilot. Its own totals (24 runs, about 744 calls) are 62 to 64 percent of 39 runs and 1,170 calls (X-010). A wrong ratio in a cost argument misleads the owner.
4. V1 route (b) "three slots (four with fable)" has no support: only three `ANTHROPIC_DEFAULT_*` names exist (codebase-context.md line 55; X-009).
5. V1 step 2 widens check 1 before the owner confirms the reversal (D1 comes at step 6; X-001). V3 has the same flaw (see Concessions). V2 does not.
6. V1 `served_models` includes `TIER ... answered` lines (FR-004), which are the proxy's own choice, not backend confirmation (X-016).
7. V2 has no mechanical never-Opus check (C-015) and no id edge-case tests, so a dated or suffixed id could pass a "catalog presence" rule. FR-011 says "catalog presence is a static check" but names no negative cases beyond a list in FR-015 with no expected results.
8. V2 FRs bundle several rules (FR-019, FR-023; S-003) and none has a pass condition, so "done" is a matter of reading. V2 also gives no concrete test names or commands for its route tests (column text only).
9. V2 gives no design answer to non-ccsession use; it only asks the question (owner decision 1; C-031).
10. V1 and V2 give no stub-gateway test pattern for the unserved and substitution cases; V3 section 8 does.

## Concessions

1. X-001: V3 widens the policy test (2.6 step 3, and 6.3 step 1) before D1 gives the mandate, while its own 6.4 says "Without this the policy change (FR-010) has no mandate". V2's order is right. Fix: put D1 before the 2.6 step 3.
2. X-004: V3 FR-020 labels an id SERVED from a list with zero model calls. A listed id can still be down, and an id in a usable tier is answered silently by a sibling (failover-research.md, section b). The label must be "LISTED", and SERVED needs one smoke call (V1 4.2, V2 FR-019).
3. X-006: V3 FR-061 ("no agent moves before its role has a result") cannot be met, because the pilot only varies the judge. V2 FR-024 states the limit correctly. Replace FR-061 with "each migrated agent cites a role smoke check".
4. X-013: FR-016 says `OWNER_APPROVED_OPUS` is "empty by default" but step 2 seeds it with the two Opus agents. It must be seeded until D2.
5. X-014: the canary is in 915 step 5 and in 916 step 3. Move it wholly to 916.
6. X-015: V3's `count_model_aliases` test is aimed at the wrong thing. That function counts env variables (runner.py:291, :665), and nothing parses frontmatter (codebase-context.md line 53). The exposure is route (b), not frontmatter.
7. A-010: V3 misses caller overrides (V2 FR-034). A frontmatter id is dead if the caller passes `model: sonnet`. I adopt FR-034.
8. A-018: V3 FR-016 denies "opus" strings only, but `claude-gw-tier1a` reaches Opus with no "opus" in it (codebase-context.md line 69).
9. A-002 and C-006: V3 uses `claude-gw-glm-5.3` for the route tests, which is not a pilot model. V2's choice (a pilot id) is better, with V3's named-id rule.
10. S-002 is a real style flaw: FR numbering has gaps (001-005, 010-016, 020-024...), and the 40, 50, 60 jumps are confusing.
11. V3's sections 4 and 6 are looser in places (no per-role evals exist; judge readiness not gated, A-015). V2's gate on a runnable Decide judge (U-010) is correct and I adopt it.

## Shared assumption responses

- A-001 QUALIFY: holds only after a named-id pass (not glm-for-pilot-models, not a tier id); gate adoption on V3 FR-052 with the four pilot ids.
- A-002 REJECT: a pass with `claude-gw-glm-5.3` proves nothing about the four pilot ids; each pilot id needs its own smoke call (V2's choice).
- A-003 QUALIFY: likely true because the child inherits env (V2 read process.py), but no variant tested it; add one test that the child reaches the same proxy port.
- A-004 QUALIFY: holds only with an isolated proxy or a run-alone rule; otherwise mark AMBIGUOUS (V3 FR-003). Isolation is untested.
- A-005 QUALIFY: log stamps are to the second (failover-research.md line 61), so compare parsed instants with a padded window, not the string compare in V3 5.4; I withdraw that awk recipe.
- A-006 QUALIFY: the log rotates at 5 MB to `proxy.log.1` (same line), so a slice reader must read both files or fail loudly when T0 predates the oldest line.
- A-007 QUALIFY: true for sanitized gateway names; for native `claude-sonnet-5-5` and `-2` suffix ids the backend name form is unknown, so a no-map result must be UNKNOWN, never VALID.
- A-008 ACCEPT: a missing `served model=` line is UNKNOWN (no line is written when the first 8192 bytes hold no model field, failover-research.md line 57).
- A-009 QUALIFY: only for generated files outside `src` after a named-id probe passes (V3 route (c) test); precedent is three tier pins only.
- A-010 ACCEPT: the per-call parameter normally overrides frontmatter (codebase-context.md line 105), so caller overrides must be inventoried (V2 FR-034). V3 missed this.
- A-011 ACCEPT: the 2026-11-05 decision (issue 384) is partly reversed only if the owner says so in chat.
- A-012 REJECT: the order in V1 and V3 (widen first, approve later) is wrong; owner approval must come first, as V2 has it.
- A-013 ACCEPT: installed agents run in other projects (project CLAUDE.md) and a gateway id stops there; V3 FR-060 stands.
- A-014 QUALIFY: 30 calls is the risk-evaluation figure; measure it before spending (V2), and count retries and effort re-runs separately.
- A-015 QUALIFY: the pilot must be blocked until a runnable Decide judge is shown (V2 FR-022); V3 had no gate.
- A-016 REJECT as stated: no variant shows how five roles take three wonsol seats, so the default-panel cell is not known to be runnable; defer it.
- A-017 ACCEPT: muse-ember-1.0 Tier 4 membership is UNVERIFIED; one smoke call settles it.
- A-018 ACCEPT: string checks for "opus" miss `claude-gw-tier1a` (first model Opus 5.5); the deny rule must also cover the tier1a id and the alias `opus` under a ccsession workspace.
- A-019 QUALIFY: moving the two Opus agents to a Sonnet-class model needs a role smoke check first, since no variant evaluates them.
- A-020 ACCEPT: grep of `src` finds `E-TIER-UNAVAILABLE` only in four Markdown files under sc-issue-protocol, no Python; a code path, exit code and message format must be specified before any FR says "stops with" it.

## Point positions

Key: V1, V2, V3, or MERGE=named combination.

| point | preferred | conf | reason |
|---|---|---|---|
| S-001 | V3 | 55 | A glossary of alias, tier id, named id, native id helps a reader, but this is style |
| S-002 | V3 | 80 | Per-FR "Accept:" lines are the main gain; fix the numbering gaps |
| S-003 | V3 | 75 | One rule per FR plus its test can be checked alone; V2 bundles |
| S-004 | MERGE=V2+V3 | 85 | No new data file; computed list plus one preflight function |
| S-005 | V3 | 80 | Named tests with arrange and expect are the only checkable form |
| S-006 | MERGE=V3 row statuses + crosswalk to V1 preflight classes | 75 | Three vocabularies need one table, with LISTED vs SERVED split |
| S-007 | MERGE=V3 numbered list + V1 test mapping | 65 | Each UNVERIFIED should point at a test or an owner question |
| S-008 | MERGE=V1 out-of-scope list + V3 decisions | 65 | Owner decisions plus a clear not-built list |
| S-009 | V3 | 60 | "Done when" and a boundary rule make the split testable |
| C-001 | V3 | 90 | All agree on route (d); V3 adds the check that the id is exact |
| C-002 | MERGE=V3 order by need + V2 no automatic fallback | 70 | Order by need, never fall back to another route on a failure |
| C-003 | V2 | 80 | Only three `ANTHROPIC_DEFAULT_*` names exist; use two, skip opus |
| C-004 | MERGE=V3 snapshot test + V1 manual checklist | 65 | Offline schema read is UNVERIFIED, so keep the manual fallback |
| C-005 | V3 | 65 | Static ids only for agents used in gateway pipelines; Option R is a later piece |
| C-006 | MERGE=V2 pilot ids + V3 FR-052 | 80 | Probe the pilot ids and require a named-id pass |
| C-007 | V3 | 90 | Same four models in all three variants |
| C-008 | V2 | 65 | Four judge-swap configs avoid the unverified default-panel cell (A-016) |
| C-009 | MERGE=V2 numbers + V3 plan guard | 70 | Honest 12 attempts, measure calls first, refuse plans over the cap |
| C-010 | V3 | 85 | Computed list; two lists already exist, a third adds drift |
| C-011 | V3 | 85 | Allowed-when-present rule plus `[1m]` and empty-value rejection |
| C-012 | V3 | 70 | Model-line-only exception; body mention still fails |
| C-013 | MERGE=V2+V3 | 75 | Explicitly allow catalog-validated undated native ids in check 4 (X-012) |
| C-014 | V3 | 80 | Eight-digit date regex with pass and fail cases |
| C-015 | MERGE=V3 deny set + V1 N5 + tier1a | 70 | Mechanical check, extended to tier1a (A-018) |
| C-016 | V3 | 75 | Stored fallback rules recomputed from the tier file, drift fails |
| C-017 | V3 | 80 | Only V3 covers every other test that moves |
| C-018 | MERGE=V2 order + V3 steps | 80 | Owner approval first, then V3's small reversible steps |
| C-019 | MERGE=V3 canary + V2 override inventory | 65 | Canary first, inventory caller overrides before every batch |
| C-020 | V3 | 70 | One function, one definition checked by grep, shared by both callers |
| C-021 | MERGE=V3 listing + V1/V2 one smoke call | 85 | Listing says LISTED; only a smoke call says SERVED |
| C-022 | V2 | 60 | Stop on not served; substitution stops new scoring and keeps evidence |
| C-023 | MERGE=V3 fields + V2 unknown never filled | 70 | Record requested, route, served, and mark missing evidence |
| C-024 | MERGE=V1/V2 isolated proxy first + V3 AMBIGUOUS fallback | 75 | Isolation is unproven, so the fallback must mark windows AMBIGUOUS |
| C-025 | V2 | 80 | TIER line is the proxy's choice; only `served model=` is backend evidence |
| C-026 | MERGE=V2 replacement cap + V3 statuses | 65 | Capped reruns and separate counts for each status |
| C-027 | V3 | 70 | Effort lines and a single reject-phrase constant |
| C-028 | MERGE=V2 inventory + V3 scope | 60 | Migrate the 17, record the 33 as exceptions; owner decides D6 |
| C-029 | MERGE=union of V1, V2, V3 lists | 60 | Merge the decision lists; each name stays in the log |
| C-030 | MERGE=V1/V2 Sonnet + V3 not-Opus | 70 | Sonnet recommended, pending a role smoke check (A-019) |
| C-031 | V3 | 90 | Only V3 designs for installed agents outside a ccsession workspace |
| C-032 | MERGE=V1/V3 boundary, canary moved to 916 | 65 | Fixes X-014 and keeps "916 starts after the widening merges" |
| C-033 | V2 | 85 | The Agent schema is closed; 915's promise is met by other routes |
| C-034 | V2 | 85 | Keep gateway dispatch apart from reflect's alias-only validation |
| X-001 | V2 | 85 | Owner approval before widening the policy test |
| X-002 | V3 | 85 | Computed list beats a new catalog; V2 agrees |
| X-003 | MERGE=V3 FR-004 as a separate issue + V1 NFR-002 for 915 | 70 | Proxy change as its own issue; 915 does not wait on it |
| X-004 | V1/V2 | 85 | A listing is not proof; one smoke call is |
| X-005 | V2 | 60 | Seed brief says unserved stops; observed substitution stops new scoring |
| X-006 | V2 | 85 | A judge pilot cannot decide agent roles; drop V3 FR-061 |
| X-007 | V3 | 70 | Opus agents move after owner decision D2 and smoke checks |
| X-008 | MERGE=V2 | 60 | Record exceptions explicitly and revise the all-agents target |
| X-009 | V2 | 85 | Only three alias variables exist (codebase-context.md line 55) |
| X-010 | V3 | 90 | V1's 2 percent claim is wrong; V3 and V2 arithmetic is right |
| X-011 | MERGE=V2 cap + wait-until-park-end rule | 65 | Park lasts 5 to 60 minutes; an immediate rerun meets the same park |
| X-012 | V2 | 80 | Make the change to check 4 explicit, as N6 needs it |
| X-013 | V3 (fixed) | 85 | Seed `OWNER_APPROVED_OPUS` with the two agents until D2 |
| X-014 | V3 (fixed) | 80 | Move the canary wholly into 916 |
| X-015 | V1/V2 | 85 | Real exposure is route (b) env remaps; V3's frontmatter test is wrong |
| X-016 | V2 | 85 | The TIER line is the proxy's choice, not backend confirmation |



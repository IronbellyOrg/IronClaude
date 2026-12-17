---
round: 1
advocate: 1
variant: V1 (sonnet, architect persona)
files_checked: variant-1, variant-2, variant-3, diff-analysis.md, enrichment/failover-research.md, enrichment/codebase-context.md, enrichment/agent-call-probe.md
extra_checks_made: grep of E-TIER-UNAVAILABLE under src (9 hits, 4 Markdown files, no Python); read of src/superclaude/cli/pipeline/process.py build_env (lines 168-183)
---

# Round 1, advocate 1 (V1, architect)

Sections are appended below one at a time.

## 1. Position summary

V1 is the strongest base for the long-run structure (one resolver, one route field, one place to change a model, tests that police the tests), but it needs fixes: it adds a third model list, widens the policy test before the owner decides, and has an arithmetic error. The best result is a MERGE: V1's single resolver with a route field and mutation tests, V3's computed id list and edge-case table, and V2's evidence honesty, stop-on-substitution rule and owner-first ordering.

## 2. Steelman of the opposing variants

### Steelman of V2 (haiku, refactorer)

The strongest version of V2: the repo already has what the pilot needs. `ClaudeProcess` adds `--model <id>` when set (process.py:163-164) and copies the parent environment (process.py:178, `os.environ.copy()`), so route (d) needs no new launcher, no new registry and no new file format. V2 says "do not maintain a third list of model spellings" (FR-010) and ties every id to ccsession's model data. It is the only variant that:
- sequences owner approval before the policy test widens ("Obtain owner policy approval, then add narrow policy-test acceptance", migration step 4);
- says plainly that the served-model line is an early-slice reading and the forwarding line is "the proxy's choice, not independent backend confirmation" (section 1), which matches failover-research.md (d) lines 57-58;
- makes substitution stop the pilot with E-TIER-UNAVAILABLE (FR-019, FR-020), which is the seed brief's stop rule;
- gates the pilot on a runnable Decide judge ("block the pilot if absent", FR-022), which fits the memory note that Decide has no issue yet;
- adds FR-034, call-level overrides defeat frontmatter ids (codebase-context.md section 6 line 105 backs this);
- keeps reflect's launch contract separate (FR-026; panel.py:153 rejects anything but sonnet, opus, haiku, codebase-context.md section 5).
What it gets right overall: smallest diff, smallest blast radius, and honest about what is unproven.

### Steelman of V3 (sonnet, QA)

The strongest version of V3: a requirement that cannot be tested is not a requirement. Every FR has an "Accept:" line, the edge-case table (2.4) catches real traps (collision suffix `-2`, `[1m]` in frontmatter, lowercased `Qwen3.8-max`, empty value), and the maintained id list is computed from `review-tiers.default.json` through `gateway_alias` (models.py:336) instead of hand-typed (FR-010), which is the right answer to the "two lists already exist" problem. V3 alone raises the point that installed agents "run in OTHER projects" where a gateway id stops with E-TIER-UNAVAILABLE (6.2), matching the project CLAUDE.md. FR-052 (adopt a route only after a pass with a NAMED id, since only tier ids have precedent) is a sound guard. The stub-gateway test inventory (section 8) reuses the existing `shim` fixture, so it is cheap. What it gets right overall: it is the only spec a CI job could actually enforce.

## 3. Strengths claimed (V1)

1. One entry point for every caller. Resolver verbs `resolve`, `check`, `record` plus a Python function (V1 section 1, P2; FR-013, FR-014). Evidence it is needed: E-TIER-UNAVAILABLE exists today only as prose. A grep under `src` finds 9 hits in 4 Markdown files (sc-issue-protocol SKILL.md, refs/claim.md, refs/create.md, refs/tiers.md) and none in Python. V2 and V3 both say "stop with E-TIER-UNAVAILABLE" but only V1 names the single place that code would live. Without it each skill re-implements the stop.
2. Extension point that costs one value. FR-020 `route` in `alias | proc | agentfile | env`, NFR-007 "a route can be removed by deleting one handler and one enum value". The route table is genuinely unsettled (named id unverified on b, c, d, e per V1 section 6.1 and agent-call-probe.md "Not tested"), so a design that lets the winner change without a rewrite is the right shape. V2 and V3 pick (d) and name fallbacks but give no seam.
3. Reversible steps with a stated revert. V1 3.4 and NFR-003, FR-007 (steps 1 to 3 touch no agent, command or skill file). Matches the project's small-PR style.
4. Tests that police the tests. N8 (a fixture with a dated id, an unlisted named id and an Opus default must each fail) and N7 (every one of the 50 agents has a role entry, so the map cannot rot). Neither V2 nor V3 guards its own new checks against going silently green.
5. Never-Opus as a mechanical check (N5, `eval_only`). The owner rule is standing (memory: never default to Opus). V1 and V3 turn it into a test; V2 has prose only. (N5 has a gap, see A-018 below, which I fix.)
6. Worked fallback for Sonnet 5.5 (V1 2.2): best tier by list position is tier1b (position 0 vs position 1 in tier1a, codebase-context.md section 5), so fallbacks are gpt-6.1-sol then muse-wonder-full-1.0, not Opus. Only V1 did this calculation; it matters for the never-Opus rule and is confirmed by the tier lists.
7. Option R (V1 8.3): role map plus render at `superclaude install`. It is the only design that lets the installed copy carry an id while `src` keeps passing the unchanged policy test, and it is the only design that can solve V3's outside-ccsession risk structurally (the installer can render an alias where no gateway exists). This is unproven (render step not built, UNVERIFIED that the installer can detect the gateway), so I claim it as a candidate, not a fact.
8. Honest evidence marks (PROVEN, CITED, UNVERIFIED) with each UNVERIFIED tied to a test T1 to T8 or an owner question. V3's consolidated list is as good, V2's is less tied to tests.
9. Test order T7, T1, T4, T2, T3, T5, T8, T6 with a gate ("do not go on if T2 and T4 both fail"). Cheap-first and fail-early; V3 runs route tests manually with no gate.

## 4. Weaknesses identified in the other variants

### V2 (haiku, refactorer)

1. No seam for changing a model later. FR-033 migrates by editing frontmatter in 17 plus batches, so every later model change is a many-file edit again (V1 8.3 Option S cost). V2 does not weigh this against a role map.
2. Bundled requirements are hard to check (diff S-003). FR-019 holds listing, smoke, substitution and timeout; FR-023 holds run count, smoke, budget caveat and replacement cap. A reviewer cannot mark one half done.
3. No per-item acceptance and almost no test names (S-002, S-005); route tests are one-liners in a table. Acceptance is one closing paragraph that "does not claim those gates have run".
4. "Reuse ccsession's maintained model data" (FR-010) does not say how the policy test reads it. Two lists already exist (proxy reads `ccsession-models.json`, engine reads `review-tiers.default.json`, X-002) and V2 does not say which wins; V3's computed list answers that and V2 does not.
5. The judge-only pilot (4 configs, 12 attempts) cannot show interaction between roles and has no homogeneous cell, so it cannot separate "model is weak at judging" from "model is weak generally". (This is a scope choice; I rate it a moderate weakness, not a flaw. It is cheaper and I concede it on cost.)
6. No guard for the never-Opus rule except prose (C-015), and the tier1a reach (A-018) is mentioned only in passing.

### V3 (sonnet, QA)

1. X-001: V3 lists D1 ("Without this the policy change (FR-010) has no mandate") but 6.3 step 1 widens the test first. Its own sentence contradicts its own order.
2. X-004: FR-020 and NFR-004 call a listing-only preflight `SERVED` with zero model calls. failover-research.md (b) says an id in a usable tier is silently answered by a sibling, and `/v1/models` is the upstream list renamed, so a listed id can still be down or substituted. The label overclaims. V1 4.2 point 3 ("the only signal that proves what actually answers") and V2 FR-019 both avoid this.
3. X-006 and U-026: FR-061 "no agent moves to an id before its role has a result" can never be met, since the pilot varies only the judge and none of the 17 agents is a Decide role.
4. X-013: the Opus allow set is "empty by default" in FR-016 and "seeded with the two known opus agents" in 2.6. An empty set fails today on `auggie-reviewer` and `eval-suite-author` (codebase-context.md section 1).
5. X-008 and C-028: "The 33 no-model agents: no change" contradicts the seed brief's goal that all agents name ids, with no owner question asked about it. V1 D6 and V2 FR-035 both raise it.
6. Route tests use `claude-gw-glm-5.3` while the pilot models are Wonder, Sol, Ember and Sonnet 5.5 (C-006, A-002). A glm pass says nothing about the four. (V1 shares this fault; see Concessions.)
7. A shared proxy log is the join (FR-003) and the only mitigation is "run alone"; there is no isolation test like V1's T8. AMBIGUOUS rows are marked, but no way to avoid them is given.
8. Several new test paths are proposals for folders that may not exist (`tests/evals/`), flagged UNVERIFIED by V3 itself.

## 5. Concessions and real weaknesses of V1

1. X-002, third list: V1 adds `model-catalog.json` and copies `expected_fallback` out of `ccsession-models.json` (FR-001). Two lists already exist; V1 makes three. V3's computed list (FR-010) and V2's "do not maintain a third list" are better. I concede C-010 and X-002. What survives of V1: the extra fields (`eval_only`, `checked_on`) can be computed or kept in a tiny overlay file, not a full catalog.
2. X-001, ordering: V1 3.4 step 2 widens check 1 before the owner decides D1 (step 6). FR-025 only gates 916 batches. Wrong. The widening must wait for D1; only the additive steps (tests that change nothing, parser, resolver) may go first.
3. X-010, arithmetic: V1 5.3 says the plan "is about 2 percent of the first" (the 39-run, 1,170-call pilot). The real ratio is 744 / 1,170 = 64 percent by calls and 24 / 39 = 62 percent by runs. The 2 percent is wrong; the comparison with 13^5 = 371,293 is fine (744 is about 0.2 percent of it). I withdraw the 2 percent sentence.
4. X-009, route (b) fourth slot: V1 says "three slots (four with `fable`)". codebase-context.md section 4 and reflect/runner.py:41-43 show only the OPUS, SONNET, HAIKU variables. V2 (two aliases, opus unused) is right.
5. X-016: V1 FR-004 counts `TIER ... answered` as served evidence. failover-research.md (d) lines 58 and 57 show that line is the proxy's own record, and only `RESPONSE backend served model=` comes from the backend. Only the second line counts. V2 is right.
6. A-002 and C-006: V1 T1 to T5 use `claude-gw-glm-5.3`. Only T1 should (it repeats the probe's own id); T2 to T5 should use a pilot id. V2 is right.
7. A-018: V1 N5 checks the catalog family `opus`; `claude-gw-tier1a` and the alias `opus` reach Opus 5.5 with no "opus" in the id (ccsession lines 1115, tier list in review-tiers.default.json). V1's own D3 says so, then N5 does not catch it. Fix below.
8. A-016: the default-panel cell P (and V3's C2) assumes five roles can take three seats (t5a fixed, t5b and t5c random, `distinct_across_slots`, `apply_to: ["first"]`, codebase-context.md section 5). Nobody defined the mapping. Drop cell P until defined, which makes V1 7 cells and 21 runs.
9. X-003: NFR-002 "no proxy change" is too firm; V2's fallback "add request correlation in the existing proxy" is the right escape if T8 fails. Keep NFR-002 as the default only.
10. X-005 and U-005: V1's "production mode warning" for substitution conflicts with the seed brief's stop rule. For evals I take V2's stop. Production behaviour is an owner question (V3 D4).
11. C-031: V1 never discusses installed agents in other projects. V3 is right that this is a High risk.
12. Size: three artifacts plus a record format is more than the first eval needs. By V1's own P5 (build only what the first eval needs) the role map for 33 `inherit` agents (N7) is speculative until the owner answers D6. I now treat it as deferred.
13. Judge-only (V2) is cheaper and does not need the unbuilt default-panel mapping or a homogeneous Decide path; I concede C-008 for the first pilot.
14. Option R is unbuilt and its premise (the installer can tell whether a gateway exists) is UNVERIFIED. It is a candidate for later, not a first move.

What I do not concede: a single resolver with a `route` field (strength 1 and 2), the T-gate order, N8, and the point that "stop with E-TIER-UNAVAILABLE" needs one code home because today it is prose only.

## 6. Shared assumption responses (every A-NNN)

- A-001: QUALIFY. Holds only after T4 passes with a named id (not glm-only), and only if the process keeps the role's prompt and tool limits (V2 FR-025: a process is not a subagent).
- A-002: REJECT. A pass with `claude-gw-glm-5.3` proves nothing about Wonder, Sol, Ember or Sonnet 5.5 (each has its own effort and tool quirks, failover-research.md (b)); use a pilot id in T2 to T5, keep glm only for the T1 enum recheck.
- A-003: ACCEPT. process.py:178 builds the child env from `os.environ.copy()`, so a child of a ccsession session sees the same base URL and sits behind the same proxy; qualify only that `env_vars` overrides and a launcher outside ccsession would break this.
- A-004: QUALIFY. True only for a sequential run on its own proxy port and log (T8) or when the slice is checked for foreign served models; otherwise mark the cell AMBIGUOUS (V3 FR-003) and stop scoring (V2 FR-009).
- A-005: QUALIFY. The log has second resolution (failover-research.md (d) line 61); one cell per window with a gap, or better a dedicated log per cell, and the parser must compare parsed timestamps, not strings.
- A-006: QUALIFY. The log rotates at 5 MB to `proxy.log.1` (same section); a dedicated log file per cell avoids it, otherwise the parser reads both files and flags a gap.
- A-007: QUALIFY. Sanitized gateway names map through `gateway_alias`; for native ids such as `claude-sonnet-5-5` the reported form is unknown, so the canned-line unit test (T7) needs a native case, and an unmappable name is `UNKNOWN`, never `SERVED`.
- A-008: ACCEPT. A missing `served model=` line (none is written if the first 8192 bytes hold no `model` field) means UNKNOWN, and an UNKNOWN row is INVALID and not scored.
- A-009: QUALIFY. Allowed only after T2 passes with a named id and its negative control (an id that is not served must error); until then the three tier-id pins are the only precedent.
- A-010: QUALIFY. True only when no caller passes a per-call model and `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` is unset (codebase-context.md section 6 line 105); adopt V2 FR-034, an override inventory before each 916 batch.
- A-011: ACCEPT. Required; the owner confirms before any change to the policy test (see A-012).
- A-012: ACCEPT as a requirement, and I admit V1 breaks it (X-001). Fix: V1 step 2 (widen check 1, narrow check 2) moves behind D1; additive steps stay first.
- A-013: QUALIFY. Real risk (CLAUDE.md: installed primitives "run in OTHER projects"; tiers.md stops a pin with E-TIER-UNAVAILABLE); add V3 FR-060 (each gateway-id agent states its outside behaviour) and evaluate Option R for rendering an alias where there is no gateway.
- A-014: QUALIFY. 30 calls per run is a floor, not measured; retries, failover and effort reruns add calls (V2: measure before spending); state the plan as a budget with a measured recount after the first cell.
- A-015: REJECT. No runnable Decide path is established (memory: Decide is a required module, no GitHub issue yet); add V2's gate "block the pilot if the judge role is not wired" and do not build Decide under 915.
- A-016: REJECT. Five roles cannot take three seats without a defined mapping (t5b and t5c random, `distinct_across_slots`); drop the panel cell until the mapping is written.
- A-017: ACCEPT. T6 (or V2's smoke) settles whether muse-ember-1.0 is in a usable tier; if not, the plan recomputes to 3 models (V3 stop rule).
- A-018: REJECT. Opus is reachable with no "opus" in the id: alias `opus` maps to `claude-gw-tier1a[1m]` whose first model is claude-opus-5-5. N5 must be computed from the tier file: any role that resolves to a tier listing an Opus-family model, including `claude-gw-tier1a` and the `opus` alias, needs an explicit owner approval entry.
- A-019: QUALIFY. Moving the two opus agents to a Sonnet-class model is the cost-safe default, but quality is not evaluated; make it a recommendation with a one-call role smoke check and an owner decision, not a decided fact.
- A-020: REJECT. The precondition is false: grep of `src` finds E-TIER-UNAVAILABLE in 9 places in 4 Markdown files and in no Python. Require a code path: the resolver `check` verb prints the fixed message and exits non-zero, and skills call it.

## 7. Point positions

All A-NNN points are answered in section 6. MERGE entries name the combination.

| point id | preferred approach | confidence | one-line reason |
|---|---|---|---|
| S-001 | MERGE: V1 evidence marks + V3 glossary | 60 | Marks tied to tests plus plain-word definitions of alias, tier, named, native |
| S-002 | V3 (Accept lines), fix numbering gaps | 75 | Per-item acceptance is checkable; gaps in numbering are cosmetic |
| S-003 | MERGE: V1 + V3 one rule per FR | 75 | V2 bundles rules (FR-019, FR-023) so partial completion cannot be marked |
| S-004 | MERGE: V3 computed list + V1 thin resolver, role map deferred | 70 | Avoids a third list yet keeps one code home for the stop rule |
| S-005 | MERGE: V1 T-gate order + V3 test inventory | 70 | Cheap-first gate plus named offline tests that reuse the shim fixture |
| S-006 | MERGE: one vocabulary (SERVED, SUBSTITUTED, UNSERVED, NO_ACCESS, UNKNOWN) with a crosswalk to row statuses | 65 | Three vocabularies with no crosswalk will fail integration |
| S-007 | MERGE: V1 marks + V3 consolidated unknown list | 60 | Each unknown gets a test or an owner question, plus one list |
| S-008 | V1 | 65 | Explicit "not built yet" list guards scope; V2 adds the Decide boundary |
| S-009 | MERGE: V1 split table + V3 "done when" | 60 | Dependency sentence and done criteria both needed |
| C-001 | MERGE: (d) via ClaudeProcess, V2 wording | 95 | All agree; process.py:163-164 and build_env reuse |
| C-002 | MERGE: V1 order (c then e for uniform) + V2 no auto fallback after availability failure | 70 | Order is useful; silent route switching after a failure would hide substitution |
| C-003 | V2 | 85 | Only three alias variables exist; V1's fourth slot has no support (X-009) |
| C-004 | V1 | 75 | One-line recheck with `claude --version` recorded; V3 snapshot test has no known way to read the schema |
| C-005 | MERGE: static ids first (V2, V3), Option R after D2 and T2 | 60 | Static has precedent in three pins; R is unbuilt but removes many-file edits later |
| C-006 | V2 | 85 | Test with a pilot id; glm tells nothing about the four models |
| C-007 | MERGE: same four models in all three | 90 | Full agreement, Opus excluded, Ember access settled by smoke |
| C-008 | V2: judge swap with Sonnet baseline first | 65 | Panel cell not runnable (A-016); homogeneous cell can follow once Decide is wired |
| C-009 | MERGE: V2 conditional count + V3 plan-size guard | 70 | Measure real calls first; refuse plans over 30 runs without owner flag |
| C-010 | V3 | 80 | Computed list through `gateway_alias`; no third list |
| C-011 | MERGE: V3 rule (alias, inherit, pin, listed id; reject `[1m]`, empty) + V1 keep pin check | 70 | Strict and testable; takes effect only after D1 |
| C-012 | V3 | 70 | Agent file may hold a tier id only on its model line; body mentions still fail |
| C-013 | V2 | 70 | Make the change to check 4 explicit so catalog-listed native ids pass (X-012) |
| C-014 | MERGE: V3 DATED_ID regex + V1 D4 owner question | 75 | Eight-digit date test passes `claude-sonnet-5-5`, fails dated ids |
| C-015 | MERGE: V1 N5 + V3 deny set, computed from the tier file to cover tier1a | 75 | Mechanical check must not miss `claude-gw-tier1a` (A-018) |
| C-016 | MERGE: V1 N2, N4, N8 + V3 fallback-drift test + V2 negative fixtures | 70 | Union is small and each guards a different failure |
| C-017 | V3 | 75 | Reviews all eleven policy tests with what breaks and what does not |
| C-018 | MERGE: V1 additive steps first, V2 owner approval before widening | 75 | Fixes X-001 without losing early no-risk work |
| C-019 | V3 | 65 | Canary first, opus agents after the decision; V1 batch A first is unnecessary risk |
| C-020 | V1 | 70 | One function plus CLI verb; V2 and V3 agree on one place, V1 gives it a name |
| C-021 | V1 | 80 | Listing plus one smoke call; V3 listing alone cannot prove served (X-004) |
| C-022 | V2 for evals; production behaviour left to owner (V3 D4) | 70 | Seed brief says stop; V1 production warning is unapproved |
| C-023 | MERGE: V1 record fields + V2 "unknown is never filled with the request value" | 70 | Richest record with the safest rule for missing data |
| C-024 | MERGE: V1 dedicated proxy (T8) + V2 stop scoring and add correlation if T8 fails + V3 AMBIGUOUS flag | 75 | Isolation first, correlation as the escape, ambiguity marked |
| C-025 | V2 | 85 | Only the `served model=` line is backend evidence (X-016) |
| C-026 | V2 | 70 | Two-replacement cap and separate counts; V1 stop rule as the trigger to stop |
| C-027 | MERGE: V3 effort constant and rows + V1 smoke calls | 65 | Both catch quirks before scoring |
| C-028 | MERGE: V2 inventory of 50 with recorded exceptions + V1 role-map `inherit` rows | 75 | 33 agents must be an explicit owner outcome, not silent no-change |
| C-029 | MERGE: union of the three lists | 80 | Each variant found a distinct decision (non-ccsession use, 50 or 17, failover in production) |
| C-030 | V2 | 70 | Verified Sonnet option pending owner approval and a role smoke check |
| C-031 | V3 | 85 | Installed agents run in other projects; add FR-060 and test Option R as a fix |
| C-032 | MERGE: V1 table + V3 done criteria | 65 | Clear dependency and measurable completion |
| C-033 | MERGE: V1 re-scope text + V2 "does not promise a schema change" | 80 | All say route (a) is closed; promise delivered through other routes |
| C-034 | V2 | 80 | Keep gateway dispatch apart from reflect's alias-only launch validation |
| X-001 | V2 | 90 | Owner approval before widening the policy test |
| X-002 | V3 | 80 | Computed list, with a drift check against `ccsession-models.json` |
| X-003 | MERGE: no proxy change by default (V1), correlation if isolation fails (V2), REQUEST line as a separate issue (V3) | 70 | Escalate in that order |
| X-004 | V1 (also V2) | 85 | Only a call proves what answers; a list is not proof |
| X-005 | V2 | 70 | Evals stop on substitution as the seed brief requires |
| X-006 | V2 | 85 | A judge pilot cannot pick models for 17 other agents; drop V3 FR-061 |
| X-007 | V3 | 65 | Opus agents migrate after the owner decision and smoke check |
| X-008 | MERGE: V2 FR-035 (record exceptions, revise the target openly) + owner question | 75 | Seed goal is all agents; silent no-change is not allowed |
| X-009 | V2 | 85 | Two aliases used, opus unused by rule |
| X-010 | V3 | 90 | Correct arithmetic and no false ratio; V1's 2 percent is wrong |
| X-011 | MERGE: V2 replacement cap + V1 record of parks + a wait-until-park-end rule | 60 | Immediate rerun meets the same park (5 to 60 minutes) and is substituted again |
| X-012 | V2 | 80 | Check 4 must change explicitly or it fails the id the catalog allows |
| X-013 | V3 (seeded set) | 85 | An empty set fails today on the two opus agents |
| X-014 | V1 | 75 | 915 touches no agent file (FR-007); the canary belongs to 916 |
| X-015 | MERGE: V3 test reframed to route (b) env remaps | 60 | `count_model_aliases` counts env variables, not frontmatter |
| X-016 | V2 | 85 | `TIER ... answered` is the proxy's own record, not backend evidence |

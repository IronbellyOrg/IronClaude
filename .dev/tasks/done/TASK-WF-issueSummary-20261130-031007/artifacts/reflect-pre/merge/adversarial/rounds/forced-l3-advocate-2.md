# Forced Round L3: Variant 2 Advocate

## Proposed L3 issues

| ID | L3 issue (one sentence) | Derived from (diff point IDs) | Which card handled it best (V1/V2/V3/EQUAL/NONE) | Is it a plan defect? Grade (Blocking/Medium/Note/Not a defect) with rule basis | Evidence (file:line) |
|---|---|---|---|---|---|
| L3-V2-1 | Between merge and the owner-filed Coder change, the two new IDs are "maintained" at test time but have no tier failover at run time. The test-time guard builds `NAMED_IDS` from the packaged review tiers. At run time, failover state is built from the deployed env slots, which still hold the old IDs. So `claude-gw-glm-5.4` and `claude-gw-qwen4-max` pass the policy guard, yet in tier mode they route with no failover and get the no-tier window rule. | C-016, C-017, A-010, A-013, A-012; plan Constraint C4 | NONE (V3 comes closest: it names "false deployed-slot claims" as the main risk, V3:42) | **Note**, form. Correcting the plan text changes no decision, behaviour or acceptance check. The source accepts the interim state (source.md:53), and the general rule is already documented (MODEL-TIERS.md:39-41). No agent file pins either ID today. The fix is one sentence in the record or docs. | Test-time guard: `NAMED_IDS` from review-tiers.default.json via `assign_aliases` (tests/skills/test_model_alias_policy.py:54-70). Run-time tiers: `tier_access(data, tenv)` env-derived (local-gateway-alias-proxy.py:228-233). `named_fallback` returns None when no tier holds the model (:443-451). Every gateway model still gets an alias, so routing works (:330-347). "A model in no allowed tier reaches ordinary forwarding with no local tier fallback" (MODEL-TIERS.md:39-41). A no-tier `--model` window is 1M only if on `one_million_context`, else 200K (README.md:650). Coder defaults "still name the old models" (source.md:53). Plan: AC1 "explicit Coder deployment coordination" (plan:54); AC2 "direct-response versus agent-file/backend-attribution limits" (plan:55). |
| L3-V2-2 | Version precedence works like a small state machine with two silent fallbacks. A bundle that fails `validate()` is dropped without an error, so `load()` falls back to the cache. An equal-version cache beats the bundle. So an invalid or equal-version bundle would leave the old IDs live with no error. | C-013, A-004, A-005, A-006; plan Task 1 version/cache mechanics | V1 (V1:23,33), the only card that traced `load()` and named `_fetch` | **Not a defect**, none. Both fallbacks are guarded by tests the plan already requires. Plan:37-38 require that the newer bundle beats a predecessor-version cache. That test fails if the bundle is invalid (cache wins) or not strictly newer (cache wins the tie). An existing test asserts the bundled file validates, and plan:39 runs it. | `_read` returns None for invalid data (models.py:217-224). `load()` puts the cache first, then the bundle, then takes `max` with first-wins ties (:233-244), and falls back to `_MINIMAL` only when neither exists (:242-243). `validate()` checks the ID and label guards (`_ID` :65, `_LABEL` :67; checks :147-214). `_fetch` refuses a copy older than the cache (:283-287). Existing guards: `assert models.validate(data) == ""` on BUNDLED (tests/unit/test_ccsession_tiers.py:328-330) and the precedence pattern (:315-325). Plan: "Advance the bundled model-data version above `2026-11-11.1`" (plan:29); targeted run includes tests/unit/test_ccsession_tiers.py (plan:39). |
| L3-V2-3 | Picker aliases depend on order and on collisions. Two models whose names sanitize to the same alias get `-2`, `-3` suffixes in first-seen order, with tier models named first. An in-place swap therefore keeps the "aliases preserved" invariant only if no new ID collides with another gateway model's alias. | C-016, C-020, A-013 | V1 (exact-ID and casing check, V1:22; alias-policy lines, V1:25) | **Not a defect**, none. The old and new names sanitize differently: `glm-5.3` and `glm-5.4` give different aliases, and so do `qwen3.8-max` and `qwen4-max`. The raw catalog lists the old and new Qwen side by side without clash. AC1 requires aliases to be preserved, and AC3 requires alias coverage through the targeted run. Residual: the full 89-entry catalog is not in the repo, so an exotic collision there is UNVERIFIED. It could only suffix a non-tier model, because tier models are named first. | `gateway_alias` lowercases and replaces non-alphanumerics with "-" (models.py:336-338). `assign_aliases` adds collision suffixes in order (:361-378). Tier models are named first, "so their picker ids never depend on the gateway's list order" (local-gateway-alias-proxy.py:342-346). The catalog contains `glm-5.4`, `qwen4-max` and old `Qwen3.8-max` (source.md:38; gateway-observations.json:8-10). Plan: "aliases ... are preserved" (plan:36); "aliases/curation with both old and new catalog IDs" (plan:38). |

## Argument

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

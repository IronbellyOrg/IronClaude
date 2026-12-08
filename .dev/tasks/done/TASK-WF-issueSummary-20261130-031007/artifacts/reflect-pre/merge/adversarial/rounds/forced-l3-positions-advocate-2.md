# Forced Round L3 Positions: Variant 2 Advocate

## Positions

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

## Argument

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

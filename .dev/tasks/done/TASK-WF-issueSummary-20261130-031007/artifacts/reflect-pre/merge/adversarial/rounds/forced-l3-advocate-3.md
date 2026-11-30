# Forced Round L3: Variant 3 Advocate

## Proposed L3 issues

| ID | L3 issue (one sentence) | Derived from (diff point IDs) | Which card handled it best | Is it a plan defect? Grade with rule basis | Evidence (file:line) |
|---|---|---|---|---|---|
| L3-V3-1 | Between this merge and the owner-filed Coder change, the package names `glm-5.4`/`qwen4-max` while the deployed env slots still hold the old IDs; that breaks the rule "a maintained named ID belongs to a deployed tier", so named requests for the new IDs get no tier failover and the 1M fallback window, while the planned tests check only the package's internal consistency and cannot see the mismatch. | A-010, A-011, C-016, C-017, X-003 (MF-03) | V3, partially: it alone made the package-versus-deployed split the main risk (V3:13, V3:42) and checked the NAMED_IDS source and agent consumers (V3:28, V3:30). No card traced the runtime state during the gap. | Note (form). Source.md:47,53 accept the gap (A-010), the behaviour is existing and documented (MODEL-TIERS.md:37-42), and no current consumer names the new IDs. AC1 "explicit Coder deployment coordination" (plan:54) and AC2's attribution limits (plan:55) carry it. Smallest fix: one line in `model-tier-check.json` describing the interim routing and window. | `named_fallback` looks for the requested model only among the env-slot tiers (local-gateway-alias-proxy.py:440-451, tiers from :228-233). If none is found the request is plainly forwarded (:706-711; README.md:657-658). `model_window` uses a slot window when an env slot holds the model (models.py:737-742), else the 1M list (:743-744). NAMED_IDS is built from the packaged review tiers only (tests/skills/test_model_alias_policy.py:54-70). The cross-data test checks slot counts, not members (tests/review/test_review_panel_live7.py:94-100). Tiers take effect only in the Coder env (MODEL-TIERS.md:11-14). The review panel picks "gateway" from `T3Model01` (src/superclaude/cli/review/panel.py:512) but resolves seats from the packaged lists (:533-540). |
| L3-V3-2 | The cache/version guard holds only while the bundled version is strictly above every copy the cache can receive. `_fetch` writes the cache from `CCSESSION_MODELS_URL` or `DEFAULT_URL` (master) and refuses only copies older than the *cache*, never ones older than the bundle; `load()` breaks ties in favour of the cache. | C-013, A-004, A-005, A-006 (MF-08) | V1: it traced `load()` and named the remote boundary (V1:23, V1:33). | Not a defect (none). Before release, master holds 2026-11-11.1 (ccsession-models.json:3), below any bump the plan requires (plan:29), so the bundle wins. After release, master equals the bundle, so the cache wins the tie with identical content. AC2 (plan:37) tests the strict-greater move from the predecessor cache. Equal-version masking can return only if a later change edits the data without bumping the version, which is outside this plan. | load() cache-first max (models.py:233-244); `_version_key` (:227-230); fetch URL (:303; README.md:830); DEFAULT_URL master (:59-61); rollback guard (:284); cache write (:288-293). |

## Argument

### Steelman of the other cards' handling

- **V1 is the strongest card at the state level on the cache.** It traced the version state machine: `load()` adds the cache before the bundle and takes `max`, so an equal-version cache wins (V1:23; models.py:233-244). It is also the only card that named the boundary the local test does not cover, the remote `_fetch` path (V1:33; models.py:260). Its agent-consumer check, "Old-ID aliases have no agent-frontmatter consumers; workers pin tiers" (V1:25), is the fact that keeps L3-V3-1 at Note: today no agent file names a GLM or Qwen ID, so nothing routes through the gap. The V1 and V2 advocates' Round 2 traces of the error-state transitions are also genuine L3 work, and correct:
  - a 400 that matches neither text-matched case is returned to the caller (local-gateway-alias-proxy.py:938, :973);
  - only a backup moves on when a request is too large (:955-960).
- **V2 is honest about scope.** It checked "stable environment slots" and "cache-version advancement" (V2:22) and declared runtime and deployment state out of scope (V2:31). For a pre-execution plan review that is defensible: the plan forbids routing changes (C1, plan:18) and deployed claims (C4, plan:21), so runtime state between merge and deployment is mostly not the executor's to change.

### L3-V3-1: the package/deployed transition state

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

### L3-V3-2: the cache/version guard

- The guard holds if the bundled version stays strictly above every copy the cache can receive. Only `_fetch` writes the cache (models.py:288-293), from `CCSESSION_MODELS_URL` or `DEFAULT_URL` (:303; README.md:830). DEFAULT_URL is master (:59-61), and `_fetch`'s rollback check compares only with the cache (:284).
- The states:
  - Before release, master holds 2026-11-11.1 (ccsession-models.json:3 at HEAD), so the bundle bump required by plan:29 wins in `load()` (models.py:233-244).
  - After release, master equals the bundle, so the cache wins the tie with identical bytes.
  - `_version_key` alternates text and digit runs (:227-230), so any later date or `.N` suffix compares cleanly. AC2 (plan:37) tests the predecessor-to-new transition.
- Not a defect. The only failure path is a later edit that keeps the version, which is outside this plan. V1 handled this best (C-013).

### Net

The L3 pass adds no Blocking or Medium finding. It confirms MF-03's Medium on state grounds, because the Coder proposal's contents decide whether the transition ends correctly. It adds one optional record-wording Note (L3-V3-1). It finds the cache guard sound (L3-V3-2, not a defect). The merged grade stays 0 Blocking, 2 Medium (MF-02, MF-03). L3-V3-1 joins the other record-wording Notes.

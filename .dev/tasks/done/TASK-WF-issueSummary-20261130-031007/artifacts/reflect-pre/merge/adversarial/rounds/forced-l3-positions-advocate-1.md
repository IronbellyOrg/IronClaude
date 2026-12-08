# Forced Round L3 Positions: Variant 1 Advocate

## Positions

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

## Argument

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

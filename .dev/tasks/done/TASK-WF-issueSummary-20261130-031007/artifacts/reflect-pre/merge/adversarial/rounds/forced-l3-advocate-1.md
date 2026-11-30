# Forced Round L3: Variant 1 Advocate

## Proposed L3 issues

| ID | L3 issue (one sentence) | Derived from (diff point IDs) | Which card handled it best (V1/V2/V3/EQUAL/NONE) | Is it a plan defect? Grade (Blocking/Medium/Note/Not a defect) with rule basis | Evidence (file:line) |
|---|---|---|---|---|---|
| L3-V1-1 | The loader's state machine has three guards the version bump must clear. The new bundled version must pass the `_NAME` validation rule; if it fails, `validate()` rejects the whole bundle and `load()` silently falls back to the old cache or the built-in minimum. It must sort strictly above `2026-11-11.1`, because a tie goes to the cache. `_fetch`'s rollback guard compares a download only with the cache, never with the bundle. | C-013, A-004, A-005, A-006 | V1 | Not a defect (none). The existing `models.validate(BUNDLED) == ""` assertion catches an invalid string. The precedence test the plan requires, "The newer bundled version wins against a valid cache carrying predecessor-version data through the unchanged loader" (plan:37-38), catches a tie or missing bump, provided it uses the real `BUNDLED` (AC2's wording requires that). Cache writes are atomic, so a concurrent read sees one whole file. No decision, behaviour or acceptance check would change. | `_NAME` regex `models.py:66` applied at `:153-154`; `_read` returns None on invalid data `:224`; bundle dropped, fallback `:239-243`; tie to the cache, cache appended first then `max` `:236-244`; rollback guard against the cache only `:283-287`; atomic `mkstemp` and `os.replace` `:288-293`; daemon thread with `join(wait)` `:306-308`; existing guard `tests/unit/test_ccsession_tiers.py:328-330`; existing monkeypatched precedence test `:315-325`; plan:29,37-38 |
| L3-V1-2 | Between merge and the owner-filed Coder change, the package and the deployed slots disagree (A-010). In that window a named launch or request for `glm-5.4` or `qwen4-max` behaves differently from the predecessor's. Its window falls through the slot lookup to the package 1M list (1,000,000, maxima UNVERIFIED), not the 850K/900K slot window the old model got. It has no tier fallback. The alias-policy rule already accepts its `claude-gw-` ID. | A-010, A-011, A-012, C-016, C-017, X-006 | NONE (V3:13,42 come closest but cover false claims in documentation only; V1:25 and V3:28 show that no agent file consumes these IDs today, which is what keeps the effect contained) | Note (form). This follows from source decisions the plan carries. Retaining 1M picker membership comes from `source.md:51` and plan:20,37. Coordination only comes from `source.md:53` and C4 plan:21. Accepting the maintained aliases comes from `source.md:23,40` and plan:38. No production agent migration comes from `source.md:41`. No named decision, behaviour or acceptance check rests on stating it. But `model-tier-check.json` (plan:49) and the "separate desired package contents from old deployed Coder slots" text (plan:47) should name this window, so readers of #916, #924 and #10554 do not mistake package acceptance for deployed support. | Window lookup: slots first, then `one_million_context`, then 200K (`models.py:737-745`); `README.md:650`. Named requests in no allowed tier get plain forwarding with no fallback (`MODEL-TIERS.md:37-42`; `README.md:657-658`). Shim aliases: tier models first, then every gateway model in gateway order (`local-gateway-alias-proxy.py:340-347`; `models.py:361-378`). Policy rule: `NAMED_IDS` comes from the packaged tiers (`tests/skills/test_model_alias_policy.py:54-70`). Deployed Coder slots still old (`source.md:53`). Raw catalog lists both new IDs (`gateway-observations.json:9`). Named-ID follow-up #916 (`.dev/iterations/iteration-3/stories/926.md:41`). UNVERIFIED: whether any of the 89 catalog IDs sanitizes to the same alias, which would make the gap-window alias depend on gateway order (`models.py:338,372-375`). |
| L3-V1-3 | The swap must keep several parallel lists in step: profiles, `picker.show`, `picker.one_million_context` and `display_overrides` in `ccsession-models.json`, and `aliases`, `names`, `classes` and the semver `version` in `review-tiers.default.json`. Missing any one either changes behaviour without an error or trips a validation guard. | C-016, C-020, C-010, C-018, A-013 | V1 (V1:22 lists every one of these locations; V3:16 names the slot-count helper) | Not a defect (none). AC1 (plan:36) names every list. AC3 (plan:38) requires "Runnable focused assertions cover cross-data agreement ... retained windows". The AC4 run (plan:39) runs every existing guard. A missed list therefore fails a mandated check rather than shipping. | Shown models need the gateway to list them (`local-gateway-alias-proxy.py:368-369`). The `[1m]` suffix is decided by `one_million_context` membership; without it Claude Code assumes 200K (`local-gateway-alias-proxy.py:377-381`; `models.py:110`). Display label falls back to `pretty()` (`local-gateway-alias-proxy.py:375-376`). Class-map invariant `ids <= set(classes)` (`tests/review/test_review_panel_reflect_profile.py:59-67`) and `validate_tiers == []` (`:58`). Semver rule (`src/superclaude/cli/review/panel.py:29,265-266`). Slot-count guard and `tier3[0]` pin (`tests/review/test_review_panel_live7.py:94-100`). Old-ID locations `ccsession-models.json:55,63,141-142,149,153,169,177`; `review-tiers.default.json:7-9,20,27`. |

## Argument

### Steelman of the other cards' handling

**Variant 3**

- It covered the tie half of L3-V1-1 accurately and briefly: "models.py:233-244 adds cache first and max returns the first equal item. The version bump addresses equal-version cache precedence" (V3:26).
- It named the cross-data guard most likely to trip in L3-V1-3: `_assert_tiers_match_ccsession_slots` with its `tier3[0] == "glm-5.3"` pin (V3:16; `test_review_panel_live7.py:94-100`).
- It is the only card that framed the package/deployed split as the story's main risk: "avoiding false deployed-slot claims" (V3:42; V3:13). That is the documentation half of L3-V1-2.
- It also checked the only model-specific runtime guards, the text-matched 400 rules (V3:28; `local-gateway-alias-proxy.py:419-426`). Those are the guards A-009 turns on.

**Variant 2**

- It listed "stable environment slots, retained windows, cache-version advancement, maintained-alias tests" among its checks (V2:22). It was the only card to say out loud that "Runtime correctness, deployment changes and backend context limits remain outside this pre-execution review" (V2:31).
- That is an honest boundary. L3-V1-2 sits exactly on it.

### Why Variant 1's handling is best on L3-V1-1 and L3-V1-3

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

### L3-V1-2, the transition window: an honest gap in every card, including V1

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

### Concession

L3-V1-2 is a coverage miss for V1 as much as for the other cards. V1:33 looked at the fetch boundary but not the deployed/package boundary at runtime. V1:24 treated the windows as settled configuration without asking which window a named new ID actually gets before the Coder change.

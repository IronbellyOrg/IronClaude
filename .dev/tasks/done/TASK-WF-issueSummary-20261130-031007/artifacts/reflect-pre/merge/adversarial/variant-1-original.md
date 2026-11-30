# Reflect Reviewer: Deviation Findings

**Reviewer persona:** analyzer
**Grounding root:** /home/coder/workspaces/worktrees/IronClaude/issue-926
**Diff scope:** pre-execution plan versus source

## Deviations
**Verdict: PASS.** Zero blocking, zero Medium, two Notes. Requested class sonnet; backend identity unverified.

| # | Category | Location | What diverged | Evidence | Label |
|---|---|---|---|---|---|
| 1 | No substantive deviation | Task 1 | Note: The source lists the reflect-profile test as live; the plan uses its golden path rather than editing assertions. Its assertions have no old-ID dependence, so correct behavior is unaffected. | tests/review/test_review_panel_reflect_profile.py:57-91; source.md:24; plan:33 | LOW |
| 2 | No substantive deviation | Task 1 AC1 | Note: New display labels are not literal source requirements but follow existing labels and valid label syntax. | src/superclaude/skills/ccsession-tag/ccsession-models.json:59,67,169,177; src/superclaude/cli/review/data/review-tiers.default.json:20 | LOW |

## Adherence summary
- Spec units audited: about 20 source requirements, covering model data, order, version, context, policy and downstream consumers (INF-001..026, 029..035, 039..042 as named in the brief).
- Fully adherent or carried by a Constraint or acceptance criterion: all of them.
- Authorized expansion: 0 | Necessary deviation: 0 | Drift: 0 | Regression: 0

## What I checked and why it holds

- **Exact IDs and casing.** The plan replaces `glm-5.3` with `glm-5.4` and `Qwen3.8-max` with lowercase `qwen4-max`. This matches `source.md:50` and `gateway-observations.json:9-10`. `qwen4-max` passes the `_ID` regex at `models.py:65`. The old IDs occur in profiles, show/large-context lists and display overrides, and review tiers/names/classes; the plan's in-place wording covers each.
- **Cache precedence.** `load()` (`models.py:233-244`) adds cache first then bundle and takes maximum version, so an equal-version cache wins. Advancing above `2026-11-11.1` with the loader unchanged and a predecessor-cache test addresses this. Test version search found no pin except the golden fixture.
- **Configured windows versus maxima.** Plan lines 20 and 37 retain 1,000,000 and external 850K/900K as configuration, leaving maxima UNVERIFIED, no giant probe or external Coder edit.
- **Named-request failover and alias policy.** Maintained IDs derive from packaged tier aliases. New-ID negative cases at test_model_alias_policy.py:312-313 must change when data changes; the plan names this and keeps genuine rejection cases and exact pins. Old-ID aliases have no agent-frontmatter consumers; workers pin tiers.
- **Golden generation.** test_review_panel_reflect_profile.py:75-91 uses `sha256_json(tiers)` and default/live7 anthropic-only resolutions through the same helpers named in the plan; frozen fixtures remain unchanged.
- **Review seats and gateway note.** The plan preserves the #935/#941 note and tier5a/5b/5c seat distinction.
- **No cross-repository claim.** Coder edits are forbidden; only documented coordination is required, consistent with source.md:31,53.
- **Mirror and history.** Canonical/plugin retry references are named. The live description set matches hits; dated decisions, frozen fixtures, legacy fixtures, swarm observations and CHANGELOG stay historical.
- **T1 card challenge.** Mechanical 20/47 measures keyword overlap; semantically carried rows are covered by Constraints/AC. I did not independently re-derive the T1 omission list because the brief supplied only an excerpt. None of the omissions probed was blocking.

## Notes
- I did not inspect the remote fetch path (`_fetch`, `models.py:260+`). I did not check whether a hosted `models.json` could carry a higher version with the old IDs. That is outside this plan's named scope. The plan's loader-precedence test covers only the local cache.
- `tests/unit/test_ccsession_tiers.py` has 56 old-ID hits. The plan says to update "package-dependent" assertions and keep "intentionally historical/synthetic" ones. That is a judgment call for the executor, and the plan's mandated pytest run catches any missed package-dependent case. This is not a defect.
- No implementation diff or post-change tests were assessed. Read-only reviewer response persisted by the parent; requested class sonnet is not a verified backend identity.

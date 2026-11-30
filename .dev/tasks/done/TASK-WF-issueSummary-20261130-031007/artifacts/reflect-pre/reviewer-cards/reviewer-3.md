# Reflect Reviewer: Deviation Findings

**Reviewer persona:** refactorer
**Grounding root:** /home/coder/workspaces/worktrees/IronClaude/issue-926
**Diff scope:** pre-execution plan versus source

## Deviations

**Verdict: PASS (with notes).** Four deviations: zero Blocking, three Medium, one Note. Requested class opus; backend identity unverified.

| # | Category | Location | What diverged | Evidence | Label |
|---|---|---|---|---|---|
| 1 | Drift | Plan line 47, AC1 line 54 | Medium: The source offers two ways to fix retry text: update it or add an explicit date. The plan drops the dating option. Several sentences are both current and dated: retry.md says the deployed first Tier 3 slot now holds glm-5.3; README and MODEL-TIERS cite dated owner decisions. Literal new-pair wording can falsely claim deployed slots already changed or relabel a historical decision. Line 47's separation of desired package contents from deployed slots reduces the risk, so not Blocking. | source.md:21,19,27,53; src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:11-12,76; src/superclaude/skills/ccsession-tag/README.md:629,641; src/superclaude/skills/sc-implement-protocol/refs/retry.md:162; docs/reference/review-panel-live7.md:50 | MEDIUM |
| 2 | Drift | Plan line 47, AC1 line 54 | Medium: Preserving old score/price rows as historical does not spell out their current Status cells. The old pair remains labelled Tier 2/2b/3 in sections 2/3. Page rules also record removals, owner unscored exceptions and tier-change dates. Leaving current status unchanged would contradict section 1 and source current-membership requirements. Strict AC1 would catch it. | src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:98-100,117-118,174-175,180-189,212-214,226,257-259; source.md:19 | MEDIUM |
| 3 | Drift | Plan line 49, AC3 line 56 | Medium: The bare Coder proposal phrase omits its specified contents: slots, short aliases and model order together, unchanged unrelated order/windows, #924 decision 10 sequence. If only slots change, a model absent from CCSESSION_MODEL_ORDER is sorted after listed models and qwen4-max loses the prior picker position. Not Blocking: PR/Coder issue author reads source.md:53 after the executor. | source.md:47,53; src/superclaude/skills/ccsession-tag/README.md:686-688; src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:363-366 | MEDIUM |
| 4 | Drift | Plan line 31 | Note: Existing `_assert_tiers_match_ccsession_slots` and `test_load_prefers_numerically_newer_copy` can be extended rather than making parallel helpers; source already says existing suites. | tests/review/test_review_panel_live7.py:94-100; tests/unit/test_ccsession_tiers.py:315-325; source.md:40 | LOW |

## Adherence summary

- Spec units audited: 28 (INF-008–014, 017–024, 031, 035–038, 040–047).
- Fully adherent: 24.
- Authorized expansion: 0 | Necessary deviation: 0 | Drift: 4 units (INF-008, INF-012, INF-036/045), in rows 1–3, plus the row 4 Note | Regression: 0.

## Clean checks

- Version/cache: models.py:233-244 adds cache first and max returns the first equal item. The version bump addresses equal-version cache precedence.
- Golden: packaged golden has tiers_sha256 and tiers_version, no GLM/Qwen native strings; existing reflect-profile resolver path suffices. Frozen golden is loaded with frozen tier data in test_review_panel_exclusion.py:24,54.
- Routing: text-only/always-thinking handling uses response text, not model IDs (local-gateway-alias-proxy.py:419-426), so no runtime change is needed. No agent uses glm/qwen named picker IDs.
- Mirror: retry.md is the only plugin copy; tests/commands/test_workflow_command.py:204-220 requires byte identity. No ccsession-tag plugin copy exists.
- Alias policy: NAMED_IDS derives from review tiers, so new aliases become accepted automatically; the new-ID negative examples need removal.

## Challenges to T1

- F1 should be a Note, not Medium: gateway-observations.json:30-31 already preserves the prior #915 pilot's no-smoke fact; Task 2 preserves that file byte-for-byte and points the check at it.
- F4 is mostly stale: #922's PR941 is merged at HEAD d42e1b241; #915 work is in done and its attribution text is already present.
- The old-metrics risk also includes old current Status cells, not just misattributing measurements to new names.

## Notes

- Unverified, not graded: MODEL-TIERS.md:67-68 says 850K except Grok, while observations give 900K slot windows in tiers 2b/3. The reviewer did not inspect Coder defaults to settle which source is current.
- Source snapshot relative links to analysis and accuracy point back into the original claim directory, not the package. Source is immutable; copied claim evidence needs an explicit mapping.
- No tests, Coder-default inspection or rows outside this slice were checked. Main risk identified is avoiding false deployed-slot claims while updating current package descriptions. These are review notes, not proof that an incorrect implementation has been produced.

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.74
citations_total: 62
citations_revalidated: 24
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> Revalidated 24 of 62 citation occurrences, with zero observed drops and zero extrapolated drops. The extrapolated value is telemetry, not a verdict. The sample-count is what the independent readers actually examined.

# Pre-execution reflection: model replacements

Review status is partial because mechanical coverage is sparse, semantic coverage is not fully row-anchored, calibration is below 0.85, and model independence is unverified. The merged binary finding verdict is PASS with zero blocking findings; these review-quality limits are not an implementation or deployment pass.

## Coverage matrix
The parsed-only requirement count is zero. Pass 2 extracted 47 quote-pinned requirements; the deterministic single-task word-containment matcher maps 20 (42.55%) and leaves 27 unmapped (density 0.5745). This is a mechanical overlap measure, not an implementation-completion result. The plan has two tasks. The parsed-sparse guard required Tier 2.

Arithmetic authority: `artifacts/coverage-recomputed.json`. The original author inventory remains in `artifacts/coverage.json`; four ratios were corrected mechanically without changing any matched/unmatched decision. Task 1 maps 11 rows; Task 2 maps 9. Reviewer semantic coverage judgments are separate from this unchanged mechanical denominator. No post-change test has run during this pre-execution review.

## Inferred requirements (Pass 2)
Citations below use package-relative `source.md`. “None” means below the deterministic 0.6 single-task threshold, not a newly classified defect. Quotes reproduce the extraction inventory.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Replace active `glm-5.3` with `glm-5.4` and active `Qwen3.8-max` with `qwen4-max`, keeping their current tier positions and unrelated models unchanged. | source.md:11 | Task 1 |
| INF-002 | Update the profiles, picker, review data, current documentation and directly affected tests, not frozen history or other Qwen models. | source.md:11 | Task 1 |
| INF-003 | Preserve existing configured windows as configuration, not as proof of backend limits, and coordinate the separate Coder defaults without claiming this repository changes them. | source.md:11 | None |
| INF-004 | Keep the #915/#922 named-request, evaluation-attribution and review-seat distinctions intact. | source.md:11 | Task 2 |
| INF-005 | Replace exact old IDs in place and advance version so an equal-version cached copy cannot mask the new bundle. | source.md:17 | Task 1 |
| INF-006 | Tier definitions use stable environment slot names, not hardcoded model members. | source.md:17 | None |
| INF-007 | Preserve unrelated order, alias spellings, review seats and the gateway note added by #935/#941. | source.md:18 | None |
| INF-008 | update current membership and current labels, but preserve dated old tier decisions and measured scores/prices. | source.md:19 | Task 2 |
| INF-009 | Do not assign old measurements to the new models; unverified new values are “Not known yet.” | source.md:19 | None |
| INF-010 | Preserve GLM-5.3-Flash and other unrelated models. | source.md:19 | Task 1 |
| INF-011 | Current profile/tier/failover descriptions need the same model names; historical experiment results remain unchanged. | source.md:20 | Task 2 |
| INF-012 | Current “now holds glm-5.3” explanation needs updating or explicit historical dating; do not change ladder variables, rungs or family rules. | source.md:21 | None |
| INF-013 | Keep mirrored text consistent if changed. | source.md:21 | Task 2 |
| INF-014 | Update package-dependent fixture/expectation pairs while retaining useful old-ID negative and historical observations. | source.md:22 | None |
| INF-015 | Once packaged tiers maintain them, update those cases and retain genuinely unknown/native/malformed/review-seat rejection tests and exact owner pins. | source.md:23 | Task 1 |
| INF-016 | refresh deterministic resolution and hashes after changing packaged review data. | source.md:25 | Task 1 |
| INF-017 | FROZEN/HISTORICAL: leave old IDs unchanged. | source.md:26 | Task 1 |
| INF-018 | HISTORICAL decisions/observations: do not blindly rename or alter worker pins. | source.md:27 | None |
| INF-019 | Preserve history unless a real dependency requires updating; do not claim old live observations establish new-model reliability. | source.md:28 | None |
| INF-020 | Unrelated example/models, not replacement targets. | source.md:29 | None |
| INF-021 | No new routing code is indicated. | source.md:30 | Task 2 |
| INF-022 | GENERATED: later sync from source and verify; never hand-edit or stage generated mirrors. | source.md:32 | None |
| INF-023 | Planning default supplied by the orchestrator: retain existing configured windows with that explicit caveat, without a giant-context test or external Coder mutation; do not block this bounded replacement on absent metadata. | source.md:38 | None |
| INF-024 | These are response-reported identities for those direct requests, not independently proven backend identities, Agent-discovery evidence or quality scores. | source.md:38 | None |
| INF-025 | Maximum context remains UNVERIFIED. | source.md:38 | Task 2 |
| INF-026 | A named ID remains **not a pin**; production silent fallback is unchanged, and evaluation scoring remains INVALID when unserved, substituted or served identity is unknown. | source.md:39 | None |
| INF-027 | The inspected #915 pilot sent no GLM/Qwen smoke and checked no gateway availability; preserve that historical fact. | source.md:39 | None |
| INF-028 | The orchestrator will write one combined #915/#922/#926 model-tier check and append the story's Decided block after the claim. | source.md:39 | None |
| INF-029 | Add/adapt focused checks in existing suites for exact new profiles/picker aliases and display labels, preserved tier order, matching names/classes, retained configured windows, cache-version precedence and accepted maintained aliases. | source.md:40 | Task 1 |
| INF-030 | Include old and new IDs in fake catalogs to prove new-ID selection; preserve true unknown/native/malformed/review-seat rejections. | source.md:40 | Task 1 |
| INF-031 | Refresh only the live packaged golden; run frozen-golden tests unchanged. | source.md:40 | Task 1 |
| INF-032 | Later implementation also runs `make sync-dev`, `make verify-sync`, `make lint` and the full `uv run pytest` gate requested by the issue | source.md:40 | Task 2 |
| INF-033 | or explicitly records any justified narrowing rather than silently dropping it. | source.md:40 | None |
| INF-034 | **Smallest complete test scope:** `uv run pytest tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py tests/review tests/skills/test_model_alias_policy.py tests/skills/test_implement_launch_alias.py`. | source.md:40 | Task 1 |
| INF-035 | No new evaluation framework, automatic upgrade workflow, provider research project, routing abstraction or production agent migration is needed. | source.md:41 | None |
| INF-036 | The Coder `defaults.sh` change has no Coder issue yet: propose to the owner that one is filed, with the same order rule as 924 decision 10. | source.md:47 | None |
| INF-037 | The owner of this story does step 1 (verify the ids and windows on the gateway) first and writes the exact spellings and the replaced Qwen id into the pull request, so 915, 917, 924 and 10554 all read one record. | source.md:47 | None |
| INF-038 | #915, #922 and #926 all edit MODEL-TIERS.md and review-tiers.default.json (same owner, Clay): one pull request or run in sequence; #926 records the check once. | source.md:49 | None |
| INF-039 | Replace exactly `glm-5.3` with `glm-5.4` and `Qwen3.8-max` with lowercase `qwen4-max`, in the same positions. | source.md:50 | None |
| INF-040 | Preserve historical evidence, unrelated Qwen/GLM variants, and the merged #935/#941 attribution and review-seat rules. | source.md:50 | Task 2 |
| INF-041 | Keep existing configured 1,000,000-token profile/picker settings and existing external slot windows (850,000 in Tier 2, 900,000 in Tiers 2b/3), without claiming those limits were verified for the replacements. | source.md:51 | None |
| INF-042 | Do not fabricate metadata or send a million-token probe. Record this limitation in the pull request. | source.md:51 | None |
| INF-043 | Preserve the observation record and final check in this story's tracked task package and link that record from the pull request rather than rerunning a pilot for each issue. | source.md:52 | None |
| INF-044 | Do not edit another repository or the installed defaults. | source.md:53 | None |
| INF-045 | The pull request proposes a separate owner-filed Coder issue to replace the existing slots, short aliases and model order together, preserving unrelated order and windows, in the order required by #924 decision 10. | source.md:53 | None |
| INF-046 | Preserve `gateway-observations.json` byte-for-byte in the plan package's artifacts as the single combined gateway record. Treat its context metadata status as UNVERIFIED. | source.md:57 | Task 2 |
| INF-047 | Live/historical boundary follows the inventory above: live current descriptions and packaged expectations change; dated/frozen evidence and unrelated variants stay. No routing implementation changes are needed. | source.md:59 | None |

POSTSCRIPT: Independent citation checks verified 24 sampled occurrences out of 62, including 21 INF rows; zero drops. No inferred row was removed, so union coverage remains 20/47 (0.4255), unmapped rows 27 and density 0.5745. The remaining citations were not independently reread under the standard sample policy.

## Deviations
Binary merged verdict: PASS, zero Blocking, four Medium and eight Notes. The actual adversarial producer reports 57/57 agreed comparison points, convergence 1.0, and zero HIGH unaddressed invariants. Agreement measures the debate, not proof of plan correctness. Source: `merge/adversarial/return-contract.yaml:3-17`; merged register: `merge/merged-review-card.md:16-42`.

### Deviation M-01: Coder proposal content is thin

- **Location:** package plan line 49.
- **Mapped tasklist item:** Task 2.
- **Spec section:** source Decided block.
- **Evidence:** The source specifies slots, short aliases and order together, while the plan says “Coder follow-up proposal” (`source.md:53`; package plan line 49). Merged classification and grade: `merge/merged-review-card.md:22`.
- **Classification:** drift.
- **Classification rationale:** Medium, not Blocking: proposal delivery and alignment with source are already required; the later owner-filed issue consumes its detailed content. No blocking plan revision is authorized for this grade.
- **Default remediation:** Record as a follow-up candidate; execute the existing source and acceptance criteria, without changing the placed plan.

### Other classified findings

The following are plan ambiguities, risks or Notes, not additional source-deviation classes. All came from the actual merged register, not synthesis.

| ID | Grade | Finding | Evidence in merged card |
|---|---|---|---|
| M-02 | Medium | Old metric rows need historical Status cells and replacement unscored placement needs an owner-exception record. | merge/merged-review-card.md:32 |
| M-03 | Medium | Removing the old Qwen display override changes the old deployed model label and conflicts with a synthetic test expectation; the targeted gate already requires resolving in-scope regressions. | merge/merged-review-card.md:33 |
| M-04 | Medium | Exact spelling should be checked against independent gateway observations, not just self-consistent changed data. The acceptance criterion already names the literal IDs. | merge/merged-review-card.md:34 |
| M-05 | Note | Updating retry prose must not claim old deployed slots already changed; truthful separation is already required. | merge/merged-review-card.md:35 |
| M-06 | Note | Configured windows differ by tier and path; the old single 850K figure is not universal. | merge/merged-review-card.md:36 |
| M-07 | Note | The preserved gateway observations already retain the prior pilot's no-smoke fact. | merge/merged-review-card.md:37 |
| M-08 | Note | Immutable source links need a mapping to copied claim evidence. | merge/merged-review-card.md:38 |
| M-09 | Note | Combined-check ownership wording remains workable. | merge/merged-review-card.md:39 |
| M-10 | Note | Package versus deployed-slot transition must remain explicit in the shared check. | merge/merged-review-card.md:40 |
| M-11 | Note | Use the change date for the bundled-data version. | merge/merged-review-card.md:41 |
| M-12 | Note | Gateway-wide new-alias uniqueness remains UNVERIFIED. | merge/merged-review-card.md:42 |

Follow-up candidates: M-01, M-02, M-03, M-04. No new issue is filed, no Medium/Note starts a plan-repair loop, and no ordinary scope question pauses this story. Existing source constraints and acceptance criteria remain authoritative. Requested reviewer classes and all backend identities remain distinct concepts: no backend independence is verified. Card calibrations were 0.79, 0.60 and 0.83; report confidence is their arithmetic mean, 0.74, not debate convergence.

## Inferred-claim audit
- citations_inferred: 0. INF extraction rows above are quote-pinned requirements, not unsupported inferred report claims.
- Inferred-fraction: 0 / final citation inventory = 0.00.
- Pre-execution scope only: no implementation pass, test pass, deployed migration, provider identity, quality score or backend maximum is claimed.

## Recommendations
### Recommendation R-001: Execute the checked plan without a blocking revision

- **File:** `../TASK-WF-issueSummary-20261130-031007.md`.
- **Change:** Implement its existing two tasks and source constraints; keep the four Medium findings as follow-up candidates rather than editing this placed plan.
- **Verifier:** The workflow remediation helper routes actual counts (blocking 0, label_high 0, medium 4) to `none`; implementation then checks every task acceptance criterion and the independent FINAL.
- **Linked deviation(s):** M-01; other classified findings M-02 to M-12.
- **Priority:** P2.

The advisory review is not product completion and does not establish a deployment or model-quality result. The story requires no plan approval stop.

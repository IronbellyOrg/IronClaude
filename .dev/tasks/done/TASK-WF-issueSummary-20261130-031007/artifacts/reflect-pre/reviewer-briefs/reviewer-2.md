# Pre-execution reviewer: qa

Review the proposed plan, not implemented code. Use the installed reflect-reviewer output template and binary PASS/FAIL. No mutation, shell, git or subagents. Return the card for parent persistence at reviewer-cards/reviewer-2.md. Grounding root is this current checkout; isolation was not requested and no snapshot checkout is claimed. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Find concrete required-behavior or deliverable defects, not a quota; grade by consequence and named consumer. Do not reinterpret recommended scope answers as unresolved user questions. Do not require new context-limit probes, provider research or external Coder writes.

## T1 card excerpt

- Why the number is low: the plan compresses the source. Plan wording such as "named-ID-not-pin" or "tier slots/access" does not share 60% of its content words with the source's longer sentences. Of the 27 unmapped rows, 20 are carried by a named plan line (table below), 4 are orchestrator or PR-phase work outside the plan executor, and 3 are genuine omissions. Only the mechanical numbers are in `coverage.json`; the plan-support column is my reading, not matcher output.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-30T03:14:57Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-926 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-926

### Full source body
`.dev/tasks/to-do/TASK-WF-issueSummary-20261130-031007/source.md:1-59`:
````markdown
# Summary: #926 Update GLM-5.3 to GLM-5.4 and the old Qwen model to qwen4-max

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/926
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`)
- Effort estimate: 3 hours
- spec-route: design — The simple, bounded replacement has stated acceptance criteria: verified IDs, consistent profiles/picker/tier mappings and preserved unrelated ordering.

## What the issue asks for

Replace active `glm-5.3` with `glm-5.4` and active `Qwen3.8-max` with `qwen4-max`, keeping their current tier positions and unrelated models unchanged. Update the profiles, picker, review data, current documentation and directly affected tests, not frozen history or other Qwen models. The orchestrator has now verified exact native spellings, raw catalog membership and tiny direct requests returning HTTP 200 with matching response model IDs for both replacements; maximum supported context remains UNVERIFIED. Preserve existing configured windows as configuration, not as proof of backend limits, and coordinate the separate Coder defaults without claiming this repository changes them. Keep the #915/#922 named-request, evaluation-attribution and review-seat distinctions intact.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/ccsession-tag/ccsession-models.json` | LIVE: profiles, picker lists, display labels and context configuration. Replace exact old IDs in place and advance version so an equal-version cached copy cannot mask the new bundle. Tier definitions use stable environment slot names, not hardcoded model members. |
| `src/superclaude/cli/review/data/review-tiers.default.json` | LIVE: tiers 2/2b/3, names and classes. Preserve unrelated order, alias spellings, review seats and the gateway note added by #935/#941. |
| `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` | MIXED: update current membership and current labels, but preserve dated old tier decisions and measured scores/prices. Do not assign old measurements to the new models; unverified new values are “Not known yet.” Preserve GLM-5.3-Flash and other unrelated models. |
| `src/superclaude/skills/ccsession-tag/README.md`; `docs/reference/review-panel-live7.md` | Current profile/tier/failover descriptions need the same model names; historical experiment results remain unchanged. |
| `src/superclaude/skills/sc-implement-protocol/refs/retry.md`; `plugins/superclaude/skills/sc-implement-protocol/refs/retry.md` | Current “now holds glm-5.3” explanation needs updating or explicit historical dating; do not change ladder variables, rungs or family rules. Keep mirrored text consistent if changed. |
| `tests/unit/test_ccsession_tag.py`; `tests/unit/test_ccsession_tiers.py` | Profile launches, picker aliases, windows and failover regression coverage. Update package-dependent fixture/expectation pairs while retaining useful old-ID negative and historical observations. |
| `tests/skills/test_model_alias_policy.py` | #935 currently rejects the two requested new picker aliases as unmaintained examples. Once packaged tiers maintain them, update those cases and retain genuinely unknown/native/malformed/review-seat rejection tests and exact owner pins. |
| `tests/review/test_review_panel.py`; `tests/review/test_review_panel_live7.py`; `tests/review/test_review_panel_reflect_profile.py` | Live packaged-tier membership/order, model classes and whole-data hashes. |
| `tests/review/fixtures/panel-golden-packaged-tiers.json` | LIVE golden: refresh deterministic resolution and hashes after changing packaged review data. |
| `tests/review/fixtures/review-tiers.frozen-1.0.0.json`; `tests/review/fixtures/panel-golden-default-live7.json`; legacy reflect cards/fixtures | FROZEN/HISTORICAL: leave old IDs unchanged. The frozen golden intentionally uses frozen tier data, not today's package. |
| `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`; `src/superclaude/agents/issue-worker-t3.md`; `docs/designs/sc-issue-command.md`; dated proxy comments; `CHANGELOG.md`; earlier `.dev/` evidence | HISTORICAL decisions/observations: do not blindly rename or alter worker pins. |
| `tests/swarm/test_coder_tier_env_2026_10.py`; `tests/swarm/test_e2e_real_proxy.py`; `tests/skills/test_implement_launch_alias.py` | Dated/synthetic environments or opt-in live reliability evidence, not packaged-model authority. Preserve history unless a real dependency requires updating; do not claim old live observations establish new-model reliability. |
| `src/superclaude/cli/eval/suites/model_capability_matrix.yaml`; unrelated Qwen display overrides | Unrelated example/models, not replacement targets. |
| `src/superclaude/skills/ccsession-tag/models.py`; `local-gateway-alias-proxy.py` in the same directory | Existing data loading, validation, cache selection, curation, env windows and named failover. No new routing code is indicated. |
| Separate Coder `templates/VSCode-AIDev02/aienv.d/defaults.sh` | COORDINATION ONLY: runtime tier IDs/windows are supplied outside this repository. Record needed coordination; do not claim an external change or deployed-tier migration. |
| `.claude/` development copies | GENERATED: later sync from source and verify; never hand-edit or stage generated mirrors. |

## Analysis

- [Standard codebase pass: analyze-ccsession-tag.md](analysis/analyze-ccsession-tag.md) — complete live-versus-history inventory, prioritized findings and smallest complete testing scope. Followed the installed `/sc:analyze` command without a depth override. Codegraph CLI reported a fresh index; MCP lookup tools and Auggie were unavailable, so the pass used Glob, Grep and Read. No source changes or tests were performed by this worker.
- **Accuracy:** out_of_date at checkout/default-branch commit `d42e1b24198ed74cadaa6ac132fb687a96e62fd0`. The model swap is still outstanding, but the new IDs now occur in policy rejection tests, #935/#941 have changed shared documentation and tests, and the orchestrator has supplied new direct gateway evidence. The live issue had no comments when checked. See [accuracy-check.md](accuracy-check.md) for claim-by-claim evidence and relevance checks for all scout PR rows.
- **Gateway evidence supplied by the orchestrator:** raw `/cli/v1/models` returned 89 entries containing exact `glm-5.4`, `qwen4-max` and old `Qwen3.8-max`; the local curated `/v1/models` still exposes the old configured IDs. Tiny direct native requests for the replacements returned HTTP 200, `message`/`end_turn`, matching response model IDs, and GLM usage 17 input/3 output and Qwen 27 input/17 output. These are response-reported identities for those direct requests, not independently proven backend identities, Agent-discovery evidence or quality scores. Catalog/detail metadata contained no limit fields; root `/model/info` had no matching entries and `/cli/model/info` returned 404. Maximum context remains UNVERIFIED. Planning default supplied by the orchestrator: retain existing configured windows with that explicit caveat, without a giant-context test or external Coder mutation; do not block this bounded replacement on absent metadata.
- **Preserve prior work:** #935 (`496664ed2`) established maintained agent-file IDs and requested/resolved/served attribution; #941 (`7b46e8f88`) documented alias suffix conventions and separated review seats from ccsession tiers. A named ID remains **not a pin**; production silent fallback is unchanged, and evaluation scoring remains INVALID when unserved, substituted or served identity is unknown. The inspected #915 pilot sent no GLM/Qwen smoke and checked no gateway availability; preserve that historical fact. The orchestrator will write one combined #915/#922/#926 model-tier check and append the story's Decided block after the claim.
- **Smallest complete test scope:** `uv run pytest tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py tests/review tests/skills/test_model_alias_policy.py tests/skills/test_implement_launch_alias.py`. Add/adapt focused checks in existing suites for exact new profiles/picker aliases and display labels, preserved tier order, matching names/classes, retained configured windows, cache-version precedence and accepted maintained aliases. Include old and new IDs in fake catalogs to prove new-ID selection; preserve true unknown/native/malformed/review-seat rejections. Refresh only the live packaged golden; run frozen-golden tests unchanged. Later implementation also runs `make sync-dev`, `make verify-sync`, `make lint` and the full `uv run pytest` gate requested by the issue, or explicitly records any justified narrowing rather than silently dropping it. These commands are proposed verification, not observed test results.
- **Effort and route:** 3 hours in one model-configuration area: 0.5 hour evidence/inventory/decisions, 1 hour data/docs/fixtures, 1 hour targeted tests/sync and 0.5 hour review. This fits the installed simple rubric of up to 4 hours. Retain the story's quick written workflow, then implement its printed checked plan; multiple touched source/data files require that plan even though the edits are bounded replacements. No new evaluation framework, automatic upgrade workflow, provider research project, routing abstraction or production agent migration is needed.

## Decided for this work (iteration 3)

Append this block, word for word, to `.dev/issues/926/issue-summary.md` in step 4 below.

- **Question:** Fixes: the new models take the tier position of the old ones; historical references and unrelated Qwen models stay; the Coder `defaults.sh` is "coordinated", not claimed. Open: the exact gateway spellings and window sizes of GLM-5.4 and the new Qwen model (not yet in any file); which Qwen model is replaced (the body assumes `Qwen3.8-max`, the title says only "the old Qwen model"); which of about 23 files that name the old ids are live and which are frozen history. **Decided:** The owner of this story does step 1 (verify the ids and windows on the gateway) first and writes the exact spellings and the replaced Qwen id into the pull request, so 915, 917, 924 and 10554 all read one record. The swap lands before the 924 and 10554 workflows exist, so their first live run finds nothing to file for these two models. The Coder `defaults.sh` change has no Coder issue yet: propose to the owner that one is filed, with the same order rule as 924 decision 10. Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request.
- **Scope:** Moved from Iteration 4 into Iteration 3 on 28 Nov 2026.
- **Between people:** #915, #922 and #926 all edit MODEL-TIERS.md and review-tiers.default.json (same owner, Clay): one pull request or run in sequence; #926 records the check once.
- **Applied recommendation (2026-11-30, Clay's 29 Nov standing rule):** Replace exactly `glm-5.3` with `glm-5.4` and `Qwen3.8-max` with lowercase `qwen4-max`, in the same positions. The raw gateway catalog lists both replacements, and one tiny direct native request to each returned HTTP 200 with the matching response `model`. This is gateway response evidence, not an agent-file discovery test or a quality score. Preserve historical evidence, unrelated Qwen/GLM variants, and the merged #935/#941 attribution and review-seat rules.
- **Window decision (recommended answer applied, not a verified backend maximum):** Gateway catalog/detail responses expose no context limits; `/model/info` has no matching entries and `/cli/model/info` returns 404. Keep existing configured 1,000,000-token profile/picker settings and existing external slot windows (850,000 in Tier 2, 900,000 in Tiers 2b/3), without claiming those limits were verified for the replacements. Do not fabricate metadata or send a million-token probe. Record this limitation in the pull request.
- **Single check for #915/#922/#926:** Reuse the #915 pilot's accurate negative evidence (no GLM-5.4 or Qwen4 gateway smoke was sent there); #926 owns the one combined gateway observation and final model-tier consistency check. Preserve the observation record and final check in this story's tracked task package and link that record from the pull request rather than rerunning a pilot for each issue.
- **Coder coordination (recommended answer applied):** This checkout's Coder defaults still name the old models. Do not edit another repository or the installed defaults. The pull request proposes a separate owner-filed Coder issue to replace the existing slots, short aliases and model order together, preserving unrelated order and windows, in the order required by #924 decision 10. No Coder issue is claimed or created by this story.

## Evidence inputs for the plan

- Preserve `gateway-observations.json` byte-for-byte in the plan package's artifacts as the single combined gateway record. Treat its context metadata status as UNVERIFIED.
- Baseline before product edits: `uv run pytest tests/skills/test_model_alias_policy.py -q` passed, 134 tests. This is a baseline only, not the final combined model-tier check.
- Live/historical boundary follows the inventory above: live current descriptions and packaged expectations change; dated/frozen evidence and unrelated variants stay. No routing implementation changes are needed.
````

### Proposed plan and current tests

Read `.dev/tasks/to-do/TASK-WF-issueSummary-20261130-031007/TASK-WF-issueSummary-20261130-031007.md`. Tests are proposed acceptance evidence, not claimed post-change passes. Existing 134-policy-test baseline is not a model/context capability test. `tests/review/test_review_panel_reflect_profile.py:75-91` uses the existing deterministic resolver and packaged golden, and explicitly distinguishes the unchanged frozen tier data. No post-execution verifier is run for this pre-execution audit.

## Coverage slice

Read the same output root's `artifacts/coverage.json` for all 47 quote-pinned source requirements, and `artifacts/coverage-recomputed.json` for mechanically recomputed ratios. All 47 quotes were asserted at their cited source lines. Inspect all source requirements, especially the shared-check provenance, prior pilot status and Coder coordination. Do not accept an omission simply because the T1 author called it medium; require an actual named consumer/consequence when grading. Keep PR-phase orchestration distinct from the implementation executor.

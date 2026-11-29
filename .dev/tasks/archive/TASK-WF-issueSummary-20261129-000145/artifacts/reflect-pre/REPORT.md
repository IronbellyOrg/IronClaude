```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.7633
citations_total: 49
citations_revalidated: 49
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
review_verdict: FAIL
review: 1 of 3
finding_counts: {blocking: 4, label_high: 3, medium: 2, note: 2}
```

# Model ID plan review

## Coverage matrix

Parsed requirement IDs: 0. Quote-pinned inferred requirements: 22. Tasks: 3. Deterministic single-task word containment matches: 7 of 22 (0.3182); unmapped density: 0.6818. Parsed-only coverage is null, not zero; coverage is defined over the inferred union. Sparse labeling forces Tier 2. The matcher and quote assertions ran successfully twice via `uv run --no-project ./coverage-check.py` from this report directory. The original worker's undocumented stopword choices were not reproducible; the recompute uses its own recorded fixed set and preserves the same five matches among the original 20 rows. This number measures word overlap, not substantive compliance. Global constraints and synonyms cause false misses, while the omitted no-tier probe creates a false positive. Calibrated review, not word overlap, decides defects.

## Inferred requirements (Pass 2)

All rows have source=inferred. Citations resolve relative to this report. Match ratios use coverage-check.py; original worker ratios remain in coverage.md as historical evidence.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Let a ccsession model id (a tier id such as `claude-gw-tier2`, or a named model id such as `claude-gw-<model>`) be used next to the Claude Code aliases, in agent calls and in agent files, by people, skills and agents alike. | ../../source.md:13 | none (0.55) |
| INF-002 | The work first establishes whether an Agent call can carry such an id and, if not, adopts the smallest supported route. | ../../source.md:13 | none (0.4545) |
| INF-003 | It also records how failover affects a named id (a named id is not a pin) and how the requested versus the served model is recorded | ../../source.md:13 | Task 3 (0.8333) |
| INF-004 | picks the first 3 or 4 models and a very small number of configurations for role evals, with the Decide module as first consumer. | ../../source.md:13 | none (0.4286) |
| INF-005 | The full model matrix is out of scope. | ../../source.md:13 | Task 3 (1.0) |
| INF-006 | The probe comes first and its route is recorded in the pull request; the probe and the policy test are not headless work. | ../../source.md:16 | none (0.5455) |
| INF-007 | The policy test gets one allow-list rule naming the folders where tier ids and named ids may appear (agent files, `src/superclaude/cli/review/data/`, and the eval slot-map data), so #916, #917, #487 and #489 follow one rule. | ../../source.md:17 | none (0.5517) |
| INF-008 | The route that launches `claude -p --model` per role is not built unless the owner confirms the headless hold does not cover it; until then the pilot uses the agent-file route only. | ../../source.md:18 | none (0.4211) |
| INF-009 | Not in this issue: giving the 32 agents without a `model:` line an explicit `model: inherit` (D3, goes to #916), migrating the 14 alias agents (D13, #916), the reflect default model (D11, #927), and the `docs/reference/model-aliases.md` refresh and `[1m]` alias values (#922, which this work builds on). | ../../source.md:19 | none (0.4) |
| INF-010 | The three `issue-worker` pins stay exact (D10) | ../../source.md:19 | Task 2 (0.7143) |
| INF-011 | `opus` stays on `auggie-reviewer` and `eval-suite-author` (D6) | ../../source.md:19 | none (0.125) |
| INF-012 | `sc-bare-review` keeps its alias (D7) | ../../source.md:19 | none (0.3333) |
| INF-013 | per-call aliases in skills stay as exceptions (D12). | ../../source.md:19 | none (0.5714) |
| INF-014 | skills and commands stay alias-only; only agent files and the named data folders accept model IDs. | ../../source.md:20 | Task 2 (0.6667) |
| INF-015 | In the pull request record: 'recommended answer applied, Clay can change it'. | ../../source.md:20 | none (0.375) |
| INF-016 | the story also edits `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` and `src/superclaude/cli/review/data/review-tiers.default.json` with #922 and #926 | ../../source.md:21 | Task 3 (0.8824) |
| INF-017 | #915 goes first, and no open pull request may touch those two files when it starts. | ../../source.md:21 | none (0.3) |
| INF-018 | Production accepts silent failover (D4); an eval run stops when the served model differs from the requested one (D9). Both belong in the recorded failover rules. | ../../source.md:22 | none (0.3889) |
| INF-019 | Headless execution remains held. | ../../source.md:53 | none (0.5) |
| INF-020 | Open scope questions use the recommended answer, recorded here and in the pull request, and do not stop work; stop only where the story requires plan approval or findings go to Clay. | ../../source.md:53 | none (0.2632) |
| INF-021 | whether the company gateway serves `glm-5.4`, `qwen4-max` and `muse-ember-1.0` to this user | ../../source.md:24 | Task 3 (0.7692) |
| INF-022 | whether the gateway accepts a request for a model in no allowed tier | ../../source.md:24 | Task 3 (0.8333); lexical only, substantive probe disputed |

POSTSCRIPT: Independent evidence validation reread all22 INF quotes; none was dropped. Union coverage and density remain .3182 and .6818.

## Findings

Review verdict: **FAIL**. The adversarial process completed successfully, but found four blocking defects in the proposed plan. Three reviewer cards and their independent calibrations were consumed. The merged verdict is merge/merged-verdict.yaml; its producer contract is merge/adversarial/return-contract.yaml. Convergence is 1.0 (38/38 points), not a claim of live functionality. Calibrated means are 0.73, 0.83, 0.73; their arithmetic mean is 0.7633. Backend identities are unknown and calibration diversity is degraded. No gateway, scratch-agent or headless run is credited. Finding counts: blocking4, label_high3, medium2, note2.

### Deviation M1: Scratch definitions conflict with final sync checks

- **Location:** ../../TASK-WF-issueSummary-20261129-000145.md:29,55,60
- **Mapped tasklist item:** Tasks 1 and 3
- **Spec section:** preserved evidence and final verification
- **Evidence:** Makefile:126-130 copies agents without pruning; Makefile:218-226 rejects extra project agents; Makefile:348-353 exits nonzero on drift. The plan preserves scratch definitions but supplies no active-copy cleanup before final checks.
- **Classification:** drift; label HIGH; grade Blocking (Decision).
- **Classification rationale:** The plan's own scratch files can make its required check fail. Variant1 F1 and Variant3 F2 are deduplicated. CRITERION-CONFLICT: the alternative Missing grade is also defensible under the reviewer rule, but both are blocking and counts are unchanged.
- **Default remediation:** After the last Task3 scratch use, copy all Task1 and Task3 scratch definitions into package artifacts, confirm the copies, then remove only their active project copies before sync and final tests; never use global agent files as scratch.

### Deviation M2: Reserved slot destination is presented as established

- **Location:** ../../TASK-WF-issueSummary-20261129-000145.md:42,46,55
- **Mapped tasklist item:** Tasks 2 and 3
- **Spec section:** conditional future slot-data entry
- **Evidence:** .dev/iterations/iteration-3/stories/915.md:41 calls a future src location UNVERIFIED. .dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md:361-363 places campaign slots under .dev/evals/<campaign>, outside src. The plan calls cli/eval/slots the reserved shipped location without this qualification.
- **Classification:** drift; label HIGH; grade Blocking (Decision).
- **Classification rationale:** The stated reason for the policy destination and documentation is unsupported. This does not prove future data belongs under cli/lab; framework code and campaign data are different.
- **Default remediation:** Keep the reserved entry and its location tests, but mark it explicitly unverified and conditional, cite the campaign design, and require no folder-existence assertion. Infer no replacement shipped location.

### Deviation M3: The no-allowed-tier gateway question is missing

- **Location:** ../../TASK-WF-issueSummary-20261129-000145.md:29-34
- **Mapped tasklist item:** Task 1
- **Spec section:** source probe questions
- **Evidence:** ../../source.md:24 assigns downstream gateway acceptance for a model in no allowed tier to the probe. src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:706-711 forwards locally, which does not establish downstream acceptance. The plan preserves forwarding but never requires answering or recording inability to answer the question.
- **Classification:** drift; label MEDIUM; grade Blocking (Missing).
- **Classification rationale:** A source-assigned probe question can remain unanswered while all planned checks pass. Word-overlap coverage does not answer it.
- **Default remediation:** Require an observed no-tier answer or an evidence-backed inability statement in Task1's probe record, using only the agent-file route. Prefer an existing permitted smoke ID outside the owner's tiers; if none qualifies, allow one gateway-listed routing alias in one scratch probe definition, not production code or policy data. No direct HTTP, headless launch or environment remap. Task3 reuses the Task1 record rather than requiring a later call to close an earlier task. The merge records Advocate2's dissent on the extra scratch ID and a nonblocking warning on task ordering.

### Deviation M4: Named owner exceptions lack an exact-value policy check

- **Location:** ../../TASK-WF-issueSummary-20261129-000145.md:42-47
- **Mapped tasklist item:** Task 2
- **Spec section:** named agent exceptions
- **Evidence:** .dev/iterations/iteration-3/stories/915.md:38 requires a removable policy exception by agent name. src/superclaude/agents/auggie-reviewer.md:6 and src/superclaude/agents/eval-suite-author.md:6 each say model: opus. The existing generic alias check at tests/skills/test_model_alias_policy.py:95-100 does not pin those values once generic IDs become permitted.
- **Classification:** drift; label HIGH; grade Blocking (Missing).
- **Classification rationale:** Preserving values in prose does not deliver the specifically requested named policy exception. The merged finding excludes sc-bare-review from this new agent map.
- **Default remediation:** Add a separate exact-value map for the two named opus agents, check it after the issue-worker pins and before generic allowances, and add entry-existence tests without changing any agent's model.

### Follow-up candidates, not reviser inputs

- M5, Medium, consumer-unknown: maintained named-ID data and order are underspecified. src/superclaude/skills/ccsession-tag/ccsession-models.json:130-147 has picker entries, including images, but omits Terra; the review data includes Terra and review-only seats (src/superclaude/cli/review/data/review-tiers.default.json:5-13). A follow-up could name the precise tier1a-to-tier4 source and alias-builder ordering. No blocking consumer was established; do not repair the plan for this item.
- M6, Medium, consumer-unknown: adding fable also widens the shared default guard, because tests/skills/test_model_alias_policy.py:24 defines ALIASES and tests/skills/test_model_alias_policy.py:180 uses it for the reflect default. tests/skills/test_implement_launch_alias.py:29-31 currently distinguishes the Agent-call set. No plan fix is authorized for this minor finding.
- M7, Note: the fixture hash wording could mean one occurrence, while tests/review/test_review_panel_reflect_profile.py:77,89 checks both the key and encoded resolutions. The planned tests catch a missed update. No fix pass.
- M8, Note: the pinned-worker probe prompt is not specified; the worker definition already bounds its actions (src/superclaude/agents/issue-worker-t2.md:28-30). No fix pass.

Initial coverage candidates B001 and B002 were dropped as not defects: the start-only check and PR publication already belong to the governing story, not a new plan step. The merged register retains their provenance.

## Inferred-claim audit

citations_inferred: 0. All load-bearing findings above cite sources; inferred requirement rows are quote-pinned extraction, not speculative report claims. No functionality is inferred from agreement or alias names. Independent evidence validation reread all49 citation occurrences with zero drops. Full-reread policy is recorded because the actual pass covered every citation, leaving no unsampled remainder. The zero-drop audit flag is recorded; zero drops is not a claim that the proposed plan passed.

## Recommendations

### Recommendation R-M1: Preserve scratch evidence outside active definitions
- **File:** proposed plan, Tasks 1 and 3
- **Change:** Apply only the merged scratch-lifecycle correction M1.
- **Verifier:** Plan text explicitly covers both tasks' scratch files and cleanup before final sync; implementation must pass make verify-sync with evidence retained.
- **Linked deviation:** M1
- **Priority:** P1

### Recommendation R-M2: Qualify the unverified future slot location
- **File:** proposed plan, Tasks 2 and 3
- **Change:** Apply only the merged reserved-location correction M2.
- **Verifier:** The entry and boundary fixtures remain; the plan/docs state it is conditional and have no existence check.
- **Linked deviation:** M2
- **Priority:** P1

### Recommendation R-M3: Answer or explicitly bound the omitted probe question
- **File:** proposed plan, Task 1
- **Change:** Apply only the merged no-tier probe correction M3, keeping the headless hold.
- **Verifier:** Task1 requires an observed result or evidence-backed inability in t1-probe.md; Task3 reuses the record.
- **Linked deviation:** M3
- **Priority:** P1

### Recommendation R-M4: Pin the named owner exceptions in policy
- **File:** proposed plan, Task 2
- **Change:** Apply only the merged named-exception correction M4.
- **Verifier:** Task2 requires named exact-value and existence checks separate from the three issue-worker pins.
- **Linked deviation:** M4
- **Priority:** P1

Only blocking findings enter workflow remediation, on a new package. Minor findings stay recorded and do not start a fix pass. No follow-up issue is created without a user request.

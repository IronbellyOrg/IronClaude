# Coverage matrix

## Summary

Parsed IDs: 0. Tasks: 3. Inferred requirements: 20; containment matches: 5. coverage_pct: null; coverage_pct_union: 0.2500; S_dev_density: 0.7500; coverage_degraded: parsed-sparse; coverage_undefined: false. FAIL (two candidate gaps; subject to grounded severity review). Worker returned this analysis but refused the requested output file due to its read-only report rule; parent persisted it as the documented inline fallback. Matching excludes global constraints, so unmatched does not itself mean missing behavior.

## Inferred requirements (Pass 2)

All citations below are to ../../source.md. Verbatim quotes are copied from the worker's quote-pinned extraction; HTML escaping normalized back to source text.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | Let a ccsession model id (a tier id such as `claude-gw-tier2`, or a named model id such as `claude-gw-<model>`) be used next to the Claude Code aliases, in agent calls and in agent files, by people, skills and agents alike. | source.md:13 | none (0.55) |
| INF-002 | The work first establishes whether an Agent call can carry such an id and, if not, adopts the smallest supported route. | source.md:13 | none (0.4545) |
| INF-003 | It also records how failover affects a named id (a named id is not a pin) and how the requested versus the served model is recorded | source.md:13 | Task 3 (0.8182) |
| INF-004 | picks the first 3 or 4 models and a very small number of configurations for role evals, with the Decide module as first consumer. | source.md:13 | none (0.5) |
| INF-005 | The full model matrix is out of scope. | source.md:13 | Task 3 (1.0) |
| INF-006 | The probe comes first and its route is recorded in the pull request; the probe and the policy test are not headless work. | source.md:16 | none (0.5455) |
| INF-007 | The policy test gets one allow-list rule naming the folders where tier ids and named ids may appear (agent files, `src/superclaude/cli/review/data/`, and the eval slot-map data), so #916, #917, #487 and #489 follow one rule. | source.md:17 | none (0.5714) |
| INF-008 | The route that launches `claude -p --model` per role is not built unless the owner confirms the headless hold does not cover it; until then the pilot uses the agent-file route only. | source.md:18 | none (0.4706) |
| INF-009 | Not in this issue: giving the 32 agents without a `model:` line an explicit `model: inherit` (D3, goes to #916), migrating the 14 alias agents (D13, #916), the reflect default model (D11, #927), and the `docs/reference/model-aliases.md` refresh and `[1m]` alias values (#922, which this work builds on). | source.md:19 | none (0.4138) |
| INF-010 | The three `issue-worker` pins stay exact (D10) | source.md:19 | Task 2 (0.7143) |
| INF-011 | `opus` stays on `auggie-reviewer` and `eval-suite-author` (D6) | source.md:19 | none (0.125) |
| INF-012 | `sc-bare-review` keeps its alias (D7) | source.md:19 | none (0.3333) |
| INF-013 | per-call aliases in skills stay as exceptions (D12). | source.md:19 | none (0.5714) |
| INF-014 | skills and commands stay alias-only; only agent files and the named data folders accept model IDs. | source.md:20 | Task 2 (0.6667) |
| INF-015 | In the pull request record: 'recommended answer applied, Clay can change it'. | source.md:20 | none (0.375) |
| INF-016 | the story also edits `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` and `src/superclaude/cli/review/data/review-tiers.default.json` with #922 and #926 | source.md:21 | Task 3 (0.8824) |
| INF-017 | #915 goes first, and no open pull request may touch those two files when it starts. | source.md:21 | none (0.3636) |
| INF-018 | Production accepts silent failover (D4); an eval run stops when the served model differs from the requested one (D9). Both belong in the recorded failover rules. | source.md:22 | none (0.4118) |
| INF-019 | Headless execution remains held. | source.md:53 | none (0.5) |
| INF-020 | Open scope questions use the recommended answer, recorded here and in the pull request, and do not stop work; stop only where the story requires plan approval or findings go to Clay. | source.md:53 | none (0.2632) |

## Supplemental extraction and deterministic recompute

The initial 20-row table above is preserved as the worker's original output, including its original ratios. QA found two source24 probe questions omitted by extraction. The recorded fixed-stopword matcher in coverage-check.py recomputes all 22 rows, asserts every quote matches its source line, and includes positive, negative and tie-order assertions. Its current output is authoritative for final metrics: parsed0, inferred22, matched7, coverage_pct null, coverage_pct_union0.3182, S_dev_density0.6818. The set of original 20 matches is unchanged; some original ratios differ because the worker did not persist its exact stopword set. This is explicitly a recompute, not a claim of reproducing its undocumented tokenization.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-021 | whether the company gateway serves `glm-5.4`, `qwen4-max` and `muse-ember-1.0` to this user | source.md:24 | Task 3 (0.7692) |
| INF-022 | whether the gateway accepts a request for a model in no allowed tier | source.md:24 | Task 3 (0.8333), lexical match only; QA identifies substantive missing probe |

Mechanical word overlap does not answer the downstream gateway question. Final adjudication belongs to the calibrated merge and evidence gate. No requirement or plan input changed.

## Findings

- B-001 (worker grade Blocking Missing): shared-file start gate absent from plan. Source line 21 versus plan Task 1 and Task 3. Worker consequence: start despite open conflicting PR. Parent context: the story's pre-claim shared-file command already returned [], before planning. Review must distinguish an already completed prerequisite from a missing plan task.
- B-002 (worker grade Blocking Missing): route publication to PR absent from Task 1 AC. Source line 16. Worker consequence: dependent stories do not receive route. Parent context: story step 10 already requires route and Decided block in PR; plan executes before that step and is not itself authorized to publish. Review must determine if an explicit local handoff for PR is missing.

## Recommendation

Review the two candidates by consequence; do not relabel all mechanical containment misses as absent work. No headless model calls ran. Worker noted UV created .venv before its first calculation failed, then succeeded. No output from that calculation was persisted by the worker.

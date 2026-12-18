# HC0 applicability and boundary scan (Wave 4.5)

Written by the parent, 2026-12-18T08:24:15Z. Decision: `pipeline_hardening_applicable = false`.

**Mechanism statement (feature-agnostic)**: the diagnosed defect is a gap in instruction text. A model that follows a skill was handed another skill's report and was free to copy text from it into its own closing sentences. The escape class this mode closes (a review signs off from an adjacent proof while the real boundary still fails) would apply to the real boundary here, the model's behaviour, only if the fix claimed to be proven by its text tests. It does not: the fix is reported with its model-behaviour effect as unproven and the live re-run as pending (Grounding Gaps).

| boundary_type | producer / transformers / consumer | evidence_source | risk | decision | rationale |
|---|---|---|---|---|---|
| CLI/subprocess | none added; prep calls pr-submit through the Skill tool, unchanged | `SKILL.md:75` | none new | not_applicable | The fix adds no call, flag or process; it limits what prep says about an existing call's result. |
| file-stdin-prompt | pr-submit report text (producer) to the prep session's context to the model's closing sentences (consumer) | `stage6-record.md:26`, `merge-guard.md:135-140` | the model can copy delivered text | not_applicable | The delivery path is unchanged and stays open by design (pr-submit must print its report). The fix is text on the consumer side; the effect on the model cannot be replayed deterministically at reasonable cost (about 18 US dollars per run) and is reported as NOT PROVEN, not closed. |
| generated-artifact-parser | none | `scripts/release_prep.py:437-444` | none new | not_applicable | No parser reads the closing sentences; the script's last line is untouched. |
| gate-status-enum | `merge_guard` enum is read, never written or decided on by the fix | pr-submit `SKILL.md:283-284` | the fix reads an enum | not_applicable | The fix gates no HALT/WARN/CONTINUE, severity or data-loss path; it selects one of two fixed sentences. |
| duplicate-evaluator | none | n/a | none | not_applicable | No second implementation of a decision is added. |
| persisted-state | none | `SKILL.md:15` ("It keeps no state file") | none | not_applicable | Prep keeps no state across runs. |
| review-selector | none | n/a | none | not_applicable | No review or audit surface is chosen by the fix. |
| sibling-pipeline | other skills that call pr-submit (`sc-release-testing-protocol`, `sc-release-protocol`, `sc-coordinator-protocol`) | `grep sc:pr-submit` over `src/superclaude/skills` | they may relay pr-submit text too | not_applicable | Out of scope for issue 1448 (the issue is about release prep); recorded as a follow-up, not claimed closed. |
| prior-escape-unmask | none | n/a | none | not_applicable | No earlier escape is being re-opened. |

HC1 to HC5 do not run (applicable=false). `known_escapes_caught`: none claimed. `waiver_status`: none. `backtest_status`: not_run. `off_path_review_decision`: not_required (the Wave 4 independent self-review and the pending live re-run are recorded separately).

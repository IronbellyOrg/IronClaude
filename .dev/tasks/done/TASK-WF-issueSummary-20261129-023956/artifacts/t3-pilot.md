# QA Research Evidence - Agent-file pilot

- **Topic:** Three-model pilot, requested-versus-served attribution and scratch cleanup
- **Date:** 2026-11-29
- **Phase:** research-evidence
- **Fix cycle:** 0 / 2
- **Template:** /home/coder/.claude/templates/modularization-template-review/qa-research-evidence_report_template.md

## Overall Verdict: PASS

## Items Reviewed
| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Sol attempt record | Verified accuracy: reused Task1 attempt returned type-not-found, no backend observation. | ./artifacts/t1-run-records.json:22-34; saved scratch/issue915-probe-sol.md |
| 2 | Terra attempt record | Verified accuracy: fresh Agent call returned `Agent type 'issue915-probe-terra' not found.` | Actual tool result; saved scratch/issue915-probe-terra.md; attempt table below |
| 3 | Wonder attempt record | Verified accuracy: fresh Agent call returned `Agent type 'issue915-probe-wonder' not found.` | Actual tool result; saved scratch/issue915-probe-wonder.md; attempt table below |
| 4 | Does a no-allowed-tier model reach the gateway successfully? | UNVERIFIABLE: reuse Task1's evidence-backed inability, not a new request. | ./artifacts/t1-run-records.json:57-69 |
| 5 | Excluded smoke candidates | Verified local-only evidence: Ember, glm-5.4 and qwen4-max are outside the resolved local tier union; neither gateway catalog membership nor served backend was observed. | ./artifacts/t1-run-records.json:37-55 |
| 6 | Scratch preservation and cleanup | Verified: four exact copies confirmed, only four active originals removed, no unmatched project agent remains. | ./artifacts/t3-cleanup.log:1-10; ./artifacts/scratch/ |
| 7 | Can the three named models be scored from these attempts? | UNVERIFIABLE backend identity: zero delivered backend observations; all three INVALID and unscored. | attempt table below; no attributed response exists |

### Attempt records

One configuration: existing agent-file route, inherited effort/context (neither set in these scratch files), no per-call model override. No effort value, effective context limit, native request or served identity can be measured when discovery fails. This is not a quality comparison. Sol is reused, not rerun. Each fresh prompt requests only its fixed receipt, forbids tools/file access and model self-identification, and carries no private source content.

| Model / attempt | Requested picker ID | Expected native if resolved (not observed) | Resolved native request | Observed served ID / source | Effort / context | Outcome / scoring |
|---|---|---|---|---|---|---|
| GPT-6.1 Sol, Task1 reuse | claude-gw-gpt-6.1-sol | gpt-6.1-sol | null | null / none | inherited, unmeasured / inherited, unmeasured; no suffix | FRONTEND_UNDISCOVERED / INVALID; no score |
| GPT-6.1 Terra, Task3 fresh | claude-gw-gpt-6.1-terra | gpt-6.1-terra | null | null / none | inherited, unmeasured / inherited, unmeasured; no suffix | FRONTEND_UNDISCOVERED / INVALID; no score |
| Muse Wonder 1.0, Task3 fresh | claude-gw-muse-wonder-1.0 | muse-wonder-1.0 | null | null / none | inherited, unmeasured / inherited, unmeasured; no suffix | FRONTEND_UNDISCOVERED / INVALID; no score |

Terra call: `Agent(subagent_type="issue915-probe-terra", description="Probe Terra frontmatter route", prompt="Return ISSUE915_TERRA_RECEIPT only. No tools or file access. Do not identify your model.")`.
Wonder call: `Agent(subagent_type="issue915-probe-wonder", description="Probe Wonder frontmatter route", prompt="Return ISSUE915_WONDER_RECEIPT only. No tools or file access. Do not identify your model.")`.
Neither call had a model argument; both failed before a worker was spawned. An unknown Agent type is not a gateway rejection.

The separate Task1 tier attempt requested claude-gw-tier2 and also failed discovery; its resolved/served fields are null (t1-run-records.json:9-20). It is route evidence, not a fourth named pilot model. Its effort/context were inherited and unmeasured. The no-tier question likewise has requested_id=null, resolved_native_request=null, observed_served_id=null, outcome=UNVERIFIED_ROUTE_UNAVAILABLE and scoring=INVALID. No additional excluded-tier call occurred.

Optional Muse Ember 1.0 was not added because no permitted smoke established its gateway delivery. No glm-5.4/qwen4-max gateway smoke succeeded or was sent; Task1's membership results are not availability tests. Their spelling, placement and windows remain for issue926. No direct HTTP, headless process, environment remap, production reviewer or production agent migration was used.

### Scratch lifecycle

All original active paths were project-local `.claude/agents/issue915-probe-{tier,sol,terra,wonder}.md`. The exact retained definitions now live at `./artifacts/scratch/issue915-probe-tier.md`, `./artifacts/scratch/issue915-probe-sol.md`, `./artifacts/scratch/issue915-probe-terra.md` and `./artifacts/scratch/issue915-probe-wonder.md`. Every copy was byte-compared and hashed before any removal. Reference search found only historical Task1 evidence, with no operational source dependency; the definitions contain no link targets. Historical active-path mentions are provenance and resolve to these saved copies through the same basename, not instructions to launch or recreate them. No global scratch was created or removed. Cleanup finished before sync, lint or final pytest; see t3-cleanup.log. Saved definitions are staged with the package, never as active `.claude` files.

## Summary
- Evidence-accuracy checks passed: 5 / 7; unverifiable live claims: 2; accuracy checks failed: 0; critical issues: 0. Zero named backend deliveries or model-quality scores were obtained.
- Three selected models, one configuration, two fresh calls plus one reused call. Decide's full matrix, a per-role runner, an eval framework and production agent migration are not built.
- A named ID is not a pin: production retains silent fallback. Any later evaluation must stop new scoring for unserved, substituted or unknown served identity. Requested/resolved/served fields stay separate; self-identification and nearby audit lines do not prove attribution.

## Issues Found
| # | Severity | Location | Issue | Required Fix |
|---|---|---|---|---|
| L1 | MINOR | Actual Agent lookups | Fresh project types were not discovered in this running session. | Keep the attempts unverified and unscored; a future discoverable-agent run is needed for live delivery evidence. No workaround is authorized. |
| L2 | MINOR | Served identity and excluded-tier access | No attributable backend response was observed. | Preserve null fields and INVALID; do not claim gateway denial or acceptance. |

## Confidence Gate
- Confidence: "Verified: 5/7 | Unverifiable: 2 | Unchecked: 0 | Confidence: 100%". Template bookkeeping metric5/(7-2)*100 covers evidence accuracy only, not availability, model quality or backend confidence. Zero named deliveries are verified.
- Tool engagement: direct source reads, two actual Agent lookup attempts, Task1 evidence reuse, reference search, four exact copy comparisons and scoped cleanup. Tool counts are not reconstructed from memory.
- Unchecked items: none among the seven declared claims. Unverifiable items:4 and7, blocked by missing discoverable types and attributable backend responses.
- This report's PASS means accurate observation records, not successful named-model delivery. Independent task QA decides plan compliance.

## QA Complete
VERDICT: PASS

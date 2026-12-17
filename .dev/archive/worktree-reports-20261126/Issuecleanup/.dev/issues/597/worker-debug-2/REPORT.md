# Troubleshoot Report
**Target**: issue 597 research routing bypasses available Context7 and Tavily
**Type**: bug
**Tier reached**: 1
**Confidence**: 0.67 (independent text-level hypothesis calibration, not runtime repair confidence)
**Status**: partial
**Escalation reason**: none (quick depth caps Tier 1)
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/issues/597/worker-debug-2/doc-context.md
**Duration**: 1049 seconds (11:49:47Z to 12:07:16Z)
**Date**: 2026-11-24T12:07:16Z
**Analyzed commit**: a7ae3dd30fcf88aaab655c37e94e58e121c2d863
## Summary
The historical delegated research bypass did not reproduce in the coordinator's current sample: the documentation case began with Context7 and the current-information case began with Tavily, and neither delegated. This establishes that direct research used the preferred tools in those two cases, not that the historical issue is fixed or that agent tool access is healthy in every route. No unique runtime cause is established; delegate-specific capability evidence remains missing, and this worker was not authorized to start another model session.
## Documentation Context
The source already assigns Context7 to documentation and Tavily to current web information and includes MCP-over-native guidance. Native websearch and local inspection remain valid fallback/specialized routes. Existing research-agent source declares both proxy and direct research MCP tools; runtime exposure is separate. No relevant release specification was found by the restricted discovery branch. No documented constraint was overridden.
Card: /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/.dev/issues/597/worker-debug-2/doc-context.md.
## Diagnosability Context
**Verdict**: insufficient. **Complexity**: trivial (one structural signal: directory scope spans several files). **Captured bytes (failing run)**: unobserved; current non-failing captures were read. The local instruction surface has no executable delegate-selection logger; the existing streams show top-level calls but do not explain a delegated choice. This is a soft warning, not a non-trivial hard-stop; no new probes or instrumentation ran.
Card: /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/.dev/issues/597/worker-debug-2/diagnosability-context.md.
Pending coverage: /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/.dev/issues/597/worker-debug-2/diagnosability-tasklist.md.
## Diagnosis
**Root cause**: UNDETERMINED - producer menu unavailable.
**Cause class**: Other (instruction routing gap candidate).
There is no local runtime producer menu or observed failing delegated arm in the supplied current sample. The empty table is not evidence that a cause was excluded. Source inspection supports a text-level omission of an explicit pre-delegation research capability check, but neither that omission nor the current successes establish historical causality.
**Pending observation M1**: capture of an actual delegate selection, its effective relevant tools and its first call/result is absent. Predictions are unknown for both truth and falsity of the candidate because this sample never delegated. A child missing the needed tools and using native calls would be consistent with the candidate; a capable MCP-first child would contradict only that particular run's bypass; no delegation, missing roster or incomplete/error capture is inconclusive. No causal discriminator was executed.
## Evidence
1. /home/coder/workspaces/worktrees/IronClaude/issue-597/.dev/issues/597/captured-run/run1.jsonl:15-23: init advertises research MCP tools; actual tool events are Context7 resolve, Context7 docs query, then Tavily extract; result reports `spawned:0` and `is_error:false`.
2. /home/coder/workspaces/worktrees/IronClaude/issue-597/.dev/issues/597/captured-run/run2.jsonl:15-31: Tavily search is first, then Context7 resolve, Tavily extract, Context7 docs query, WebFetch to npm's registry, Tavily extract and Tavily search; result reports `spawned:0` and `is_error:false`. Some tools were requested in the same assistant turn; this is event order, not a claim of serial execution.
3. /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/src/superclaude/core/CLAUDE.md:22-26 assigns `Official library/framework docs` to Context7, `Web search, current information` to Tavily, and calls flags advisory. The ten core rules at lines 34-43 do not add a research delegate-capability check.
4. /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/src/superclaude/core/RULES.md:192-199 already states `MCP > Native > Basic`, delegates complex operations, and names Context7 for docs. This is not an absent-MCP-policy defect.
5. /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/src/superclaude/agents/deep-research.md:5-19 lists proxy/direct Tavily and Context7 tools; lines 41-43 name preferred search/extraction and documentation tools. No new research-agent roster is established as necessary.
6. /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/src/superclaude/core/RESEARCH_CONFIG.md:114-117 includes native local files, simple explanations and code generation; lines 139-141 preserve native websearch as Tavily fallback and Tavily search as Context7 fallback.
7. /home/coder/workspaces/worktrees/IronClaude/issue-597/.dev/issues/597/owner-grant.md:6-7 limits the grant to two coordinator-created captures, not any further run or outward action.
8. Parent bounded JSON parse (`uv run python -I -c`, `itertools.islice(f,80)`) exited 0: run1 has 3 tool calls, run2 has 7, neither has a Task call, both result events report zero spawned agents; no `tool_result.is_error` flag found. Captured output is retained at /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/.dev/issues/597/worker-debug-2/tier1-observation.md. This does not certify every tool payload/answer correct.
## Proposed Fix
No causal fix established. A conditional, bounded improvement is one clear research-routing rule in /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/src/superclaude/core/CLAUDE.md: prefer Context7 for library documentation and Tavily for current information, confirm a promising page before expanding search, check the proposed delegate's required tools or do the lookup directly, and preserve explicit native/local fallback conditions. Existing agent and research profiles need no speculative redesign. A text-contract regression check would prove that wording remains present, not that live tool routing is fixed. Delegated-route runtime evidence is a separate prerequisite for any repair claim; no patch, test, installation or new model run was performed.
## Risk + Rollback
No production behavior changed and no runtime rollback is needed. A future overbroad native-tool ban could break local inspection or suitable machine-readable endpoint checks; a demand for unavailable exposure proof could block otherwise useful research. Keep unknown capabilities explicit, allow direct lookup, and do not treat agent frontmatter or static tests as live verification.
## Follow-up tasks
None outside the issue's requested routing and verification scope. No issue, comment, push or paid run was initiated.
## Grounding Gaps
- UNVERIFIED: historical backend health, effective loaded instruction set, effective delegate tools, and frequency beyond the recorded incident. The supplied summary's historical recovery account was treated as attributed context, not independently re-investigated in this current-sample task.
- UNVERIFIED: forced delegation, interactive behavior, other model aliases/providers, native-only/unavailable-MCP fallback, and routing after a proposed fix. One ordinary prompt per case is one current sample, not statistical coverage.
- Configured model alias is `claude-gw-tier2`; assistant events label `gpt-6.1-sol`. These metadata fields do not establish physical model/provider identity; no broader model claim is made.
- The run2 WebFetch queried a machine-readable npm endpoint while research MCP tools were also requested. This is not native-first research and is not proof Tavily was unavailable. A blanket claim of complete Tavily exclusivity would be unsupported.
- Parent Augment retrieval on pushed master succeeded. Restricted discovery/diagnostic analysts lacked Augment in their effective tool roster and used local Grep/Read; negative results are scoped, not exhaustive. Codegraph readiness was fresh, but Markdown is not indexed.
- No current failing delegated arm, no proved comparator, no runtime repair claim; pending M1 remains unobserved. No behavior tests or additional captured research sessions ran; the prescribed diagnostic and verification subagents did run.
## Next Steps
The coordinator should retain this as a partial diagnosis and distinguish the verified current direct-route successes from the conditional instruction improvement; do not close the issue as repaired on this evidence.
Pending M1: actual delegation event, effective child tools, first research call and result, with parent/child provenance. The report stays `partial` until M1 has evidence that distinguishes the relevant claim; unknown true/false predictions remain inconclusive, a missing-tool native child is consistent, and an MCP-first capable child contradicts only that run's bypass, not historical causality. No-delegate and incomplete/error captures prove neither side. No automatic new run is recommended or authorized; any further paid capture is solely a coordinator/owner decision outside this grant.
No implementation or remediation command follows this diagnostic run.
## Audit
Artifacts under /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/.dev/issues/597/worker-debug-2/:
- tier1-hypothesis.md: one text-level hypothesis, independently calibrated in tier1-calibration.md.
- doc-context.md and wave1_5-branch-A.md, wave1_5-branch-B.md, wave1_5-branch-C.md: discovery and constraints.
- diagnosability-context.md, diagnosability-tasklist.md and wave1_6-branch-A.md, wave1_6-branch-B.md: observation limits and pending coverage.
- execution-locus.md, producers.md and tier1-observation.md: provenance and bounded capture readout.
- audit.log: grounded searches and final machine-readable outcome.
- evidence-validation.md: independent PASS, 7 file citations verified, zero dropped, one command passed through without re-execution. Prior partial status retained; PASS is evidence validation, not runtime repair proof.
No Tier 2 fan-out or adversarial fix debate; quick depth stops at Tier 1. No Tier 3 remediation.
## Pipeline Hardening Closure
HC0 not run: applicability unassessed on this inconclusive quick-depth off-ramp. No hardening proof, effective-input proof, replay, waiver or caught-escape claim is made. Default wire value `not_applicable` is not an earned boundary-scan verdict. Rerun permission is no for new worker-started model sessions, not a claim that existing artifact reading is blocked.

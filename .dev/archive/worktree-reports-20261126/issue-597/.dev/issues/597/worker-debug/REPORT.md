# Troubleshoot Report

**Target**: issue 597, ordinary research bypasses available Context7/Tavily through unsuitable delegation
**Type**: bug
**Tier reached**: 1 (grounding and diagnosability only)
**Confidence**: 0.0 (unestablished causal confidence, not a calibrated score; hypothesis/calibration skipped at the evidence stop)
**Status**: blocked
**Escalation reason**: none (capture-capability stop before hypothesis gate)
**Test is wrong**: false
**Behavior is documented**: false (no observed behavior established)
**Doc context card**: .dev/issues/597/worker-debug/doc-context.md
**Duration**: 459 seconds to draft checkpoint
**Date**: 2026-11-23T22:40:24Z

## Summary
Historical causal diagnosis is blocked because no original delegate/tool trace is supplied and this run has artifact-only access to that session. Source inspection confirms a bounded instruction gap: the core rules do not explicitly require checking a research delegate's tools, while an existing research agent already declares and prioritizes the research MCP tools. This is consistent with the reported incident, not proof of its cause or a universal routing default. The next discriminating evidence is the original session's tool availability, delegate selection, first tool call and fallback/error record.

## Documentation Context
The architecture describes an instruction-based framework, not an executable universal research router. Existing research-agent instructions prefer Tavily web search/extraction and Context7 documentation, preserving unavailable-tool fallback and native local-file handling. No release contract was found in the scoped current/complete lookup. Architectural documents are current by the mtime/header heuristic only; checkout times do not establish semantic freshness. Full discovery and constraints: .dev/issues/597/worker-debug/doc-context.md.

## Diagnosability Context
**Verdict**: insufficient. **Complexity classification**: trivial (score 1: inspected surface spans more than two files). **Captured bytes**: n/a (audit-time only).
Wave 1.6 stopped on historical capture capability, not on the non-trivial complexity rule: zero usable routes to the actual historical event sequence were established in supplied artifacts. Existing eval/terminal sinks could support a future authorized capture, but cannot reconstruct an absent past trace. No hypothesis work, source instrumentation or model replay followed the stop. Round 1 of 3; this is not a cap stop.
Full card: .dev/issues/597/worker-debug/diagnosability-context.md. Measurement tasklist: .dev/issues/597/worker-debug/diagnosability-tasklist.md.

## Diagnosis
**Root cause**: UNDETERMINED - producer menu unavailable. No comparable passing run is proven (comparator=none).
**Cause class**: Other: conversational instruction/delegation boundary, runtime cause unestablished.
**Falsifiers**:
- Core M-route: pending because the original transcript is absent. True/false values remain unknown until a trace shows available parent MCPs, delegate capability and first call/error. An incompatible delegate with available tools is consistent, not causal proof; contrary captured events refute that instance; missing/error/ambiguous events are inconclusive.
- Core M-control: pending because no proven comparable control or authorized model replay exists. Both predictions are unknown; a current captured route alone neither proves nor refutes the past; incomplete output stays unobserved. CONTROL-PROOF: unknown.
No discriminator was executed. Source instructions and current host tool descriptions are not substitutes for captured failing-run events. root_cause_summary remains empty.

## Evidence
1. `src/superclaude/core/CLAUDE.md:22-26` names Context7 documentation and Tavily current-information roles; only the Flag column is advisory.
2. `src/superclaude/core/CLAUDE.md:32-43` contains ten core rules, including Auggie-before-significant-edits, but no explicit research-delegate tool-capability check in that section.
3. `src/superclaude/core/RULES.md:192-199` already says MCP > Native > Basic, context7 for docs, and agent delegation for complex work. The general MCP preference is not absent.
4. `src/superclaude/agents/deep-research.md:5-22` declares direct/proxy Context7 and Tavily tools; `src/superclaude/agents/deep-research.md:41-43` makes them primary and native web tools conditional fallbacks.
5. `.dev/issues/597/accuracy-check.md:7` explicitly records the historical transcript and broader root cause as unknown. This is prior-evidence provenance, not independent runtime proof.
6. `src/superclaude/cli/eval/claude_process.py:170-205` exposes stream-json and separate output/error destinations; `tests/cli/eval/test_pty_lifecycle.py:204-221` persists terminal output. These are future capture leads, not the failing run.
7. `src/superclaude/hooks/scripts/auggie-flag-clear.sh:22-29` logs only matching Auggie events with pending state, not a complete research delegation trace.

## Proposed Fix
No causal fix established. A conditional small instruction change could explicitly prefer Context7 docs, Tavily current information, capable delegation or direct orchestrator lookup, and candidate-page confirmation before more search, while retaining legitimate native/local fallback. It is not an implementation plan or proof of runtime correction. Do not add an agent, broaden a host agent's tools, redesign depth profiles or change the installer on the evidence available here. No source fix was applied or authorized by this diagnosis-only invocation.

## Risk + Rollback
The main risk is mistaking static tool declarations or new instruction wording for observed routing compliance. No source change or diagnostic instrumentation needs rollback. Protocol bookkeeping added this branch/venue's first round to the existing shared counter and retained its unrelated key; the new lock file remains. The local UV run created an ignored virtual environment and installed the checkout/dependencies there, not a shared/global installation.

## Follow-up tasks
None filed. The primary missing-evidence work is retained below; no outward action was taken.

## Grounding Gaps
- No captured failing-run output corpus: observation_paths is explicitly empty. No historical frequency, latency, answer-quality or server-failure measurement exists from this run.
- Parent Augment and codegraph were available; restricted branch analysts did not expose Augment and used native fallback. Markdown was unindexed (graph:empty); this does not establish missing code or callers.
- Initial 80-line scout read exceeded the token limit due long embedded rows; a bounded 28-line header read recovered without inferring unread content.
- No routing test, paid replay, shared/global install, source edit, commit, push or GitHub write ran. No causal calibration was performed after the capture stop. The round script completed its assertions and recorded round 1; this is bookkeeping, not a routing regression test.

## Next Steps
The coordinator must resolve the missing evidence before any causal remediation. Core M-route stays pending until an owner-supplied original transcript has provenance and actual delegate/tool/error events; predictions remain justified unknown, with consistent/refuted/inconclusive meanings above. Core M-control stays pending until a separately authorized comparable capture retains the actual question, effective tools and first call; current behavior is not historical causal proof. The existing capture sites are leads for isolated invocation-site fixtures, not ready-to-run commands. Do not automatically rerun, bypass the audit, install, execute this measurement proposal or start a fix. No remediation plan was created, so the worker's plan-approval boundary was not reached.

## Audit
Hypothesis cards: none, skipped by the Wave 1.6 capture stop. Adversarial debate: not reached. Audit log: .dev/issues/597/worker-debug/audit.log. Counter snapshot: .dev/issues/597/worker-debug/diagnosability-rounds.json. Execution locus: .dev/issues/597/worker-debug/execution-locus.md. Independent evidence validation: PASS for publication validity, seven Evidence items verified and zero dropped; no structural assertion fired. Validation report: .dev/issues/597/worker-debug/evidence-validation.md. The validator suggested partial for the evidence limitation; the preexisting capture-capability blocked contribution takes precedence. No routing correctness or historical causality is certified.

## Pipeline Hardening Closure
HC0 not run - applicability unassessed because the diagnosability stop skips Waves 1.7-4.5. The default contract value is not_applicable, not an assessed non-applicability verdict or a proof of closure. No hardening cards or known escapes caught are claimed; waiver_status=none, backtest_status=not_run. The capture-capability block is not a blocked-on-authorization verdict: unknown permission was not converted to refusal, and generic future sinks were not claimed to expose the historical datum.

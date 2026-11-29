# QA Research Evidence: Model-route probe

- **Topic:** Agent-call schema, agent-file route, no-tier gateway observation
- **Date:** 2026-11-29
- **Phase:** research-evidence
- **Fix cycle:** 0 / 2
- **Template:** /home/coder/.claude/templates/modularization-template-review/qa-research-evidence_report_template.md
- **Scope:** Evidence accuracy, not a gateway availability or model-quality verdict. Unrun, undiscoverable and unknown-served cases never count as live success.

## Overall Verdict: PASS

This verdict means the observations below are recorded accurately. It does not mean named-model delivery or gateway access passed a live check. Independent task QA still owns the implementation verdict.

## Items Reviewed

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Can Agent.model directly carry a named or tier picker ID? | SCHEMA EXCLUDED. The exposed enum permits only sonnet/opus/haiku/fable. No invalid-schema call was sent; this is schema inspection, not a reproduced runtime rejection. | ./artifacts/t1-agent-schema.json:2-6 |
| 2 | Does the documented agent-definition route accept a full ID and outrank inherited model defaults when no call override is passed? | DOCUMENTED. Select literal frontmatter plus Agent(subagent_type), not environment interpolation, remapping or a generated dispatcher. | ./artifacts/t1-official-docs.txt:2-15 |
| 3 | Is a force override active? | Both model-default and force variables are unset; printenv exit1, no environment change. | ./artifacts/t1-agent-schema.json:7 |
| 4 | Have existing tier-pinned definitions been exercised without a model override? | HISTORICAL FRONTEND ACCEPTANCE during the required issue claim: issue-worker-t3 and issue-worker-t1 launches had no model argument, non-error tool results and produced their claim artifacts. These are not fresh smoke calls or served-backend proof. Do not rerun those workers outside their issue-protocol-only contract. | ./artifacts/t1-run-records.json:71-75; installed issue-worker-t3.md:6 and issue-worker-t1.md:6 |
| 5 | Fresh scratch tier definition | FRONTEND UNDISCOVERED: Agent type issue915-probe-tier not found. No resolved native request, served ID or quality score. | ./artifacts/t1-run-records.json:9-20 |
| 6 | Fresh maintained named definition | FRONTEND UNDISCOVERED: Agent type issue915-probe-sol not found. Expected native gpt-6.1-sol was not observed as a request or response. | ./artifacts/t1-run-records.json:22-34 |
| 7 | Do excluded smoke candidates fall outside valid current allowed-tier data? | Local tiers command exits0 and lists seven tiers. Ember, glm-5.4 and qwen4-max each return membership exit1 and are absent from that resolved model union. This is local membership, not gateway listing or availability. | ./artifacts/t1-run-records.json:37-55; src/superclaude/skills/ccsession-tag/models.py:893-904 |
| 8 | Can this session establish no-allowed-tier gateway acceptance using the permitted route? | EVIDENCE-BACKED INABILITY: both new project types are undiscoverable, and no attributable catalog/response for an excluded smoke ID is available through this route. No extra scratch definition or gateway request was sent. Local forwarding is not downstream acceptance. | ./artifacts/t1-run-records.json:57-69; src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:706-711 |
| 9 | Does a maintained named ID actually reach its requested backend here? | UNVERIFIABLE through this session's discovered types. Do not infer success from docs or historical tier workers. | ./artifacts/t1-run-records.json:22-34 |
| 10 | Does the gateway accept a model in no allowed tier? | UNVERIFIED. No qualifying attributed response exists. A future permitted agent-file smoke must establish it, not a direct HTTP/headless workaround. | ./artifacts/t1-run-records.json:57-69 |

## Summary

- Checks passed: 8 / 10 observation claims; checks failed: 0; unverifiable live claims: 2; critical issues: 0. These are evidence-accuracy counts, not model-quality or availability scores.
- Selected configuration route: author a project agent definition before it is discoverable, place a literal maintained picker ID in model frontmatter, then call Agent(subagent_type) with no model argument. Humans author the same file; skills and agents select the same type. Existing alias calls remain untouched. No new router, generator, environment remap or headless process.
- Current limitation: the project agent directory was absent at intake; after the two files were written, both actual lookup attempts still returned type-not-found. This proves failure to discover these files in this running session, not a universal hot-reload rule. Official passages retrieved did not settle reload behavior. No restart was performed.
- Native request and served identity are null for both failed scratch attempts. Every attempt is INVALID for scoring. A receipt or model self-identification would not prove identity anyway. Proxy served audit samples only the first8192 response bytes (local-gateway-alias-proxy.py:1033-1048), and a separate response line has no guaranteed same-record request pairing.
- Active scratch files: .claude/agents/issue915-probe-tier.md and .claude/agents/issue915-probe-sol.md. Task3 retains final copies under package artifacts, confirms them, then removes the active originals before sync or full pytest. Never stage these active .claude files.
- Existing issue-worker pins, E-TIER-UNAVAILABLE behavior, production agents and runtime proxy code are unchanged. GLM/Qwen placement and windows remain with issue926. Task3 reuses the no-tier inability record; it does not claim an unrun request happened earlier.

## Issues Found

| # | Severity | Location | Issue | Required Fix |
|---|---|---|---|---|
| L1 | MINOR | Current Agent lookup | Newly authored project agent types are unavailable in this running session. | Record unsupported attempts, preserve scratch evidence, and require a discoverable-agent follow-up for live named delivery; no workaround is authorized here. |
| L2 | MINOR | Gateway-side identity/access | No attributed response for a named or excluded-tier request was obtained. | Leave availability and no-tier acceptance unverified and unscored. This is an allowed evidence-backed inability, not a claim the gateway denied access. |

## Confidence Gate

- Confidence: "Verified: 8/10 | Unverifiable: 2 | Unchecked: 0 | Confidence: 100%". Computed template metric:8/(10-2)*100, scoped strictly to recorded evidence accuracy. It is not100% confidence in backend delivery. Zero fresh backend deliveries were verified.
- Tool engagement: actual schema inspection, official-doc retrieval, two Agent lookup attempts, local tiers read and three membership checks are recorded above. Read/Grep confirmed alias generation and both callers (models.py:701,889), proxy fallback/forwarding/audit, installed pins and prior claim artifacts. Aggregate tool counts are not reconstructed from memory.
- Unchecked items: none among the ten declared claims. Unverifiable items:9 and10, for the discovery and attributable-response limits stated in their rows.

## QA Complete

VERDICT: PASS

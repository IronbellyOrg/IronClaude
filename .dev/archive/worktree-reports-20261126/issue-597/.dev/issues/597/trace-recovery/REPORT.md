# Troubleshoot Report

**Target**: issue 597, direct owner-requested follow-up after the settled diagnostic worker
**Type**: bug
**Date**: 2026-11-23T23:37:59Z
**Status**: partial (historical route observed; no live server health or fix verification)
**Confidence**: not newly calibrated; this addendum reports recovered events, not a fresh full protocol run

## Summary
Both original local transcripts were recovered, so the earlier missing-trace blocker no longer applies to understanding this incident. The parent delegated a current CLI documentation question to the guide agent whose advertised tools omitted Context7/Tavily; the child performed ten native WebFetch calls and no research MCP call before the user interrupted it. This confirms a delegation capability mismatch in this instance, not a universal routing default or a failed MCP backend. No production instruction or test was changed by this follow-up.

## Documentation Context
`src/superclaude/core/CLAUDE.md:22-26` assigns Context7 to documentation and Tavily to current web information, with only flags advisory. Its core rules at `:32-43` lack an explicit research-delegate capability check. `src/superclaude/agents/deep-research.md:5-22,41-43` already provides a declared MCP-capable destination and conditional native fallback. No new agent, tool permission expansion or installer change is established as necessary.

## Diagnosability Context
The original trace is now readable locally, replacing the prior artifact-only assumption that no capture route existed. Original parent and child records are linked by the Agent tool result, historical branch and session identity; fingerprints and selected events are retained in `evidence.md`. Historical backend health and a corrected-route run remain unobserved. No additional diagnosability counter round, paid run, fresh worker Dispatch or approval was created.

## Diagnosis
**Observed routing mechanism**: the parent selected a domain-relevant but native-only guide for a lookup that carried Context7-first instructions. The delegated context advertises only Glob/Grep/Read/WebFetch/WebSearch for that guide, and the child's actual external calls stay on WebFetch. The parent did not perform a direct MCP lookup before delegation in the captured first request. Tool availability was lost across this delegation boundary; the symptom is not explained by a recorded Context7/Tavily error or a server outage, since neither was attempted.

**Causal limit**: the event sequence and advertised capability mismatch are observed; hidden model reasoning and historical MCP connectivity are not. The absence of a capability-check rule is an evidenced instruction gap and a justified repair target, not experimental proof that adding wording alone changes future model decisions. This follow-up does not assign a newly calibrated confidence or claim a completed fix.

## Evidence
- Original parent physical records 29,39,41 identify the advertised roster, guide selection and matching child.
- Original child physical record 18 is the first native external fetch. All actual child tool-use records count ten WebFetch, two Read, one Glob and three Grep, with zero Context7/Tavily calls.
- Child record 91 and parent record 67 independently record user interruption and killed state.
- Parent record 79 is the user's research-tool question; record 84 is the assistant's retrospective explanation, treated as corroboration only.
- Full local source paths, hashes, timestamps and extraction boundaries: `evidence.md`. No original private transcript is copied into distributable source or published.

## Proposed Fix
Proceed on the current, source-backed acceptance criteria rather than waiting for more historical evidence. The smallest supported proposal is an explicit rule in the canonical core entry point: use Context7 first for official library/framework/SDK/CLI documentation, Tavily first for current web information; check the proposed delegate's effective tool access before handing off, otherwise do the lookup directly. Confirm a likely Tavily result's page before more searches. Retain native/local tools for appropriate scope and unavailable/error cases, with disclosed fallback reason. Keep existing research agents and depth profiles unchanged unless separate verification demonstrates a defect there.

This remains diagnosis and a repair recommendation, consistent with the original command without --fix. It is not an approved implementation plan. No source edits, commits, installation or external posts were made.

## Risk + Rollback
Do not confuse a source tool declaration with actual connected MCP access. Conversely, the historical guide roster and native calls now are evidence, not guesses. Future acceptance should observe documentation routing, current-information routing, unsuitable-delegate handling and legitimate fallback without imposing a blanket native-tool ban. There is no production change to roll back. Retain the earlier report and settled contract as historical records; this addendum supersedes their missing-trace assessment, not their worker lifecycle state.

## Grounding Gaps
- Historical Context7/Tavily server health remains unknown; no failure or successful response was captured from them.
- No default frequency, latency or answer-quality comparison is established by one interrupted incident.
- No fixed-route live replay or regression test ran; the original display-setting answer is outside this diagnosis and remains unverified.
- A complete new troubleshooting protocol/calibration was not run; this is the owner's requested local trace recovery and evidence update, with independent review of this addendum.

## Next Steps
The missing-transcript prerequisite is resolved. Carry the narrow core-instruction repair and focused static guard into the next authorized design/implementation step, then verify actual routes and legitimate fallbacks. Do not wait for deletion/loss confirmation or require the owner to recreate the historical run. The prior settled worker remains settled; no lifecycle message uses its old Task or Dispatch IDs.

## Audit
New user-owned follow-up, authorized by: `Look for the trace files locally, if cant find assume they were deleted or lost and proceed 2ithout them`. No loss assumption was needed because original evidence was found. Source originals remain untouched; only issue evidence/report/index files change. The previous report/contract/counter are preserved. Independent citation review: PASS, 19 verified items, zero dropped and three explicitly passed-through search/hash/URL-topic claims; see `review.md`. Review certified evidence validity, not backend health or a completed fix. Parent's runnable assertions also passed for original hashes, linkage, exact tool counts and interruption; no source original was modified.

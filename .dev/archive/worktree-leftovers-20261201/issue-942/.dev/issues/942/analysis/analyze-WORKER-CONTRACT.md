# Code analysis for #942: worker prompt identification

## Scope and method

Standard analysis, with no depth override, following the installed analyze command. Target: `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`; supporting review covered the merged contract, launch guard, sweep and watcher changes recorded in the scout.

Baseline: `origin/integration` at `aa48fb18e9a3709be069cb336db831a8b6d38ad9`. The Coordinator checkout is older than this reference. Findings use the reference's file contents and merge patches, not the checkout's older line numbers. Git reference searches and file reads were used; no source was changed.

Codegraph: index_state=fresh, checked_at=2026-11-30T13:00:41Z; degraded: graph:unlisted

Access: CLI readiness only. The graph describes the Coordinator checkout, not the integration reference. Codegraph MCP lookup tools and Auggie were unavailable, so the codebase pass used Glob, Grep, Read and read-only Git reference inspection. No graph results were used as integration evidence.

## Prioritized findings

### Medium — the issue's source locations are stale, but the underlying ambiguity remains

On the checked reference, S3's empty-prompt condition is at `src/superclaude/core/WORKER-CONTRACT.md:124`, S11's unknown-state veto at `:132`, A3's positive idle/empty check at `:139`, and the input veto at `:141`. The issue cites `:128`, `:136` and `:141-144`; those are no longer the right locations for the stated rules.

The rules still do not define how to tell an unaccepted suggestion from actual input. A targeted search for ghost text, autocomplete suggestions and unaccepted suggestions in integration's source, tests and docs returned no matches. This is not proof that an external terminal API cannot distinguish them. The reported terminal incident was not reproduced during this pass.

Recommendation: obtain read-only evidence from an isolated terminal for an empty prompt, an unaccepted suggestion, a real draft, and a draft with a suggestion. Determine whether the available representation reliably exposes the difference before changing permission to send. Assumption: this can initially be investigated without changing an external terminal implementation. If the distinction remains uncertain, preserve S11 and send nothing.

### Medium — the fix must reach the newer continuation guidance as well as liveness checks

PR #944 added two issue-pipeline continuation paths in `src/superclaude/core/WORKER-CONTRACT.md:323-324`. Both depend on an idle, empty prompt. The wake order at `:321` also places the probe before the send. These are additional consumers of any shared definition of an empty prompt; neither path is permission to bypass the input veto.

The current contract additionally has S12 and API-error continuation guidance at `:133` and `:171-179`. Preserve its requirement to prove that the turn and automatic retries have ended; classifying a suggestion is not proof of an idle session.

Recommendation: define the distinction once in the shared contract, then reference it consistently from S3, A3 and the continuation bullets. Keep real drafts, unknown evidence, busy sessions, person prompts, pending asks and the existing send limits protected. Do not add a new sender or a second retry allowance.

### Medium — static contract checks cannot establish terminal behaviour

`tests/skills/test_worker_contract.py` checks required phrases, including the acknowledgement rules at `:324-330`, through `test_contract_states_rule` at `:1013-1014`, with removed-rule negative checks at `:1242-1248`. PR #944 also added continuation checks; the explicit idle-prompt requirement is pinned at `:4007`.

These are appropriate places to pin new guidance, but they do not exercise suggestion rendering or prove a safe terminal detector. The targeted reference search found no suggestion-specific fixtures under source, tests or docs.

Recommendation: extend positive and removed-rule checks for the clarified distinction and unchanged veto. If investigation finds a detector that needs changing, add paired suggestion/draft fixtures to its own tests rather than treating a wording check as runtime proof.

## Quality, safety, performance and architecture assessment

- Quality: the contract and its phrase checks provide an existing home for a small, shared clarification. Avoid separate inconsistent definitions in each send path.
- Safety: no new vulnerability was established. The main regression risk is overwriting a real draft or interrupting a busy/person-prompt session. Grey text alone must not become permission to send.
- Performance: no measured bottleneck was established. Avoid adding repeated probes outside the existing costly-probe limits.
- Architecture: this is currently a coordinator-guidance and terminal-observation problem. A specific repository-owned detector or external API change is Not known yet. The sweep remains read-only, and watcher authorization changes are not a suggestion detector.

## Merged-change assessment

- #944: directly relevant contract/test changes add continuation consumers of the idle-prompt rule. Its launch-guard patch adds coordinator-only `advance` classification; it does not inspect screen styling or fix suggestion handling.
- #945: contract-path resolution and allowed-root checks in sweep models/probes/classification and their tests. No prompt-input distinction is added.
- #946: watcher Status-mover authorization and same-second marker handling, corresponding tests and design notes. No prompt-input distinction is added.
- #941: reference/configuration/fixture updates unrelated to prompt observation.
- #940: research and task material only; its merge has no source, test, docs or plugin changes outside that material.

## Verification plan and limits

1. Capture the isolated terminal cases above without clearing or accepting suggestions in a real person's session. Include busy output, a person prompt and unknown/stale observation as veto cases.
2. After a bounded contract change, run the contract tests, including positive and negative checks. Add detector tests only if a detector is identified and changed.
3. Run the full test suite, lint and component-sync verification as requested by the issue. These checks were not run during this read-only accuracy pass; the Coordinator checkout would not test the integration reference's current content.
4. Verify the permitted send only in an isolated, positively idle session, and verify that drafts, busy sessions, person prompts and ambiguous evidence remain blocked. Do not treat accepted input alone as proof that a worker resumed.

Runtime terminal styling, the original “close it by hand” incident, frequency and the external read API's fidelity are Not known yet. The issue remains open in substance; the accuracy verdict is out_of_date because its locations and list of affected contract consumers need updating.

# /sc:analyze — ccsession effort-incompatibility recovery (#517)

## Scope and grounding

Standard-depth static analysis, following the installed `/sc:analyze` command without a depth override. Main target: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`; accompanying routing tests, tier resolution, model data and worker pin were inspected.

- Default branch: `origin/integration`, commit `4e35750e716ae01fc657b44362629a95e7f8061f`.
- Checkout: `0dd726d181a15e4cb2c0cf9e4b9fb0ed0f91cfe6`. A scoped Git diff confirmed that the ccsession skill directory, tier tests and lookup-worker definition match `origin/integration`.
- Codegraph: index_state=fresh, checked_at=2026-11-24T23:28:23Z; degraded: none
- Graph access: CLI readiness only (version 1.6.2, index up to date); the required graph MCP lookup tools are not available. As the command requires for CLI-only access, discovery and evidence use Glob, Grep and Read. Auggie is also unavailable in the tool list.
- No source edits, tests, live gateway calls or inspection of private runtime settings/logs. No analysis template exists in the installed issue-protocol templates directory; this output follows the analyze command's required scope, severity, impact, metrics and recommendation sections.

## Discovery and request flow

The affected subsystem is the Python standard-library HTTP proxy, not provider configuration or the tier-membership system. Tier requests and allowed named-model requests share `Handler._forward_tier`. Its bounded model-list walk skips insufficient context windows and existing cooldowns, replaces only the model field, and forwards the otherwise unchanged request. It streams successful responses immediately. Error handling separates usage failures, counted server failures, request-size failures and the newer image-incompatibility case.

PR #738 added a request-local skip without parking the model for a specific image rejection. That is a reusable precedent, not a fix for the effort error. PRs #516 and #518 changed the lookup worker's effort and tier pin rather than this shared routing code.

## Prioritized findings

### Medium — the reported effort rejection still stops the list walk

**Evidence:** proxy lines 396–433 contain no rule for `This model always engages in thinking and cannot be disabled; please use low, high, or max`. Lines 844–847 forward effort unchanged. The server-error status set at line 933 excludes 400; the image exception at lines 956–961 only matches `allowed values: ['text']`. The supplied effort-only error therefore reaches the unchanged-response return at line 962, without trying the next model.

**Impact:** a default-medium request can fail despite a compatible backup. This is verified as a static routing result for the supplied error, not as a fresh measurement of today's provider behavior. Current live effort support is Not known yet.

**Smallest complete recommendation:** narrowly recognize the reported effort-incompatibility 400 and move this request to the next eligible model in the existing loop. Do not change the request's effort, tier membership or worker pin. This is a recommendation for design, not an approved implementation choice; the issue also permits a retry with low effort.

### Medium — a plain switch-rule addition violates the no-parking acceptance criterion

**Evidence:** every nonempty switch reason reaches `cool_down` at lines 914–932. That helper writes `_cooldowns[model]` at lines 471–475. Server-failure accounting is separate at lines 478–498 and 933–944. The image-specific skip at lines 956–961 calls neither helper.

**Impact:** treating this compatibility error as a health/usage failure would remove the model from other requests that it could answer. The issue explicitly requires a following high-effort request to use the same model. Existing named-model shared-park behavior is pinned by tier tests at lines 3642–3651.

**Recommendation:** keep this new compatibility case outside usage cooldown and server-failure counting. Leave existing failure counters and timers unchanged; do not reset them merely because a request is incompatible.

### Medium — exhaustion reporting must distinguish incompatibility from usage

**Evidence:** the current loop retains `size_error` and `text_only_error` separately (lines 834–838). Terminal handling at lines 966–987 provides size/image-specific messages, including a retryable 429 when other eligible models are parked. The generic terminal branch at lines 988–993 says all models are out of usage.

**Impact:** adding only a loop `continue` for effort rejection could falsely report quota exhaustion when every available model rejected the request. Reusing the image state unchanged could falsely blame an image. Mixed size, image, effort and parked-backup outcomes need explicit precedence.

**Recommendation:** preserve a request-compatibility error for exhaustion reporting, preserving the original diagnostic when no compatible model exists. Distinguish temporarily unavailable alternatives from proven incompatible alternatives. Do not claim a parked model was tested for effort support. Keep the existing size-error precedence and image-specific behavior intact.

### Low — existing regression coverage does not pin the effort case

**Evidence:** the tier-test search found no `always engages` or medium-effort rejection scenario. Existing tests at lines 1048–1060 pin unrelated request-error pass-through; lines 1075–1101 pin backup-size behavior; lines 1104–1149 cover image skips and terminal outcomes; lines 3540–3554 and 3579–3596 cover server-failure thresholds and unchanged accounting for request errors.

**Recommendation:** extend the existing scripted gateway fixture rather than add a capability cache or a new provider abstraction.

## Regression plan

1. Adaptive thinking plus medium effort: first model returns the exact supplied 400, backup succeeds; assert model call order and unchanged effort on the backup.
2. Follow with high effort: original model answers again; verify no compatibility-triggered cooldown or server-failure count change.
3. Cover streamed and non-streamed requests, tier aliases and allowed named-model routing through the shared handler.
4. Preserve unrelated first-model 400 pass-through, oversized-backup skipping, context-window eligibility and existing usage/server cooldown behavior.
5. Cover every available model rejecting effort, no eligible compatible backup, parked backups, and mixed image/size/effort failures without a false quota or image diagnosis.
6. Run focused tier/proxy regression tests after implementation. A live check would require separate authorization and an isolated proxy; none was attempted here.

## Quality, security, performance and architecture assessment

- **Quality:** one confirmed recovery gap and two implementation hazards in the same routing loop. Exact provider-error wording is the known compatibility boundary; do not broaden to every HTTP 400.
- **Security:** no new security defect established by this pass. Preserve allowed-tier selection and existing credential-redacted audit logging; no extra raw request/response logging is needed.
- **Performance:** forwarding to a backup adds one rejected upstream round trip per incompatible request. No latency measurement was run. A cache would add shared state and invalidation beyond the issue's required fix and is not recommended for the first implementation.
- **Architecture:** keep compatibility recovery request-local in the existing handler used by tier and named-model callers. Provider configuration, caller defaults and tier contents are separate concerns and out of scope.

## Metrics and implementation roadmap

- Reviewed primary handler: lines 823–993, a single ordered model walk.
- Prioritized items: 3 Medium (one current defect, two change hazards), 1 Low (missing targeted regression).
- Runtime tests executed: 0. Live reproductions executed: 0.
- Estimated effort: 8 hours in one subsystem: 2 hours design/error-outcome choices, 2 hours focused implementation, 3 hours regressions, 1 hour focused verification and documentation.
- Sequence: settle request-local fallback versus low-effort retry in design; implement the chosen narrow recovery; add failure-first coverage and terminal-outcome guards; verify existing behavior. No implementation decision or live-call authorization is inferred from issue comments.

## Limits

The historical request captures, traffic counts, benchmark comparisons, settings and deployment addresses in the issue were not independently re-measured. Today's provider acceptance of each effort value is Not known yet. This pass establishes that the current source still returns the supplied effort rejection unchanged and identifies what a repository fix must preserve.

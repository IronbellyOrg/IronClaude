# Hypothesis: `_forward_tier` has no branch for a model that rejects the request's thinking effort, so the 400 is returned to the caller at proxy:962 and the tier's next model is never tried

**Agent**: root-cause-analyst (formed inline by the orchestrator; no restricted-profile dispatch)
**Tier**: 1
**Timestamp**: 2026-11-24T23:41:00Z
**Cause class**: Missing branch / unhandled error class
**Claim class**: `runtime_behavior`
**Evidence class**: `runtime_repro`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: not_applicable
runs-in=local ccsession proxy process (local-gateway-alias-proxy.py:_forward_tier)

## Claim

`_forward_tier` handles a first-model 400 in only two ways: the oversized-backup rule (proxy:950, backups only) and the text-only image rule (proxy:956). A 400 saying `This model always engages in thinking and cannot be disabled; please use low, high, or max` matches no `SWITCH_RULES` entry (proxy:396-414), is outside the server-error statuses (proxy:933), and is neither of those two 400 exceptions, so it falls to `return self._send_body(...)` at proxy:962 and the caller gets the 400. The other models in the tier are never asked. The model is not parked today (kind=request, count=0), so a naive fix that adds the text to `SWITCH_RULES` would introduce parking via `cool_down` at proxy:915.

## Evidence

- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:396-414` — `SWITCH_RULES` has no entry for this 400; `_TEXT_ONLY` (proxy:422) is image-only.
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:945-947` — logs `kind=request count=...` for any unmatched error.
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:956-962` — only `_TEXT_ONLY` continues; everything else returns the upstream body unchanged.
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:915` — the `reason` branch calls `cool_down(model, ...)`, which is why a plain switch rule parks the model (issue 517 comment: default 1 hour, keyed by model across tiers).
- Command: `uv run pytest .dev/issues/517/worker-debug/repro/test_repro_517.py -p no:cacheprovider --rootdir=. -q --no-header` → `test_current_effort_400_is_returned_and_next_model_never_tried` PASSED (status 400, models_called == ["muse-spark-1.3"], log has `kind=request count=0`) and `test_desired_effort_400_reaches_next_model` FAILED `assert 400 == 200` (captured in `repro/run1.txt`).

## Proposed Fix

Mirror the #738 image precedent, request-local, no cooldown, no failure count: add a module constant for the effort rejection marker (`"always engages in thinking"`), and in `_forward_tier` next to the `_TEXT_ONLY` branch (proxy:956) add `if status == 400 and _EFFORT_REJECT in text.lower(): audit(...); last = effort_error = (status, headers, raw); continue`. Place it before `return self._send_body` at proxy:962 and make the check position-independent (unlike the size rule). After the loop, add an `effort_error` terminal branch beside the `text_only_error` one (proxy:975-987): when other models were skipped for usage, return a 429 wait; otherwise return the 400 with a note that no available model accepts this effort level, never "out of usage". Both terminal branches must also stay truthful when both an image error and an effort error occurred (note names the last-seen class, or a combined note).

Files that would change:
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` — marker constant, one skip branch, one terminal branch.
- `tests/unit/test_ccsession_tiers.py` — new regressions.

Alternative (named in the issue, not chosen here): retry the same model once with `output_config.effort` rewritten to a compatible value. Needs a decision on which value and mutates the caller's request; larger.

Tests that prove it:
- New: effort 400 on the first model, request with `thinking: adaptive` + `effort: medium` → 200 from the second model; both `stream: true` and `stream: false`.
- New: after that, an `effort: high` request is answered by the first model (not parked: `_cooldowns` has no entry and `models_called()` starts with the first model).
- New: every model returns the effort 400 → 400 with the effort note and no "out of usage".
- New: first model effort 400, others cooling → 429 wait, not a refusal.
- New: effort 400 on the only/last model (no backup) → 400 passed through with the note.
- Existing, must still pass unchanged: `test_errors_outside_the_rules_pass_back_unchanged`, `test_backup_rejecting_size_tries_the_next_one`, `test_out_of_usage_switches_and_cools_down`, the three #738 image tests.

## Confidence

Self-reported confidence: 0.9

Per-dimension self-assessment:
- Evidence grounding: 1.0 — every claim cites a read `file:line` of the proxy
- Runtime check: 1.0 — executed reproducer against the real proxy with captured pass/fail output
- Symptom coverage: 0.5 — the proxy-side symptom is reproduced; the live gateway 400 text is only the supplied historical string
- Reproducibility fit: 1.0 — deterministic scripted reproduction
- Fix directness: 1.0 — the fix site is the single place all callers (tier and named-model routes) converge, `_forward_tier`
- Domain coherence: 1.0 — single domain (routing)

## Risks

- A marker that is too broad would swallow real 400s (unrelated 400 test at tests/unit/test_ccsession_tiers.py `test_errors_outside_the_rules_pass_back_unchanged`). The marker string must be specific to the thinking-effort rejection.
- If the next model also rejects medium effort, the request still fails. This is reported truthfully by the terminal branch, not hidden.
- The skip sends the request to a different (possibly weaker) model than the owner picked as first; the rewrite alternative would keep the first model.

## If I'm wrong, it's probably because...

The live gateway wraps the provider text differently from the supplied log line today (the exact wording is historical evidence, not re-observed), so the marker would not match and the fix would silently do nothing. Check the marker against a fresh live capture before merging.

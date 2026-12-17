# Troubleshoot Report

**Target**: issue 517: ccsession proxy fails a tier's requests with HTTP 400 when its first model rejects the default medium thinking effort, and never tries the next model
**Type**: bug
**Tier reached**: 1
**Confidence**: 0.92
**Status**: partial
**Escalation reason**: none
**Test is wrong**: false
**Behavior is documented**: n/a
**Doc context card**: .dev/issues/517/worker-debug/doc-context.md
**Duration**: not measured
**Date**: 2026-11-24T23:43:00Z

---

## Summary

Reproduced against the real proxy: when the first model of a tier answers the effort rejection ("This model always engages in thinking and cannot be disabled; please use low, high, or max"), the proxy returns that 400 to the caller and never asks the next model. The cause is that `_forward_tier` has no branch for this 400; only the oversized-backup and image (text-only) 400s continue to the next model. Status is partial because the Wave 1.5 and 1.6 branch dispatches were done inline (see Grounding Gaps), and the live gateway wording was not re-observed today.

## Documentation Context

- **Relevant refs**: None found for the proxy's behaviour; issue analysis files only
- **Documented behavior**: none documented for effort rejection
- **Restrictions honored**: issue 517 acceptance (no cooldown entry for this 400; other 400s, size rule and usage/server cooldowns unchanged)
- **Restrictions overridden**: None
- **Card path**: .dev/issues/517/worker-debug/doc-context.md

## Diagnosability Context

**Verdict**: unknown
**Complexity classification**: non-trivial
**Captured-bytes (failing run)**: n/a (audit-time only)

Wave 1.6 was evaluated inline, not by the two audit branches. One producer site, no categorical enum, discriminator not required, no hard-stop. The failure is observable from the proxy's own audit log line.

## Diagnosis

**Root cause**: `_forward_tier` handles a first-model 400 in only two ways (oversized backup, text-only image) and returns every other 400 to the caller, so the effort rejection never reaches the next model.

**Cause class**: Missing branch / unhandled error class

**Detailed explanation**: The effort 400 matches no `SWITCH_RULES` entry, is outside the server-error statuses, and is neither the `position > 0 and too_large` case nor the `_TEXT_ONLY` case, so it reaches the final `return self._send_body(...)`. Today it is not parked (it is logged as `kind=request`). A plain `SWITCH_RULES` entry would fix the fall-through but would call `cool_down` and park the model, which the issue forbids. The fix therefore needs a request-local skip like the image one.

## Evidence

- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:396` — `SWITCH_RULES = [` (list runs to line 414 with no effort 400 entry)
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:422` — `_TEXT_ONLY = "allowed values: ['text']"` (image only)
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:915` — `until = cool_down(` (inside `if reason:`, the parking path a switch rule would take)
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:945` — `audit(` of `kind=request count=` for unmatched errors
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:956` — `if status == 400 and _TEXT_ONLY in text.lower():` (the only continue for a non-switch 400, besides the size rule at 950)
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:962` — `return self._send_body(resp.status, headers, raw)  # not a switch error`
- Command: `uv run pytest .dev/issues/517/worker-debug/repro/test_repro_517.py -p no:cacheprovider --rootdir=. -q --no-header` → `1 failed, 1 passed`: the current-behaviour test passes (status 400, only `muse-spark-1.3` called, log has `kind=request count=0`); `test_desired_effort_400_reaches_next_model` fails with `assert 400 == 200` (captured in `.dev/issues/517/worker-debug/repro/run1.txt`)

## Proposed Fix

Mirror the #738 image precedent, request-local, without cooldown or failure count. In `local-gateway-alias-proxy.py` add a marker constant for the effort rejection (`"always engages in thinking"`), and next to the `_TEXT_ONLY` branch add a position-independent `status == 400 and marker in text.lower()` branch that audits, records `last` and an `effort_error`, and continues. After the loop add a terminal branch beside the `text_only_error` one: if other models were skipped for usage, return the 429 wait; otherwise return the 400 with a note that no available model accepts this effort level, never "out of usage" and never the image note. When both an image error and an effort error occurred, the note must name the last class seen or both.

Files to change:
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`
- `tests/unit/test_ccsession_tiers.py`

Tests: effort 400 on the first model then 200 from the next, streaming and non-streaming; a following `effort: high` request is answered by the first model and `_cooldowns` has no entry for it; every model rejects (400 with the effort note, not "out of usage"); first model rejects and the rest cooling (429 wait); only model rejects (400 passed through with note). Existing tests that must stay green: `test_errors_outside_the_rules_pass_back_unchanged`, `test_backup_rejecting_size_tries_the_next_one`, `test_out_of_usage_switches_and_cools_down`, and the three image tests. The existing `_ask(base, model, extra)` helper already takes extra body fields for `thinking` and `output_config`.

## Alternative Fixes Considered

Retry the same model once with `output_config.effort` rewritten to a compatible value (named in the issue). It keeps the owner's preferred first model but mutates the caller's request, needs a choice of value, and is larger. Not approved either way; the issue permits both.

## Risk + Rollback

The marker must stay specific, or real 400s would be swallowed. If the live gateway wording differs from the supplied log line, the fix does nothing silently: capture one live rejection before merging. If the next model also rejects, the request still fails, and the terminal note says so. Rollback: revert the one branch.

## Grounding Gaps

- Wave 1.5 (three documentation branches) and Wave 1.6 (two audit branches) and the Wave 1.7 hypothesis were done by the orchestrator inline, not by dispatched restricted-profile workers. Not a tool failure; chosen for the small scope.
- Codegraph and Augment search were not called; Grep/Read only.
- The effort rejection text and the tier3/GLM-5.3 first-model behaviour are supplied historical evidence (issue 517 body), not re-observed. The reproducer used the scripted stand-in gateway on tier2.
- The choice between request-local skip and effort rewrite is open and was not made by an approver.

## Next Steps

1. Owner decides skip versus effort rewrite (issue 517 allows either).
2. Capture one live effort rejection and confirm the marker string.
3. Implement under `/sc:workflow` then `/sc:implement`, or directly, with the tests above. This run did not use `--fix` and changed no source.

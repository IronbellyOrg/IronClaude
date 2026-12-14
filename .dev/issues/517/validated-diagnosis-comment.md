## Diagnosis validated (2026-11-25)

An independent agent in the issue 517 worktree re-checked the diagnosis against the committed code (commit 4e35750e7) and reran the reproduction. Verdict: **validated** for the code and reproduction claims.

**Root cause.** In `_forward_tier` in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, a first-model 400 continues to the next model in only two cases: the oversized-backup rule and the text-only image rule (`_TEXT_ONLY`). Every other 400 is returned to the caller. The effort rejection ("This model always engages in thinking and cannot be disabled; please use low, high, or max") matches neither, so the next model is never tried. It is not parked today; it is only logged as `kind=request`.

**Why a plain switch rule is the wrong fix.** A `SWITCH_RULES` entry would call `cool_down` and park the model for 3,600 s by default, which this issue's acceptance criteria forbid.

**Reproduction.** Against the committed code: 1 failed, 1 passed (the "desired" test fails with `assert 400 == 200`). Confidence 0.92.

**Proposed fix.** A request-local skip, as in the image case: a 400 carrying the marker "always engages in thinking" continues to the next model, with no cooldown and no failure count. If every model rejects, return the 400 with a note that no available model accepts this effort level.

**Not validated.**
- The live gateway wording was not re-observed today. If it changed, the fix would silently stop matching. Capture one live rejection before merging.
- Skipping to the next model versus rewriting the effort value is still not decided.

**Relation to PR 738.** PR 738 (fixes #737) handles only the text-only image rejection. It does not cover the effort rejection, which still returns 400 at the committed code.

Artifacts: `.dev/issues/517/worker-debug/REPORT.md` and `repro/test_repro_517.py` in the issue 517 worktree.

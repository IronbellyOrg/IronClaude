# Tier 1 observation

## Captured failing-run output (observation corpus)

Run 1 (local, same-shell): `uv run pytest .dev/issues/517/worker-debug/repro/test_repro_517.py -p no:cacheprovider --rootdir=. -q --no-header`, captured in `repro/run1.txt`:

```
.dev/issues/517/worker-debug/repro/test_repro_517.py .F
E   assert 400 == 200
FAILED ...::test_desired_effort_400_reaches_next_model
1 failed, 1 passed
```

Meaning: the real proxy, with the first model of tier2 scripted to answer the supplied effort rejection once, returned HTTP 400 to the caller, called only that one model (`models_called() == ["muse-spark-1.3"]`), and logged `kind=request count=0`. The next model was never tried.

Supplied historical evidence (issue 517 body, not re-run today):
`HTTP 400 invalid_request_error: This model always engages in thinking and cannot be disabled; please use low, high, or max`
`TIER tier3: glm-5.3 status=400 kind=request count=0; error=This model always engages in thinking and cannot be disabled; please use low, high, or max`

## Behaviour definitions

None needed: the claim is about this repo's own control flow, observed in run 1. The provider's accepted effort values come only from the supplied evidence and are not asserted as fact.

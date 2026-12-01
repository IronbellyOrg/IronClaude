# Historical review-severity plan provenance

Ordinary tests still check all 58 cap rows and 25 sweep rows against shipped text. They do not certify where the fixture bytes came from.

Run the original byte-copy comparison explicitly with independently authenticated, authorized external plan tables:

```sh
uv run --offline --no-sync pytest acceptance/review_severity --evidence-dir /path/to/external/plan-tables
```

The directory must contain authentic `cap-edits.yaml` and `sweep-edits.yaml` directly at its root. Never create these by copying the shipped fixtures or reconstructing expected bytes: that is not independent historical proof. Missing input, checkout-contained input, a directory containing the checkout, or linked input fails with `INCOMPLETE` and a nonzero exit, never a skip. No checkout `.dev` records are consulted.

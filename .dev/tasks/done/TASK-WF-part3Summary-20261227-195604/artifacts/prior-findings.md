review: 2 of 4

# Re-review: part 3 of issue 1777

## In plain words

Background: an independent re-check of the repaired plan.
What each answer does: No answer needed.
Risks: a settings file that is not valid text should be skipped, not crash the check (handled while building).

verdict: PASS

F1 and F2 resolved. One note (F5): read the settings file with errors replaced.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "read it with `pathlib` and `re`, not `origin_repo`", "claim": "A settings file with a byte that is not UTF-8 could crash preflight."}
```

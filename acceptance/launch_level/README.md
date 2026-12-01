# Authentic launch observation acceptance

Run from this checkout with an existing environment:

```sh
uv run pytest acceptance/launch_level --observation-evidence-dir /absolute/external/evidence
```

Supply the authentic observation evidence directory, not synthetic probe fixtures. Missing input, an in-checkout path, symbolic links, or missing required files produces INCOMPLETE with nonzero exit, never a skip or approval. No evidence is bundled here.

The production `GOVERNED_LEVELS_ALLOWED` assertion and all seven original authentic checks run together here: main/nested session identity and wrapped self-started turns (H1), real claim binding (H2), all three launch levels (H3), and concurrent context identity (CTX). The gate assertion explicitly invokes every authentic check even when selected alone. Their original assertions remain intact; only the evidence root and checker location are routed differently. The production constant and launch behavior are unchanged.

`tests/hooks/test_launch_level_observations.py` now checks synthetic probe behavior and the pure pending-item rule only. Its green result is not authentic observation approval. Existing pending observations remain declared there with their pre-existing skips; no new skip was added.

This acceptance unit was not run against authentic evidence during separation. Source search found no workflow or release command naming the old observation test nodes outside historical documentation; no required CI or release invocation was changed.

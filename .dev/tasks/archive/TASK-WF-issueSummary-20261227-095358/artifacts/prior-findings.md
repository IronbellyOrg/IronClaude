review: revision after escalation

## Blocking
- F1 Blocking (Decision): the plan relies on `worker-list --full`, which was never observed to work. Decision taken by the worker session (message msg_303aa2d7cc62 told it to decide): do not use the flag. Instead the observer's `parse_page` in src/superclaude/cli/observe/parse.py accepts the reply without a `page` object (one page, no more), and reads the row outcome from top-level `outcome` when `projection` is absent, as src/superclaude/cli/sweep/models.py:162 does for the sweep, and, when neither is present and the row's top-level `state` is `failed` or `stopped`, treats that as the outcome (the recorded reply's failed row has only `state`). The command in adapter.py stays unchanged. Test with the recorded short reply tests/sweep/fixtures/live-worker-list-concise.json. A reply that has a `page` object is parsed as before, and a broken one is still rejected.

## Notes
- N1: remove the review labels "B1" and "(F1)" from the plan text.

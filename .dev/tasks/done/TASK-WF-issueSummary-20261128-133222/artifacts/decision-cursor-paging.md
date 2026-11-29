# Decision B: cursor paging and the ten fixed Orca templates (issue 766)

Ruled by: the owner, in chat, 2026-11-28.

Question: how may the sweep follow worker-list pages while `ALLOWED_ORCA` keeps ten exact read-only templates?

Owner's answer: "A" (add one narrow cursor form). This waives the source's "keep exactly ten templates" constraint for that one call only; the other nine templates and the single writing function stay unchanged.

Allowed argument form and value rules (to be pinned by tests):
- The worker-list call may add `--limit <n>` and an optional `--cursor <value>`, each as its own argument, alongside `--run <run id>` and `--json`. The base call without a cursor keeps working.
- The run id keeps its existing shape check. The limit is a decimal number from 1 to 100.
- The cursor must be a non-empty string, must not start with `-`, must not contain a NUL byte, and must be under a byte cap (copy the cap and checks of `src/superclaude/cli/observe/adapter.py`, `check_cursor`).
- Following pages stops at a page cap (the ledger builder uses 50, `src/superclaude/cli/sweep/ledger.py`) and fails closed on a repeated or lost cursor. A failure or the 90-second Budget ends in an explicit partial-coverage row, never a silent drop. Duplicate worker ids are merged.
- Open point: no live capture of a real second page exists (the issue's capture shows `total: 101` with `hasMore: false` and 98 to 100 workers read). Task 5 should detect a gap from `total` as well as `hasMore`.

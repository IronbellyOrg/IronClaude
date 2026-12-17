# Tier 1 reflection card (UC-1, orchestrator inline pass)

Mode: pre. Spec: `.dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/source.md` (1 line). Tasklist: `.dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/TASK-WF-planWorkPackageW-20261201-045225.md` (7 tasks, 4 phases).

## Coverage and acceptance (qa slice)

Pass 1 found 0 parsed ids (the source has no R-, REQ-, SPEC- or T- ids). Pass 2 inferred 8 rows, each quote-pinned to `source.md:1`; containment matching (threshold 0.6, best single task) mapped 4 of 8: INF-002 (Task 3), INF-003 (Task 2), INF-004 (Task 7) and INF-007 (Task 7). The four unmatched rows are INF-001 (the pointer to the design report), INF-005 (log-only behaviour), INF-006 (exclusions) and INF-008 (plan only); content-level reading below finds each carried by the Constraints section and Tasks 1 to 2. Rows and ratios are in `artifacts/coverage-matrix.md`. `coverage_pct` (parsed-only) is null and `coverage_pct_union` is 0.5. `inferred_count` (8) is greater than `parsed_count` (0), so the parse-density guard sets `coverage_degraded: parsed-sparse` and forbids the Tier 1 stop.

Content-level reading of the unmatched rows: INF-006 (exclusions of W4, W8, the StopFailure hook, E9, W10) and INF-008 (plan only) are constraints carried by the plan's Constraints bullets 1 to 3 and by the file list of Task 7; they have no deliverable task. INF-005 says the hook "logs would-block decisions"; the plan states in Constraints bullet 5 that W1 cannot decide a would-block (K4 to K8 belong to W2 to W4), so every row says `allow` with unknown signals. That is a stated difference from the coordinator's wording, not an omission.

## Findings (orchestrator self-review; a self-review is the biased path, so each is a lead for the reviewers)

- F1 (Medium lead). Task 2 rotates the log with `stat -c %s` and reads the mode-file mtime with `stat -c %Y`. Both are GNU forms. On a system whose `stat` rejects `-c` the size read fails, so the 1 MiB rotation may never run and the log may grow without bound; the plan says only "null when `stat` is missing" for the mtime, and names no fallback for the size.
- F2 (Medium lead). Task 4 acceptance asks that "a throwaway copy" of the script with a line deleted make a named test fail. A reviewer sees only the diff and cannot observe a throwaway copy, so that line may not be checkable from the delivered files.
- F3 (Medium lead). Task 7 says the folders `tests/cli` and `tests/hooks` "passed before the change". The baseline run of this plan covers only `tests/cli/test_install_hooks.py` and `tests/cli/eval/test_hook_adapter.py` (62 passed) and part of `tests/hooks`; the full folders were not shown to pass, and `make verify-sync` failed to finish together with them in 300 s.
- F4 (Note lead). Task 2 writes `session_id` and `payload_session_id` from the same payload value; the design lists both fields (design report section 5, row fields), so the duplicate is the design's, not the plan's.
- F5 (Note lead). Task 2 gives `mode_invalid` precedence over `ok` but says nothing about a row that is both `mode_invalid` and `payload_malformed`.
- F6 (Note lead). The plan puts the handle test before the mode test and the mode test before the payload test; the design report section 3.2 puts the payload tests first. Constraints bullet 5 states the change and its reason.

## Risk surface (analyzer slice)

Blast radius: `_FRESHNESS_SCRIPTS` has one reader (`_copy_scripts`, `install_hooks.py:269`) plus the Makefile verify-sync check; `install_hooks` has two production callers (`install`, `update`) and `deploy_hooks_to` (`hook_adapter.py:183`), which installs the new hook into every per-eval HOME. The real-source tests that iterate every event (`test_install_hooks.py:1189`) pick up `Stop` automatically; the one that breaks is the assertion at `:999`, which Task 3 rewrites in the same task. `plugins/superclaude/hooks/` is a checked-in subset mirror that the plan leaves untouched and flags for the owner. Untested invariant: a Stop that fires inside an eval HOME that inherited `ORCA_TERMINAL_HANDLE` would write a log under that HOME.

## Recommendations (actionability slice)

- Give Task 2 a size fallback that works without `stat -c` (for example the shell builtin read of the file length), or state that Linux is the only target.
- Restate Task 4's "throwaway copy" line as a check the diff can show, for example by naming the assertion that fails.
- Restate Task 7's baseline claim to what was observed, or name the command that proves it.

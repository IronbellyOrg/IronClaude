## Accuracy check for #820

**Verdict:** current

Checked against `origin/integration` at d06928211, and the pull requests merged since the issue was opened (194, list truncated: no). Only the line numbers the issue gives as "around" have moved; every behaviour it relies on still holds, so no deep analysis was run.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "`slo_numbers` ... has no caller in `src/`; only a fixture test and the manual snippet" | still true | `git grep slo_numbers origin/integration -- src tests`: only the definition at `src/superclaude/cli/issue_watch/cycle.py:2343` and `tests/issue_watch/test_slo_helper.py`; the manual snippet is at `docs/designs/issue-watcher-setup.md:468` |
| 2 | "on `integration` the definitions are `SloNumbers` and `slo_numbers` ... (around lines 2094 and 2114)" | changed (lines only) | `SloNumbers` is now at `cycle.py:2323` and `slo_numbers` at `cycle.py:2343` on `origin/integration` (the issue says "around"; the files moved by about 230 lines, mostly from PRs #946, #1031, #1066) |
| 3 | "the shared reader `AuditLog.read_tail` opens only `audit.jsonl` and `audit.jsonl.1`" | still true | `src/superclaude/cli/issue_watch/audit.py:260` docstring: "Files `.2` to `.4` are never opened"; `_ROTATIONS = 4` at `audit.py:132` |
| 4 | "it must use a read budget above `STATUS_TAIL_BYTES`" | still true | `STATUS_TAIL_BYTES = 256 * 1024` at `audit.py:138`; it is the default `budget_bytes` of `read_tail` |
| 5 | "the reader's race argument needs a budget below `ROTATE_BYTES`", so a handle-identity guard (`st_dev`, `st_ino`) must be added first (DC-1) | still true; guard not built | `ROTATE_BYTES = 5 * 1024 * 1024` at `audit.py:131`; the comment at `audit.py:134-137` ties the budget to the race argument; `audit.py` has no `st_ino` comparison (the only ones are in `record.py` and `cycle.py` for other files); design text at `docs/designs/issue-watcher.md:775` |
| 6 | "`docs/designs/issue-watcher.md` (section 10.3, "SLO helper")" | still true | `docs/designs/issue-watcher.md:750` heading "10.3 SLO helper"; line 775 says the W12 caller is not built and carries DC-1 |
| 7 | "the live test record (`docs/designs/issue-watcher-live-test.md`, PR 1097) still lists U5, U9 and U11 as not run" | still true | `docs/designs/issue-watcher-live-test.md` lines 112 to 114 and 134 say NOT RUN for U5, U9, U11; the file was last changed by commits cc0b2115e and 7396e53d2 (PR 1097 is merged, 2026-12-02) |
| 8 | "The ship gate was opened on 2026-11-25 (PR 851)" | still true | PR #851 "Open watcher ship gate", merged 2026-11-26T04:06:32Z (the merge is on 11-26 UTC); `src/superclaude/cli/issue_watch/launch.py` |
| 9 | "the exact date of the first live enable is not written in any place read" | still true (not checked beyond the files read) | no date found in `docs/designs/issue-watcher-live-test.md`; left open |
| 10 | Plan files `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`, `DECISIONS.md` and the techref are on `integration` | still true | all three paths exist in `origin/integration` (`git ls-tree`) |
| 11 | "FU-10 SLO review with `slo_numbers` ... after 7 days live" | still true | `docs/designs/issue-watcher.md:869` |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1031 | Alert on bad cycles and read audit tail in status | `src/superclaude/cli/issue_watch/audit.py`, `cli.py`, `cycle.py` | Added the shared reader `AuditLog.read_tail` that the W12 caller would extend; shifted `slo_numbers` line numbers |
| #946 | Re-arm and same-second claim marker | `audit.py`, `cycle.py`, `github.py`, `predicates.py` | Audit and cycle changes; no effect on the four numbers' requirements |
| #1066 | Claim a Ready issue with no stage | `audit.py`, `cycle.py`, `launch.py`, `predicates.py` | Shifted `cycle.py` lines only |
| #1015 | Raise daily claim cap | `cycle.py` | None on the issue |
| #1092 | Read operation id and record live test | `launch.py` | None on the issue |
| #851 | Open watcher ship gate | `launch.py` | Starts the clock for the 7 days only once a live enable happens; the enable date is still unknown |
| #856 | Release integration into master | `launch.py` | None on the issue |

<!-- sc:issue:accuracy-check -->

# Code analysis: issue watcher daily cap (#1013)

## Scope and method

Followed the installed `/sc:analyze` command's Discover, Scan, Evaluate, Recommend and Report flow at standard depth (no `--depth`). This is a read-only static pass over `src/superclaude/cli/issue_watch/`, the cap tests in `tests/issue_watch/`, and the four documentation files named by the issue. Baseline: `origin/integration`, commit `6cc2e8291258e25d6fce531a72137ee8a7b0002e`; all source line references below refer to that commit, not the older Coordinator checkout (`e20e8cce6d4ed41657556467783f4ffee71f3171`). Git object contents were inspected directly, with Read on their saved tool outputs.

Codegraph: index_state=stale, checked_at=2026-12-01T08:24:43Z; degraded: graph:stale

Access: none. No codegraph or Augment MCP tools are listed in this worker's tool inventory. The readiness guard found a running `codegraph.js init/index` process, so CLI status was skipped and no initialization or index mutation was attempted. Continued with Glob, Grep, Read and read-only git inspection. The analyze command names an output outline, not a separate report template; the sections below follow that outline.

## Discovery and architecture

- `cycle.py:34-36`: candidate limit 10, per-cycle launch limit 1, daily cap 6. The requested production change is only the daily constant, to 50.
- `cycle.py:943-952`: `_day_cap_reached` adds real-store counts and any dry-run shadow launches still in the same time window, then compares with `DAY_CAP`. The two admission checks raise `day_cap` (`:1134`, `:1301`). Neither needs a new algorithm.
- `record.py:478,724-738`: the window remains 24 hours, counting timestamps in `(now - 24 h, now]` from entries and `consumed_log`. No ceiling is implemented in this counting helper, and its six-item unit fixtures are not themselves a six-launch policy.
- `cycle.py:1632`, `cli.py:159`, `audit.py:78`: status count, text output and skip reason are independent of the ceiling. `dispatch.py:27` documents that each repository applies its own cap.
- Documentation has nine explicit cap statements to update: technical reference `:1742`; watcher design `:380,794,823`; setup runbook `:215,234,366,443`; status-pipeline note `:149`. The FU-11 estimate in setup `:679` is optional scope, as the issue states.

## Severity-rated findings

### Medium — the issue's acceptance-test recipe cannot exercise the new ceiling

Evidence: `tests/issue_watch/test_cycle.py:4638-4690`. The test permits at most one launch per cycle, advances 30 minutes each time, and runs only 48 cycles per day. Changing `capped = min(count, 6)` to 50 while retaining 48 cycles cannot produce 50 launches for the existing 50- and 99-issue cases. The first-day total assertion will fail. The issue's Step 4 instruction that the cycle counts can stay because 48 half-hours span a day is therefore incorrect, even though the overall feature request remains valid.

Recommendation: keep production cadence unchanged; change only this test's clock interval and number of cycles so it has more than 50 opportunities within one day and still advances exactly 24 hours between day starts. One concrete option is 96 cycles at 15-minute intervals per day. That permits a cap observation after the 50th launch, then tests rolling release of the slots on day two. Update first/second-day expectations, comments and the final `count <= 12` completeness condition to match two days at a cap of 50. Preserve independent literal expectations; do not derive the expected ceiling from the constant under test. Include 49, 50 and 51 among boundary cases; keep 99 for the two-day case.

### Medium — the dry-run rescale also needs its clock-boundary adjustment

Evidence: `tests/issue_watch/test_cycle.py:4391-4421`. Besides seven issues/cycles and six shadow timestamps, the fixture advances `24 * 3600 - 7 * 60 - 1` seconds before the exact-window boundary checks. After 51 one-minute cycles that subtraction must reflect 51 elapsed minutes, or the purported just-before-boundary observation is already past the boundary. The issue does not mention this dependent edit.

Recommendation: update the candidate setup, loop, expected would-launch results, shadow count and elapsed-time subtraction together; preserve the final just-before/exactly-24-hours assertions. Rework the final decision-list expectation within the existing 10-candidate budget rather than assuming one capped cycle examines all 51 issues. Keep the real dispatch store byte-identical during dry runs.

### Low — record-test counts are fixture cardinalities, not the policy threshold

Evidence: `tests/issue_watch/test_record.py:1591-1634` and `record.py:734-738`. Keeping the six-entry fixture is correct for membership, immutability and reset preservation. The comment at `:1596` saying six reaches the cap, and the test name at `:1632` claiming a new issue still hits the cap, become misleading at 50. Replacing unrelated literal counts with 50 without expanding the fixture would make correct tests wrong.

Recommendation: preserve the small fixture and numeric membership assertions, and reword the policy-specific comment/name. Rescaling the entire fixture is unnecessary for this issue.

### Low — some issue citations are already inaccurate

For example, the half-open-window test begins at `test_cycle.py:3176`, with its seed at `:3181`, and the consumed-log test begins at `:3187`, with its seed at `:3192`. The issue lists several of these four lines earlier. The technical-reference cell already cites obsolete helper/window locations; refresh those particular references when changing the cap cell, without expanding into a general documentation rewrite.

## Quality, security and performance assessment

The narrow change adds no dependencies, interfaces, persistent fields, migrations or trust-boundary logic. No new security finding was identified in this scoped static pass; this is not a whole-watcher security audit. A cap of 50 permits about 8.3 times the previous daily claim-session volume, not 50 concurrent sessions and not 50 launches per cycle. Actual resource consumption and queue throughput were not measured. Existing per-cycle bounds, approval checks, storage locking and launch-count semantics must stay unchanged. The separately reported blocked-claim counting problem is not fixed here.

## Implementation and validation roadmap

1. Change only `cycle.DAY_CAP` in production code, from 6 to 50.
2. Rescale the cap admission tests to 49/50 and preserve exactly-at/one-second-inside the 24-hour boundary and consumed-log coverage.
3. Correct the acceptance-test schedule and dry-run boundary arithmetic described above; update the long-run rolling-window ceiling assertion.
4. Keep record membership fixtures small and remove only misleading cap-specific wording.
5. Update the nine numeric cap statements across the four documents. Preserve unrelated sixes, error codes, retry behavior, scheduler settings and optional store-growth work.
6. Run `uv run pytest tests/issue_watch/` after implementation. Review the status count and `day_cap` skip tests as regressions, then perform the project's broader checks as appropriate. Search for cap-specific sixes rather than demanding every occurrence of 6 disappear.

No tests, builds, live watcher cycles or launches ran during this analysis. Test pass/fail after the proposed change is Not known yet. No source files, runtime state or GitHub objects were changed.

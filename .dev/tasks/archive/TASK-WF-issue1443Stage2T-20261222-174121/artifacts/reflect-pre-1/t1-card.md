# Tier 1 reflection card (UC-1, mode pre)

spec: .dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/source.md
tasklist: .dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md
codegraph: index_state=stale (graph:stale); Grep, Glob and Read were used.

## Coverage matrix (Step 1B.0, two passes)

Parsed rows (Pass 1, ID_REGEX over source.md lines 63 to 67), exact match against the `Covers:` lines of the tasklist (lines 30, 50, 68, 87, 104):

| Requirement | Matched tasks | Method | Source |
|---|---|---|---|
| REQ-1443001 (source.md:63) | Task 5 | exact | parsed |
| REQ-1443002 (source.md:64) | Task 5 | exact | parsed |
| REQ-1443003 (source.md:65) | Task 1, Task 2, Task 3, Task 4 | exact | parsed |
| REQ-1443004 (source.md:66) | Task 2, Task 3, Task 4, Task 5 | exact | parsed |
| REQ-1443005 (source.md:67) | Task 2 | exact | parsed |

Inferred rows (Pass 2, quote-pinned; containment rule, threshold 0.6, computed by a script, not by judgment):

| Id | Quote | Citation | Best task, ratio | Result |
|---|---|---|---|---|
| INF-001 | The implementation must choose a bounded reading method, not a new policy for ignoring missing evidence. | source.md:18 | Task 2, 0.40 | none |
| INF-002 | Finish only the large-worktree half: read Git state, or obtain equivalent reliable state another way, when output size alone would currently cause failure. | source.md:35 | Task 2, 0.44 | none |
| INF-003 | Keep refusal of executable filters, failed or malformed reads and genuinely missing evidence, and preserve ask detection and relay behavior. | source.md:35 | Task 2, 0.53 | none |
| INF-004 | Do not redo the removed-worktree exemption already delivered by PR #1445 or the later ended-worker handling from PR #1596. | source.md:35 | Task 5, 0.31 | none |
| INF-005 | the remaining acceptance check must prove successful worktree reading, not just that the watcher can seed. | source.md:35 | Task 2, 0.56 | none |
| INF-006 | Preserving the existing security checks is required, but changing security policy is not in scope. | source.md:37 | Task 1, 0.12 | none |
| INF-007 | Handle large Git output with bounded reading or a reliable alternative, preserving filter safety and genuine read failures | source.md:24 | Task 2, 0.50 | none |
| INF-008 | Reproduce output beyond 8 MiB and cover successful large-worktree reads, filter safety, and genuine read failures | source.md:25 | Task 4, 0.53 | none |
| INF-009 | Verify large-worktree observations permit seeding while unreadable sources remain incomplete and existing removed-worker, ask detection, and relay behavior remains intact | source.md:26 | Task 2, 0.37 | none |
| INF-010 | Run targeted and full regression checks, lint, sync verification, and scope review | source.md:27 | Task 2, 0.20 | none |

Numbers: parsed_count 5, inferred_count 10, coverage_pct 1.0 (parsed only), coverage_pct_union 0.3333, unmapped_requirements [], unmapped_requirements_union [INF-001 to INF-010], S_dev_density 0.6667 (union), coverage_degraded parsed-sparse (inferred_count 10 greater than parsed_count 5), S_scope 5 tasks, S_domains 2 (code, tests).

The containment rule compares prose with prose and under-matches: every inferred row restates intent the tasks cover in different words (for example INF-003 and INF-005 are the acceptance bullets of Task 2 and Task 4). Reviewers must judge each inferred row against the tasks themselves, not trust the 0.6 threshold.

## Observations of the single-agent pass (grounded)

- O1. Task 2 batches `check-attr` input by 1 MiB and 20,000 paths (tasklist:50). The probes.py walk today passes the whole `ls-files` output at once (probes.py:1389 to 1392); the plan keeps `ALLOWED_GIT` unchanged (tasklist:19) and so reaches the same argv.
- O2. Task 1 adds `limit` to `_git` (probes.py:411) and keeps the default message `output over 8388608 bytes` (probes.py:448), which the existing boundary test pins (test_probes_allowlist.py:2173).
- O3. `GitFake.__call__` has the signature `(cwd, *args, timeout=10.0, stdin=None, binary=False)` (tests/sweep/conftest.py:78); Task 1 adds `limit` there, which is needed before Task 2 passes `limit=` to `_git`.
- O4. The deadline for the attribute walk uses `time.monotonic` (Task 2) while `Budget` has its own injectable clock (probes.py:198); Task 3 patches `probes.time.monotonic`.
- O5. Task 4 builds more than 8 MiB of `ls-files` output with `git update-index --index-info`; status over the same index would also exceed 8 MiB, so one test covers both calls.
- O6. Task 5 calls `probes.read_worktree` with a stand-in `_git` and feeds the observation (tests/coord_watch/test_observation.py uses `source`, `payload`, `settled`, `gone`).
- O7. No finding of the single-agent pass is a blocker; residual risk is the strictness change in Task 2 (count equality of attribute triples) against fakes in existing tests.

## Rubric scores (self-reported, to be re-graded blind)

Citation grounding 0.90, Coverage completeness 0.85, Deviation-classification clarity 0.80 (UC-1 has no deviations; plan-versus-spec gaps are classed as findings), Risk surface coverage 0.80, Recommendation actionability 0.85.

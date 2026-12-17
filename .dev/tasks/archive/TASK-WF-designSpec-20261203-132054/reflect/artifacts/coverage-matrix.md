# Coverage matrix (UC-1, Pass 2 inferred rows, containment rule 0.6)

parsed_count: 0 (no labelled ID of the forms R-n, REQ-n, SPEC-n, T-n in the spec outside fenced blocks)
inferred_count: 71 (valid) / 0 (dropped at emission)
coverage_pct (parsed): null
coverage_pct_union: 0.9014 (64 of 71)
coverage_degraded: parsed-sparse
S_dev_density (union): 0.0986
tasks: 18

| id | source line | quote | match | ratio |
|---|---|---|---|---|
| INF-001 | source.md:77 | published by the same function, generalised by one parameter (the suffix), under the name `report.stem + ".json"` | Task 6 | 0.73 |
| INF-002 | source.md:79 | The JSON is still printed to standard output, unchanged, so the ask relay and any script keep working. | Task 6 | 0.64 |
| INF-003 | source.md:80 | A failure to publish the JSON file is not fatal: one stderr line `[sweep publish] json file not written: <reason>`, exit 0, report and stdout unchanged. | Task 6 | 0.93 |
| INF-004 | source.md:81 | `tests/sweep/test_readonly.py:445` asserts the folder holds exactly `[report.name]`; it changes to the report name plus the JSON name. | Task 6 | 0.79 |
| INF-005 | source.md:87 | A survival test (V-1) pins every current key and its type. | Task 8 | 0.67 |
| INF-006 | source.md:89 | Per row, one new object. Its name is chosen here: `detail`. | Task 10 | 0.89 |
| INF-007 | source.md:109 | `phase`, `approval`, `admission`, `evidence_packet` and `tests_review` are never set and are not exported. | Task 8 | 0.75 |
| INF-008 | source.md:115 | The allow-list `ALLOWED_GIT` and `check_git_args` (`probes.py:312-315`) stay exactly as they are. | Task 7 | 0.9 |
| INF-009 | source.md:117 | WP-1 adds a second reader over the same bytes and stores a normalised `owner/name` in `WorktreeState.origin_repo`. | none | 0.58 |
| INF-010 | source.md:122 | One fixed template over fields already in the row: `"{class}: {evidence}"` | Task 8 | 0.75 |
| INF-011 | source.md:123 | an optional `<login>/`, then `issue-<N>`, then optionally `-<words>` | Task 8 | 0.8 |
| INF-012 | source.md:124 | only when `origin_repo` is in a one-entry constant `LINKABLE_REPOS = {"ironbellyorg/ironclaude"}` | Task 8 | 1.0 |
| INF-013 | source.md:145 | names matching `^\d{8}-\d{6}-sweep(-\d+)?\.json$` in that folder only (no recursion) | Task 10 | 0.83 |
| INF-014 | source.md:149 | Open once with `O_RDONLY \| O_NOFOLLOW \| O_CLOEXEC` | Task 10 | 1.0 |
| INF-015 | source.md:150 | Read at most `SWEEP_FILE_MAX_BYTES + 1` bytes from that descriptor. | Task 10 | 1.0 |
| INF-016 | source.md:151 | Parse with a hook that rejects duplicate object keys. | Task 10 | 1.0 |
| INF-017 | source.md:151 | Require `schema_version == 1` | Task 10 | 1.0 |
| INF-018 | source.md:152 | Drop `asks` immediately after parsing so question text is never held by the observer's new code (FR-15). | Task 10 | 0.62 |
| INF-019 | source.md:154 | passes `observe/sanitize.sanitize` | Task 10 | 1.0 |
| INF-020 | source.md:155 | Reasons are fixed codes (`no-file`, `not-regular`, `too-large`, `parse`, `duplicate-key`, `schema`, `unreadable`). | Task 10 | 1.0 |
| INF-021 | source.md:182 | Age comes from `collected.end`, computed with the injected clock the view already uses | none | 0.4 |
| INF-022 | source.md:182 | A `collected_end` more than `SKEW_TOLERANCE_S` in the future shows "clock skew". | Task 12 | 1.0 |
| INF-023 | source.md:183 | "stale" is shown only when `--sweep-max-age <seconds>` is given. | Task 12 | 0.86 |
| INF-024 | source.md:184 | With no limit set, no last good data is shown | Task 12 | 0.83 |
| INF-025 | source.md:184 | the age is under four times the limit | Task 12 | 1.0 |
| INF-026 | source.md:188 | An empty, absent or `UNKNOWN` dispatch id | Task 13 | 1.0 |
| INF-027 | source.md:190 | one inspector line "sweep rows N, observer rows M, sweep cut: yes or no" | Task 13 | 1.0 |
| INF-028 | source.md:191 | the LINKED SESSION desk pane reuses it | Task 13 | 1.0 |
| INF-029 | source.md:191 | No new list column in this issue | Task 13 | 1.0 |
| INF-030 | source.md:192 | lifecycle word with a text label (reads under NO_COLOR and ASCII) | Task 13 | 1.0 |
| INF-031 | source.md:193 | `("open session", "cannot open sessions from here")` | Task 15 | 1.0 |
| INF-032 | source.md:193 | "ask relay: last complete scan <time>" | Task 15 | 1.0 |
| INF-033 | source.md:194 | Row facts shown verbatim from the file: class, rule, evidence, policy, `safe_to_close.reason` (FR-18). | Task 13 | 0.69 |
| INF-034 | source.md:198 | gain only: the sweep state code, the file age in whole seconds, and per row the lifecycle word | Task 14 | 0.92 |
| INF-035 | source.md:198 | Paths and branches are screen-only. | Task 15 | 0.67 |
| INF-036 | source.md:202 | `CycleResult` gets one optional field `sweep: SweepRead \| None = None` | Task 11 | 1.0 |
| INF-037 | source.md:203 | The read is skipped when the chosen file's `st_mtime_ns` and size are unchanged since the last read | Task 11 | 0.78 |
| INF-038 | source.md:203 | This is a file read, not an Orca call: the 5-call cap and the 15 s budget | Task 11 | 0.71 |
| INF-039 | source.md:204 | gets `--sweep-dir` and `--sweep-max-age`; both optional. | Task 11 | 1.0 |
| INF-040 | source.md:205 | gets matching sweep fixtures so scale tests can run with no live sweep | Task 11 | 0.75 |
| INF-041 | source.md:217 | adapter templates and `FORBIDDEN_PREFIXES` equal a stored copy | none | 0.5 |
| INF-042 | source.md:218 | Render at 160, 116, 80 columns, NO_COLOR and ASCII, with the sweep group present and absent | Task 17 | 1.0 |
| INF-043 | source.md:226 | line 47 says a frozen worker carries the frozen marker | Task 1 | 1.0 |
| INF-044 | source.md:226 | say two exports in the same second overwrite each other | Task 2 | 1.0 |
| INF-045 | source.md:226 | gets the parallel-experiment case | Task 3 | 0.75 |
| INF-046 | source.md:229 | `inspector_line_bound` update (`view.py:1227`) | Task 13 | 0.8 |
| INF-047 | source.md:230 | inventory `tests/observe/test_fixtures.py` `make_rows` and the fixture variants | Task 4 | 1.0 |
| INF-048 | source.md:230 | add only the missing combinations | Task 5 | 1.0 |
| INF-049 | source.md:230 | add the sweep-file cases (absent, stale, oversize, ambiguous join) | Task 18 | 1.0 |
| INF-050 | source.md:249 | the observer's dispatch id and the sweep's `<dispatch>` may differ in form | Task 13 | 0.67 |
| INF-051 | source.md:250 | WP-1 step 1 settles it | none | 0.33 |
| INF-052 | source.md:267 | M-01: gate the sweep-JSON dimension keys on a recorded answer to Q3 | none | 0.56 |
| INF-053 | source.md:268 | M-02: give one task the sweep file's age | Task 10 | 0.71 |
| INF-054 | source.md:269 | M-03: carry `policy` and `safe_to_close.reason` | Task 14 | 0.6 |
| INF-055 | source.md:270 | M-04: the reader checks `observed_at`, `collected`, `scope` and `rows` for presence and type | Task 10 | 0.78 |
| INF-056 | source.md:271 | M-05: the export task depends on the join task. | Task 10 | 0.6 |
| INF-057 | source.md:272 | M-06: Task for the branch carries the branch name, not the whole status header | Task 7 | 0.75 |
| INF-058 | source.md:273 | M-07: a row without a worktree has null path, branch, origin and issue link only | Task 8 | 0.8 |
| INF-059 | source.md:274 | M-08: a test runs the ask relay's `run_sweep` over JSON produced by the changed sweep | Task 8 | 0.8 |
| INF-060 | source.md:275 | M-09: the row-detail wording tasks wait for a recorded answer to Q7 | Task 15 | 0.67 |
| INF-061 | source.md:301 | M2-01: the JSON file is published under the exact path of the report just published | Task 6 | 0.78 |
| INF-062 | source.md:302 | M2-02: the ask-relay line is gated on a recorded Q6 answer | Task 15 | 0.67 |
| INF-063 | source.md:303 | M2-03: the text check "sweep file: not configured" belongs to the view task | Task 13 | 0.7 |
| INF-064 | source.md:305 | M2-05: the failed-read criteria carry the note "no age limit set" in both view tasks. | Task 11 | 0.69 |
| INF-065 | source.md:306 | M2-06: the V-8 hold covers only the line that enables the join, behind a constant `JOIN_ENABLED` | none | 0.5 |
| INF-066 | source.md:309 | M2-07: a skewed read is not last good | Task 12 | 0.67 |
| INF-067 | source.md:311 | M2-09: the boundary grep keeps the design's exception for the file reader. | none | 0.33 |
| INF-068 | source.md:316 | M2-14: the reader bounds the number of folder entries it scans, not only the bytes it reads. | Task 10 | 0.6 |
| INF-069 | source.md:318 | M2-16: name a screen-only place for the ask-relay line, not `_meta` | Task 15 | 0.78 |
| INF-070 | source.md:321 | M2-19: the scale-grid inventory names `tests/observe/conftest.py` as the home of `make_rows` | Task 4 | 0.83 |
| INF-071 | source.md:322 | M2-20: fixture mode never reads the real sweep folder | Task 11 | 0.67 |

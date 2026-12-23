# Evidence validation (second review of the issue 1099 plan)

Three independent evidence-validator runs re-read every citation of the draft report: finding rows 1 to 33, finding rows 34 to 66, and the 60 inferred-requirement rows. Totals: 126 citations re-read, 1 dropped, 1 corrected (line range), 125 kept as cited.

Dropped: row 28 (finding F8, citation plan line 156): the line describes `to_json` and says nothing about `worktreeKey`, `label` or sort position, so it does not support the identity claim. The finding stays on its other citations (plan line 76, source.md lines 87 and 201).
Corrected: row 51 (finding F15): `src/superclaude/cli/sweep/commands.py` line 606 is only `ctx = SweepContext(`; the cited fact needs lines 606 to 607 and the assignment of `now` at line 661. The report cites the corrected lines.
Extra citations that the rendered report adds beyond the finding rows were re-read by the orchestrator: plan lines 123 and 131, `quality-gates.md` line 22, merged-requirements.md lines 211 and 250, `coord_watch/state.py` line 27 and `estimate/estimate_table.py` line 37 (both assign `SCHEMA_VERSION`), `export.py` lines 192 to 231 (the cited range 192 to 248 was cut to 231, where `snapshot_dict` returns). All matched.

## Part A: finding rows 1 to 33

| # | Finding | Verdict (KEEP / DROP / LINE-OFF) | What you saw (one sentence, with the line number) | Correct range if LINE-OFF |
|---|---|---|---|---|
| 1 | F1 | KEEP | Line 92 is Task 5's `fit_budget` step 1, which drops worktree rows from the end until `rest_bytes` plus the document fits `limit`. | |
| 2 | F1 | KEEP | Line 97 contains "drops every row" ("A second fixture whose `rest_bytes` alone exceeds the budget drops every row"). | |
| 3 | F1 | KEEP | Line 162 contains the quote ("keeps `progress` rows for the first worktrees") in Task 9's 100 x 235 x about 86 B fixture check. | |
| 4 | F1 | KEEP | source.md 205 gives step (1), which drops `progress.worktrees[]` rows from the end, and the 1.75 MiB budget. | |
| 5 | F1 | KEEP | source.md 401 (D-002) gives the fixture size: about 86 B per entry, 235 entries per worktree, 100 worktrees. | |
| 6 | F2 | KEEP | Line 69 has the four-task fixture (two complete, one blocked, one untouched) and "phase `running`". | |
| 7 | F2 | KEEP | source.md 188 has "`blocked` (any blocked task and none running)". | |
| 8 | F3 | KEEP | Line 218 has "optional root `progress` holding the consumed progress object (the fields `parse_consumer` keeps...)". | |
| 9 | F3 | KEEP | Line 92 defines `parse_consumer` as tolerant: it validates only known fields and ignores unknown ones, which supports "the fields parse_consumer keeps". | |
| 10 | F3 | KEEP | source.md 248 has "an optional root `progress` holding the document unchanged". | |
| 11 | F3 | KEEP | `snapshot_dict` (192-231) builds the root keys with no `progress` key. The `View` fields it reads are `sweep_state`, `sweep_age_seconds`, `questions` and the collection meta. | |
| 12 | F3 | KEEP | Line 6 has `"additionalProperties": false` at the snapshot root, so a new root field must be declared. | |
| 13 | F4 | KEEP | Line 156 describes the step 2 cut: it empties the `packages` list and adds `packages_omitted`. | |
| 14 | F4 | KEEP | Line 161 contains "only `progress` and the new `packages_omitted` key of a cut `worktrees[]` entry differ". | |
| 15 | F4 | KEEP | source.md 401 says each cut list is emptied and the entry gets one new key `packages_omitted`, which confirms the emptied list is a third difference. | |
| 16 | F5 | KEEP | Line 225 contains "known worktrees over discovered". | |
| 17 | F5 | KEEP | merged-requirements.md 275 has "Known: Fully measurable active worktrees over active plus unknown worktrees". | |
| 18 | F5 | KEEP | source.md 115 lists the project fields (`activeWorktrees`, `unknownWorktrees`, `omittedWorktrees`, `finishedOrIdleWorktrees`, `tasks`, `stageCounts`). None is `discovered`. | |
| 19 | F6 | KEEP | Line 99 contains "an AST test in `tests/test_progress.py`" and the claim that the constants are assigned only in `progress.py`. | |
| 20 | F6 | KEEP | export.py line 20 is `SCHEMA_VERSION = 1`. | |
| 21 | F6 | KEEP | engine/cli.py line 24 is `SCHEMA_VERSION = 1`. | |
| 22 | F7 | KEEP | Line 31 says `reason` is a closed enum and lists `worktrees[]` fields with no `reason` field. | |
| 23 | F7 | KEEP | Line 84 has an unknown worktree row with reason `unread` (acceptance criterion of Task 4). | |
| 24 | F7 | KEEP | Line 108 has `_failed_worktree` attaching `unknown_worktree(reason)` with reason `unread` or the existing unscanned reason. | |
| 25 | F7 | KEEP | source.md 116 lists the `worktrees[]` fields, and none is a reason. | |
| 26 | F7 | KEEP | source.md 118 lists exactly 11 `reason` values, and `unread`, `no-evidence` and the unscanned text are not among them. | |
| 27 | F8 | KEEP | Line 76 contains "the helper `unknown_worktree(reason)`" with only a reason argument. | |
| 28 | F8 | DROP | Line 156 describes `to_json` and the progress key. It says nothing about `worktreeKey`, `label`, sort position or how a None progress row is identified, so it does not support the identity claim. | |
| 29 | F8 | KEEP | source.md 87 shows `WorktreeFacts` carries `worktree_key` and `label`, which `unknown_worktree(reason)` is not given. | |
| 30 | F8 | KEEP | source.md 201 has "Order for display: blocked rows first, then stage index, then `worktreeKey`". | |
| 31 | F9 | KEEP | Line 189 puts the 30 s rule in `parse_sweep` and says `Collector._read_sweep` caches the whole `SweepRead` by folder, inode, modification time and size. | |
| 32 | F9 | KEEP | Line 196 has the 31 s / 29 s acceptance check, which sits in the `parse_sweep` task. | |
| 33 | F9 | KEEP | sweepfile.py 268 is `def parse_sweep(data: bytes, file_name: str \| None = None)`, which has no clock argument. | |

Totals: kept 32, dropped 1, line-off 0

I did not re-check claims that rest on files outside the cited ranges. One example is the "ten modules assign SCHEMA_VERSION" count, where I only confirmed two assignments. Row 28 is the one judgement call: the line is on topic but silent on identity.

## Part B: finding rows 34 to 66

| # | Finding | Verdict | What you saw | Correct range if LINE-OFF |
|---|---|---|---|---|
| 34 | F9 | KEEP | `view.py:540-542` is `_sweep_skewed(read, now)`, which compares `collected_end` with `now` against `SKEW_TOLERANCE_S`. The view already holds the clock and the skew rule. | |
| 35 | F9 | KEEP | `collector.py:276-277` returns `cache[1]` when the cache key matches, so the cached `SweepRead` is reused until the file changes. | |
| 36 | F10 | KEEP | Line 189 of the task file contains "more than 30 seconds ahead of the observer's clock" and the `observedAt`/`generatedAt` rule. | |
| 37 | F10 | KEEP | Line 196 checks `observedAt` 31 s ahead and an older `observedAt` keeping the first object. It has no check for a future `generatedAt` and no check on the retained object's age. | |
| 38 | F10 | KEEP | `source.md:414` (D-012) requires rejecting a `generatedAt` or `observedAt` more than 30 s ahead, and keeping the last accepted document and its age. | |
| 39 | F11 | KEEP | Lines 61-70 are Task 3, which names `measure_package(...)` but never defines `PackageFacts`. A grep finds `PackageFacts` only at line 76, in Task 4. | |
| 40 | F11 | KEEP | Line 76 (Task 4, "Depends on: Task 3") introduces "the frozen dataclasses `PackageFacts` and `WorktreeFacts`". | |
| 41 | F11 | KEEP | `source.md:93-94` shows `measure_package(...) -> PackageFacts`. | |
| 42 | F12 | KEEP | `source.md:312` (WP8) says "a live look at the screen on a known fixture matches the counts". | |
| 43 | F12 | KEEP | `collector.py:250-260` reads `sweep_dir` from the source object and comments "a replay: explicit, no search". `FixtureSource` sets `sweep_dir` at line 119, so a fixture overrides `--sweep-dir`. | |
| 44 | F12 | KEEP | `commands.py:179-185`: when `options.fixture` is set, `_build_source` returns `FixtureSource(options.fixture)`. No sweep dir is passed in. | |
| 45 | F13 | KEEP | Line 76 lists the stage-index rules (index 1, 2 and 3, null and the raw word). It does not mention that `stageCounts` use the word. | |
| 46 | F13 | KEEP | `source.md:192` ends "Stage counts in `project.stageCounts` use the word, not the index." The quote matches. | |
| 47 | F14 | KEEP | Line 76 says `build_document` computes `revision` as the SHA-256 prefix over the document. Nothing there mentions recomputing it after a cut. | |
| 48 | F14 | KEEP | Line 92 says `fit_budget` drops rows, removes their tasks from the sums and sets coverage `partial`. It says nothing about recomputing `revision`. | |
| 49 | F14 | KEEP | `source.md:200` defines `revision` as the hash of the document without `generatedAt`, `observedAt` and `revision`. It has no recompute-after-fit rule. | |
| 50 | F15 | KEEP | Line 156 says "`observedAt` is the sweep's `collected.end` and `generatedAt` is the scan's `observed_at`". | |
| 51 | F15 | LINE-OFF | Line 606 is only `ctx = SweepContext(`. The `now` argument is on line 607. `now` is assigned at line 661 (`datetime.now(...)`), and `report.py:1072` sets `observed_at` to `ctx.now`. The substance holds but the cited line does not show it. | 606-607 (assignment of `now` at 661) |
| 52 | F15 | KEEP | `probes.py:2185-2186` has `collected_start=started` and `collected_end=_utcnow()`, so the end of collection is set there. | |
| 53 | F15 | KEEP | `merged-requirements.md:129` defines `generatedAt` as the UTC publication time and `observedAt` as the UTC end of input collection. | |
| 54 | F16 | KEEP | Line 76 gives stage index 1 (spec evidence) and index 2 (bound plan with an open task). It states no precedence between them. | |
| 55 | F16 | KEEP | Line 123 says a worktree is active when it has a "bound spec run whose four milestones are not all present". | |
| 56 | F16 | KEEP | Line 173 lists the four milestones, including "at least one regular file inside `enrichment/`". | |
| 57 | F16 | KEEP | `SKILL.md:57-58` lists the `enrichment/` files, each marked "(if applicable)". | |
| 58 | F17 | KEEP | Line 234 (Task 14) says filled cells are "the floor of width times complete over total". Its only zero rule is "a project with no active worktree shows `0 active` and no percent". | |
| 59 | F17 | KEEP | Line 240 has the zero-active-worktrees criterion (`0 active`, no percent) and no rule for 0 of 0 totals. | |
| 60 | F18 | KEEP | Line 247 says the band lines are built in `_compose` and handed to `_framed_ledger`, with the budget computed from `capacity0` at line 1222. | |
| 61 | F18 | KEEP | `render.py:1222` is the `capacity = policy.height - above_len - ...` expression inside `_framed_ledger`. The variable is called `capacity` here, and the task calls it `capacity0`. | |
| 62 | F19 | KEEP | Line 203 corrects "the comments that call the sweep a ten minute job" and the `--sweep-dir` help. It does not mention the `--sweep-max-age` help. | |
| 63 | F19 | KEEP | `commands.py:530` reads "is two intervals of the 10 minute sweep job", and line 527 sets the default `SWEEP_MAX_AGE_DEFAULT`. | |
| 64 | F20 | KEEP | Line 140 (Task 8) lists "names inside one brainstorm folder" in its allow-list. Task 10 is the task that adds the brainstorm reads. | |
| 65 | F20 | KEEP | Line 171 is Task 10's "Depends on: Task 7". | |
| 66 | F20 | KEEP | Line 180 says Task 10's check uses "the wrapped-`open` test of Task 8". | |

Totals: kept 32, dropped 0, line-off 1

I dropped nothing because every row matched the live files. Row 51 is the only weak one: the substance holds, but the cited line is off. I did not check the "ten modules assign SCHEMA_VERSION" claim, because it is outside rows 34 to 66. I only read the truncated claim text in the table, plus the draft's own wording for F9.

## Part C: inferred rows (60)

| # | INF id | Verdict (MATCH / DROP / LINE-OFF) | What you saw (one sentence) | Correct line if LINE-OFF |
|---|---|---|---|---|
| 1 | INF-001 | MATCH | Line 28 (D-4) holds the quote word for word. | n/a |
| 2 | INF-002 | MATCH | Line 29 (D-5) holds the quote word for word. | n/a |
| 3 | INF-003 | MATCH | Line 33 holds the "Out of scope" list OD-1 to OD-5 word for word. | n/a |
| 4 | INF-004 | MATCH | Line 70 opens with the quoted coupling rule sentence. | n/a |
| 5 | INF-005 | MATCH | Line 120 starts "No percent is stored. Unknown is JSON null plus a `reason`". | n/a |
| 6 | INF-006 | MATCH | Line 136 has the quote, except the source writes `O_NOFOLLOW \| O_NONBLOCK` with a pipe and the quote shows "/". That is the pipe being swapped for a slash so it fits in a table cell, not a wording change. | n/a |
| 7 | INF-007 | MATCH | Line 140 starts "No write, no process, no git call is added". | n/a |
| 8 | INF-008 | MATCH | Line 146 (observer table, `sweepfile.py` row) contains "a bad object sets only `progress_state` and leaves every other field as before". | n/a |
| 9 | INF-009 | MATCH | Line 151 contains "optional root `progress` holding the same document". | n/a |
| 10 | INF-010 | MATCH | Line 154 ends with "The renderer decides how many rows fit; the snapshot export carries all of them." | n/a |
| 11 | INF-011 | MATCH | Line 163 contains "Folder presence never binds; `PackageRecord.active` is not the activity rule". | n/a |
| 12 | INF-012 | MATCH | Line 178 contains "when `last_verdict` is `complete` and `last_start < last_verdict`". | n/a |
| 13 | INF-013 | MATCH | Line 180 is the quoted sentence, word for word. | n/a |
| 14 | INF-014 | MATCH | Line 186 contains the quoted pin clause, word for word. | n/a |
| 15 | INF-015 | MATCH | Line 188 is the quoted `phase` list, word for word. | n/a |
| 16 | INF-016 | MATCH | Line 192 contains "A worktree whose stage word is `plan`, `implement` or `debug` with no bound package gets index null, reason `package-unbound`." | n/a |
| 17 | INF-017 | MATCH | Line 196 (4.5 step 1) holds the quote word for word. | n/a |
| 18 | INF-018 | MATCH | Line 200 (4.5 step 5) holds the quote word for word. | n/a |
| 19 | INF-019 | MATCH | Line 201 (4.5 step 6) holds the quote word for word. | n/a |
| 20 | INF-020 | MATCH | Line 205 contains "(2) if still over, shrink the existing `worktrees[].packages` lists of the sweep section". | n/a |
| 21 | INF-021 | MATCH | Line 205 also contains "(3) never touch `rows[]` (session rows) and never truncate JSON text." | n/a |
| 22 | INF-022 | MATCH | Line 231 contains "plus one new glyph `bar_empty` (unicode `░`, ASCII `-`) added to `GLYPHS`". | n/a |
| 23 | INF-023 | MATCH | Line 235 contains "otherwise `View.progress` is None and the screen is byte-identical to the release-1 surface". | n/a |
| 24 | INF-024 | MATCH | Line 241 contains the exact `allowed = max(0, min(W, capacity0 - min(MIN_LEDGER_ROWS, max(len(visible_rows), 1))))` expression. | n/a |
| 25 | INF-025 | MATCH | Line 243 contains "Budget 0: no band and nothing else changes. Budget 1: project row only." | n/a |
| 26 | INF-026 | MATCH | Line 244 is the quoted sentence, word for word. | n/a |
| 27 | INF-027 | MATCH | Line 248 contains the full `find_sweep_dir` sentence up to "it runs no process and no git". | n/a |
| 28 | INF-028 | MATCH | Line 288 (T32) holds the quote word for word. | n/a |
| 29 | INF-029 | MATCH | Line 289 (T33) holds the quote word for word. | n/a |
| 30 | INF-030 | MATCH | Line 291 (T35) holds the quote word for word. | n/a |
| 31 | INF-031 | MATCH | Line 292 (T36) holds the quote word for word. | n/a |
| 32 | INF-032 | MATCH | Line 293 (T37) holds the quote word for word. | n/a |
| 33 | INF-033 | MATCH | Line 294 (T38) holds the quote word for word. | n/a |
| 34 | INF-034 | MATCH | Line 295 (T39) holds the quote word for word. | n/a |
| 35 | INF-035 | MATCH | Line 297 contains "then `make test` and `make lint`". | n/a |
| 36 | INF-036 | MATCH | Line 305 (WP1 scope cell) holds the quote word for word. | n/a |
| 37 | INF-037 | MATCH | Line 306 (WP2 scope cell) holds the quote word for word. | n/a |
| 38 | INF-038 | MATCH | Line 306 (WP2 "Done when" cell) contains "one measured sweep on this checkout stays inside the 90 s budget (measurement recorded, not assumed)". | n/a |
| 39 | INF-039 | MATCH | Line 307 (WP3 scope cell) holds the quote word for word. | n/a |
| 40 | INF-040 | MATCH | Line 308 (WP4 scope cell) holds the quote word for word. | n/a |
| 41 | INF-041 | MATCH | Line 309 (WP5 scope cell) holds the quote word for word. | n/a |
| 42 | INF-042 | MATCH | Line 311 (WP7 "Done when" cell) holds the quote word for word. | n/a |
| 43 | INF-043 | MATCH | Line 312 (WP8 "Done when" cell) holds the quote word for word. | n/a |
| 44 | INF-044 | MATCH | Line 347 contains the quoted OD-4 sentence, word for word. | n/a |
| 45 | INF-045 | MATCH | Line 392 contains the quoted clause, word for word. | n/a |
| 46 | INF-046 | MATCH | Line 400 (D-001) contains the quoted `to_json` sentence, word for word. | n/a |
| 47 | INF-047 | MATCH | Line 401 (D-002) contains the quoted `packages_omitted` clause, word for word. | n/a |
| 48 | INF-048 | MATCH | Line 402 (D-003) begins with the quoted sentence. | n/a |
| 49 | INF-049 | MATCH | Line 402 (D-003) also contains "a pass line: under 90 seconds and no worktree row marked unscanned because of the budget". | n/a |
| 50 | INF-050 | MATCH | Line 403 (D-004) contains the quoted `build_document` clause, word for word. | n/a |
| 51 | INF-051 | MATCH | Line 404 (D-005) begins with the quoted activity clause. | n/a |
| 52 | INF-052 | MATCH | Line 405 (D-006) contains the quoted allow-list sentence, word for word. | n/a |
| 53 | INF-053 | MATCH | Line 406 (D-007) contains the quoted parser-check sentence, word for word. | n/a |
| 54 | INF-054 | MATCH | Line 410 (D-008) contains "`validate_document` imports `jsonschema` inside the function and reads the schema file". | n/a |
| 55 | INF-055 | MATCH | Line 411 (D-009) contains the quoted `_compose` sentence, word for word. | n/a |
| 56 | INF-056 | MATCH | Line 412 (D-010) contains "reads every fenced line of `ledger.md` that begins with `^`". | n/a |
| 57 | INF-057 | MATCH | Line 413 (D-011) contains the quoted AST-test clause, word for word. | n/a |
| 58 | INF-058 | MATCH | Line 414 (D-012) contains the quoted `observedAt` clause, word for word. | n/a |
| 59 | INF-059 | MATCH | Line 414 (D-012) also contains the quoted 30-second `generatedAt` or `observedAt` clause. | n/a |
| 60 | INF-060 | MATCH | Line 418 holds the quote word for word. | n/a |

Totals: match 60, drop 0, line-off 0

I looked for drops and found none. All 60 quotes sit on their cited lines. Row 6 (INF-006) is the only one that differs, by one character: `|` in the source, "/" in the quote. I counted it as a match, because the pipe cannot be written inside a table cell. If you want character-exact quotes, treat it as a wording flag.

I did not write or change any file.

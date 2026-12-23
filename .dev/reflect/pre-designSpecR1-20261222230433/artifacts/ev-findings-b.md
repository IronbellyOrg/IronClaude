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

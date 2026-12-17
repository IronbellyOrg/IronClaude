<!-- Provenance: produced by /sc:adversarial -->
<!-- Base: Variant 2 -->
<!-- Merge date: 2026-12-03 -->
<!-- Merge executor: merge-executor, Step 5; plan: adversarial/refactor-plan.md changes 1 to 11 -->

# Merged review findings: plan TASK-WF-designSpec-20261203-120201 against design source.md

Plan file: `.dev/tasks/to-do/TASK-WF-designSpec-20261203-120201/TASK-WF-designSpec-20261203-120201.md` (244 lines). Design file: `.dev/tasks/to-do/TASK-WF-designSpec-20261203-120201/source.md` (260 lines). Plan and design line numbers below were re-read for this merge; code line numbers (`probes.py`, `report.py`, `view.py`, `collector.py`, `export.py`) are as the cards cite them and were not re-read here.

Grades are the final grades after Round 2 as the refactoring plan and the debate transcript state them. For a Blocking finding, "test of Blocking" names the type the card used: Missing (a design requirement no task carries) or Decision (a gate or choice a task gets wrong or leaves open).

Counts: 9 Blocking, 11 Medium, 6 Note (26 findings).

## Merged findings

### Blocking

#### M-01 Q3 gate is missing, and the lifecycle word has no producer when Q3 is No

- Grade: Blocking
- Test of Blocking: Missing (no task asks or gates Q3), plus the downstream condition that Tasks 10 to 16 need the answer
- Location: plan lines 24, 116, 187, 228 (also 173); design `source.md:25`, `source.md:109`, `source.md:227`, `source.md:175-178`
- Evidence: "Plan line 116 says the dimension-keys answer is "part of the first DECISION NEEDED line", but that line (plan line 24) does not ask it." (R1-1). "With Q3 = No an executor builds a lifecycle word with no producer." (INV-001)
- What changes if corrected: a recorded Q3 answer is required before the dimension keys are published; with Q3 = No, `detail.dimensions` is dropped, and Tasks 10 to 16 that export or show the lifecycle word (12, 13, 16) get the Q3 gate or a stated fallback. The claim at plan line 116 that the first DECISION NEEDED line covers the answer is false and is corrected or the line is extended. Task 8 gates on "same as Task 6", which waits only for data-source option (a).
- Merge note: R1-1 merged with the Q3 half of R2-F6; the Q4 half of R2-F6 is Note M-21.
<!-- Source: Variant 1, R1-1; Variant 2, R2-F6 (Q3 half); probe INV-001 -->

#### M-02 Age, skew, stale label and the "no age limit set" note have no owner and no test

- Grade: Blocking
- Test of Blocking: Missing
- Location: plan lines 145, 159, 162, 173, 187, 225; design `source.md:165-166`, `source.md:182`, `source.md:183`, `source.md:184`, `source.md:215-216`; code `report.py:818-821` (`to_json` writes `collected.end` as ISO text)
- Evidence: "No task owns the sweep file's age computation (`collected.end` with the injected clock), the skew constant `SKEW_TOLERANCE_S = 1.0` and the "clock skew" label, and no test covers skew." (R2-F1). "A successfully read file whose age is over `--sweep-max-age` is never labelled stale by any task" (R2-F3).
- What changes if corrected: one task owns age, the ISO-to-epoch conversion of `collected.end`, the skew constant and the "clock skew" label. A stated rule and a test cover "age over limit gives stale" and the note "no age limit set". Skew edge rules are stated: a skewed read is not a good read or last-good read (INV-003); age and the four-times-limit expiry are recomputed on every cycle, including cycles where the read is skipped because mtime and size are unchanged (INV-004). Task 12's "file age in whole seconds" depends on the age owner.
<!-- Source: Variant 2, R2-F1, R2-F3; probe INV-003, INV-004 -->

#### M-03 Verbatim row facts policy and safe_to_close.reason are not carried

- Grade: Blocking
- Test of Blocking: Missing
- Location: plan line 187 (Task 13), plan line 173 (Task 12 allow-list context), plan Task 10 (line 145); design `source.md:194` (FR-18), `source.md:175-178`; code `report.py:846` (`"policy"`), `report.py:848-854` (`safe_to_close.reason`)
- Evidence: "Task 13 omits the verbatim row facts class, rule, evidence, policy and `safe_to_close.reason` that design `source.md:194` (FR-18) requires" (R2-F2). The design's own `SweepRowFacts` (`source.md:175-178`) has no `policy` or `safe_to_close` field, so the gap is in the design and the plan copied it.
- What changes if corrected: Task 10 adds both fields (sanitized) to `SweepRowFacts`, Task 13 shows them with tests; the fix touches both the design and the plan. The data is in the JSON today.
<!-- Source: Variant 2, R2-F2 -->

#### M-04 Shape validation is narrower than the design

- Grade: Blocking
- Test of Blocking: Missing
- Location: plan Task 10 (line 145); design `source.md:151`
- Evidence: "Task 10 requires only `schema_version == 1`; design `source.md:151` also requires `observed_at`, `collected`, `scope`, `rows` with the right types, mapped to the `schema` reason." (R2-F4)
- What changes if corrected: shape checks and tests are added, so a version-1 file with a broken shape cannot raise in `run_once`.
<!-- Source: Variant 2, R2-F4 -->

#### M-05 Task 12 depends on Task 13 but declares only Task 11

- Grade: Blocking
- Test of Blocking: Decision (an ordering the plan states wrongly)
- Location: plan lines 169 (Task 12 "Depends on: Task 11"), 173, 183 (Task 13), 187; code `export.py:141-155,205` (rows built from `view.all_rows`)
- Evidence: "Task 12 exports the per-row lifecycle word but depends only on Task 11; that word reaches a row only through the join built in Task 13" (R2-F5)
- What changes if corrected: Task 12 depends on Task 13 and shares the V-8 condition. Task 12 is then numbered before a task it depends on; see Note M-25 for the renumbering or reordering question.
<!-- Source: Variant 2, R2-F5; probe INV-009 (ordering effect) -->

#### M-06 The branch header is the whole header, not the branch name

- Grade: Blocking
- Test of Blocking: Missing
- Location: plan line 103 (Task 7), Task 8 branch table around plan line 120; design `source.md:123`; code `probes.py:608-649` (`header = fields.pop(0)[3:]`; `_parse_header` splits on `" ["` and `"..."`)
- Evidence: "The parser keeps the whole header (`probes.py:608-649`: `header = fields.pop(0)[3:]`; `_parse_header` splits on `" ["` and `"..."`), so a header like `ironbelly/issue-706...origin/ironbelly/issue-706 [ahead 1]` would be carried as the branch" (R1-2). Verified in code by the orchestrator and both advocates in the debate.
- What changes if corrected: Task 7 extracts the branch name (tracking, ahead/behind, unborn, detached cases), and Task 8's tests include the status-header-to-issue path. Task 8's current branch table feeds bare names and would pass while the shown branch is wrong.
<!-- Source: Variant 1, R1-2 -->

#### M-07 Null semantics are wider than the design allows

- Grade: Blocking
- Test of Blocking: Decision
- Location: plan line 121 (Task 8 criterion); design `source.md:92-107` (nullable summary at line 101, "null or unknown" rule at line 106)
- Evidence: "A row with no worktree gives null `detail` fields, never empty strings" (plan line 121) conflicts with the design: dimension strings stay strings ("unknown" stays "unknown"), per-field source tags are fixed (R1-3).
- What changes if corrected: null applies to worktree-dependent facts only (path, branch, origin, issue link). Dimensions, summary and source tags stay. (Narrowed: Variant 1's advocate conceded the summary half, since the design allows a nullable summary.)
<!-- Source: Variant 1, R1-3 (narrowed) -->

#### M-08 No test feeds the new JSON through the relay's successful read path

- Grade: Blocking
- Test of Blocking: Missing (a verification the design requires)
- Location: plan line 122 (Task 8 criterion), plan line 89 (Task 6 reader statement); design `source.md:132` (V-15); code `tests/sweep/test_asks.py:394-451`, `tests/asks/test_asks.py:498-509`, `src/superclaude/cli/asks/relay.py` `run_sweep`
- Evidence: "no test parses the new output" (R1-4 summary). `tests/sweep/test_asks.py` tests transcript-tail ask extraction; the relay's own test returns a failed subprocess result and checks arguments only. Plan line 122 names `tests/sweep/test_asks.py` as an output reader.
- What changes if corrected: a reader inventory (found by search, not assumed) and a test passing JSON produced by the changed sweep through the relay's successful read path. This is a missing verification, not a shown regression.
<!-- Source: Variant 1, R1-4 -->

#### M-09 The Q7 gate (read-only boundary) is missing on Tasks 13 and 14

- Grade: Blocking
- Test of Blocking: Missing
- Location: plan lines 185 (Task 13 "Gate: same as Task 10"), 198 (Task 14 gate); design `source.md:29` (Q7 row), `source.md:229` (WP-3 gate lists Q5, Q6, Q7)
- Evidence: "the design's WP-3 gate also lists Q7 (read-only boundary), which no task mentions." (R2-F7, second half)
- What changes if corrected: Tasks 13 and 14 carry an explicit Q7 gate. The earlier argument that the Q7 half is weak (Constraints line 20 states read-only) is dropped: Variant 1's advocate held it Blocking and the plan removes the weakening argument.
<!-- Source: Variant 2, R2-F7 (Q7 half); Variant 1 advocate Round 2; debate points X-002, C-010 -->

### Medium

#### M-10 Owner answers the plan relies on are not recorded in any file

- Grade: Medium
- Location: plan lines 24, 28, 87, 143, 198; design WP-3 gate `source.md:229`
- Evidence: "Task 14's gate uses the owner answer "2) B", recorded in no file under `.dev/`" (R2-F7, first half). The plan flags the conflict at line 24, but Tasks 6 to 17 gate on "has answered with option (a)" (plan lines 87, 143), so an executor that finds "1) A" would pass the gate (INV-011).
- What changes if corrected: the answers are recorded in a file the executor can read, and the gate says a conflict between recorded answers means stop (INV-011 rule). Held at Medium: Variant 1's advocate could not verify the owner history.
<!-- Source: Variant 2, R2-F7 (first half); probe INV-011 -->

#### M-11 Task 16 should depend on Task 14 only, not on Task 15

- Grade: Medium
- Location: plan lines 209, 213, 217, 221 (Task 16 "Depends on: Task 13"), 28
- Evidence: "Task 16 (render and height checks) depends only on Task 13, so it can run before Tasks 14 and 15 add lines" (R2-F8). "Task 15 ends in a stop report when the answer is "B and c", the answer the plan quotes." (INV-002)
- What changes if corrected: the proposed fix is "Task 16 depends on Task 14 only". Depending on Task 15 would block Task 16 behind a task that can end as a stop report (plan line 217). Task 14 also has no render criterion of its own.
<!-- Source: Variant 2, R2-F8; probe INV-002 -->

#### M-12 The ask-relay line sits in SnapshotMeta with no on-screen place and no snapshot rule

- Grade: Medium
- Location: plan line 200 (Task 14); code `view.py:203-205`; design `source.md:193`, `source.md:198`
- Evidence: Task 14 puts the ask-relay line in `SnapshotMeta` (docstring: "Typed (not display) values the JSON snapshot needs", `view.py:203-205`) without naming where on screen it is drawn or stating that it stays out of the snapshot. Task 12 allows three fields only. (R2-F10)
- What changes if corrected: Task 14 names the screen location and says the line stays out of the snapshot.
<!-- Source: Variant 2, R2-F10 -->

#### M-13 The collector decides nothing about staleness, but Task 11 puts expiry there

- Grade: Medium
- Location: plan lines 159, 162 (Task 11); design `source.md:184`; code `collector.py:4-5,39`
- Evidence: "The collector's rule is that it decides nothing about staleness (`collector.py:4-5,39`); Task 11 puts the four-times-limit expiry and labelling in the collector and its test." (R2-F11)
- What changes if corrected: the collector keeps the last good read and the view decides; expiry tests move to the view tests.
<!-- Source: Variant 2, R2-F11 -->

#### M-14 "The join is switched on for users only after the release gate" has no switch

- Grade: Medium
- Location: plan line 185 (Task 13)
- Evidence: "The join is switched on for users only after the Orca-access release gate in Constraints is recorded as verified." No task builds a switch; in practice it can only mean a merge hold. (R2-F12)
- What changes if corrected: the plan names the switch as a task, or states that it is a merge hold.
<!-- Source: Variant 2, R2-F12 -->

#### M-15 Item-5 and item-7 facts-only lines wait for the data-source decision they do not need

- Grade: Medium
- Location: plan lines 185, 198, 209, 213; design WP-3 bundling `source.md:229`
- Evidence: The item-5 line and the item-7 facts-only line need no sweep file, yet wait for the data-source decision through the dependency chain; the design bundles them into WP-3. (R2-F13)
- What changes if corrected: either the plan splits them from the sweep-file chain, or it states that the bundling is deliberate.
<!-- Source: Variant 2, R2-F13 -->

#### M-16 Bad rows are not "skipped and counted", and the boundary grep omits `transcript`

- Grade: Medium (raised from Note: `bad_rows` is an interface field)
- Location: plan Task 10 (line 145); design `source.md:153` ("skipped and counted"), `source.md:170` (`bad_rows` field), `source.md:217` (boundary grep)
- Evidence: Design says bad rows are "skipped and counted" and the boundary grep covers `transcript`; Task 10 does neither. (R2-F16)
- What changes if corrected: Task 10 skips and counts bad rows into `bad_rows` and adds `transcript` to the boundary grep.
<!-- Source: Variant 2, R2-F16 -->

#### M-17 Scope-match wording in Task 11 does not fit a failed read

- Grade: Medium
- Location: plan line 159; design `source.md:184`
- Evidence: "Scope root and Runs match" in Task 11 equals the design's test; the design compares against the failed read's folder and a failed read has no scope. (INV-005)
- What changes if corrected: the plan states what the failed read is compared with (its folder), not its scope.
<!-- Source: probe INV-005 -->

#### M-18 The export forbidden list and marker test do not cover the new verbatim facts

- Grade: Medium
- Location: plan lines 173, 176; design `source.md:194`, `source.md:198`
- Evidence: plan line 173 already puts evidence, summary, worktree path, branch, links, `asks` and question text in the "never enter the record" list; after adding the verbatim facts of M-03, `policy` and `safe_to_close.reason` are not in that list. The marker test at plan line 176 names only the `asks`, `evidence` and `worktree_path` markers, so summary, branch, links and the two new facts are not covered by it. (INV-006, narrowed by the evidence validator)
- What changes if corrected: the forbidden list adds `policy` and `safe_to_close.reason`, and the marker test covers summary, branch, links and the two new facts.
<!-- Source: probe INV-006 -->

#### M-19 The size-limit fixture may not match the real file

- Grade: Medium
- Location: plan line 145; design `source.md:150`, `source.md:190`, `source.md:255`
- Evidence: a limit measured on the 100-session fixture may not be safe; the real file also holds `transcript:` person rows, `asks` and `detail` on every row, and the plan does not say the fixture includes them. (INV-007)
- What changes if corrected: the fixture includes person rows, asks and `detail`.
<!-- Source: probe INV-007 -->

#### M-20 Rows whose `row_id` does not start with `orca:` are not handled

- Grade: Medium
- Location: plan lines 145, 187; design `source.md:169`, `source.md:190`
- Evidence: for a `row_id` such as `transcript:<sid>` the plan does not say whether it is skipped, counted in "sweep rows N" or in `bad_rows`. (INV-008)
- What changes if corrected: the plan states one handling and tests it.
<!-- Source: probe INV-008 -->

### Note

#### M-21 Plan line 26 wording on the Q4 gate

- Grade: Note (narrowed from R2-F6 Blocking; the Q3 half is M-01)
- Location: plan lines 26, 157, 159, 225; design `source.md:26`, `source.md:228-229`
- Evidence: Task 11's gate only says an unset limit is supported, yet its criteria still require the with-limit path. Advocate 2 conceded the Q4 half: the design builds the limit path before Q4 is answered (design 228 to 229). Advocate 1 final: Note.
- What changes if corrected: plan line 26 wording says the limit path is built before Q4 is answered and only the choice of a number waits.
<!-- Source: Variant 2, R2-F6 (Q4 half) -->

#### M-22 Task 17 lists only Task 16 as a dependency

- Grade: Note (lowered from Medium)
- Location: plan lines 236, 238
- Evidence: Task 17 builds on Task 5 and writes into Task 4's inventory but lists only `Depends on: Task 16`. Plan line 238 names Tasks 5 and 11 in prose. (R2-F9)
- What changes if corrected: the dependency line names Tasks 4 and 5.
<!-- Source: Variant 2, R2-F9 -->

#### M-23 `inspector_line_bound` already sums over any number of fields

- Grade: Note
- Location: design `source.md:229`; code `view.py:1227-1233`
- Evidence: `inspector_line_bound` "already sums over any number of fields, so "update" probably means "check"" (R2-F14).
<!-- Source: Variant 2, R2-F14 -->

#### M-24 Task 12 cites the wrong builders

- Grade: Note
- Location: plan line 173; code `export.py:89-102,158,207` versus `_row_line` (:53), `_row_dict` (:141), `snapshot_dict` (:183)
- Evidence: the cited builders near `export.py:89-102,158,207` are the question builders; the row builders are `_row_line`, `_row_dict`, `snapshot_dict`. (R2-F15)
<!-- Source: Variant 2, R2-F15 -->

#### M-25 Task 12 is numbered before Task 13 while depending on it

- Grade: Note
- Location: plan lines 169-171, 183-185
- Evidence: Task 12 numbered before Task 13 while depending on it breaks the numeric-order convention and needs renumbering. No cycle arises (chains: 11, 13, 12 and 13, 14, 16). (INV-009)
- What changes if corrected: renumber, or state that numeric order is not execution order.
<!-- Source: probe INV-009 -->

#### M-26 Tasks 9 and 14 were not read in full by either card, and two related claims are open

- Grade: Note
- Location: plan lines 130, 187, 200; design `source.md:138`, `source.md:193`
- Evidence: Task 14 puts the open-session line next to the dispatch id (plan line 200) while the design puts it in the unavailable-facts list (`source.md:193`). Task 13 has no dependency on Task 9 although V-13 (`source.md:138`) limits the "same facts as the sweep" claim to mapped sections. (INV-010)
- What changes if corrected: the plan states where the open-session line lives, and Task 13 depends on Task 9 or limits its "same facts" claim.
<!-- Source: probe INV-010 -->

## Checked and found correct

Union of both variants' lists, duplicates removed. The first group is from Variant 1 (Constraints, Tasks 1 to 9); the second is from Variant 2 (Tasks 10 to 17).

From Variant 1:

- Tasks 1 to 3: guide passages, fixture-only frozen expression, export timestamp functions, WC-11 wording; the duplicate-bullet search found only the cited occurrence.
- Tasks 4 to 5: fixture calls, variants, render helpers, nine-cell matrix, inventory-first approach.
- Task 6: publisher, caller, output construction, folder assertion, report-first publication, paired names, unchanged stdout, non-fatal failure.
- Task 7: model, config parser, four-entry allow-list. Coverage-matrix row INF-009 is a false negative (Variant 1's reading).
- Task 8: schema constant, producer, additive keys, summary template, issue pattern, fork-only URL allow-list, null pull-request link.
- Task 9: section tuple, three outcomes.

From Variant 2:

- Collector lines and constructions: `collector.py` :38, :92, :193, :248; :159, :256, :308, :323.
- View lines: `view.py` :113, :134, :204, :480, :491-537, :559, :560, :664, :675, :888, :968, :1227, :1264.
- Export: `record_path` :247; `write_atomic` :257 with `os.replace` :267; the plain-text record is built from row lines, headers and question lines only.
- Adapter: :29-32, :34-50, :57.
- `observe` group at `commands.py:449`.
- `report.py` fields: `collected.end`, `scope.runs`, `policy`, `safe_to_close.reason`, `safety_net` :919-925, docstring :18-21, 600 s at :69.
- Tasks 10 (file pattern, open flags, caps, reason codes), 11, 12, 13, 15, 16, 17 against design 5.1 to 5.8 and WP-4 step 3.
- The three DECISION NEEDED lines stay open.
- No task adds an Orca command or a write path (Variant 1 for Task 7: no new command; Variant 2 for the rest).
- Task 10 to 8 and Task 11 to 10 match WP-2 to WP-1.

## Not checked

- The owner comments on issues 706 and 409 (history, the conflicting ruling): neither card read them; M-10 rests on the plan's own text only.
- The runtime form of the dispatch id (V-8): neither card checked it at run time.
- Task 9 and Task 14: the probe (INV-010) treats both as not read by either card. Variant 1's card lists Task 9 as checked and Variant 2 raises findings on Task 14 (R2-F7, R2-F10) without listing it as checked, so treat their full content as not independently verified.
- Phases 1 to 3 were read by Variant 2 only as far as gating.

<!-- Provenance: produced by /sc:adversarial -->
<!-- Base: Variant 2 -->
<!-- Merge date: 2026-12-03 -->

# Merged review findings (second review)

Counts: 6 Blocking, 9 Medium, 5 Note.

Line-number note. Plan line numbers (the plan `TASK-WF-designSpec-20261203-123603.md`) and design line numbers (`source.md`) in this file were confirmed by reading those two files in this merge. Code line numbers (`commands.py`, `view.py`, `export.py`, `probes.py`, `report.py`, tests) are copied from the reviewer cards and the probe and were not re-read here.

## Prior findings

| Prior | Status | Evidence |
|---|---|---|
| M-01 | resolved | plan line 26 asks Q3 and removes lifecycle lines and checks when Q3 is No; line 117 gates the dimensions with the No fallback (Variant 1) |
| M-02 | resolved | Task 12 owns age, `SKEW_TOLERANCE_S = 1.0`, skew label, stale on a good read and the note; Task 10 converts `collected.end`, `report.py:818-821` (Variant 2) |
| M-03 | resolved | Task 10 `SweepRowFacts` carries `policy` and `safe_to_close_reason`; Task 13 shows and tests them; both exist in the JSON, `report.py:846,848-854` (Variant 2) |
| M-04 | resolved | plan line 149 requires `observed_at`, `collected`, `scope`, `rows` with reason `schema`; tests cover three of four keys, see M2-17 (Variant 2) |
| M-05 | resolved | Task 14 depends on Task 13 (Variant 2) |
| M-06 | resolved | plan lines 105-108 require branch-name extraction and test tracking, gone-upstream, unborn and detached headers; matches `probes.py:608-649` (Variant 1) |
| M-07 | resolved | plan lines 119-124 limit nulls to worktree-dependent facts (Variant 1) |
| M-08 | resolved | plan lines 119-126 require a reader inventory and a successful relay test; `relay.py:53-59` confirms this exercises the JSON parse and `asks` check (Variant 1) |
| M-09 | resolved | Task 13 gate has Q7, Task 15 gate has Q5 and Q7, third DECISION line agrees (Variant 2) |
| M-12 | open per Variant 2; downgraded by the debate to the Note M2-16 | Variant 2 N1: the `_meta` pointer in Task 15 is wrong; the debate found no leak follows |

## Merged findings

### Blocking

### M2-01 Blocking: Task 6 cannot keep the JSON name paired with the report name

- Grade: Blocking. Test: Decision.
- Location: plan lines 91-96 (Task 6; the check at line 94); design `source.md:77-80`; code `commands.py:155-157,184-198`.
- Evidence: "`_publish` (`commands.py:155-157,184-198`) derives its timestamp stem internally and picks the first free name on its own."
- What changes if corrected: the JSON publication receives or uses the actual selected report stem, keeps the no-overwrite rule and the non-fatal failure rule, and a check covers the failed-JSON-then-second-run case (a report `-2.md` must not sit beside an unsuffixed `.json`).
<!-- Source: Variant 1, R1-01; debate C-001, Variant 2 advocate and Variant 1 rebuttal -->

### M2-02 Blocking: the ask-relay line sits under Q5 and Q7 but the design ties it to the item-7 answer (Q6)

- Grade: Blocking. Test: Decision.
- Location: plan lines 222-224 (Task 15), 30, 235-237 (Task 16); design `source.md:28`, `source.md:193`.
- Evidence: "Task 15 builds the line with only Q5 and Q7 recorded, but the owner's relayed item-7 answer is \"3) B and c\" (plan line 30)."
- What changes if corrected: the line moves under the Q6 gate (Task 16's facts-only branch or a recorded Q6 answer) and the third DECISION line changes to match.
<!-- Source: Variant 2, N2; debate C-003 -->

### M2-03 Blocking: Task 11 criterion "not configured" cannot pass in Task 11

- Grade: Blocking. Test: Decision.
- Location: plan line 171 (Task 11), with lines 194, 196, 199 (Task 13); design `source.md:144` (the ancestor search and "not configured"), `source.md:189` (the outcomes), `source.md:188,249` (the V-8 hold); code: `.dev/sweeps/` of this checkout (four `*-sweep.md` files, per the card).
- Evidence: "the observer starts with neither set and says 'sweep file: not configured'" (Task 11 changes only the collector and options; the view text arrives in Tasks 12 and 13; with neither option, Task 10 falls back to the nearest ancestor holding `.dev/sweeps`).
- What changes if corrected: the text check moves to Task 12 or 13 and the test runs from a folder with no ancestor `.dev/sweeps`, or asserts the state code. If the check moves to Task 13 it ships only in the held pull request, so this is fixed together with M2-06.
<!-- Source: Variant 2, N3; probe INV-001 -->

### M2-04 Blocking: Task 16 re-runs Task 17's tests before they exist

- Grade: Blocking. Test: Decision.
- Location: plan line 242 (Task 16), with lines 233, 246 and 255; also plan line 216 (Task 14, minor).
- Evidence: "Plan line 242 (Task 16): \"the render tests of Task 17 are run again\" but Task 16 comes first by number and Task 17 does not depend on Task 16."
- What changes if corrected: drop Task 14's third criterion (plan line 216; Task 15's own criterion at line 228 covers it); for Task 16 order Task 17 first or point the check at the existing `tests/observe/test_render.py` and `tests/observe/test_height_budget.py`. Keep a re-run of the existing `tests/observe/test_height_budget.py` after Task 16 adds its line, so the 80-column height budget stays checked.
<!-- Source: Variant 2, N4; debate C-005 (Variant 1 won); probe INV-003 -->

### M2-05 Blocking: the failed-read criteria of Tasks 12 and 17 omit the note "no age limit set"

- Grade: Blocking. Test: Missing (the Variant 2 card writes "Decision" for the same finding and the Variant 1 advocate wrote "Missing"; the refactoring plan names no test, so the split is recorded here).
- Location: plan lines 183 (Task 12) and 254 (Task 17); design `source.md:216`.
- Evidence: "The plan's cases at lines 183 and 254 omit the note, so an implementation that drops it after a failed read passes both."
- What changes if corrected: add the note "no age limit set" to both criteria.
<!-- Source: Variant 2, N5; debate C-006 -->

### M2-06 Blocking: the V-8 merge hold covers all of Task 13 and the work after it, with no failure path

- Grade: Blocking. Test: Decision.
- Location: plan lines 32 and 194; design `source.md:188` and `source.md:249`.
- Evidence: "the plan has no path for a failed V-8 and Tasks 14 to 18 build on Task 13 [INFERRED]."
- What changes if corrected: the hold is limited to the join, and a failed V-8 leaves the group and fallbacks shippable with nothing joined, as the design says; the gates of Tasks 14, 15, 17 and 18 state what ships. Fixed together with M2-03.
<!-- Source: Variant 2, N10; debate C-011 (Variant 1 won); probe INV-001 -->

### Medium

### M2-07 Medium: a skewed read can count as the last good read

- Grade: Medium.
- Location: plan lines 165 and 180.
- Evidence: "a negative age always passes \"under four times the limit\"."
- What changes if corrected: one stated rule that a skewed read is not last good, and a test of a skewed read followed by a failed read.
<!-- Source: Variant 2, N6; Variant 1 advocate advisory (future-dated read) -->

### M2-08 Medium: "current scope root" has no source in the observer

- Grade: Medium.
- Location: plan lines 180 and 185; code `export.py:236-244`, `view.py:603-608`.
- Evidence: "the observer has no scope root (a search for `root` in `observe/` finds only the export state folder, `export.py:236-244`".
- What changes if corrected: the plan says what "current" is compared with (the observer's only scope is `snapshot.scope["source"]`).
<!-- Source: Variant 2, N7 -->

### M2-09 Medium: the grep check dropped the design's exception for the file reader

- Grade: Medium.
- Location: plan line 157; design `source.md:217`; code `render.py:227,851`, `terminal.py:35`, `view.py:297`.
- Evidence: "`git` already matches \"digit\" in `observe/` (`render.py:227,851`, `terminal.py:35`, `view.py:297`)."
- What changes if corrected: restore "other than the file reader" or check imports and calls instead of the terms.
<!-- Source: Variant 2, N8 -->

### M2-10 Medium: Task 18 waits on more than the design requires

- Grade: Medium.
- Location: plan lines 261 and 246; design `source.md:230`.
- Evidence: "design WP-4 step 3 needs only WP-2 (`source.md:230`); only the ambiguous-join case needs Task 13."
- What changes if corrected: Task 18's dependency is narrowed so that it does not wait on Q5, Q7 and the V-8 merge hold for the cases that do not need the join.
<!-- Source: Variant 2, N9 -->

### M2-11 Medium: Task 7's origin reader has no plumbing for the config bytes, and a filter-blocked worktree has no branch or origin

- Grade: Medium (probe severity HIGH; graded Medium by the orchestrator: names no check or decision the plan rests on; stays in `unaddressed_invariants`).
- Location: plan line 105; code `probes.py:1026-1063,1101-1124,1144-1153`.
- Evidence: "`_worktree_state(path, status, packages)` never receives the config bytes".
- What changes if corrected: the plan names the signature change and the filter-blocked case (built with status None, so no branch and no origin) and adds a test for it.
<!-- Source: probe INV-002 -->

### M2-12 Medium: Task 13's exact-lines test fails after Tasks 15 and 16

- Grade: Medium.
- Location: plan lines 202 (Task 13), 224 (Task 15), 237 (Task 16).
- Evidence: "Tasks 15 and 16 add entries for every row, so it fails once they land".
- What changes if corrected: the Task 13 criterion is worded so it stays true after Tasks 15 and 16 land.
<!-- Source: probe INV-004 -->

### M2-13 Medium: no criterion for a valid version-1 file whose rows lack newer keys

- Grade: Medium.
- Location: plan lines 26, 91, 119, 152-157.
- Evidence: "no criterion covers a valid file whose rows lack `detail`, `dimensions`, `policy` or `safe_to_close`, nor says whether such a row counts in `bad_rows`".
- What changes if corrected: a criterion and a test for such a file, and a stated rule for `bad_rows`.
<!-- Source: probe INV-005 -->

### M2-14 Medium: the number of `scandir` entries is unbounded

- Grade: Medium.
- Location: plan lines 149 and 165; design `source.md:253`.
- Evidence: "Task 10 bounds the bytes read, not the number of `scandir` entries, and the sweep never deletes files and now leaves two per run (`source.md:253`)".
- What changes if corrected: the reader's bound covers the number of `scandir` entries as well as the bytes read.
<!-- Source: probe INV-006 -->

### M2-15 Medium: a skipped read has no stated behaviour when the file is deleted or replaced

- Grade: Medium.
- Location: plan lines 165 and 169.
- Evidence: "the plan does not say what happens when the file is deleted, replaced by a different newest file, or when the previous result was a failed read".
- What changes if corrected: the skip rule states these three cases and a test covers them.
<!-- Source: probe INV-008 -->

### Note

### M2-16 Note: the `_meta` pointer in Task 15 is wrong; no leak follows

- Grade: Note (Variant 2 graded it Blocking in Round 1; Variant 2 conceded in Round 2).
- Location: plan lines 224 and 228; code `view.py:664-695`, `view.py:205`, `export.py:184`, `view.py:988-1035`, `export.py:76-78`, `commands.py:262`.
- Evidence: "`_meta` (`view.py:664-695`) returns `SnapshotMeta` (\"Typed (not display) values the JSON snapshot needs\", `view.py:205`), read by `snapshot_dict` (`export.py:184`); it draws no screen lines."
- What changes if corrected: the plan names a screen-only place (for example a screen-only field such as `screen_header2` at `view.py:374`, or the inspector) and drops the `_meta` pointer. Acceptance checks do not change. This is the first review's M-12.
<!-- Source: Variant 2, N1; debate C-002 (Variant 1 won) -->

### M2-17 Note: no shape test for `observed_at`

- Grade: Note.
- Location: plan line 152.
- Evidence: "the shape tests do not cover `observed_at`."
- What changes if corrected: the Task 10 tests add a case for `observed_at`.
<!-- Source: Variant 2, N11 -->

### M2-18 Note: Task 16 lacks the deliberate-wait statement

- Grade: Note.
- Location: plan lines 233-235.
- Evidence: "Task 16 does not say that waiting for the data-source chain is deliberate (the M-15 statement)."
- What changes if corrected: one sentence in Task 16 says the wait is deliberate.
<!-- Source: Variant 2, N12 -->

### M2-19 Note: Task 4 cites the wrong file for `make_rows`

- Grade: Note (probe severity LOW).
- Location: plan line 67; code `tests/observe/conftest.py:179`, `tests/observe/test_fixtures.py` lines 289 and 293.
- Evidence: "plan line 67 puts `make_rows` in `tests/observe/test_fixtures.py`, but it is defined in `tests/observe/conftest.py:179` and test_fixtures.py only calls it (lines 289, 293)".
- What changes if corrected: Task 4 names `tests/observe/conftest.py` as the definition and `tests/observe/test_fixtures.py` as a caller.
<!-- Source: probe INV-007 -->

### M2-20 Note: fixture mode may read the real `.dev/sweeps`

- Grade: Note (advisory in the Variant 2 card, not graded there).
- Location: plan lines 149 (Task 10) and 165 (Task 11); code `commands.py:165-166`, `collector.py:92-101` (`FixtureSource.__init__(self, variant)`).
- Evidence: "`FixtureSource` takes no folder input (`commands.py:165-166`), so fixture runs and render tests could read real files once `.json` files exist."
- What changes if corrected: Task 10's automatic folder search and Task 11's `FixtureSource` sweep fixtures are made to agree, so fixture runs and render tests do not read the real sweep folder.
<!-- Source: Variant 2, advisory -->

## Checked and found correct

From the Variant 1 card (Constraints, Tasks 1 to 9):

- Constraints and decisions stay open with the recorded-answer and conflict rules, the Q3 No fallback and the merge hold.
- Tasks 1 to 3: cited guide passages, fixture-only frozen expression, export naming functions, whole-second timestamp, WC-11 wording, duplicate-bullet search.
- Tasks 4 and 5: fixture calls, variants, row generator, render helpers, nine cells, six cases.
- Task 6, except the pairing in M2-01.
- Task 7: `StatusParse`, `WorktreeState`, header and config parsing, the four allowed argument shapes; optional defaults keep constructors working (the missing plumbing is M2-11).
- Task 8: schema constant, worktree-path field, dimension strings, producer fields, relay parser, narrowed null semantics, relay test on the successful path.
- Task 9: `SECTIONS`, `render`, `to_json`.
- The coverage-matrix row for the origin reader is a false negative (Task 7 carries it).

From the Variant 2 card (Tasks 10 to 18, order and gates):

- Collector lines (:38, :92, :193, :248, constructions :159, :256, :308, :323, rule at :4-5, :39).
- View lines (:113, :134, :204, :480, :491, the unavailable-facts lines at :532, :559, :560, :664, :888, :968, :1227, :1264).
- Export builders (:53, :89, :141, :158, :183, :247, :257, `os.replace` :267) and that the record excludes inspector and desk lines.
- Adapter (:29-32, :34-50, :57); `commands.py:449` and `:262`; `sanitize.py:27`; `report.py` fields and `safety_net` lines.
- Every test file the plan names exists.
- All "Task N" mentions after the renumbering are correct except plan lines 216 and 242 (M2-04).
- No cycles, and no task depends on a higher number.
- Q3 reaches Tasks 10 to 18 through Task 8; Q4 is not decided; Task 16 stops when the answer is "B and c"; no Orca command or write path is added.
- Design 5.8 rows 1 to 4, 7 and 8 are covered; row 5 is covered; row 6 is covered except the note (M2-05).

## Not checked

- Owner comments on issues 706 and 409 (every quoted owner answer is unverified here).
- The runtime dispatch id (check V-8).
- Whether `ctx.runs` can be empty in an unscoped sweep, in which case every row would read "outside sweep scope" [INFERRED risk].
- Code line numbers in the Medium and Note blocks were copied from the cards and the probe and not re-read in this merge; the Blocking blocks' code line numbers were also copied, not re-read.
- From the cards: owner-comment history (Variant 1), Tasks after 9 apart from the Q3 fallback and the decision declarations (Variant 1), Phases 1 to 3 beyond their gates (Variant 2).
- The `export.py:76-78` half of M2-16 was not read by the base-selection scorer either.

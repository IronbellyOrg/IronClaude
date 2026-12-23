## Rebuttals to the Variant 1 advocate

**(1) C-001 repair wording. I accept the core and challenge three details.**
- The inference "`still_over_by` above 0 means every row is already gone" holds. Plan line 92 defines it as the overage "after every row that may be dropped is dropped". Line 97 says the second fixture "drops every row". Spec 4.6 (`source.md:205`) says step 2 runs "if still over". The "keeps `progress` rows" clause on plan line 162 therefore cannot pass in any run where step 2 runs.
- I challenge the "about 86 bytes as serialized by `to_json`" figure in the wording. I measured the live file at `/home/coder/workspaces/IronClaude/.dev/sweeps/latest.json`.
  - It has 7,074 package entries across 30 worktrees. The mean is 85.94 bytes in compact form and 90.94 bytes with the file's real `", "` and `": "` separators (the file starts `{"schema_version": 1, "observed_at": ...`).
  - At 100 x 235 x 90.9 the package entries alone are about 2.14 MB. That is over both the 1.75 MiB budget and the 2 MiB reader cap.
  - The contradiction is stronger than V1 says. The repair should say "the real entry size as written", not "about 86".
- V1 calls "under `SWEEP_FILE_MAX_BYTES` (2 MiB)" a second mismatch. It is not one. Under 1.75 MiB implies under 2 MiB, so the plan's bound is true but weak. An implementation that stops step 2 at 2 MiB would pass it while breaking Revision D-002 ("until the file fits" the budget). V1's tighter wording is right, but this is a check that is too loose, not a mismatch. It belongs inside the C-001 repair and is not a separate finding.
- The second fixture ("shorter package lists so the scan without `progress` is under the budget but with `progress` over it") needs a number.
  - The window is narrow: `rest` must sit between (budget minus the progress document) and budget.
  - `rest` includes the non-package part of the scan. V1's Round 1 put that at about 0.57 MB at 30 worktrees, which is UNVERIFIED at 100.
  - The bullet should say the test tunes the list length until that window holds.

**(2) Blocking grades.**
- **C-008, Blocking. I agree, at confidence 58.**
  - Plan line 161 compares against "its output before this change". Plan line 156 empties the `packages` list of each cut entry, so a third value differs. As written the check cannot pass.
  - The counter-reading ("differ" means keys added) exists. It is the reading a test author would have to adopt, which is what "cannot pass as written" means.
  - The first review's Blocking grade on the old sentence points the same way.
- **C-004, Blocking. I agree, at confidence 55, with two caveats.**
  - Caveat one: `source.md:248` says "unchanged", but `source.md:235` says the strings are sanitized. "Unchanged" cannot mean byte-identical. The real gap is only "fields `parse_consumer` keeps" against all fields. In v1 nothing visibly breaks until a producer adds an optional field.
  - Caveat two, which V1 missed: V1's repair ("unknown fields kept" plus a bullet that an unknown optional field survives into the snapshot) can collide with the plan's own snapshot bullet at plan line 224. The plan says the root is closed and the field "is declared". If the declared inner shape copies the closed producer schema (`additionalProperties: false`), a surviving unknown field fails `test_snapshot_schema.py`. The repair must say the inner `progress` schema is open or version-only. It must also give `ConsumedProgress` a way to carry the unknown fields, because Task 5 (plan line 92) gives it no field list at all.
  - It is Blocking because correcting it changes the data model across Tasks 5, 11 and 13, which is a deliverable.
- **C-011, Blocking. I agree, at confidence 58, with a weakness in V1's argument.**
  - `reflect-reviewer.md:119` does say "a wrong number used in an acceptance check blocks".
  - `reflect-reviewer.md:124` excludes "an expected value that depends on a choice the spec leaves open". `source.md:235` names "known n/m" and never defines it. The definition is only in `merged-requirements.md:275` ("Fully measurable active worktrees over active plus unknown worktrees"). The requirements mock-up (`merged-requirements.md:241`) shows "known 2/3" beside "2 active +?", which fits that definition.
  - The plan's "known worktrees over discovered" differs in both numerator and denominator. `discovered` is not a project field. It appears only as a `build_document` argument at `source.md:98`. The project fields are `activeWorktrees`, `unknownWorktrees`, `omittedWorktrees` and `finishedOrIdleWorktrees` (`source.md:115`).
  - Blocking holds because Task 13 is where the value is built and its text, followed literally, gives the wrong denominator for any fixture with an idle or omitted worktree.

**(3) C-010 as a Medium bullet of Task 15 with `observe --once --sweep-dir`. Grade Medium, but V1's wording cannot pass as written.**
- With `--fixture`, the command ignores `--sweep-dir`. `FixtureSource.sweep_dir` is `_SWEEP_FIXTURE_DIR` (`collector.py:119`), and `_read_sweep` uses that fixed folder first and passes `auto=False` (`collector.py:250-260`).
- Without `--fixture`, `_build_source` returns `LiveSource(production_runner)` (`commands.py:179-185`), so the run calls Orca. The band could render, because `run_once` passes `show_sweep=True` and `--width` prints the screen text (`commands.py:272-277`). The run is not hermetic, though. Whether it renders without an Orca runtime is UNVERIFIED.
- The packaged fixture `/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/fixtures/sweeps/latest.json` is 1,220 bytes. I did not open it, so whether it holds a `progress` object is UNVERIFIED. No task edits it, and other `--fixture` tests that read it with the sweep group on could change if it did.
- V1 flagged the `--fixture` and `--sweep-dir` interaction as UNVERIFIED itself, and it is now answered. The bullet needs either a live run on a host with Orca or a test through the `Collector(sweep_dir=...)` seam. Task 15 needs the exact command and start state written out.

**(4) C-005 as Medium. I agree, at confidence 68.** The cache hazard V1 now cites is my Round 1 point.
- The obvious fix is an optional `now` parameter on `parse_sweep` and `read_sweep`, which keeps old callers valid.
- The precedence question is real but harmless. `view.py:670` says a skewed read still joins, and `view.py:38` sets the skew tolerance at 1.0 s.
- Nothing named fails, so Medium.

## Updated assessment of Variant 1

- V1's Round 2 is now close to my Round 1 count of five Blocking points (C-001, C-002, C-004, C-008, C-011). Its principle is that a finding is Blocking when the plan text followed literally gives wrong behaviour or an unpassable check, and Medium when the obvious completion is right. That is stricter than the stated rule, but it gives the same grades here.
- V1 applies the principle unevenly to C-006.
  - Line 122 of `reflect-reviewer.md` blocks a Medium that "passes a named acceptance check while a behaviour the spec states is absent". Plan line 196 omits `generatedAt` and retained-age checks that Revision D-012 (`source.md:414`) asks for.
  - Line 124 limits its "wrong implementation could pass" exclusion to the broken-plan-check exception. Medium for C-006 is still defensible, because the behaviour is stated in plan line 189, but the rule text does not support V1's reason for it.
- V1's C-010 repair is not usable (see point 3).
- V1's C-013 repair rests on an "obvious reading", but the requirements example is not among the sections Task 4 cites.

## New evidence

- Measured entry size: 85.94 bytes compact and 90.94 bytes with the file's own separators, over 7,074 entries (live file, 1,210,406 bytes, 30 worktrees, at most 244 entries per worktree). The break-even is 1,835,008 / 23,500 = 78.1 bytes per entry.
- `--fixture` overrides `--sweep-dir` (`collector.py:250-260`). `run_once` always builds the view with the sweep group on (`commands.py:272`).
- `ConsumedProgress` has no field list in the plan (plan line 92). The closed snapshot root bullet at plan line 224 can reject an "unknown field survives" test unless the inner schema is open.
- `source.md:115` lists no `discovered` project field.
- `source.md:192` ends "Stage counts in `project.stageCounts` use the word, not the index". Task 4 (plan line 76) copies the rest of that line but not that sentence. Task 1 (plan line 31) lists `stageCounts` with no key rule, and no bullet tests it.

## Concessions

- C-003, C-006, C-009 and C-010 are over-graded on my card. Each is Medium.
- C-007 is a Note. Task 12's own search for `10 minute` finds the help string, and `commands.py:530` contains it.
- C-012 is a Note.
- V1 was right that C-005 was missing from my card. My summary said I verified the clock placement and then emitted no finding.
- V1's point that rewording Task 9 is within the plan author's remit is right. I had wrongly accepted V1's "owner-level choice" line as possible.
- My F1 said the fix "must respect" the order but gave no repair. V1's wording is a usable base.
- No finding on my card is invalid. F9's citation of `source.md:227` is a pointer, not the definition, and the finding stands on `merged-requirements.md:275`.

## Per-point positions

| id | position | evidence | confidence |
|---|---|---|---|
| S-001 | MERGE | Form only. Keep V1's by-id accounting and V2's grade words. | 60 |
| S-002 | NEITHER | Under the rule, 5 Blocking (C-001, C-002, C-004, C-008, C-011). V1's 2 is too few and V2's 9 is too many. | 70 |
| C-001 | MERGE | Plan lines 92, 97, 156, 162. `source.md:205` and `:401`. Measured entry size (see New evidence). Both cards Blocking; repair is V1's wording with the corrections above. | 88 |
| C-002 | MERGE | Plan line 69. `source.md:188`. | 90 |
| C-003 | V1 | Plan line 76. `source.md:87`. Real, but the obvious completion passes. | 65 |
| C-004 | V2 | Plan line 218. `source.md:248` and `:235`. Plan lines 92 and 224. | 55 |
| C-005 | V1 | `collector.py:276-277`. `view.py:38`, `:540-542`, `:670`. Plan line 189. | 68 |
| C-006 | MERGE | Plan lines 189 and 196. `source.md:414`. V2's finding, Medium grade. | 66 |
| C-007 | MERGE | `commands.py:530`. Plan line 203. | 88 |
| C-008 | V2 | Plan lines 156 and 161. `source.md:401`. | 58 |
| C-009 | MERGE | `source.md:93-94`. Plan lines 61 and 76. V2's finding, Medium grade. | 62 |
| C-010 | MERGE | `source.md:312`. `collector.py:119`, `:250-260`. `commands.py:179-185`, `:272-277`. Need is real; the carrier is a Task 15 bullet, and V1's wording fails. | 55 |
| C-011 | V2 | Plan line 225. `merged-requirements.md:241` and `:275`. `source.md:115`, `:235`. | 58 |
| C-012 | V1 | Plan lines 140, 171, 180. Numeric order makes it work. | 80 |
| C-013 | V2 | `source.md:192`. Plan lines 31 and 76. Plan gap, not just a matrix gap; Medium. | 55 |
| X-001 | V1 | Same evidence as C-003. | 65 |
| X-002 | V2 | Same evidence as C-004. | 55 |
| X-003 | MERGE | Same evidence as C-010. Need is V2's, the form (a bullet only) is V1's. | 58 |

## Final grade proposal

| point id | grade | one-line reason |
|---|---|---|
| C-001 | Blocking | Task 9's "keeps `progress` rows" cannot pass once step 2 runs; reword it and keep the spec's order. |
| C-002 | Blocking | Expected phase `running` contradicts `source.md:188`; the fixture gives `blocked`. |
| C-003 | Medium | `unknown_worktree(reason)` has no key or label inputs; the obvious fix is to pass them. |
| C-004 | Blocking | Task 13 exports "fields `parse_consumer` keeps", not the document; the fix changes the Task 5, 11 and 13 data model. |
| C-005 | Medium | The 30 s rule sits where no clock exists; an optional `now` parameter is the obvious fix. |
| C-006 | Medium | Plan line 189 states the rule; only `generatedAt` and retained-age tests are missing. |
| C-007 | Note | Task 12's own `10 minute` search finds the help string. |
| C-008 | Blocking | "Only `progress` and `packages_omitted` differ" is false once step 2 empties the lists. |
| C-009 | Medium | `PackageFacts` is introduced one task after its first use; defining it early is obvious. |
| C-010 | Medium | The live-check bullet is real but its carrier must be re-specified (Orca-dependent or a test seam). |
| C-011 | Blocking | Task 13's Known measure ("known over discovered") differs from the requirements ("active over active plus unknown"). |
| C-012 | Note | Numeric order makes Task 8 and Task 10 work. |
| C-013 | Medium | Task 4 omits "stage counts use the word"; nothing named tests it. |

Duplicates and groupings:
- **Duplicates to merge:** X-001 into C-003, X-002 into C-004, X-003 into C-010. The cross-card pairs are already merged in the C rows: V1 F1 with V2 F1, V1 F2 with V2 F3, V1 F4 with V2 F5, V1 F5 with V2 F6, and V1 F7 with V2 F11.
- **No duplicates inside either card.**
- **Group the repair briefs, not the findings:** C-001 with C-008 (Task 9 bullets 161-162), C-005 with C-006 (Task 11), and C-003 with C-009 (Task 3 and Task 4 definitions).

## Shared assumptions

- **A-001: ACCEPT.** I re-read these lines and they match:
  - **Plan:** 24-134 (Tasks 1 to 7 and their acceptance bullets), 135-273.
  - **Spec:** `source.md` 84-94, 186-205, 235, 241-248, 300-320, 394-414.
  - **Code:** `commands.py` 125-195, 255-285, 395-440, 455-560; `collector.py` 108-125, 240-290; `view.py` 536-545, 1370-1400, with `:670` seen through a search; `report.py` 1110-1160.
  - **Requirements and rule text:** `merged-requirements.md` 262-280; `reflect-reviewer.md` 117-124.
  - **Not opened:** `sweepfile.py:268`, `quality-gates.md` lines 22 and 30, `coverage-matrix.yaml`, `source.md:152`. I rely on the cards for those.
- **A-002: ACCEPT, with a correction to the figure.** I measured the live file myself. The conclusion is safe (packages alone exceed the budget above 78.1 bytes per entry). The per-entry figure is 85.94 bytes compact and 90.94 bytes as the file is actually written. "About 86" is the compact number. The budget applies to the whole sweep file (`source.md:205`: `rest + len(progress) > budget`).

Not done: I ran no tests. I did not verify whether `observe --once` renders the band with no Orca runtime, which tests read the packaged `fixtures/sweeps/latest.json`, or `rest_bytes` at 100 worktrees.

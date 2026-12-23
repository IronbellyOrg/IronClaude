## Position summary

I agree with Variant 2 on the substance of 11 of its 13 findings and on the grades of 5 of its 9 blocking ones. Both cards find the two real, check-breaking defects. Task 9's size fixture cannot keep progress rows, and Task 3's phase `running` is wrong.

Variant 2 also finds three things Variant 1 misses. Task 9's "only `progress` and `packages_omitted` differ" check contradicts the step 2 cut. Task 13's Known denominator contradicts the requirements. Task 13 exports less than the spec's "document unchanged".

Under the stated grade rule, Variant 2 over-grades four findings (F4, F5, F7, F8). Its F4, F5 and F7 describe real defects, but an obvious implementation choice or a weaker check hides them, so they are Medium. F8 is Medium at most. After regrading, Variant 2 has 5 blocking findings (F1, F2, F3, F6, F9), not 9.

Variant 1 under-reports. It misses six real defects, and I count four of them as Medium or higher (the Task 9 check, the Known denominator, the missing `generatedAt`/age tests and `PackageFacts`). It is right on one thing Variant 2 skipped: Task 11 places a clock rule in a function with no clock.

## Steelman of Variant 1

Variant 1 applies the grade rule more faithfully than Variant 2 does. It blocks only where a named check cannot pass. For F4 and F5 it says an implementer can derive a key, a label or a field list, and no named check changes. That is exactly the "passable by an obvious implementation choice" exclusion.

It is also honest about what it did not verify (F-07 to F-13, the 109 callers, the entry size). Its one unique finding, the clock location (C-005), is correct. I checked `sweepfile.py`. It has a `parse_sweep` (line 268) and a `read_sweep` (line 317), and no `now` or `clock` anywhere in the file. The existing skew rule sits in `view.py:540`, which takes `now`. Its last strength is the warning that fixing C-001 is an owner-level choice. A fit-order change would contradict the spec.

## Strengths claimed (Variant 2)

1. **C-001, the better fix direction.** Variant 2 says the fix must respect the drop-progress-first order. The spec fixes that order: `source.md:205` and `source.md:401` ("After `fit_budget` has dropped progress rows, `to_json` shrinks..."). Variant 1's "reorder the fit steps" option would contradict Revision 1.
2. **C-008 (F2).** Plan line 161 says "after a step 2 cut, only `progress` and the new `packages_omitted` key of a cut `worktrees[]` entry differ". Plan line 156 requires step 2 to empty the `packages` list of each cut entry, so that value differs too. Revision 1 D-002 (`source.md:401`) says it replaces the old "only the new key differs" sentence. The plan wrote a replacement that is still not true.
3. **C-011 (F9).** `merged-requirements.md:275` defines Known as "Fully measurable active worktrees over active plus unknown worktrees". Plan line 225 pins "known worktrees over discovered", and `discovered` also counts finished or idle worktrees. Task 14 defers its KPI labels to that requirements file (plan line 234), so the two tasks can disagree.
4. **C-004 (F6).** `source.md:248` says "holding the document unchanged". Plan line 218 says "the fields `parse_consumer` keeps". Plan line 92 says `parse_consumer` "ignores unknown fields". So the export drops them.
5. **C-013 (F10) is bigger than the card says.** The matrix row INF-016 (`coverage-matrix.yaml:159-165`) quotes only the `package-unbound` sentence of `source.md:192`. Searching the plan, `stageCounts` appears only in the Task 1 schema list (line 31). No plan line carries "stage counts use the word, not the index". So the omission is in the plan as well as the matrix. Nothing named rests on it, so it is Medium.
6. **C-010 (F8) names the right route.** Variant 2 says to use an acceptance bullet in the rendering task, not a new task. That matches the precedent of D-003 (`source.md:402`), where a real run's wall time became a bullet of Task 9.

## Weaknesses identified (Variant 1)

- It misses C-008. Plan line 161 is a literal contradiction in a named acceptance check.
- It misses C-011, where the plan's check disagrees with the requirements file the plan itself cites.
- It misses the Task 11 test gaps (C-006). The plan text at line 189 lists `generatedAt`, but the checks at line 196 test only `observedAt`. Revision 1 D-012 (`source.md:414`) asks for their own checks. A reader that ignores `generatedAt` passes.
- It misses `PackageFacts` (C-009). `source.md:93-94` says `measure_package(...) -> PackageFacts`, and plan line 76 introduces `PackageFacts` only in Task 4.
- It leaves out the `stageCounts` gap and the missing `unknown_worktree` identity inputs, though it does see the identity gap as F4.
- Its F1 fix menu includes "reorder the fit steps", which the spec forbids.
- It calls C-005 a free implementer choice and misses a hazard. `collector.py:275-277` returns the cached `SweepRead` whenever the folder, inode, mtime and size are unchanged. A clock check made inside `parse_sweep` would freeze its verdict, so a document rejected as 31 s ahead stays rejected after the clock catches up. That does not change a named check, so it stays Medium.

## Concessions

- **C-003 / X-001 (F5), over-graded.** Task 4 line 84 and Task 6 line 116 can pass with an implementer who adds key and label parameters. A wrong implementation (empty keys) can also pass. Grade: Medium. The defect is real: `unknown_worktree(reason)` at plan line 76 cannot fill `worktree_key` or `label` (`source.md:87`).
- **C-006 (F7), over-graded.** The behaviour is in plan text (line 189 names `generatedAt`), and only the checks are weak. A wrong implementation passes, so by the rule this is Medium.
- **C-009 (F4), over-graded.** Task 3's checks (plan lines 66 to 70) assert counts, phases and reasons. They can pass if the implementer defines the type early. Medium.
- **C-010 (F8), over-graded.** See the live-check question below. It is Medium at most.
- **F8 internal tension.** Variant 2's own summary says final test and lint runs "belong to the executor". It then asks for a live check that is also verification. The tension is only resolved by the "acceptance bullet of a delivery task" form.
- **C-005.** Variant 2 said in its summary that it verified the clock-placement concern, then emitted no finding. That is an omission, and Variant 1 is right to raise it.
- **C-012.** Variant 2 correctly refuted the stronger "task-order failure". Listing a future allowed read does not require it to exist yet. Variant 1's MINOR is the right size: Task 10 uses Task 8's test (line 180) but declares `Depends on: Task 7` only (line 171).
- **Unverified.** I did not run any code. I did not verify the exact 86-byte entry size, `ConsumedProgress`'s fields, or whether the JSON schema requires a non-empty `worktreeKey`.

## Per-point positions

| id | position | evidence | confidence |
|---|---|---|---|
| S-001 | MERGE | Form only. Keep Variant 2's grade-word prefix, but apply the rule rather than the prefix. | 60 |
| S-002 | NEITHER | Regraded under the rule, Variant 1's 2 blocking and Variant 2's 9 are both wrong. My count: 5 blocking (C-001, C-002, C-004, C-008, C-011), the rest Medium or Note. | 70 |
| C-001 | V2 on fix direction, both Blocking | Plan line 97 "drops every row", line 162 "keeps `progress` rows", `source.md:205` and `:401` fix the order. 100 x 235 x 86 = 2,021,000, over 1,835,008. | 85 |
| C-002 | MERGE (both Blocking) | Plan line 69 says `running`. `source.md:188`: blocked is "any blocked task and none running". An untouched task has no record, so nothing is running. | 85 |
| C-003 | MERGE, Medium | Plan line 76 gives `unknown_worktree(reason)` no key or label (`source.md:87`). An obvious implementation choice fixes it, so Medium by the rule. | 60 |
| C-004 | V2 | Plan line 218 vs `source.md:248`. A faithful implementation of the plan produces the wrong export. Concession: no check pins "unchanged". | 55 |
| C-005 | V1 | `sweepfile.py` has no clock. Task 11 puts the rule in `parse_sweep` (plan line 189). The `collector.py:275-277` cache adds a staleness hazard. Medium. | 70 |
| C-006 | V2 on substance, Medium | Plan line 189 names `generatedAt`; line 196 tests only `observedAt`. `source.md:414` asks for the check. | 70 |
| C-007 | MERGE (Note) | `commands.py:530` and `:103` both say "10 minute sweep job"; Task 12 (plan line 203) says "comments". | 90 |
| C-008 | V2 | Plan lines 156 and 161. Literal reading cannot pass; a generous reading passes. | 60 |
| C-009 | V2 on substance, Medium | `source.md:93-94` returns `PackageFacts`; plan line 76 introduces it in Task 4. | 65 |
| C-010 | V2 on substance, Medium | WP8 (`source.md:312`) has no carrier. Carry it only as a bullet of Task 15, never as a task. | 60 |
| C-011 | V2 | Plan line 225 vs `merged-requirements.md:275`. A named check pins the wrong denominator. | 60 |
| C-012 | MERGE (Note) | Plan lines 140, 171 and 180. Numeric order makes it work. | 65 |
| C-013 | V2 | The matrix row `coverage-matrix.yaml:159-165` omits the sentence. The plan has no `stageCounts` sentence. Medium. | 75 |
| X-001 | MERGE | Real defect, Medium. See C-003. | 60 |
| X-002 | V2 | See C-004. A faithful follower of the plan builds the wrong deliverable. | 55 |
| X-003 | NEITHER | The coverage gap is real, so Variant 1's silence is a miss. Blocking is wrong. See below. | 65 |

## Shared assumptions

- **A-001: ACCEPT.** I re-read the cited lines in the plan (69, 76, 97, 156, 161, 162, 189, 196, 218, 225), the spec (87, 93-94, 188, 192, 205, 248, 312, 401, 402, 414), `sweepfile.py:268`, `view.py:540`, `commands.py:103` and `:530`, and `merged-requirements.md:275`. All match. One caveat: Variant 2's F9 cites `source.md:227`, which is only a pointer to the KPI table. The definition is `merged-requirements.md:275`, which it also cites. I did not open `source.md:152` (F11).
- **A-002: ACCEPT.** The conclusion survives a smaller entry size. The break-even is 1,835,008 / 23,500 = 78.09 bytes per entry, before counting any session rows. The entry written at `report.py:1128` has three fields (`id`, `location`, `state`), and my rough count puts it between 80 and 90 bytes. Whether the sweep file is written with default separators is UNVERIFIED.

**Live screen check (F8 / C-010) against `quality-gates.md` lines 22 and 30.**
- Line 22 bars a verification-only task. It permits only a final task that runs the shipped command unchanged in a named start state and writes only under `./artifacts/`.
- `source.md` has no `Launch contexts` text at all. I counted zero matches.
- Line 30 bars REQ ids off `Covers:` lines, so the added text must not name them.
- The check can be carried only as an acceptance bullet of an existing delivery task, such as Task 15, with the evidence under `./artifacts/`. It cannot be a task of its own.
- It is not Blocking. Task 14's line-level tests (plan line 239) and Task 15's golden screens (line 253) already compare known fixtures cell for cell. Nothing named rests on a live run.
- If it is carried, the bullet must say how the screen is rendered without a terminal (UNVERIFIED), or it cannot pass.

I did not run any tests, and I did not open `source.md:152` for F11.

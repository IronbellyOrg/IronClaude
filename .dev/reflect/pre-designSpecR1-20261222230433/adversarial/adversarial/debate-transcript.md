# Adversarial Debate Transcript

## Metadata

- Depth: standard (Round 1, Round 2, Round 2.5 invariant probe)
- Rounds completed: 3 (Round 1, Round 2, Round 2.5); Round 3 not run (depth is not deep)
- Convergence achieved: 85.0% (17 of 20 points). Method: a content point (C) is agreed when both advocates give the same final grade in their Round 2 grade table (12 of 13 agree); a structural (S), contradiction (X) or assumption (A) point is agreed when both name the same position or stance (5 of 7 agree). Strict equality of the position labels over all 20 points is 65.0% and is kept as telemetry: the labels of the content points differ (for example MERGE against V1) while the grades agree.
- Convergence threshold: 80% (default)
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (one per card; both ran on the sonnet class so the scoring judge is a different class)
- Diff points: 2 structural (S), 13 content (C), 3 contradiction (X), 2 promoted shared assumptions (A) = 20
- Process notes: (1) Both advocates argued as neutral readers and conceded over-graded findings of their own cards in Round 2; a debate in which both advocates concede is recorded as agreement, and the debate scoring still counts it as one. (2) The invariant probe items are in `invariant-probe.md`; at depth standard there is no Round 3, so HIGH items are carried into the refactor plan. (3) Round 1 advocate files: `round1-v1.md`, `round1-v2.md`; Round 2: `round2-v1.md`, `round2-v2.md`.

## Round 1: Advocate Statements

### Variant 1 Advocate (sonnet:analyzer)

#### Position summary

V1 got the plan's real unpassable checks right. Its two blocking items, the Task 9 size check (C-001) and the Task 3 phase check (C-002), are the two I would block on, and I reproduced both against the files. V1's grading discipline also matches the stated rule better than V2's. Six of V2's nine blockers are checks that a wrong implementation could pass, or that an obvious implementation choice would rescue. By the rule those are Medium.

V1 has real gaps:
- It missed V2's Known-denominator finding (C-011). I verified that one against the requirements file, and it probably deserves Blocking.
- It missed four other valid V2 findings: C-006, C-008, C-009 and C-010.
- It left six Tier 1 items unexamined and said so.
- Its "owner-level choice" remark on C-001 is overstated.

My net grading, by the stated rule:
- **Blocking:** C-001, C-002, and probably C-011.
- **Medium:** C-003, C-004, C-005, C-006, C-008, C-009, C-010.
- **Note:** C-007, C-012, C-013.

#### Steelman of Variant 2

V2 audits all 16 tasks against the spec, Revision 1, the issue criteria and its own coverage matrix. It finds things V1 never looked at.

- **C-011 is a real wrong value in a named check.**
  - Plan line 225, Task 13's acceptance bullet, says "known worktrees over discovered".
  - `.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md:275` says "Fully measurable active worktrees over active plus unknown worktrees".
  - Task 14 sends the implementer to that same requirements file for KPI labels, so the plan contradicts itself.
  - The "discovered" count also includes finished or idle worktrees (see Task 4's AC at plan line 84).
- **C-008 is a literal self-contradiction.** Plan line 161 says that after a step 2 cut "only `progress` and the new `packages_omitted` key ... differ". Plan line 156 says step 2 empties the `packages` lists, so those values differ too.
- **C-009 is a real ordering defect.** Task 3 must return what the spec calls `PackageFacts` (`source.md:84`). Task 4 (plan line 76) is the task that "adds" that type.
- **C-006 is a real test gap.** Task 11's acceptance bullet (plan line 196) tests `observedAt` 31 and 29 seconds ahead, but never `generatedAt`, which Revision D-012 (`source.md:414`) also requires. It also doesn't test that a rolled-back document keeps the retained object's age.
- **C-010 follows the spec.** WP8 (`source.md:312`) names a live screen check as a done-when item. V2 also gets the form right: attach it to an existing task, not a verification-only task (`quality-gates.md:22`).
- **V2 refuses to over-confirm Tier 1.** It rejects F-06, F-07, F-09, F-11 and F-12 where the evidence does not show an unavoidable failing check.

#### Strengths claimed (Variant 1)

Every V1 citation I opened matched the file.

1. **F1 (C-001) is correct and the first-order defect.**
   - The check at plan line 162 says the 100-worktree fixture "keeps `progress` rows for the first worktrees".
   - Task 5's bullet at plan line 97 says a `rest_bytes` over budget "drops every row".
   - Task 9 at plan line 156 only cuts package lists afterwards. Nothing restores the rows.
   - Revision D-002 (`source.md:401`) fixes the same order: "After `fit_budget` has dropped progress rows, `to_json` shrinks the `packages` lists".
2. **F2 (C-002) is correct.**
   - Plan line 69 expects phase `running` for two complete, one blocked and one untouched task.
   - `source.md:188` defines `blocked` as "any blocked task and none running".
   - No task in that fixture has an open start, so the phase is `blocked`. This is an unpassable check.
3. **F3 (C-005) is correct, and I can strengthen it.**
   - `parse_sweep(data, file_name)` takes no clock (`sweepfile.py:268`).
   - Task 9 (plan line 156) sets `observedAt` to the sweep's `collected.end`. The existing 1 second skew rule tests that same value: `view.py:540-542`, `end - now > SKEW_TOLERANCE_S`, and `view.py:38` sets `SKEW_TOLERANCE_S = 1.0`.
   - So a document 1 to 30 seconds ahead is "skewed" for the whole sweep under the old rule and "accepted" under Task 11's new rule (plan line 196, 29 seconds accepted). Nothing says which wins.
4. **F7 (C-007)** is a correct catch. `commands.py:530` holds "is two intervals of the 10 minute sweep job", and Task 12 (plan line 203) names only comments.
5. **V1 grades by consequence, not by presence.** It asks whether a named check changes. That is the stated grade rule.
6. **V1 is honest about what it did not check:** F-07, F-08, F-09, F-11, F-12 and F-13, the 109 callers figure, any test run, and the golden files.

#### Weaknesses identified (Variant 2)

1. **It over-grades against the stated rule.** The rule says a check that a wrong implementation could pass is not Blocking. Take each of these.
   - **F5 (C-003).** No acceptance bullet tests a key or label. Task 4's bullet (plan line 84) and Task 6's bullet (plan line 116) pass with key `""`.
   - **F6 (C-004).** A reader that drops unknown fields still passes Task 13's bullets (plan lines 224-226). V2 says so itself: "while the listed schema checks could still pass".
   - **F7 (C-006).** The task body at plan line 189 already says "generatedAt or observedAt". Only a test is missing, and a reader that ignores `generatedAt` passes the listed bullets.
   - **F4 (C-009).** Defining the dataclass one task early is the obvious choice, and it breaks nothing.
   - **F2 (C-008).** The first clause of the same sentence says "only the new `progress` key differs", which reads as key presence. Line 156 in the same task states the emptying.
   - **F8 (C-010).** A fix would add a bullet. The plan's goldens at plan lines 240 and 253 already match fixture counts cell for cell.
2. **It applies its own standard unevenly.**
   - It rejects V1's F-06 because "Listing future allowed reads does not require those reads to exist yet".
   - It then blocks on F4, the same kind of forward reference, with a weaker consequence.
3. **F10 (C-013) is about the review's own matrix.** The real plan gap is narrower: only Task 1 (plan line 31) mentions `stageCounts`, and no task says `build_document` counts by stage word. V2 never states that.
4. **F1 gives no repair.** It says the fix "must respect" the drop-first order, but that order is exactly what makes the Task 9 check unpassable. It never says what to change.
5. **Provenance is unclear.** The card's `model_observed` is "unknown", and the self-report is "OpenAI ChatGPT; exact backend model identifier is not exposed". A reviewer whose identity cannot be confirmed weakens the heterogeneity claim.

#### Concessions

- **V1 missed C-011.** I checked it. Plan line 225 says "known worktrees over discovered", the requirements say "active plus unknown", and `discovered` includes finished or idle worktrees. A fixture with an idle worktree gives a different denominator. Correcting it changes the text of a named acceptance bullet, so Blocking is defensible.
- **V1 also missed C-006, C-008, C-009 and C-010.** All four are real findings, graded Medium by me.
- **V1 left six Tier 1 items unexamined.** One of them, F-08, is where C-010 comes from.
- **"Owner-level choice" (V1's closing line) is overstated.**
  - Revision 1 D-002 already fixed the order, so rewording the check is within the plan author's remit.
  - Only reversing the order, or refitting after step 2, would need the owner.
- **V1's F-02 said it "did not check whether `Collector` has a clock".** It does. `collector.py:5` says it reads time from the injected clock, and `collector.py:200` calls `clock.wall()`. So the 30 second rule is easy to place, and F3 stays Medium.
- **V1's F6 (C-012) is weak.** Plan lines 140, 171 and 180 show the dependency gap, but numeric order makes it work. V1 admits this. V2 was right not to confirm it as a failure. The card also asserts "the wrapped-open allow-list is new" while its own summary says it did not verify that. That is plausible, since `tests/sweep/test_readonly.py` only shows argv allow-lists, but V1 did not prove it.
- **V1 repeated the 86 byte figure without measuring it.** My measurement (below) shows it is the compact figure, so slightly low.

#### Per-point positions

| id | position | evidence | confidence |
|---|---|---|---|
| S-001 | MERGE | V1's by-id confirm / not-confirm accounting is more honest. V2's grade words at the head of each claim are more useful downstream. | 60 |
| S-002 | MERGE | By the grade rule, 2 blockers is too few, because C-011 is missed. 9 is too many. My set is C-001, C-002 and probably C-011 as Blocking. | 75 |
| C-001 | V1 | Plan lines 97, 156 and 162 plus `source.md:205` and `source.md:401`. Arithmetic below. Both cards reach Blocking; V1 is right that the check cannot pass. | 90 |
| C-002 | V1 | Plan line 69 versus `source.md:188`. Same conclusion in both cards. | 92 |
| C-003 | V1 | Task 4 and Task 6 acceptance bullets (plan lines 84 and 116) name no key or label check. The `WorktreeFacts` fields `worktree_key` and `label` are in `source.md:87`, so it is a real Medium defect, but nothing named fails. | 72 |
| C-004 | V1 | Plan line 218 versus `source.md:248` ("the document unchanged"). Bullets at plan lines 224-226 test only the schema. It is a real wording deviation, fixed by one clause. | 65 |
| C-005 | V1 | `sweepfile.py:268`, `view.py:540-542`, `collector.py:200`. V2 did not raise it. Medium. | 72 |
| C-006 | MERGE | V2's finding is valid and unique. The plan body at line 189 already names both timestamps, and the bullet at line 196 tests only `observedAt`. I grade it Medium, not Blocking. | 68 |
| C-007 | V1 | `commands.py:530` and `commands.py:103` still say "10 minute sweep job". Task 12 acceptance (plan line 211) checks comments only. Both cards say minor. | 85 |
| C-008 | MERGE | V2's finding is valid and V1 missed it. Plan line 161 versus line 156. I lean Medium, since the sentence reads as key presence and the task body states the emptying. If the reviewer reads it literally, it is unpassable and therefore Blocking. | 55 |
| C-009 | MERGE | Task 3 (plan lines 57-70) returns what `source.md:84` calls `PackageFacts`, and Task 4 (plan line 76) adds it. The fix is to define it earlier. Medium. | 65 |
| C-010 | MERGE | `source.md:312` names a "live look". Task 9 has a precedent: a real sweep run attached as a bullet (D-003, `source.md:402`). I grade it Medium, because the plan's goldens at plan lines 240 and 253 already match fixture counts. A bullet can pass in Task 15 (plan lines 243-256) with a hand-built fixture sweep file. UNVERIFIED: whether the observer can start without a live Orca runtime. | 55 |
| C-011 | V2 | Plan line 225 versus `merged-requirements.md:275`. Correcting it changes a named acceptance bullet, so I lean Blocking. | 68 |
| C-012 | V2 | Numeric order resolves it. Even V1 says "works in practice". Note only. | 85 |
| C-013 | V2 | Plan line 31 is the only `stageCounts` mention. The matrix row cites `source.md:192` for a different rule (index null, `package-unbound`). The real plan gap is "Task 4 does not say stage counts use the word". Note or Medium. | 60 |
| X-001 | V1 | Same evidence as C-003. No named check changes. | 72 |
| X-002 | V1 | Same evidence as C-004. The wrong implementation passes the listed bullets. | 65 |
| X-003 | V2 on need, V1 on form | The spec needs it carried. The gate bars a verification-only task. Attach it as a Task 15 bullet with fixture-count evidence under `./artifacts/`. Medium. | 60 |

#### Shared assumptions

**A-001: QUALIFY.** The load-bearing lines I opened all match the files:
- **Plan:** lines 69, 76, 97, 156-162, 189, 196, 218 and 225.
- **Spec:** `source.md:188`, 201, 205, 248, 401 and 414.
- **Code:** `sweepfile.py:268`, `view.py:540-542` and `commands.py:530`.

The qualification is that V1 tags source files as `role: plan`, which is form only, and the matrix lines V2 cites (`coverage-matrix.yaml:159-165`) are the review's own artifact, not plan evidence.

**A-002: QUALIFY.** The conclusion is safe, but the per-entry figure is a compact-JSON number.

My arithmetic:
- **Fixture:** 100 × 235 × 86 = 2,021,000 bytes.
- **Budget:** 1.75 × 1,048,576 = 1,835,008 bytes.
- **Gap:** over by 185,992 bytes (about 10%). The fixture's package entries alone take 96% of the 2 MiB cap (2,097,152).
- **Break-even:** packages alone would fit only if an entry were 1,835,008 / 23,500 = 78.1 bytes or less.
- **Live file** (`/home/coder/workspaces/IronClaude/.dev/sweeps/latest.json`, 1,210,487 bytes):
  - 30 worktrees and 7,074 package entries, 198 to 244 per worktree, about 236 on average.
  - Entry size is 85.9 bytes on average in compact form (min 71, max 107). The file uses `", "` and `": "` separators, so real bytes per entry are higher. I estimate about 90, UNVERIFIED.
  - The spec's own figures put the `worktrees` key at 643,316 bytes of a 1,229,720 byte file (`source.md:205`). That leaves about 0.57 MB of other content, and `rest_bytes` includes it.
- **Total:** `rest_bytes` for the 100 worktree fixture is about 2.6 MB. That is over both the budget and the 2 MiB cap, so the fixture cannot reach step 1's goal. This 0.57 MB figure is measured at 30 worktrees and may grow with 100.
- **Step 2 cost** (my estimate, under the same assumption): about 750 KB must be cut, or about 38 of the 100 package lists.

**Right repair of C-001:**
- Reword the Task 9 bullet at plan line 162 to what the spec's order actually yields at this size:
  - all 100 progress rows omitted (`omittedWorktrees` 100, coverage `partial`);
  - step 2 cuts package lists, and each cut entry carries `packages_omitted`;
  - the file ends under the 1.75 MiB budget and the 2 MiB cap, session rows are intact, and `parse_sweep` still returns ok.
- Keep Task 5's "keep first rows" check at plan line 97 on the pure function with a smaller `rest_bytes`.
- Only if the owner wants rows kept at this size must the fit order change. That means refitting the rows after step 2, which touches Task 5's second fixture at plan line 97 and `source.md:205`.

Not checked: any test run, how many package lists step 2 really cuts (my 38 is arithmetic, not a run), and whether the observer starts without a live Orca runtime.

Main risk: I lean Blocking on C-011, but its wrong denominator shows only on a fixture that holds a finished or idle worktree. If the debate treats "a named check holds the wrong value" as less than "cannot pass", C-011 drops to Medium.

### Variant 2 Advocate (sonnet:qa)

#### Position summary

I agree with Variant 2 on the substance of 11 of its 13 findings and on the grades of 5 of its 9 blocking ones. Both cards find the two real, check-breaking defects. Task 9's size fixture cannot keep progress rows, and Task 3's phase `running` is wrong.

Variant 2 also finds three things Variant 1 misses. Task 9's "only `progress` and `packages_omitted` differ" check contradicts the step 2 cut. Task 13's Known denominator contradicts the requirements. Task 13 exports less than the spec's "document unchanged".

Under the stated grade rule, Variant 2 over-grades four findings (F4, F5, F7, F8). Its F4, F5 and F7 describe real defects, but an obvious implementation choice or a weaker check hides them, so they are Medium. F8 is Medium at most. After regrading, Variant 2 has 5 blocking findings (F1, F2, F3, F6, F9), not 9.

Variant 1 under-reports. It misses six real defects, and I count four of them as Medium or higher (the Task 9 check, the Known denominator, the missing `generatedAt`/age tests and `PackageFacts`). It is right on one thing Variant 2 skipped: Task 11 places a clock rule in a function with no clock.

#### Steelman of Variant 1

Variant 1 applies the grade rule more faithfully than Variant 2 does. It blocks only where a named check cannot pass. For F4 and F5 it says an implementer can derive a key, a label or a field list, and no named check changes. That is exactly the "passable by an obvious implementation choice" exclusion.

It is also honest about what it did not verify (F-07 to F-13, the 109 callers, the entry size). Its one unique finding, the clock location (C-005), is correct. I checked `sweepfile.py`. It has a `parse_sweep` (line 268) and a `read_sweep` (line 317), and no `now` or `clock` anywhere in the file. The existing skew rule sits in `view.py:540`, which takes `now`. Its last strength is the warning that fixing C-001 is an owner-level choice. A fit-order change would contradict the spec.

#### Strengths claimed (Variant 2)

1. **C-001, the better fix direction.** Variant 2 says the fix must respect the drop-progress-first order. The spec fixes that order: `source.md:205` and `source.md:401` ("After `fit_budget` has dropped progress rows, `to_json` shrinks..."). Variant 1's "reorder the fit steps" option would contradict Revision 1.
2. **C-008 (F2).** Plan line 161 says "after a step 2 cut, only `progress` and the new `packages_omitted` key of a cut `worktrees[]` entry differ". Plan line 156 requires step 2 to empty the `packages` list of each cut entry, so that value differs too. Revision 1 D-002 (`source.md:401`) says it replaces the old "only the new key differs" sentence. The plan wrote a replacement that is still not true.
3. **C-011 (F9).** `merged-requirements.md:275` defines Known as "Fully measurable active worktrees over active plus unknown worktrees". Plan line 225 pins "known worktrees over discovered", and `discovered` also counts finished or idle worktrees. Task 14 defers its KPI labels to that requirements file (plan line 234), so the two tasks can disagree.
4. **C-004 (F6).** `source.md:248` says "holding the document unchanged". Plan line 218 says "the fields `parse_consumer` keeps". Plan line 92 says `parse_consumer` "ignores unknown fields". So the export drops them.
5. **C-013 (F10) is bigger than the card says.** The matrix row INF-016 (`coverage-matrix.yaml:159-165`) quotes only the `package-unbound` sentence of `source.md:192`. Searching the plan, `stageCounts` appears only in the Task 1 schema list (line 31). No plan line carries "stage counts use the word, not the index". So the omission is in the plan as well as the matrix. Nothing named rests on it, so it is Medium.
6. **C-010 (F8) names the right route.** Variant 2 says to use an acceptance bullet in the rendering task, not a new task. That matches the precedent of D-003 (`source.md:402`), where a real run's wall time became a bullet of Task 9.

#### Weaknesses identified (Variant 1)

- It misses C-008. Plan line 161 is a literal contradiction in a named acceptance check.
- It misses C-011, where the plan's check disagrees with the requirements file the plan itself cites.
- It misses the Task 11 test gaps (C-006). The plan text at line 189 lists `generatedAt`, but the checks at line 196 test only `observedAt`. Revision 1 D-012 (`source.md:414`) asks for their own checks. A reader that ignores `generatedAt` passes.
- It misses `PackageFacts` (C-009). `source.md:93-94` says `measure_package(...) -> PackageFacts`, and plan line 76 introduces `PackageFacts` only in Task 4.
- It leaves out the `stageCounts` gap and the missing `unknown_worktree` identity inputs, though it does see the identity gap as F4.
- Its F1 fix menu includes "reorder the fit steps", which the spec forbids.
- It calls C-005 a free implementer choice and misses a hazard. `collector.py:275-277` returns the cached `SweepRead` whenever the folder, inode, mtime and size are unchanged. A clock check made inside `parse_sweep` would freeze its verdict, so a document rejected as 31 s ahead stays rejected after the clock catches up. That does not change a named check, so it stays Medium.

#### Concessions

- **C-003 / X-001 (F5), over-graded.** Task 4 line 84 and Task 6 line 116 can pass with an implementer who adds key and label parameters. A wrong implementation (empty keys) can also pass. Grade: Medium. The defect is real: `unknown_worktree(reason)` at plan line 76 cannot fill `worktree_key` or `label` (`source.md:87`).
- **C-006 (F7), over-graded.** The behaviour is in plan text (line 189 names `generatedAt`), and only the checks are weak. A wrong implementation passes, so by the rule this is Medium.
- **C-009 (F4), over-graded.** Task 3's checks (plan lines 66 to 70) assert counts, phases and reasons. They can pass if the implementer defines the type early. Medium.
- **C-010 (F8), over-graded.** See the live-check question below. It is Medium at most.
- **F8 internal tension.** Variant 2's own summary says final test and lint runs "belong to the executor". It then asks for a live check that is also verification. The tension is only resolved by the "acceptance bullet of a delivery task" form.
- **C-005.** Variant 2 said in its summary that it verified the clock-placement concern, then emitted no finding. That is an omission, and Variant 1 is right to raise it.
- **C-012.** Variant 2 correctly refuted the stronger "task-order failure". Listing a future allowed read does not require it to exist yet. Variant 1's MINOR is the right size: Task 10 uses Task 8's test (line 180) but declares `Depends on: Task 7` only (line 171).
- **Unverified.** I did not run any code. I did not verify the exact 86-byte entry size, `ConsumedProgress`'s fields, or whether the JSON schema requires a non-empty `worktreeKey`.

#### Per-point positions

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

#### Shared assumptions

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

## Round 2: Rebuttals

### Variant 1 Advocate (sonnet:analyzer)

#### Rebuttals to the Variant 2 advocate

**(a) C-001 is Blocking, and the repair is to reword Task 9. The spec's fit order stays.**
- I concede the point that cost V1 most. V1's card offered "reorder the fit steps". That is not available. `source.md:205` and Revision 1 D-002 (`source.md:401`) fix the order, and requirements INV-003 (`merged-requirements.md:411`) says "progress dropped first, then `packages`". The first review's invariant probe already predicted the outcome: following that order "empties every progress row" (`.dev/reflect/pre-designSpec-20261222215123/adversarial/adversarial/invariant-raw.md:75`). Its repair note, `REPORT.md:86`, only asked to add step 2. So rewording is the plan author's job, not the owner's. My card's "owner-level choice" line was overstated, as V2 says.
- **Why the check cannot pass.**
  - Task 5 (plan line 92) defines `still_over_by` as what remains "after every row that may be dropped is dropped". So step 2 runs only when every row is already gone.
  - Task 9's bullet (plan line 162) needs step 2 and also needs "keeps `progress` rows for the first worktrees". Those two cannot both happen.
  - This holds whatever the byte size is. The size only decides whether step 2 runs. The plan's own figure (100 x 235 x 86 = 2,021,000 bytes against 1,835,008) says it runs.
- **Second mismatch in the same bullet.** It says "under `SWEEP_FILE_MAX_BYTES` (2 MiB)", but step 2 stops at the 1.75 MiB budget.
- **Wording that can pass** (replaces plan line 162):
  > A 100-worktree sweep file built by the test, each worktree listing 235 package entries of the real entry size (about 86 bytes as serialized by `to_json`), has a scan without `progress` that already exceeds `SWEEP_FILE_BUDGET_BYTES` (1.75 MiB). After both steps: `progress.omittedWorktrees` is 100, coverage is `partial`, and every `worktrees[]` entry cut from the last backwards has an empty `packages` list and an integer `packages_omitted`. The whole file is at or under 1.75 MiB, so under `SWEEP_FILE_MAX_BYTES`. The session rows are byte-equal to the uncut output, and `parse_sweep` returns state ok. A second fixture, with shorter package lists so the scan without `progress` is under the budget but with `progress` over it, keeps the first rows, sets `omittedWorktrees` above 0 and has no `packages_omitted` key.
- Product consequence to record, not a plan defect: at about 100 worktrees the band would carry no rows. Whether that is acceptable is the owner's call.

**C-011 is Blocking, not Medium.** I conceded V2 is right to look hard at this, but the grading text decides it.
- Plan line 225 pins "known worktrees over discovered". `merged-requirements.md:275` says "Fully measurable active worktrees over active plus unknown worktrees". Task 14 (plan line 234) sends the implementer to that file for the KPI labels.
- "Discovered" also counts finished or idle worktrees (Task 4, plan line 84). Following the plan text gives a different number from the requirements on any fixture with an idle worktree.
- `reflect-reviewer.md:119` says "a wrong number used in an acceptance check blocks".
- Repair: replace the phrase and add an idle-worktree fixture.
- My Round 1 worry, that the error shows only on a fixture with an idle worktree, does not change the grade. Line 122 asks whether the named check can pass while the spec's behaviour is wrong, and here it can.

**C-008 is Blocking. I move from my Round 1 lean to Medium, now conceding.**
- The Task 9 bullet (plan line 161) says that after a cut "only `progress` and the new `packages_omitted` key ... differ". Plan line 156 empties the `packages` list of each cut entry, so a third value differs.
- Revision 1 D-002 (`source.md:401`) says the old "only the new key differs" sentence is replaced. The replacement is still false at value level.
- The first review graded the old sentence Blocking on that same value-level reading ("PLAN 158 forbids the old-key change", `debate-transcript.md:339`). Consistency says the same grade here.
- Counter-reading, for the record: "differ" could mean keys added. Task 9's described tests (plan line 156) would pass either way.
- Repair: add "and the `packages` list of a cut entry is empty".
- Confidence 60.

**(d) C-003, C-004, C-006, C-009.** The principle I now use is this. A finding is Blocking when the plan's own text, followed literally, gives wrong behaviour or an unpassable check. It is Medium when the text is incomplete or thin and the obvious completion is right.
- **C-003 (Medium).**
  - Plan line 76 gives `unknown_worktree(reason)` no key or label. Task 9 (plan line 156) hands `build_document` only `result.worktrees[*].progress`, so a None entry loses the worktree's identity.
  - `WorktreeFacts` (`source.md:87`) has `worktree_key` and `label` as fields with no defaults. Building one without them fails loudly, and the fix is to pass them in. That is an obvious completion, so no named check changes.
- **C-004 (Blocking). I concede this one.**
  - Plan line 218 says the export is "the fields `parse_consumer` keeps". `source.md:248` says "the document unchanged". Plan line 92 says `parse_consumer` ignores unknown fields, so an additive field in the producer's document would vanish from the snapshot.
  - Task 13's bullets (plan lines 224-225) pass either way, which is exactly the line-122 case: a named check passes while the spec's behaviour is wrong.
  - This differs from C-006, where the plan text states the right behaviour.
  - Repair: "the progress document as read, strings sanitized, unknown fields kept", plus one bullet that an unknown optional field survives into the snapshot. Confidence 55.
- **C-006 (Medium).** Plan line 189 already states the `generatedAt` rule. Only the checks at line 196 are thin, and an implementation that follows the body text is right.
- **C-009 (Medium).**
  - `PackageFacts` appears in the plan only at line 76, in Task 4. Task 3 returns it per `source.md:93-94`. Task 2 already defines `TaskCounts` and `LedgerFacts` in the task that first needs them, so defining the type early is the obvious move.
  - Task 3's bullets assert counts and phases, so they are passable.

**(e) C-010 (live screen check) is Medium and can be carried, in Task 15.**
- Quality-gates line 22 and the template (line 18) allow a final live-run task only when it runs the shipped command "in a start state named by the Source's `## Launch contexts` block". `source.md` has no such block (grep count 0), so it cannot be a task. The gate also bars a verification-only task, so it cannot be a task of its own.
- Line 30 only bars REQ ids off `Covers:` lines, and the bullet needs none.
- As an acceptance bullet of Task 15, the last delivery task that changes the screen, it is allowed. Task 9's real-run bullet (D-003, `source.md:402`) is the precedent.
- It can pass without a terminal. `observe` has `--once`, `--width`, `--fixture` and `--sweep-dir` (`commands.py:466-520`).
- Not Blocking: WP8 (`source.md:312`) is a verification package the gate bars as a task. The line-level tests (plan line 239) and the goldens (plan line 253) already compare fixture counts cell for cell.
- Wording that can pass, for Task 15:
  > One run of `uv run superclaude observe --once --width 116 --sweep-dir ./artifacts/t15-sweep`, with the fixture folder holding a hand-built `latest.json`, prints a project row whose counts equal the fixture's. The output is saved as `./artifacts/t15-screen.txt`.
- UNVERIFIED: whether `--fixture base` or `--sweep-dir` switches the sweep group on. The executor must confirm that before the bullet can pass.

**(f) C-005 is Medium. The place is wrong and the cache hazard is real, so I concede V2's point.**
- `parse_sweep(data, file_name)` (`sweepfile.py:268`) and `read_sweep` have no clock. The observer clock "already used for `sweep_age_seconds`" lives in `build_view`, where `now` is available (`view.py:540-542`, `:1541`).
- `Collector._read_sweep` returns the cached `SweepRead` while folder, inode, mtime and size are unchanged (`collector.py:276-277`). A 30-second verdict computed at read time would freeze until the file is rewritten.
- The cache is right for the "older `observedAt`" rule, which compares reads and not clocks.
- Medium because plan line 196 tests one read at one moment, and the plan leaves two clean placements: `build_view` with `now`, or a per-cycle check in the collector.
- Which rule wins is also unstated. `observedAt` is `collected.end` (plan line 156), and the 1.0 s skew rule tests the same value (`view.py:38`, `:540-542`). A document 1 to 30 seconds ahead is "skewed" for the file line but accepted for progress. A skewed read still joins (`view.py:670` comment), so this is Medium.

#### Updated assessment of Variant 2

- I rate V2 higher than in Round 1. It found three defects V1 missed that I now grade Blocking: C-004, C-008 and C-011. Its repair direction for C-001 ("respect the drop-first order") was right and V1's menu was wrong.
- V2's own Round 1 left it one grading step off. It applies the rule to V1's findings but also calls C-003, C-006 and C-009 Blocking on weaker grounds. Its own F5 and F6 claims admit the listed checks can pass.
- V2 still missed C-005 and C-012, and its summary said it verified the clock-placement concern but then emitted no finding.
- V2's provenance is weak: "model_observed: unknown".
- Net: V2 is better on breadth and V1 is better on grading discipline. The merge should take V2's finding list and the regraded set below.

#### New evidence

- `still_over_by > 0` means every row is already gone (plan line 92). That proves the C-001 contradiction without any byte figure.
- Task 12's own instruction (plan line 203) says to locate the stale texts "with a search for `10 minute`". The help string at `commands.py:530` contains "10 minute sweep job". The obvious implementation catches it, so C-007 is a Note.
- C-013: `source.md:192` ends "Stage counts in `project.stageCounts` use the word, not the index". Task 4 (plan line 76) copies the rest of that line but not that sentence. The requirements example (`merged-requirements.md:166`) shows `{"spec": 1, "implement": 1}`, so the obvious implementation uses words.
- Task 9 says "under `SWEEP_FILE_MAX_BYTES` (2 MiB)" but step 2 stops at the 1.75 MiB budget. That is a second mismatch in the C-001 bullet.
- Arithmetic checked: 23,500 x 86 = 2,021,000. 1.75 MiB = 1,835,008. Break-even is 78.08 bytes per entry.
- The first review recorded this same order problem (`invariant-raw.md:75`) but did not decide it. Revision 1 then fixed the order.

#### Concessions

- V1 missed C-008, C-011, C-006, C-009 and C-010, and C-004's grade was wrong (I now say Blocking).
- V1's "reorder" option was unavailable, and "owner-level choice" was overstated.
- V1 did not know about the cache hazard in C-005.
- V1's C-012 is a Note only. Numeric order makes Task 8 and Task 10 work.

#### Per-point positions

| id | position | evidence | confidence |
|---|---|---|---|
| S-001 | MERGE | Form. Keep V1's by-id accounting and V2's grade words. | 60 |
| S-002 | NEITHER | Regraded: 5 Blocking (C-001, C-002, C-004, C-008, C-011), not 2 or 9. | 70 |
| C-001 | V1 on grade and need, V2 on fix direction | Plan lines 92, 97, 156, 162; `source.md:205`, `:401`; `merged-requirements.md:411`. | 88 |
| C-002 | MERGE | Plan line 69; `source.md:188`. | 90 |
| C-003 | V1 | Plan lines 76, 156; `source.md:87`. | 65 |
| C-004 | V2 | Plan line 218; `source.md:248`; plan line 92. | 55 |
| C-005 | V1 | `sweepfile.py:268`; `view.py:540-542`; `collector.py:276-277`. | 72 |
| C-006 | V2 on substance, Medium | Plan lines 189, 196; `source.md:414`. | 68 |
| C-007 | MERGE | `commands.py:530`; plan line 203. | 88 |
| C-008 | V2 | Plan lines 156, 161; `source.md:401`. | 60 |
| C-009 | V2 on substance, Medium | `source.md:93-94`; plan lines 61, 76. | 65 |
| C-010 | V2 on need, Task 15 bullet | `source.md:312`; template line 18; `commands.py:466-520`. | 60 |
| C-011 | V2 | Plan line 225; `merged-requirements.md:275`; `reflect-reviewer.md:119`. | 68 |
| C-012 | V1 | Plan lines 140, 171, 180. | 80 |
| C-013 | NEITHER | `source.md:192`; the matrix is the review's own artifact. | 62 |
| X-001 | V1 | Same as C-003. | 65 |
| X-002 | V2 | Same as C-004. | 55 |
| X-003 | NEITHER | Real gap, but Medium, and only as a Task 15 bullet. | 60 |

#### Final grade proposal

| point id | grade | one-line reason |
|---|---|---|
| C-001 | Blocking | Task 9's "keeps rows" cannot pass once step 2 runs; reword the bullet and keep the order. |
| C-002 | Blocking | Expected phase `running` contradicts `source.md:188`; the fixture gives `blocked`. |
| C-003 | Medium | Unknown rows lack identity inputs; required dataclass fields force the obvious fix. |
| C-004 | Blocking | The plan's own export text contradicts "document unchanged"; the named checks pass either way. |
| C-005 | Medium | Clock rule placed where no clock exists, plus the cache-freeze hazard; two clean placements. |
| C-006 | Medium | Behaviour is in plan line 189; only the future `generatedAt` and retained-age tests are missing. |
| C-007 | Note | Task 12's own search for `10 minute` finds the help string. |
| C-008 | Blocking | The Task 9 bullet still says "only `progress` and `packages_omitted` differ"; the emptied lists also differ. |
| C-009 | Medium | `PackageFacts` is introduced after its first use; define it early. |
| C-010 | Medium | Carriable only as a Task 15 bullet; goldens already match fixture counts. |
| C-011 | Blocking | The plan's Known measure contradicts the cited requirements and can pass wrongly. |
| C-012 | Note | Numeric order makes Task 8 and Task 10 work. |
| C-013 | Note | The matrix omission is a review artifact; the plan gap is passable by the obvious reading. |

#### Shared assumptions

- **A-001: ACCEPT with one gap.** I re-read these and they matched:
  - the plan lines I cite (61, 69, 76, 92, 97, 156, 161, 162, 189, 196, 203, 218, 225);
  - the `source.md` lines (87, 93-94, 188, 192, 205, 248, 312, 401, 402, 414);
  - `sweepfile.py:268`, `view.py:38` and `:540-542`, `commands.py:103` and `:530`, `collector.py:174` and `:276-277`;
  - `merged-requirements.md:275`.
  I did not open `coverage-matrix.yaml:159-165` or `source.md:152`.
- **A-002: QUALIFY.** The arithmetic is right (2,021,000 against 1,835,008; break-even 78.08 bytes). The 86-byte entry size is the plan's own figure and I did not measure it. The C-001 contradiction does not depend on it.

Skipped: I ran no tests and measured no sweep file. I did not verify the schema accepts an empty `worktrees[]`, or that `--once` renders the band for a hand-built sweep folder. Both are UNVERIFIED.

### Variant 2 Advocate (sonnet:qa)

#### Rebuttals to the Variant 1 advocate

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

#### Updated assessment of Variant 1

- V1's Round 2 is now close to my Round 1 count of five Blocking points (C-001, C-002, C-004, C-008, C-011). Its principle is that a finding is Blocking when the plan text followed literally gives wrong behaviour or an unpassable check, and Medium when the obvious completion is right. That is stricter than the stated rule, but it gives the same grades here.
- V1 applies the principle unevenly to C-006.
  - Line 122 of `reflect-reviewer.md` blocks a Medium that "passes a named acceptance check while a behaviour the spec states is absent". Plan line 196 omits `generatedAt` and retained-age checks that Revision D-012 (`source.md:414`) asks for.
  - Line 124 limits its "wrong implementation could pass" exclusion to the broken-plan-check exception. Medium for C-006 is still defensible, because the behaviour is stated in plan line 189, but the rule text does not support V1's reason for it.
- V1's C-010 repair is not usable (see point 3).
- V1's C-013 repair rests on an "obvious reading", but the requirements example is not among the sections Task 4 cites.

#### New evidence

- Measured entry size: 85.94 bytes compact and 90.94 bytes with the file's own separators, over 7,074 entries (live file, 1,210,406 bytes, 30 worktrees, at most 244 entries per worktree). The break-even is 1,835,008 / 23,500 = 78.1 bytes per entry.
- `--fixture` overrides `--sweep-dir` (`collector.py:250-260`). `run_once` always builds the view with the sweep group on (`commands.py:272`).
- `ConsumedProgress` has no field list in the plan (plan line 92). The closed snapshot root bullet at plan line 224 can reject an "unknown field survives" test unless the inner schema is open.
- `source.md:115` lists no `discovered` project field.
- `source.md:192` ends "Stage counts in `project.stageCounts` use the word, not the index". Task 4 (plan line 76) copies the rest of that line but not that sentence. Task 1 (plan line 31) lists `stageCounts` with no key rule, and no bullet tests it.

#### Concessions

- C-003, C-006, C-009 and C-010 are over-graded on my card. Each is Medium.
- C-007 is a Note. Task 12's own search for `10 minute` finds the help string, and `commands.py:530` contains it.
- C-012 is a Note.
- V1 was right that C-005 was missing from my card. My summary said I verified the clock placement and then emitted no finding.
- V1's point that rewording Task 9 is within the plan author's remit is right. I had wrongly accepted V1's "owner-level choice" line as possible.
- My F1 said the fix "must respect" the order but gave no repair. V1's wording is a usable base.
- No finding on my card is invalid. F9's citation of `source.md:227` is a pointer, not the definition, and the finding stands on `merged-requirements.md:275`.

#### Per-point positions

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

#### Final grade proposal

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

#### Shared assumptions

- **A-001: ACCEPT.** I re-read these lines and they match:
  - **Plan:** 24-134 (Tasks 1 to 7 and their acceptance bullets), 135-273.
  - **Spec:** `source.md` 84-94, 186-205, 235, 241-248, 300-320, 394-414.
  - **Code:** `commands.py` 125-195, 255-285, 395-440, 455-560; `collector.py` 108-125, 240-290; `view.py` 536-545, 1370-1400, with `:670` seen through a search; `report.py` 1110-1160.
  - **Requirements and rule text:** `merged-requirements.md` 262-280; `reflect-reviewer.md` 117-124.
  - **Not opened:** `sweepfile.py:268`, `quality-gates.md` lines 22 and 30, `coverage-matrix.yaml`, `source.md:152`. I rely on the cards for those.
- **A-002: ACCEPT, with a correction to the figure.** I measured the live file myself. The conclusion is safe (packages alone exceed the budget above 78.1 bytes per entry). The per-entry figure is 85.94 bytes compact and 90.94 bytes as the file is actually written. "About 86" is the compact number. The budget applies to the whole sweep file (`source.md:205`: `rest + len(progress) > budget`).

Not done: I ran no tests. I did not verify whether `observe --once` renders the band with no Orca runtime, which tests read the packaged `fixtures/sweeps/latest.json`, or `rest_bytes` at 100 worktrees.

## Round 2.5: Invariant Probe

Full table in `invariant-probe.md`. HIGH items, if any, block convergence until the refactor plan resolves them and are re-checked after the merge.

## Scoring Matrix

Winner is, for a content point, the grade both advocates gave in their Round 2 final grade table, and for the other points the choice both named (V1, V2, MERGE or NEITHER; for a shared assumption ACCEPT, REJECT or QUALIFY); confidence is the mean of the two; a split point is `unresolved` at 50%.

| Diff Point | Level | Winner | Agreement | Confidence | Evidence Summary |
|---|---|---|---|---|---|
| S-001 | L1 | MERGE | agreed | 60% | Form. Keep V1's by-id accounting and V2's grade words. |
| S-002 | L2 | NEITHER | agreed | 70% | Regraded: 5 Blocking (C-001, C-002, C-004, C-008, C-011), not 2 or 9. |
| C-001 | L3 | grade Blocking | agreed | 88% | Plan lines 92, 97, 156, 162; `source.md:205`, `:401`; `merged-requirements.md:411`. |
| C-002 | L2 | grade Blocking | agreed | 90% | Plan line 69; `source.md:188`. |
| C-003 | L3 | grade Medium | agreed | 65% | Plan lines 76, 156; `source.md:87`. |
| C-004 | L2 | grade Blocking | agreed | 55% | Plan line 218; `source.md:248`; plan line 92. |
| C-005 | L3 | grade Medium | agreed | 70% | `sweepfile.py:268`; `view.py:540-542`; `collector.py:276-277`. |
| C-006 | L3 | grade Medium | agreed | 67% | Plan lines 189, 196; `source.md:414`. |
| C-007 | L1 | grade Note | agreed | 88% | `commands.py:530`; plan line 203. |
| C-008 | L2 | grade Blocking | agreed | 59% | Plan lines 156, 161; `source.md:401`. |
| C-009 | L2 | grade Medium | agreed | 64% | `source.md:93-94`; plan lines 61, 76. |
| C-010 | L2 | grade Medium | agreed | 58% | `source.md:312`; template line 18; `commands.py:466-520`. |
| C-011 | L2 | grade Blocking | agreed | 63% | Plan line 225; `merged-requirements.md:275`; `reflect-reviewer.md:119`. |
| C-012 | L2 | grade Note | agreed | 80% | Plan lines 140, 171, 180. |
| C-013 | L2 | unresolved | split | 50% | `source.md:192`; the matrix is the review's own artifact. (V1 grade Note; V2 grade Medium) |
| X-001 | L3 | V1 | agreed | 65% | Same as C-003. |
| X-002 | L2 | V2 | agreed | 55% | Same as C-004. |
| X-003 | L2 | unresolved | split | 50% | Real gap, but Medium, and only as a Task 15 bullet. (V1: NEITHER; V2: MERGE) |
| A-001 | L2 | ACCEPT | agreed | 90% | Round 2 stances: V1 ACCEPT, V2 ACCEPT |
| A-002 | L3 | unresolved | split | 50% | Round 2 stances: V1 QUALIFY, V2 ACCEPT |

## Convergence Assessment

- Points resolved: 17 of 20
- Alignment: 85.0%
- Threshold: 80%
- Status: BLOCKED_BY_INVARIANTS (agreement and taxonomy gates pass; 4 HIGH UNADDRESSED invariants, INV-005, INV-006, INV-007 and INV-022, are open until the refactor plan resolves them; INV-006 and INV-007 were checked by the orchestrator against the repository and the spec and are plan defects)
- Taxonomy coverage: L1 2 points, L2 12 points, L3 6 points; every level had every point answered by both advocates
- Unresolved points: C-013, X-003, A-002 (settled in the refactor plan)
- Generated: 2026-12-22T23:56:39Z


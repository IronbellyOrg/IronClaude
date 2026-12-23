## Position summary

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

## Steelman of Variant 2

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

## Strengths claimed (Variant 1)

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

## Weaknesses identified (Variant 2)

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

## Concessions

- **V1 missed C-011.** I checked it. Plan line 225 says "known worktrees over discovered", the requirements say "active plus unknown", and `discovered` includes finished or idle worktrees. A fixture with an idle worktree gives a different denominator. Correcting it changes the text of a named acceptance bullet, so Blocking is defensible.
- **V1 also missed C-006, C-008, C-009 and C-010.** All four are real findings, graded Medium by me.
- **V1 left six Tier 1 items unexamined.** One of them, F-08, is where C-010 comes from.
- **"Owner-level choice" (V1's closing line) is overstated.**
  - Revision 1 D-002 already fixed the order, so rewording the check is within the plan author's remit.
  - Only reversing the order, or refitting after step 2, would need the owner.
- **V1's F-02 said it "did not check whether `Collector` has a clock".** It does. `collector.py:5` says it reads time from the injected clock, and `collector.py:200` calls `clock.wall()`. So the 30 second rule is easy to place, and F3 stays Medium.
- **V1's F6 (C-012) is weak.** Plan lines 140, 171 and 180 show the dependency gap, but numeric order makes it work. V1 admits this. V2 was right not to confirm it as a failure. The card also asserts "the wrapped-open allow-list is new" while its own summary says it did not verify that. That is plausible, since `tests/sweep/test_readonly.py` only shows argv allow-lists, but V1 did not prove it.
- **V1 repeated the 86 byte figure without measuring it.** My measurement (below) shows it is the compact figure, so slightly low.

## Per-point positions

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

## Shared assumptions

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

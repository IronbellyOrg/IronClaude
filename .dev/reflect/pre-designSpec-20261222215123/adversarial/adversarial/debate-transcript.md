# Adversarial Debate Transcript

## Metadata

- Depth: standard (Round 1, Round 2, Round 2.5 invariant probe)
- Rounds completed: 3 (Round 1, Round 2, Round 2.5); Round 3 not run (depth is not deep)
- Convergence achieved: 92.0% (23 of 25 points; with two advocates an agreed point means both name the same winner)
- Convergence threshold: 80% (default)
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (one per card; both ran on the sonnet class so the scoring judge is a different class)
- Diff points: 3 structural (S), 15 content (C), 4 contradiction (X), 3 promoted shared assumptions (A) = 25
- Process notes: (1) The Variant 2 advocate argued as a neutral reader and conceded the invalid findings of its own card (C-011, C-015) in Round 2; a debate in which both advocates concede is recorded as agreement, and the debate scoring below still counts it as one. (2) The invariant probe found 3 HIGH UNADDRESSED items (INV-010, INV-011, INV-016), all about how the blocking findings are repaired; at depth standard there is no Round 3, so they are carried into the refactor plan. (3) Round 1 advocate files: `round1-v1.md`, `round1-v2.md`; Round 2: `round2-v1.md`, `round2-v2.md`.

## Round 1: Advocate Statements

### Variant 1 Advocate (sonnet:analyzer)

#### Position summary

Variant 1 (V1) found the plan defects that rest on code and tests. Its main findings checked out against the files, and it graded most of them correctly. Variant 2 (V2) found three real plan defects that V1 missed (C-012, C-013, C-014). Four of its eight blocking findings do not hold up: C-011 and C-015 are not plan defects, and C-003 and C-004 are over-downgraded or over-graded. The best result is V1's list plus V2's three real additions, with C-001 merged and C-011 and C-015 dropped.

#### Steelman of Variant 2

V2's strongest form is a card that reads the plan as a contract with the spec and ignores what the code might do.

- **Gaps in the plan's own wording.** Three findings need no code reading.
  - Task 8's allow-list omits the locator reads that spec line 138 explicitly lists (C-012).
  - Task 2's "open 2" cannot come from a parser that only sees ledger text (C-013).
  - The reader time rules in `merged-requirements.md:211` appear in no task (C-014).
- **The best finding on size fit (C-001).** V2 adds a point V1 lacks. Task 9 requires every old key to stay unchanged (plan line 158: "only the new `progress` key differs"). Spec 4.6 step 2 shrinks the existing `worktrees[].packages`, so the plan's own check forbids a required fallback.
- **Careful on the conditional risk (C-004).** V2 declines to count the exact-key tests as a defect because it did not see the fixtures. Withholding an unproven finding is defensible.
- **No wasted blocking grades on "implementation obligations" (C-005).** V2 argues that Task 6 already names the unknown-worktree outcome, so the remaining work is for the implementer. This is a coherent line, and it matches the rule that a check which is absent does not by itself make a finding blocking.

#### Strengths claimed (Variant 1)

1. **C-004: the exact-key pin is real, and it breaks.** `tests/sweep/test_cli_contract.py:1115-1132` asserts the 15-key set and `assert len(payload) == 15`. Line 1143 runs `_misfits(payload, GOLDEN_V1)`, and `_misfits` (line 1091) flags any key set that differs (`if set(value) != set(spec)`).
   - The key-set test runs the real CLI (`_run(env, "--run", CAPTURED_RUN)`). The fixture `_captured_world` builds a worktree, `wt-a`, and the real `collect` runs over it.
   - Task 6 hooks `read_progress_inputs` into `_read_worktree`, so every worktree read yields facts, including `unknown` ones. The conditionality V2 raised is therefore weak in the end-to-end tests.
   - The plan promises "no edit to any existing test" at Task 6 (line 111) and Task 7 (line 130). The cited file is not named in any task.
   - The "48 callers" metric cannot see this file. `tests/sweep/test_cli_contract.py` is absent from my `to_json(` grep, because it calls the CLI rather than `to_json`.
   - The reflect-reviewer severity rule (`~/.claude/agents/reflect-reviewer.md:124`, "Broken plan check") grades a plan-stated check that fails as written as Blocking (Decision).
2. **C-006: the spec-run clause is dropped, and V2 never raised it.**
   - Spec 4.1 step 5 (`source.md:167`) says: "or a bound spec run whose four milestones are not all present".
   - Plan Task 7 (line 121) says: "A worktree is active when it has a bound package that is not finished".
   - Task 10 (lines 166-177) has no activity clause. A search of plan lines 166-177 for "active" finds nothing.
   - Task 10's acceptance criterion gives a brainstorm-only worktree "stage index 1 of 3" but never says it is active.
   - Project sums run over active worktrees only (spec 4.5 step 3), and REQ-1099001 and REQ-1099002 depend on this.
3. **C-001: the second step is missing, and it is likely needed.**
   - Spec 4.6 step 2 is at `source.md:203-205`. Task 5 (line 90) drops only progress rows, and no task shrinks `worktrees[].packages`.
   - I re-measured A-002 on the newest real sweep file, `/home/coder/workspaces/IronClaude/.dev/sweeps/20261222-221004-sweep.json`: 1,209,712 bytes, 30 worktrees, 7,066 packages, with `worktrees` at 624,100 bytes compact. The file is written with default JSON separators, which add about 6.2% (whole document compact is 1,138,688 bytes).
   - That works out to about 22.1 KB per worktree. For 100 worktrees that is about 2.2 MB, over 2 MiB (2,097,152 bytes) before any progress row. This is my own arithmetic.
4. **C-002: the WP2 timing check is weakened.** Spec line 306 reads "one measured sweep on this checkout stays inside the 90 s budget (measurement recorded, not assumed)". Plan lines 153 and 161 time one function on a synthetic fixture and call it "a design check, not a guarantee".
5. **C-007: the render guard is real, and V2 never raised it.** `tests/observe/test_render.py:2421-2447` is a guard that checks the fields read inside `_framed_ledger` against a 15-name allow-list. Plan line 243 says the test "registers" `_framed_ledger`, which misdescribes it. Reading `view.progress` there would fail it, and Task 13 promises no edit to an existing assertion (line 222).
6. **C-008: the ledger pin test only covers two patterns.** `ledger.md` has exactly two `ledger-grammar-block` markers (lines 92 and 100). Task 2 (line 45) reads "the fenced blocks that follow the `ledger-grammar-block` markers". Only the retry and halt regexes (lines 102-103) sit behind markers. Task 2's check that "every pattern ... agrees" cannot hold for the start, verdict, Ruling, header or archive patterns.
7. **C-005 (partly): an early-return hazard in `_read_worktree`.** The code at `probes.py:1411-1428` has four early returns through `_failed_worktree`, which calls `_worktree_state(path, None, packages)` (line 1442). Task 6 inserts the call "right after `_worktree_state` has the status (line 1429)". Its own check (line 114) requires `active` null for an unread status. V2 itself concedes the early return in its Notes (line 26).
8. **C-003, C-009, C-010: graded correctly as non-blocking.**
   - `jsonschema>=4.0.0` is in `pyproject.toml` `dependencies` (line 39), and `src/superclaude/cli/swarm/schema.py:68` already imports it. So the conflict is wording, not a runtime break.
   - Task 2's AST test (line 54) only forbids `superclaude.cli`, skill scripts and the observer, so no check fails.
   - C-009: Makefile Check 11 (lines 520-522) scans `src/superclaude/cli/` for names owned by `contracts/__init__.py`. It cannot see constants defined in `progress.py`, but spec T38 (`source.md:294`) already claims otherwise, so the plan inherits the weakness.
   - C-010: `_read_worktree(path, budget)` (`probes.py:1402-1403`) has no memo slot, but the collect-scoped `Budget` object could carry one.
9. **X-004 / C-015: V1 correctly left the acceptance block alone.**
   - `quality-gates.md:30` says every REQ id appears on a `Covers:` line and "no block ID appears on any other plan line".
   - The block is already in `source.md:394-402`, marked "written by script, do not edit".
   - All six REQ ids are on `Covers:` lines in the plan.
10. **C-011: V1 correctly did not raise final verification.** `quality-gates.md:22` says: "Final verification belongs to the executor: no status field, no checkbox, no verification-only task." The plan has no `make test`, no `make lint` and no live look, and the gate says it should not.
11. **S-002 and S-003: the structure is correct.** The reflect-reviewer rule says to grade each finding by what changes if the text is corrected, and that a label is never the grade. V1 grades finding by finding, while V2 blocks everything. The findings schema allows only `role` plan or spec (`reviewer-spec.md:39`), so V1's `role:"plan"` on code files was the only legal choice.

#### Weaknesses identified (Variant 2)

1. **F8 / C-015 asks for something the gate forbids.** A verbatim block on plan lines would put block ids on lines other than `Covers:` (`quality-gates.md:30`), failing the plan gate. The block is already carried unchanged by `source.md:394-402`.
2. **F3 / C-011 contradicts `quality-gates.md:22`.** It demands a final verification step the gate says belongs to the executor. It also uses spec WP8 (`source.md:312`), which that gate overrides.
3. **F4 / C-003 is over-graded.** `jsonschema` is a runtime dependency (`pyproject.toml:34-39`) and is already imported in `src/`. The fix is one sentence of wording in Task 2, and no named acceptance check changes.
4. **It drops C-004, the strongest code-level defect, on a conditional.** V2 read `test_cli_contract.py:1110-1143` itself and saw the pin. Yet the test drives the real `collect`, and Task 6 gives every worktree facts, so the "depends on fixtures" doubt is weak. It then contradicts its own warning ("a real compatibility risk") by not counting it.
5. **It rejects C-005 as an "implementation obligation" while conceding the facts.** Its Notes (line 26) admit the failed-worktree path returns before the insertion point. A plan whose stated insertion point makes its own check fail is a plan defect. Both of V2's own principles ("required behaviour" and "a check as written") point that way.
6. **Its coverage is code-blind.** It reports no finding on `_read_worktree`, the render guard, the ledger markers or the lint check. The "Drift: 8 | Regression: 0" taxonomy line also mislabels pre-execution plan findings with a post-execution taxonomy. The saved card omits its Deviations table (card_note), which cuts into inspectability (S-001).
7. **Blanket blocking weakens the signal (S-002).** Eight of eight blocking is not a grading. C-003 and the `make` and acceptance-block findings (C-011, C-015) are over-blocked, and these are the ones the gate rules contradict.

#### Concessions

- V2 is right on C-012. Spec 4.1 item 4 (`source.md:138`) lists the locator read of "the first five lines of `P/source.md` for each to-do package" and the `return-contract.yaml` status check. Task 8's allow-list (plan lines 137-143) names the plan, `source.md`, `return-contract.yaml` and `progress.md` "of a bound package" only. The wrapped-`open` test (line 143) would fail on correct locator code. This is a Blocking (Decision) finding.
- V2 is right on C-013. Task 2's acceptance criterion (line 50, "two complete, one blocked, one untouched yields ... open 2") requires an untouched task to count as open. `parse_ledger(text)` sees only ledger text, and `total` comes from plan headings in Task 3 (spec 4.3 item 2).
- V2 is right on C-014 as a real gap, with weaker grading force. `merged-requirements.md:211` has the older-observation and 30-second-ahead rules, and `source.md:17` says that file wins. No plan task, and no line of `source.md`, covers them (my search for `30 s`, `older` and `ahead` found no hits). It is a spec gap the plan inherits, so a plan fix would be a new acceptance criterion.
- V2 sharpens C-001 with the old-key contradiction (Task 9 line 158).
- My own finding F3 (V1) overclaims one half. It says Task 6 "cannot pass on its own" because binding first appears in Task 7. Task 7's rule starts from the existing `_package_active(pkg, changed)`, so a Task 6 fixture can bind by changed path. Only the early-return half survives.
- My quantification in item 3 above depends on fixture row size. The plan says "about 235 packages" per worktree and fixes no id length. A fixture with short ids would pass Task 9 without step 2. The missing step is still a required behaviour absent from the plan. The "cannot pass" half is conditional, and I did not re-measure with the fixture's own rows.
- V1's F6 and F7 are possibly under-graded. F7's own category label is `unpassable-check`, yet it is marked non-blocking. Under the "Broken plan check" rule (`reflect-reviewer.md:124`), both could be Blocking (Decision).
- UNVERIFIED: `archive_workspace.py:44-67`, `source.md:241`, V1's "2 of 9" (I confirmed only 2 markers), and the "48 callers" count (the `to_json(` grep gives 38 in `tests/sweep`, but that is not the plan's count).

#### Per-point positions

| id | position | evidence | confidence |
|---|---|---|---|
| S-001 | V1 | V1 names which Tier 1 ids it confirms, and its ten findings are fully inspectable. V2's saved card omits its Deviations table (card_note) and puts "Drift 8" on pre-execution findings. | 55 |
| S-002 | V1 | Graded per finding, which is what the severity rule asks (`reflect-reviewer.md:119`). V2 blocks all eight, including ones the gate contradicts (C-011, C-015). V1's F6 and F7 are the ones most likely to be re-graded blocking. | 70 |
| S-003 | V1 | The schema allows `plan` or `spec` roles only (`reviewer-spec.md:39`). Code citations are what make F1, F3, F6 and F7 checkable. | 70 |
| C-001 | MERGE | V1's step-2 gap plus my re-measure (about 2.2 MB for 100 worktrees at real row sizes), with V2's old-key contradiction (plan line 158). | 82 |
| C-002 | MERGE | Same conclusion in both. Spec line 306 against plan lines 153 and 161. | 85 |
| C-003 | V1 | `jsonschema` is in `pyproject.toml:39` and already imported at `swarm/schema.py:68`. The AST test (plan line 54) does not forbid it, and no acceptance check changes, so it is non-blocking. | 70 |
| C-004 | V1 | `test_cli_contract.py:1115-1132` and `:1143`. The test runs the real `collect`, where every worktree gets facts. It contradicts "no edit to any existing test" (plan lines 111 and 130). | 80 |
| C-005 | V1 | The four early returns at `probes.py:1411-1428` and the insertion point at line 1429 conflict with the check at plan line 114. V2 concedes the facts. The grade is arguable, and my "cannot pass alone" half is overstated. | 60 |
| C-006 | V1 | `source.md:167` against plan line 121; Task 10 has no activity clause. V2 never raised it. | 85 |
| C-007 | V1 | `test_render.py:2421-2447` is a guard with a 15-name allow-list, not a registration (the plan's own word at line 243 is wrong). Non-blocking is acceptable. | 72 |
| C-008 | V1 | Exactly two `ledger-grammar-block` markers (`ledger.md:92,100`). It may deserve a blocking grade. | 70 |
| C-009 | V1 | Makefile Check 11 scans the wrong set of names, but spec T38 (`source.md:294`) makes the same claim, so the plan inherits it. MINOR, non-blocking is right. | 58 |
| C-010 | V1 | `_read_worktree(path, budget)` has no memo parameter, but `Budget` could carry it. Real but trivial. | 55 |
| C-011 | NEITHER | `quality-gates.md:22`: "no verification-only task". The spec's WP8 is overridden by the gate. V1's silence is right and V2's finding is not a plan defect. | 70 |
| C-012 | V2 | Spec `source.md:138` lists the locator reads. Plan Task 8 (lines 137-143) allows reads only for a bound package. Blocking (Decision). | 75 |
| C-013 | V2 | Task 2 acceptance (plan line 50) needs `total`, and `total` comes from plan headings in Task 3 (spec 4.3 item 2). | 75 |
| C-014 | V2 | `merged-requirements.md:211` carries the rules, and no task covers them. The spec itself omits them (inherited gap). | 60 |
| C-015 | NEITHER | The block is already in `source.md:394-402`. A verbatim copy on plan lines would fail `quality-gates.md:30`. V2's finding is a false positive. | 85 |
| X-001 | V1 | The pin is live because the test runs the real `collect` and Task 6 gives all worktrees facts. V2's own Notes (line 27) call it "a real compatibility risk". | 80 |
| X-002 | V1 | The early-return paths are in the code and V2 concedes the facts. The dispute is only classification. V1's "cannot pass alone" half is overstated. | 60 |
| X-003 | V1 | A MINOR/non-blocking grade is right because it is wording-only. | 70 |
| X-004 | V1 | V2's F8 would make the plan fail its gate. Keep the block in the source and the REQ ids on `Covers:` lines. | 85 |

#### Shared assumptions

- **A-001: QUALIFY.** I opened every plan and spec range both cards cite, except the lines marked UNVERIFIED above, and the quoted text matched. That includes V1's code ranges: `test_cli_contract.py:1110-1132`, `test_render.py:2421-2447`, `probes.py:1402-1443`, `report.py:1119-1142`, `ledger.md:92-104` and `Makefile:520-523`. I cannot show the files equal an earlier snapshot, because the package is untracked (`??` in git status) and has no baseline.
- **A-002: QUALIFY.** The spec figure holds on the newest real sweep file I measured (about 22.1 KB per worktree against the spec's 22.2 KB). That puts 100 worktrees over 2 MiB at real row sizes. The conclusion that Task 9's check cannot pass depends on the fixture's row size, which the plan leaves open. The missing step 2 stands either way.
- **A-004: QUALIFY.** The written rule (`reflect-reviewer.md:119-124`) matches Decision and Missing but also has a Safety branch. It adds a Broken-plan-check rule and an exclusion: "a check that is absent, a check a wrong implementation could pass, or an expected value that depends on a choice the spec leaves open". C-011 and part of C-014 rest on an absent check. A-004 as worded drops the Safety branch and the exclusion.

I did not run any tests and I changed no file. The runtime claims in V1's F1, F3 and F6 are read from the code, not executed. My size arithmetic uses only the newest sweep file, not the plan's fixture.

### Variant 2 Advocate (sonnet:qa)

#### Position summary

Variant 2 is right on the findings only it raised: the Task 2 parser count that cannot be met (C-013), the locator reads against Task 8's allow-list (C-012), and the reader time rules (C-014). It is wrong to grade all eight findings blocking, and its acceptance-block finding (C-015) is invalid. Variant 1 is right on the code-level traps and on the dropped spec clause (C-006), but it under-grades one of its own findings. The best result keeps Variant 1's C-004 to C-010 and Variant 2's C-012 to C-014. It drops C-015 and downgrades C-011.

#### Steelman of Variant 1

Variant 1 read the code the plan will actually run into, and its code claims hold up when opened.
- `tests/sweep/test_cli_contract.py:1110-1132` asserts `set(payload) == {15 keys}` and `len(payload) == 15`. `_misfits` (line 1091) also demands an exact key set at the root. No task in the plan names this file. A grep of the plan for `GOLDEN_V1` and `test_cli_contract` finds nothing.
- `tests/observe/test_render.py:2421-2447` fails when `_framed_ledger` reads any `view.<name>` outside a 15-name list. Task 15 says this test "registers" the function, which is wrong.
- `ledger.md` has exactly two `ledger-grammar-block` markers (lines 92 and 100).
- `Makefile:519-523` scans only `src/superclaude/cli/` for names owned by `contracts/__init__.py`.
- It found the dropped spec clause at `source.md:166-169`, "or a bound spec run whose four milestones are not all present". Task 7 (plan line 121) covers only a bound package, and Tasks 4 and 10 never add the clause.
- It grades with discipline. Five findings block and five do not. It does not fall into the acceptance-block trap, and it does not call a gate-assigned job a plan defect.

#### Strengths claimed (Variant 2)

1. **C-013 (Task 2 count that cannot be met).** Plan line 45 declares `parse_ledger(text) -> LedgerFacts`. The acceptance bullet at line 50 expects "four tasks (two complete, one blocked, one untouched) yields complete 2, blocked 1, open 2". An untouched task has no ledger record. Total and `open = total - done` appear only in Task 3 (line 60), and task ids from plan headings appear only in Task 3. As declared, the parser cannot reach "open 2". This is an unpassable named check, and Variant 1 missed it.
2. **C-012 (locator versus read allow-list).** Task 7 (line 121) has the locator read `source.md` and `return-contract.yaml` of candidate to-do packages. Task 8 (line 137) allows reads only of "a bound package", and its wrapped-`open` test (line 143) fails on anything off the allow-list. Spec line 138 lists the locator read as an input, so the plan's allow-list is narrower than the spec's. Variant 1 missed this too.
3. **C-001, second half.** Task 9 (line 158) says "with progress facts only the new `progress` key differs". Spec 4.6 step 2 (source.md:203-205) shrinks the existing `worktrees[].packages`. So the plan forbids the fallback the spec requires. Variant 1 states only that no task builds step 2.
4. **C-014 (reader time rules).** `merged-requirements.md:211` says "an older `observedAt` than the last accepted one is not shown as newer" and "A clock more than 30 s ahead is an error". A grep of the plan folder finds neither rule. `source.md:17` says the requirements win where the two differ.
5. **C-003, I/O angle.** Variant 2 ties the jsonschema conflict to spec 3.1, "pure, no I/O" (source.md:76). Applying a schema file is I/O. Variant 1 treated it as an import-list nit only.
6. **Calibration.** It explicitly declined F-09 and F-13 and refined F-05, instead of confirming everything.

#### Weaknesses identified (Variant 1)

1. **Its F7 (ledger pin covers 2 of 9 patterns, C-008) is under-graded.** Variant 1 labels it `unpassable-check` but sets `blocking:false`. Plan line 22 forbids changing `src/superclaude/skills/sc-implement-protocol/`, so the missing markers cannot be added. The Task 2 bullet at line 53 ("fails when one pattern drifts") therefore cannot hold for most patterns. Under rule 4 this blocks.
2. **F3 (C-005) overreaches on "cannot pass alone".**
   - `_package_active` already exists (spec line 163, `probes.py:1315-1319`), so Task 6's conflict and unread-worktree acceptance bullets are testable without Task 7.
   - Task 6 line 114 states the unknown-worktree outcome in so many words.
   - The real gap is only that the insertion point at line 1429 skips the four early returns at `probes.py:1411, 1416, 1421, 1427`, so this is an implementation hint, not missing coverage.
3. **The "48 callers" claim is unverified.** Variant 1 calls the number a file count of an unscoped search. My grep of `to_json` across `tests/` found 44 files with 240 occurrences, which fits neither "48" nor Variant 1's description. The charge is UNVERIFIED. Its core point, that the CLI contract test pins the key set, stands anyway.
4. **It has no coverage of `merged-requirements.md` or the plan's tail.** It missed C-011 to C-014 entirely, and it never says whether F-08 holds.
5. **It leaves the jsonschema contradiction (C-003) at MINOR.** It misses the "no I/O" point.

#### Concessions

- **C-004 and X-001: Variant 1 wins.** Variant 2's own notes say "real compatibility risk" and then decline to count it as "conditional". The second contract test builds a package in worktree `wt-a` (`test_cli_contract.py:1139`). A worktree with such a package gets progress facts, so a new root key breaks the exact-key checks at lines 1115-1132 and 1091. A plan that promises "pass unchanged" needs the fix named, and Variant 2 should have counted it.
- **C-006, C-007, C-008, C-009, C-010: Variant 1 wins on existence.** I opened the lines and the claims are true. C-006 is the most serious. Variant 2 raised none of them.
- **C-015 and X-004: Variant 2 is wrong.** `quality-gates.md:30` says "no block ID appears on any other plan line". Plan line 261 carries `REQ-1099005` only on a `Covers:` line. Pasting the acceptance block into the plan would break the gate. The spec's own "carry unchanged" (source.md:392) is met by the snapshot plus the `Covers:` mechanism. Variant 2's recommended fix would make the plan fail its gate.
- **C-011 is over-graded.** `quality-gates.md:22` says "Final verification belongs to the executor: no status field, no checkbox, no verification-only task". WP8 has no files, so it cannot become a task. A fix would put `make test` or a fixture screen check into an existing task's acceptance bullets. That makes it a non-blocking note.
- **C-003 is arguable.** `jsonschema` is a runtime dependency (`pyproject.toml:39`, inside `dependencies` at line 34), and no acceptance bullet breaks. Blocking is defensible only as a self-contradicting plan sentence.
- **C-014's grade depends on A-003.** The time rule lives in the requirements file, not in `source.md`.
- **S-001: the "Adherence summary: Drift 8" line is misplaced.** Drift and the other categories belong to post-execution review, so this is out of place in a pre-execution card.

#### Per-point positions

| id | position | evidence | confidence |
|---|---|---|---|
| S-001 | MERGE | V1 names ten Tier 1 ids but never addresses F-08. V2 declines F-09 and F-13 explicitly but uses the post-execution "Drift 8" taxonomy. Both are L1 form issues. | 55 |
| S-002 | NEITHER | Per-finding grades are needed. V1 under-grades F7 (C-008). V2 over-grades F3 (C-011), F4 (C-003) and F8 (C-015, invalid). | 65 |
| S-003 | V1 | Its code citations hold up (`test_cli_contract.py:1110-1132`, `test_render.py:2421-2447`, `ledger.md:92-104`, `Makefile:519-523`). The reviewer spec allows citation role only `plan` or `spec`, so `plan` on code files is forced. | 60 |
| C-001 | MERGE | Task 5 bullet (line 95) tests dropping rows only. Task 9 line 158 forbids changing old keys. Spec 4.6 step 2 is built by no task. | 85 |
| C-002 | MERGE | Spec line 306 requires a measured sweep inside 90 s. Plan lines 153 and 161 give a synthetic 29-worktree figure with no threshold. Both cards agree. | 85 |
| C-003 | V2 on existence, V1 on grade | Plan line 45 says "imports only the standard library" and line 90 says jsonschema applied to a schema file. No acceptance bullet breaks. Grade is borderline, and I lean non-blocking. | 55 |
| C-004 | V1 | `test_cli_contract.py:1115-1132` pins 15 keys and `_misfits` pins key sets at line 1091. No task edits the file. Task 9 promises "pass unchanged". | 75 |
| C-005 | V2 on grade, with V1's hint folded in | `probes.py:1411-1427` has early returns before line 1429. Task 6 line 114 names the outcome. Implementation obligation, non-blocking. | 60 |
| C-006 | V1 | `source.md:167` has the spec-run clause. Plan line 121, Task 4 line 82 and Task 10 lines 175-176 never add it. It affects REQ-1099002 and REQ-1099004 counts. | 75 |
| C-007 | V1 | `test_render.py:2428-2444` allow-list; Task 15 line 243 says "registers". Non-blocking MAJOR is fair. | 80 |
| C-008 | V1, graded blocking | Only two markers exist (`ledger.md:92,100`). Plan line 22 forbids editing that skill folder. Level L2. | 80 |
| C-009 | V1 | `Makefile:519-523` scans `cli/` for names from `contracts/__init__.py`, so a second definition goes unseen. Spec T38 (source.md:294) makes the same claim. Low. | 70 |
| C-010 | V1 | `_read_worktree(path, budget)` (`probes.py:1402`) has no memo parameter. Task 6's signature is `(path, packages, changed, branch, budget)`. Low. | 65 |
| C-011 | NEITHER, non-blocking note | Spec lines 297 and 312 want `make test` and `make lint`. `quality-gates.md:22` bars a verification-only task. The fix is a bullet in an existing task. | 60 |
| C-012 | V2 | Task 7 line 121 reads candidate packages. Task 8 line 137 allows bound packages only. Spec line 138 lists the locator read as an input. | 70 |
| C-013 | V2 | Plan lines 45 and 50 give a text-only parser and "open 2". Total and ids come in Task 3 (lines 56-60). | 80 |
| C-014 | V2 | `merged-requirements.md:211` has both rules. A grep of the plan folder finds no match. Authority rests on `source.md:17`. | 60 |
| C-015 | V1 (not raised) | `quality-gates.md:30` bars block ids outside `Covers:` lines. Plan line 261 follows it. | 85 |
| X-001 | V1 | Same evidence as C-004. V2's "conditional on fixtures" is a reason to name the fix, not to skip the finding. | 75 |
| X-002 | V2 on grade | Same evidence as C-005. | 60 |
| X-003 | MERGE | Same evidence as C-003. I lean toward V1's non-blocking grade, plus V2's I/O point. | 55 |
| X-004 | V1 | V2's fix would fail the plan's own gate. Treat the finding as invalid. | 85 |

#### Shared assumptions

- **A-001: ACCEPT.** I opened the cited plan lines (45, 90, 106-121, 137, 153-161, 255-268) and the spec lines (17, 76, 138, 166-169, 203-205, 297, 306, 312, 392-402), and the quotes match. The code cites I opened also match: `test_cli_contract.py:1110-1132`, `test_render.py:2421-2447`, `ledger.md:92-104`, `Makefile:519-523`, `probes.py:1402-1443`. One risk is that the plan folder is untracked and a later fix pass could shift its lines.
- **A-002: ACCEPT.** I measured the live `/home/coder/workspaces/IronClaude/.dev/sweeps/latest.json`, which is 1,209,821 bytes. It has 30 worktrees, and the `worktrees` key is 624,099 bytes compact or 667,184 with default separators. Scaled to 100 that is about 2.08 to 2.22 MB, against a 2 MiB cap of 2,097,152. The `rows` key adds another 480,089 bytes that do not scale with worktree count. So the conclusion holds. Task 9's fixture picks its own entry sizes, but realistic ones give the same result.
- **A-004: QUALIFY.** The rule is right as a default, but three additions are needed. A check that cannot pass as written (C-008, C-013) counts as one the fix would change. A finding whose fix would break the plan's own gate (C-015) is invalid. And a MINOR finding is never blocking, per `reviewer-spec.md` line 39.

Not checked: `report.py:1070-1142`, the 48-caller count, and which model each card actually ran on. I did not run any test or sweep.

## Round 2: Rebuttals

### Variant 1 Advocate (sonnet:analyzer)

#### Rebuttals to the Variant 2 advocate

Path key (all absolute):
- PLAN is `/home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md`.
- SPEC is `source.md` in the same folder.
- REQS is `/home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md`.
- Code and test paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1099/`.
- "Grading text" means `/home/coder/.claude/agents/reflect-reviewer.md` lines 119-124.

The Variant 2 advocate raised five criticisms of Variant 1.

**1. "F7 (C-008, the ledger pin) is under-graded." Conceded on the grade, with one correction to the reason.**
- `ledger.md` has exactly two `ledger-grammar-block` markers, at lines 92 and 100. They cover only the retry and halt regexes.
- The start, verdict and Ruling regexes (lines 38, 57, 71) sit in unmarked fences. So do the header regex (line 24) and the PLAN, FINAL and ARCHIVE regexes (lines 242-244).
- PLAN line 45 says the test "asserts that every pattern in `progress.py` agrees" with the marker blocks. Line 53 says it "fails when one pattern ... drifts". Neither holds for the start, verdict or Ruling patterns, which decide the done counts.
- Grading text line 122 says to grade Blocking if a named check can pass while a behaviour the spec states is absent. A pin test that never reads the start pattern passes while that pattern drifts.
- The advocate's reason is incomplete. PLAN line 22 forbids editing the skill folder, but the fix does not need the markers. The test can read the unmarked fenced blocks, or Task 2 can name the pinned subset. So the finding rests on the false universal "every" and "one pattern", not on an impossible fix.

**2. "F3 (C-005) overreaches on 'cannot pass alone'." Half conceded, half countered.**
- Conceded: `_package_active` already exists at `src/superclaude/cli/sweep/probes.py:1315-1319`. So Task 6 can bind a package by changed path without Task 7. My "Task 6 cannot pass alone" claim is withdrawn.
- Countered, on the grade. PLAN line 106 pins the call to "right after `_worktree_state` has the status (line 1429)". `_read_worktree` has four early exits through `_failed_worktree`, at `probes.py:1411, 1416, 1421 and 1427`, and all of them skip line 1429. PLAN line 114 requires the unread-status worktree to come back with `active` null and coverage partial.
- Those are two sentences of the same task that disagree. That is not an "implementation obligation" in the sense of a gap the implementer must fill. It is a plan choice that makes the plan's own check fail as written.
- That is exactly the "Broken plan check" in grading text line 124. The advocate concedes the facts. The remaining dispute is only the label.
- The "would happen anyway" carve-out of line 122 does not fit. Nothing in the plan tells the implementer to hook `_failed_worktree`.

**3. "The 48-callers claim is unverified." Conceded on the wording, not on the point.**
- My phrase "a file count of an unscoped name search" was an inference, and I withdraw it.
- The 48 comes from the plan's own `artifacts/codegraph-grounding.md` line 35, which calls it "48 callers". That is a caller count, not a file count.
- My counts disagree with the advocate's 44 files and 240 occurrences. I found 38 `to_json(` occurrences under `tests/sweep` in three files (`test_report.py` 33, `test_terminal_ask.py` 4, `test_classify.py` 1). I found 46 test files that mention `to_json` at all. I cannot reproduce 44/240, and the advocate also marked its own count as unchecked.
- None of these counts decides anything. `tests/sweep/test_cli_contract.py` has zero `to_json(` calls because it drives the real CLI, so the "48 callers pass unchanged" metric cannot see it. Its tests assert `set(payload) == {15 keys}` and `len(payload) == 15` at lines 1115-1132. That is what makes C-004 real.

**4. "V1 has no coverage of `merged-requirements.md` or the plan tail." Conceded for C-012, C-013 and C-014. Not conceded for C-011 and C-015, where silence was right (see New evidence).**

**5. "V1 left C-003 at MINOR and missed the I/O point." Half conceded.**
- The I/O half is real. PLAN line 90 has `validate_document(doc)` apply the schema file, which means reading a file. SPEC line 76 calls the module "pure, no I/O". PLAN line 45 says "imports only the standard library".
- MINOR was too low. Medium is right, not Blocking (reasons under New evidence, item 6).

#### Updated assessment of Variant 2

- Variant 2 is better than my Round 1 steelman credited on plan-internal consistency. C-013 is a clean unpassable check, which I now confirm by my own reading (item 8 under New evidence). C-012 is a real conflict between the Task 8 safety allow-list and the locator reads SPEC line 138 lists.
- Its blanket "all eight Blocking" is still wrong. C-011 and C-015 are not defects. C-003 and C-014 are Medium. Nothing in the saved card grades findings one by one.
- It under-counted C-004 and C-005. Its Notes line 27 admits the exact-key test is "a real compatibility risk" and then does not count it. Its own Notes line 26 admits the failed-worktree early return.
- It did not check any code outside one test file. It raised nothing on C-006, C-007, C-008, C-009 or C-010.
- The Variant 2 advocate's Round 1 already concedes C-004, C-011, C-015, and the existence of C-006 to C-010. The only live disputes left are the grades of C-005, C-008, C-003 and C-014, and the open questions below.
- Net: the right result is the union of both cards' real findings with Variant 1's grading discipline. Variant 1 gets the Blocking grade right on 4 of the 7 findings I now grade Blocking. Variant 2 gets 4 of 7 and blocks four more that are not blocking.

#### New evidence

1. **C-001, size fit (clears the A-002 qualification).**
   - I measured the newest sweep file, `/home/coder/workspaces/IronClaude/.dev/sweeps/20261222-222504-sweep.json`. It has 30 worktrees and 198 to 244 packages each, averaging 235.5.
   - The average package entry is 85.9 bytes in compact JSON.
   - So 100 worktrees times 235 entries is about 2.02 MB for the package lists alone. That already exceeds the 1.75 MiB design budget (1,835,008 bytes) and nearly fills the 2 MiB cap (2,097,152) before any `progress` row or session row.
   - A fixture with entries under about 57 bytes would pass, because the real file's session rows are about 480 KB. This is my arithmetic from the live file, and the plan fixes no id length. The missing step 2 (SPEC lines 203-205) stands either way.
2. **C-008, extra detail.**
   - Task 2 (PLAN line 45) says "six compiled patterns" but lists seven names, and omits the header and ARCHIVE patterns that SPEC line 176 counts as legal ledger records.
   - The header is the first line of every real ledger (`ledger.md:18`). Read literally, "a line matching no pattern gives `ledger-nonconforming`" would flag every real ledger.
   - This is mitigated because Task 2 says it "follows section 4.2" of the spec. It is a further reason the pin and pattern list need correcting.
   - `archive_workspace.py:44-67` does hold all nine patterns, so the UNVERIFIED mark I left on it in Round 1 is cleared.
3. **C-014, answers question (d).**
   - SPEC (`source.md`) does not carry either time rule. I grepped it for "older", "ahead", "30 s" and "clock".
   - The only hits are unrelated: line 221 ("no `maxAgeSeconds`"), line 264 (sweep file older than the observer's limit) and line 379 ("one clock per document").
   - Both rules appear only in REQS line 211, inside Consumer rule 8: "an older `observedAt` than the last accepted one is not shown as newer" and "a clock more than 30 s ahead is an error".
   - A grep of PLAN finds neither rule. REQS lines 379-385 (tests T25-T31) have no row for them. I did not read the whole REQS test table, so "no test anywhere" is UNVERIFIED.
   - SPEC line 17 says requirements win "where the two differ". The spec is silent here rather than different, and section 12.2 does not list it as a dropped item. So this is an inherited spec gap that the plan copied.
   - The rule is also under-specified. "An error" is not defined (producer or observer?). "Last accepted" needs state across polls that SPEC's design never places.
   - The planner cannot write a precise acceptance check without a design decision. No acceptance item REQ-1099001 to 006 names these rules.
4. **C-011, answers question (e).**
   - `~/.claude/skills/sc-workflow-protocol/refs/quality-gates.md` line 22 says: "Final verification belongs to the executor: no status field, no checkbox, no verification-only task." It allows one exception, a final task that runs the shipped command unchanged in a named start state and changes no file outside `./artifacts/`.
   - The template comment (`~/.claude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` line 18) ties that exception to a start state "named by the Source's `## Launch contexts` block".
   - `source.md` has no such block. I grepped the whole package folder, and the only start-state text is the "Start state: none" bullets inside PLAN tasks.
   - So the exception is not available here. `make test` and `make lint` as a final task is barred.
   - The live-screen part of WP8 is covered in substance by the fixture goldens in Task 14 and Task 15.
   - One small residual is a Note at most: no task runs ruff on touched files, and only `make lint-architecture` is named.
5. **C-015.** Every `REQ-1099` id in PLAN sits on a `Covers:` line. Filtering those out leaves no hit. `quality-gates.md:30` bars any other occurrence, so a verbatim acceptance block would fail the gate. The block is already in `source.md` lines 394-401.
6. **C-003.**
   - `jsonschema>=4.0.0` is in `pyproject.toml` dependencies (line 38). It is already imported at `src/superclaude/cli/swarm/schema.py:68` and `src/superclaude/cli/eval/loader.py:39`.
   - Task 2's AST test (PLAN line 54) forbids only `superclaude.cli`, skill scripts and the observer, so it does not fail.
   - SPEC's own signature list (line 100) puts `validate_document(doc)` with no schema argument in this module. So the spec has the same tension, and no named check fails.
7. **C-009.**
   - `Makefile:519-523` runs Check 11 as `--check-contracts src/superclaude/contracts/__init__.py --scan-paths src/superclaude/cli/`.
   - It cannot see constants defined in `contracts/progress.py`, so the "because" in PLAN line 97 is unsupported. This is a false rationale, not only weak wording.
8. **C-013.**
   - PLAN lines 45 and 50 give `parse_ledger(text) -> LedgerFacts` and expect "open 2" with one untouched task.
   - An untouched task has no ledger line. Plan task ids appear only in Task 3 (line 60, `open = total - done`).
   - A ledger-only parse sees 3 tasks, not 4, so "open 2" is unreachable as declared.
9. **C-007.** `tests/observe/test_render.py:2421-2447` is a guard that checks every `view.<name>` read inside `_framed_ledger` against a fixed 15-name set. PLAN line 243 says it "registers" `_framed_ledger`, which is wrong. A band read of `view.progress` there fails it. Task 15 does not forbid editing the guard, so the check is passable.

#### Concessions

- C-008 is Blocking, not non-blocking (rebuttal 1).
- The "cannot pass alone" and Task 7 coupling half of C-005 is withdrawn (rebuttal 2).
- The "file count of an unscoped name search" description of the 48 callers is withdrawn (rebuttal 3).
- C-012 and C-013 are real plan defects that Variant 1 missed, and both are Blocking.
- C-014 is a real gap, but Medium and mostly an inherited spec gap.
- C-003 is Medium, not MINOR.
- C-009 moves from MINOR to Medium, because its rationale is false and not only unchecked.
- C-001 can fail on the size check only with realistic entry sizes. That half is conditional on the fixture. The missing behaviour (spec step 2) stands regardless. Task 9 (PLAN line 158) also forbids changing old keys, which the fallback needs.
- S-001: Variant 2's saved card omits its Deviations table because of the orchestrator's `card_note`, so that cannot be held against Variant 2. Its "Drift 8" line on a pre-execution card is still misplaced.

#### Per-point positions

| id | position | evidence | confidence |
|---|---|---|---|
| S-001 | MERGE | Variant 1 names its confirmed ids. The Variant 2 table omission is the orchestrator's doing (`card_note`). The "Drift 8" taxonomy on a pre-execution card is a form issue. | 55 |
| S-002 | V1 | Variant 1 graded per finding and was closer. Variant 2 blocked all eight, including C-011 and C-015, which are not defects. Variant 1 mis-graded only C-008, and over-claimed on C-005's "cannot pass alone". | 62 |
| S-003 | V1 | The role field allows only plan or spec (`~/.claude/skills/sc-reflect-protocol/refs/reviewer-spec.md` line 39; I confirmed the line exists but did not re-read its full text). The code citations are what let F1, F6 and F7 be checked. | 62 |
| C-001 | MERGE | SPEC 203-205; PLAN 90, 95, 158-159. Real entries average 85.9 bytes, so the package lists alone are about 2.02 MB for 100 worktrees. | 85 |
| C-002 | MERGE | SPEC 306 requires a recorded measured sweep inside 90 s. PLAN 153 and 161 time one function on a synthetic fixture with no pass line. | 85 |
| C-003 | MERGE | PLAN 45 and 90 contradict each other, and 90 against SPEC 76. `pyproject.toml:38`, `swarm/schema.py:68`. No named check fails. | 58 |
| C-004 | V1 | `tests/sweep/test_cli_contract.py:1115-1132` runs the real CLI and pins 15 keys. PLAN 111, 130 and 158 promise no test edit and "pass unchanged". | 82 |
| C-005 | V1 (narrowed) | `probes.py:1411,1416,1421,1427` exit before 1429. PLAN 106 against 114. Early-return half only. | 55 |
| C-006 | V1 | SPEC 167 has the spec-run clause. PLAN 121 covers bound packages only, and Task 10 (lines 166-177) has no activity clause. | 82 |
| C-007 | V1 | `test_render.py:2421-2447` guard against PLAN 243 ("registers"). Passable by a deliberate allow-list edit. | 65 |
| C-008 | MERGE | `ledger.md:92,100` are the only markers. Existence is Variant 1's finding; the Blocking grade is Variant 2's. | 70 |
| C-009 | V1 | `Makefile:519-523` scans `cli/` for `__init__.py` names. PLAN 97's "because" is unsupported. | 60 |
| C-010 | V1 | `_read_worktree(path, budget)` has no memo slot (`probes.py:1402`). A `Budget` field or an optional parameter fixes it. | 58 |
| C-011 | NEITHER | `quality-gates.md:22`, the template comment line 18, and no Launch contexts block in `source.md`. | 72 |
| C-012 | V2 | SPEC 138 lists the locator reads. PLAN 137-143 allows only bound-package reads and fails any other path. | 72 |
| C-013 | V2 | PLAN 45, 50 and 60. A ledger-only parser cannot reach "open 2". | 80 |
| C-014 | V2 (existence), Medium | The rules exist only in REQS 211. `source.md` has neither, and no plan task covers them. Inherited spec gap. | 58 |
| C-015 | NEITHER | Every REQ id is only on `Covers:` lines, and `quality-gates.md:30` bars any other line. | 88 |
| X-001 | V1 | Same evidence as C-004. Variant 2's "depends on fixtures" is weak because the test drives the real `collect`. | 82 |
| X-002 | V1 (narrowed) | Same evidence as C-005. The classification dispute stands. "Cannot pass alone" is dropped. | 55 |
| X-003 | MERGE | Existence from Variant 2 (the I/O point), grade Medium from Variant 1's direction. | 58 |
| X-004 | V1 | Variant 2's fix would fail the plan gate. | 88 |

#### Final grade proposal

| finding point id | grade | one-line reason |
|---|---|---|
| C-001 | Blocking | Spec step 2 (shrink `worktrees[].packages`) is built by no task. Task 9 also forbids the old-key change the step needs. |
| C-002 | Blocking | The spec requires a recorded whole-sweep measurement inside 90 s. The plan has only a synthetic one-function timing with no threshold. |
| C-003 | Medium | PLAN 45 contradicts PLAN 90 and the SPEC 3.1 "no I/O" header. `jsonschema` is a real dependency and no named check fails. |
| C-004 | Blocking | `test_cli_contract.py:1115-1132` pins 15 keys, so a new `progress` key fails. Task 9 says existing callers pass unchanged and no task edits the file. |
| C-005 | Blocking | Narrowed to the early-return half. PLAN 106 places the hook at line 1429, which four exits skip. PLAN 114 requires unread worktrees to come back with `active` null (Broken plan check, line 124). If the "would happen anyway" carve-out is applied, this drops to Medium. |
| C-006 | Blocking | Spec 4.1 step 5 (a bound spec run counts as active) is absent from every task. A brainstorm-only worktree is not active, which breaks REQ-1099002's spec stage. |
| C-007 | Medium | The render guard is misdescribed as "registers". The check is passable by extending the allow-list, and nothing named fails. |
| C-008 | Blocking | The pin test reaches 2 of 9 regexes. The "every pattern" and "one pattern drifts" checks cannot hold for the start, verdict and Ruling patterns. |
| C-009 | Medium | The AC's "because" is unsupported, since Check 11 cannot see `progress.py` constants. The operative check is unaffected. |
| C-010 | Note | The memo has no stated path into `_read_worktree`, but an optional parameter or a `Budget` field solves it trivially. |
| C-011 | Drop | The gate bars a verification-only task, and `source.md` has no Launch contexts block, so the template exception does not apply. |
| C-012 | Blocking | Task 7's locator must read candidate packages. Task 8's allow-list and wrapped-`open` test allow only bound-package reads, so correct locator code fails the stated check. |
| C-013 | Blocking | A ledger-only `parse_ledger(text)` cannot count an untouched task, so Task 2's "open 2" cannot pass as written. |
| C-014 | Medium | The time rules exist only in REQS 211. The spec is silent and under-specifies them, and no acceptance item names them. The fix belongs upstream in the spec. |
| C-015 | Drop | The finding would make the plan fail `quality-gates.md:30`. The block is already carried in `source.md`. |

#### Shared assumptions

- **A-001: ACCEPT.** I re-read the PLAN ranges 22, 45-54, 106-121, 137-143, 153-161, 166-177, 243 and 255-267. I also re-read the SPEC ranges 17, 76, 100-104, 127, 138, 163-169, 203-205, 306-312 and 392-402. All quotes match, and so do the code ranges `probes.py:1270-1319, 1402-1443`, `test_cli_contract.py:1105-1145`, `test_render.py:2421-2447`, `ledger.md` and `Makefile:515-526`. The package is untracked, so there is no baseline to diff against. I cannot show the files equal an earlier snapshot.
- **A-002: QUALIFY.** The spec's 22 KB per worktree matches the live file. For 100 worktrees the `worktrees` part is about 2.1 to 2.2 MB, of which the package lists are about 2.02 MB at realistic entry size. That makes the "Task 9 cannot pass" conclusion hold for realistic fixtures and fail for fixtures with entries under about 57 bytes. The PLAN leaves the entry size open, so the conclusion is conditional while the missing step stays.
- **A-004: QUALIFY.** The written rule (grading text 119-124) also has a Safety branch. Line 122 adds a Medium to Blocking lift: following the text as written passes a named check while a stated behaviour is absent. Line 124 adds the Broken plan check, with an exclusion for a check that is absent, a check a wrong implementation could pass, and an expected value that depends on an open spec choice. A-004 as worded drops all of this. It also drops the rule that a defect of form only is a Note.

Not checked: whole-suite test behaviour, whole REQS test table, and any real sweep timing. The C-005 grade is a close call, as marked above.

### Variant 2 Advocate (sonnet:qa)

#### Rebuttals to the Variant 1 advocate

Path key: PLAN is `/home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md`. SPEC is `source.md` in the same folder.

**1. C-001 measurement (about 85.9 bytes per entry, 235.5 packages per worktree). I reproduced it, but its claim that Task 9's fixture cannot pass needs a qualifier.**
- I read the live `/home/coder/workspaces/IronClaude/.dev/sweeps/latest.json` (1,215,114 bytes, 30 worktrees). It holds 7,066 package entries, an average of 235.53 per worktree (198 to 244).
- Entries average 85.94 bytes in compact JSON. The `worktrees` key is 624,094 bytes compact, about 20.8 KB per worktree. With default JSON separators that is about 22 KB, which matches the spec's 643,316 bytes for 29 worktrees.
- 100 worktrees times 235 entries times 85.9 bytes is 2.02 MB compact. That is already above the 1.75 MiB design budget (1,835,008) and about 96% of the 2 MiB cap (2,097,152) before any progress row. With default separators it is over the cap.
- The `rows` key, the session rows that are never dropped, adds 480,237 bytes at 30 worktrees. The sweep file at 100 worktrees would therefore be about 2.6 MB compact before any progress. That is a stronger point than the advocate made.
- Task 9's fixture (PLAN line 159) fixes no id length. A fixture entry `{"id":"p001","location":"to-do","state":"unfinished"}` is about 55 bytes, so 23,500 entries would be about 1.3 MB and could pass without step 2. So "Task 9 cannot pass" holds only for realistic ids. The advocate's own Round 2 admits this ("under about 57 bytes").
- The grade does not depend on the fixture. SPEC 4.6 step 2 (lines 203-205) is a required step that no task builds, and PLAN line 158 ("only the new `progress` key differs") forbids it. Blocking (Missing).
- Task 5's check (PLAN line 95) supplies a "1.2 MB rest" for 100 worktrees. 1.2 MB is the live file at 30 worktrees, so it is not a 100-worktree figure. This confirms the size path was never exercised against real row sizes.

**2. C-005 narrowed to the early-return half. I disagree with the framing "two sentences of the same task disagree", but I now lean Blocking on a different ground.**
- I read `probes.py:1402-1443`. Four exits (lines 1411, 1416, 1421, 1427) go through `_failed_worktree` and skip line 1429. That is confirmed.
- The two sentences do not contradict each other. PLAN line 106 pins the call to the success path, and the same line also says "when ... `git status` was not read, the worktree is `unknown`". The acceptance check at line 114 repeats it. That is an unspecified step, not a conflict.
- The real defect is what is missing. I grepped the plan for `None` handling. The only hits are the field declaration at line 106 and Task 11 (line 186) and Task 13 (line 214). No task says that a worktree whose `progress` stays `None` becomes an `unknown` row.
- Task 9 (PLAN line 153) builds the document from `result.worktrees[*].progress`, and its check says "no progress facts" gives byte-equal output. An unread worktree could therefore silently vanish from the discovered count and the unknown count instead of making coverage `partial`.
- The grading text, line 124, says to grade `Blocking (Missing)` when a step the plan leaves out makes a stated check fail. The line 122 carve-out "would happen anyway" does not apply, because nothing in the plan makes that happen.
- Blocking (Missing), confidence 55. This is the weakest of the Blocking grades. The counter-argument is that a natural implementation fixes it, and PLAN line 114 names the outcome.

**3. C-008 Blocking. I reject it, and I withdraw my own Round 1 grade.**
- Facts reproduced. `ledger.md` has exactly two markers, at lines 92 and 100. The fenced blocks hold the retry and halt forms and their two regexes (lines 102-103). The start (38), verdict (57), Ruling (71) and header (24) regexes sit in unmarked fences.
- PLAN line 45 says the test "asserts that every pattern in `progress.py` agrees with them". Line 53 says the test "fails when one pattern ... drifts". The word "every" is an overclaim.
- Task 2 does not claim a pin on all patterns beyond that sentence. The acceptance check at line 53 can be passed by editing the retry pattern. That falls under the line 124 exclusion "a check a wrong implementation could pass".
- The spec carries the same scope. SPEC line 104 says "retry and halt in the block that starts at :92" and "A pin test (T3) reads the `ledger-grammar-block` fenced text". WP1 (SPEC line 305) says the same. Only the word "every" is the plan's own.
- The advocate grades C-014 Medium because it is inherited from the spec, and C-008 Blocking although the pin scope is inherited too. That is inconsistent.
- My Round 1 ground, that PLAN line 22 makes the markers impossible to add, was wrong. The advocate is right that the test can read unmarked fences.
- Header and ARCHIVE omissions are mitigated, because Task 2 says it "follows section 4.2" and SPEC line 176 names them as bookkeeping records. At most a Note.
- Grade: Medium, confidence 55. The strongest counter is the line 119 clause that a wrong stated check changes a named acceptance check.

**4. C-014 as an inherited spec gap, Medium. Conceded on the grade, not on existence.**
- I grepped the plan folder for "older", "ahead", "30 s", "rollback", "last accepted" and "last good". Neither rule appears in the plan or in `source.md`. They appear only in `merged-requirements.md:211`.
- SPEC line 17 says the requirements win "where the two differ", and differences are listed in section 12. A silent omission is not a listed difference. I did not read section 12, so that last point is UNVERIFIED.
- The acceptance block REQ-1099001 to 006 names neither rule, so the Missing branch ("named by the task, template or acceptance criteria") is weak. Medium, kept in the report as an upstream gap. It should not be dropped.

**5. C-011 and C-015 Drop. Both conceded, with verification.**
- C-011: `quality-gates.md:22` says "Final verification belongs to the executor: no status field, no checkbox, no verification-only task". The template exception needs a start state named by the source's `## Launch contexts` block. `source.md` has none. WP8 has no files. A residual note that no task runs ruff on touched files is at most a Note.
- C-015: the template says to write a block ID "nowhere else" than a `Covers:` line, so a verbatim block would fail the plan gate. The block is already in `source.md`.

**6. Other points.**
- "The 48 callers" is UNVERIFIED on my side. The advocate withdrew its wording, and the count is not needed for the grade.
- C-009 as Medium. I read Makefile lines 519-523. Check 11 scans only `src/superclaude/cli/` for names owned by `contracts/__init__.py`, so the "because" in PLAN line 97 is unsupported.
- The check itself still passes, and line 124 excludes an absent or weak check. Medium is right. I do not agree it is Blocking under the line 119 "false reason" clause, because no outcome of the named check changes.
- C-010 should be Note or Medium, merged with C-005. The memo carrier question (a `Budget` field or a parameter) is a detail of the same function.
- C-007 Medium agreed. `test_render.py:2421-2447` is a guard on `view.<name>` reads in `_framed_ledger`, and Task 15 (PLAN line 243) calls it "registers". Task 15's checks (lines 247-251) do not promise "no edit", so it is passable, though it needs an allow-list edit or a band passed in another way.

#### Updated assessment of Variant 1

- Its code reading is accurate. I reproduced C-004, C-006, C-007, the two-marker count, the Makefile scan scope, the four early-return lines and the sweep-file figures.
- Grading is closer to the text than Variant 2's blanket Blocking, but not consistent. C-008 is graded Blocking after its own rebuttal. C-014 is Medium for being inherited. Both are inherited or overclaim cases.
- Its Round 2 withdrawals (C-005 "cannot pass alone", the "file count" wording) were the right ones.
- Its Round 1 weakness list asserted C-011 and C-015 are not plan defects. That is confirmed.

#### New evidence

1. The real sweep file would exceed the 2 MiB cap at 100 worktrees before any progress is added (about 2.6 MB compact, package lists about 2.02 MB). SPEC step 2 matters in production, not only in Task 9's test.
2. No task says what happens to a worktree whose `progress` is `None`. Task 9's "no progress facts, byte-equal" wording means unread worktrees can silently drop out of the counts.
3. SPEC line 104 and WP1 (line 305) pin only "the `ledger-grammar-block` fenced text". The overclaim "every pattern" (PLAN line 45) is Task 2's own wording. That is why C-008 should be Medium.
4. `test_cli_contract.py:1110-1132` has comments on `asks`, `safety_net` and `ask_coverage` ("issue 980: added after the first twelve; the schema version stays 1"). Earlier additive keys were added by editing this test. The plan's "no edit to any existing test" (PLAN lines 111, 130) therefore contradicts the repo's own precedent for an additive key. C-004 is strong.
5. Plan activity: grep for "active" in Task 10 (lines 166-177) finds nothing. The spec-run clause in SPEC 4.1 step 5 (lines 166-167) is in no task. Task 7 (PLAN line 121) covers bound packages only. C-006 is confirmed.

#### Concessions

- C-011 is invalid (Drop). C-015 is invalid (Drop). Both Variant 2 findings F3 and F8.
- C-003 was over-graded: Medium. `jsonschema` is a runtime dependency, and Task 2's AST check (line 54) forbids only `superclaude.cli`, skill scripts and the observer.
- C-014 was over-graded: Medium.
- C-008 is Medium. My Round 1 reason was wrong.
- C-004 and X-001 go to Variant 1. C-006 to C-010 exist as Variant 1 said.
- Of my eight findings, F3 and F8 are invalid. F4 and F7 are over-graded to Medium. F1, F2, F5 and F6 stand as Blocking.
- Variant 1's C-001 qualifier is right: the "cannot pass" half is conditional on fixture entry size.

#### Per-point positions

| id | position | evidence | confidence |
|---|---|---|---|
| S-001 | V1 | V1 names the confirmed ids. V2 uses the post-execution "Drift 8" taxonomy on a pre-execution card; its omitted table is the orchestrator's `card_note`. | 55 |
| S-002 | V1 | Per-finding grading matches grading text line 119. V2 blocked C-011 and C-015, which are invalid. V1 over-graded C-008. | 65 |
| S-003 | V1 | Code citations (test_cli_contract, test_render, ledger.md, Makefile) are what make F1, F6, F7 checkable. | 62 |
| C-001 | MERGE | SPEC 203-205, PLAN 90, 95, 158-159. My measure of the live file. V2's old-key point is added. | 85 |
| C-002 | MERGE | SPEC 306 against PLAN 153 and 161. Both cards agree. | 82 |
| C-003 | MERGE | PLAN 45 against 90, SPEC 76. No named check fails. | 60 |
| C-004 | V1 | `test_cli_contract.py:1110-1132`; PLAN 111, 130, 158; precedent in lines 1126-1128. | 85 |
| C-005 | V1 | `probes.py:1411, 1416, 1421, 1427`; PLAN 106 and 114; no None rule in the plan. Narrowed to the early-return half. | 55 |
| C-006 | V1 | SPEC 166-167; PLAN 121; Task 10 has no activity clause. | 80 |
| C-007 | V1 | `test_render.py:2421-2447`; PLAN 243 and 247-251; Medium. | 68 |
| C-008 | V2 on the grade (Medium); V1 on existence | Two markers (`ledger.md:92,100`). SPEC 104 pins the same scope. | 55 |
| C-009 | V1 | Makefile 519-523. Check 11 cannot see `contracts/progress.py` constants. | 62 |
| C-010 | V1 | `_read_worktree(path, budget)` has no memo slot (`probes.py:1402`). Trivial fix. | 62 |
| C-011 | NEITHER | `quality-gates.md:22`; template says final verification is executor-owned; no Launch contexts block. | 75 |
| C-012 | V2 | SPEC 138 lists the locator reads; PLAN 137 and 143 allow bound-package reads only. | 66 |
| C-013 | V2 | PLAN 45 (`parse_ledger(text)`) and 50 ("open 2"); total only in Task 3 (line 60). | 78 |
| C-014 | V2 on existence, Medium | Rules only in `merged-requirements.md:211`; absent from the plan and `source.md`. | 58 |
| C-015 | NEITHER | Template: block IDs on `Covers:` lines only. | 88 |
| X-001 | V1 | Same evidence as C-004. | 85 |
| X-002 | V1 (narrowed) | Same evidence as C-005; I agree on grade, not on framing. | 55 |
| X-003 | MERGE | Same as C-003; Medium. | 60 |
| X-004 | V1 | V2's fix would fail the plan gate. | 88 |

#### Final grade proposal

| point id | grade | reason |
|---|---|---|
| C-001 | Blocking | SPEC 4.6 step 2 (shrink `worktrees[].packages`) is built by no task. PLAN 158 forbids the old-key change it needs. |
| C-002 | Blocking | SPEC 306 requires a recorded whole-sweep measurement inside 90 s; PLAN 153 and 161 time one function on a synthetic fixture with no pass line. |
| C-003 | Medium | PLAN 45 says stdlib only, PLAN 90 uses `jsonschema` and a schema file, SPEC 76 says "no I/O". No named check fails. |
| C-004 | Blocking | `test_cli_contract.py:1110-1132` pins 15 keys. A new `progress` key breaks it. No task edits the file. |
| C-005 | Blocking | No task creates an unknown row for an unread worktree with `progress` None. The hook at line 1429 skips four exits (borderline, 55). |
| C-006 | Blocking | The spec-run activity clause is in no task, so a brainstorm-only worktree is not active (REQ-1099001, 002). |
| C-007 | Medium | The guard at `test_render.py:2421-2447` is misdescribed as "registers". Passable through an allow-list edit or another route for the band. |
| C-008 | Medium | The pin test reaches 2 of 7 patterns. "Every" is an overclaim, and the check is passable. Scope inherited from the spec. |
| C-009 | Medium | The "because" in PLAN 97 is unsupported, since Check 11 cannot see `progress.py`. The named check itself is unaffected. |
| C-010 | Note | The memo has no stated carrier into `_read_worktree`, but a `Budget` field or a parameter fixes it. |
| C-011 | Drop | The template and gate bar a verification-only task, and no Launch contexts block exists. |
| C-012 | Blocking | Task 7's locator must read candidate packages. Task 8's allow-list allows bound-package reads only. |
| C-013 | Blocking | A ledger-only `parse_ledger(text)` cannot count an untouched task, so "open 2" cannot pass as declared. |
| C-014 | Medium | The time rules exist only in `merged-requirements.md:211`. Missing from the spec and the plan, and named by no acceptance item. |
| C-015 | Drop | A verbatim block would fail `quality-gates.md:30`. The block is already carried in `source.md`. |

Pairs to merge in the final report:
- C-004 with X-001, C-005 with X-002, C-003 with X-003, and C-015 with X-004. These are the same issue counted twice in the debate.
- C-005 with C-010: both concern how `read_progress_inputs` is reached from `_read_worktree`. Keep the Blocking grade for the hook half and a Note for the memo half.
- C-001 and C-002 are already merged across the cards. C-008 and C-013 are separate defects in the same task.

#### Shared assumptions

- **A-001: ACCEPT.** I opened PLAN lines 1-36, 38-61, 62-84, 84-97, 98-145, 145-165, 166-176, 208-251, 255-267 and the SPEC ranges 12-19, 136-193, 194-205, 295-314. The quotes and the code ranges (`probes.py:1402-1443`, `test_cli_contract.py:1106-1145`, `test_render.py:2418-2448`, `ledger.md:86-110`, Makefile 514-526) match. The package folder is untracked, so no earlier snapshot exists to diff against.
- **A-002: QUALIFY.** The spec's figure is accurate (my measure: about 22 KB per worktree with default separators). The conclusion that Task 9 cannot pass without step 2 holds for realistic ids and fails for short fixture ids. The missing step stands regardless, and in production the sweep file already exceeds 2 MiB at 100 worktrees.
- **A-004: QUALIFY.** The rule is right as a default, but the text has more branches. These are the line 119 "stated reason false or unsupported" branch, the line 122 Medium-to-Blocking lift, and the line 124 Broken plan check with its exclusions (absent check, check a wrong implementation could pass, expected value tied to an open spec choice). "Something named rests on it" decides Medium versus Note (line 120). Read literally, "correcting the text would change a named check" would make almost every wording fix Blocking, and C-003, C-007, C-009 and C-008 show why that is too broad.

Not verified: SPEC section 12, the full test table of `merged-requirements.md`, `reviewer-spec.md:39`, the "48 callers" count, any real sweep timing, and whether a Task 9 fixture with realistic ids would in fact fail (I computed it; I did not run a fixture).

## Round 2.5: Invariant Probe

Full table in `invariant-probe.md` (16 findings: 4 ADDRESSED, 12 UNADDRESSED = 3 HIGH, 7 MEDIUM, 2 LOW). Convergence is blocked by the invariant gate while INV-010, INV-011 and INV-016 are open; they are resolved in the refactor plan and re-checked after the merge.

## Scoring Matrix

Winner is the choice both advocates named in Round 2 (V1, V2, MERGE or NEITHER; for a shared assumption ACCEPT, REJECT or QUALIFY); confidence is the mean of the two; a split point is `unresolved` at 50%.

| Diff Point | Level | Winner | Agreement | Confidence | Evidence Summary |
|---|---|---|---|---|---|
| S-001 | L1 | unresolved | split | 50% | Variant 1 names its confirmed ids. The Variant 2 table omission is the orchestrator's doing (`card_note`). The "Drift 8" taxonomy on a pre-execution card is a form issue. (V1: MERGE; V2: V1) |
| S-002 | L2 | V1 | agreed | 64% | Per-finding grading matches grading text line 119. V2 blocked C-011 and C-015, which are invalid. V1 over-graded C-008. |
| S-003 | L1 | V1 | agreed | 62% | The role field allows only plan or spec (`~/.claude/skills/sc-reflect-protocol/refs/reviewer-spec.md` line 39; I confirmed the line exists but did not re-read its full text). The code citations are what let F1, F6 and F7 be checked. |
| C-001 | L3 | MERGE | agreed | 85% | SPEC 203-205; PLAN 90, 95, 158-159. Real entries average 85.9 bytes, so the package lists alone are about 2.02 MB for 100 worktrees. |
| C-002 | L2 | MERGE | agreed | 84% | SPEC 306 requires a recorded measured sweep inside 90 s. PLAN 153 and 161 time one function on a synthetic fixture with no pass line. |
| C-003 | L2 | MERGE | agreed | 59% | PLAN 45 against 90, SPEC 76. No named check fails. |
| C-004 | L3 | V1 | agreed | 84% | `test_cli_contract.py:1110-1132`; PLAN 111, 130, 158; precedent in lines 1126-1128. |
| C-005 | L3 | V1 | agreed | 55% | `probes.py:1411,1416,1421,1427` exit before 1429. PLAN 106 against 114. Early-return half only. |
| C-006 | L3 | V1 | agreed | 81% | SPEC 167 has the spec-run clause. PLAN 121 covers bound packages only, and Task 10 (lines 166-177) has no activity clause. |
| C-007 | L2 | V1 | agreed | 66% | `test_render.py:2421-2447`; PLAN 243 and 247-251; Medium. |
| C-008 | L2 | unresolved | split | 50% | `ledger.md:92,100` are the only markers. Existence is Variant 1's finding; the Blocking grade is Variant 2's. (V1: MERGE; V2: V2 on the grade (Medium); V1 on existence) |
| C-009 | L2 | V1 | agreed | 61% | Makefile 519-523. Check 11 cannot see `contracts/progress.py` constants. |
| C-010 | L2 | V1 | agreed | 60% | `_read_worktree(path, budget)` has no memo slot (`probes.py:1402`). Trivial fix. |
| C-011 | L2 | NEITHER | agreed | 74% | `quality-gates.md:22`; template says final verification is executor-owned; no Launch contexts block. |
| C-012 | L3 | V2 | agreed | 69% | SPEC 138 lists the locator reads. PLAN 137-143 allows only bound-package reads and fails any other path. |
| C-013 | L3 | V2 | agreed | 79% | PLAN 45, 50 and 60. A ledger-only parser cannot reach "open 2". |
| C-014 | L3 | V2 | agreed | 58% | The rules exist only in REQS 211. `source.md` has neither, and no plan task covers them. Inherited spec gap. |
| C-015 | L2 | NEITHER | agreed | 88% | Every REQ id is only on `Covers:` lines, and `quality-gates.md:30` bars any other line. |
| X-001 | L3 | V1 | agreed | 84% | Same evidence as C-004. |
| X-002 | L3 | V1 | agreed | 55% | Same evidence as C-005. The classification dispute stands. "Cannot pass alone" is dropped. |
| X-003 | L2 | MERGE | agreed | 59% | Same as C-003; Medium. |
| X-004 | L2 | V1 | agreed | 88% | Variant 2's fix would fail the plan gate. |
| A-001 | L2 | ACCEPT | agreed | 90% | Round 2 stances: V1 ACCEPT, V2 ACCEPT |
| A-002 | L3 | QUALIFY | agreed | 90% | Round 2 stances: V1 QUALIFY, V2 QUALIFY |
| A-004 | L2 | QUALIFY | agreed | 90% | Round 2 stances: V1 QUALIFY, V2 QUALIFY |

## Convergence Assessment

- Points resolved: 23 of 25
- Alignment: 92.0%
- Threshold: 80%
- Status: BLOCKED_BY_INVARIANTS (agreement and taxonomy gates pass; 3 HIGH UNADDRESSED invariants open until the refactor plan resolves them)
- Taxonomy coverage: L1 2 points, L2 13 points, L3 10 points; every level had every point answered by both advocates
- Unresolved points: S-001, C-008 (S-001 form of the cards; C-008 grade Blocking vs Medium, settled in the refactor plan)
- Generated: 2026-12-22T22:43:33Z


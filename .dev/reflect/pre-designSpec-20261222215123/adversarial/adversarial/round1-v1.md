## Position summary

Variant 1 (V1) found the plan defects that rest on code and tests. Its main findings checked out against the files, and it graded most of them correctly. Variant 2 (V2) found three real plan defects that V1 missed (C-012, C-013, C-014). Four of its eight blocking findings do not hold up: C-011 and C-015 are not plan defects, and C-003 and C-004 are over-downgraded or over-graded. The best result is V1's list plus V2's three real additions, with C-001 merged and C-011 and C-015 dropped.

## Steelman of Variant 2

V2's strongest form is a card that reads the plan as a contract with the spec and ignores what the code might do.

- **Gaps in the plan's own wording.** Three findings need no code reading.
  - Task 8's allow-list omits the locator reads that spec line 138 explicitly lists (C-012).
  - Task 2's "open 2" cannot come from a parser that only sees ledger text (C-013).
  - The reader time rules in `merged-requirements.md:211` appear in no task (C-014).
- **The best finding on size fit (C-001).** V2 adds a point V1 lacks. Task 9 requires every old key to stay unchanged (plan line 158: "only the new `progress` key differs"). Spec 4.6 step 2 shrinks the existing `worktrees[].packages`, so the plan's own check forbids a required fallback.
- **Careful on the conditional risk (C-004).** V2 declines to count the exact-key tests as a defect because it did not see the fixtures. Withholding an unproven finding is defensible.
- **No wasted blocking grades on "implementation obligations" (C-005).** V2 argues that Task 6 already names the unknown-worktree outcome, so the remaining work is for the implementer. This is a coherent line, and it matches the rule that a check which is absent does not by itself make a finding blocking.

## Strengths claimed (Variant 1)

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

## Weaknesses identified (Variant 2)

1. **F8 / C-015 asks for something the gate forbids.** A verbatim block on plan lines would put block ids on lines other than `Covers:` (`quality-gates.md:30`), failing the plan gate. The block is already carried unchanged by `source.md:394-402`.
2. **F3 / C-011 contradicts `quality-gates.md:22`.** It demands a final verification step the gate says belongs to the executor. It also uses spec WP8 (`source.md:312`), which that gate overrides.
3. **F4 / C-003 is over-graded.** `jsonschema` is a runtime dependency (`pyproject.toml:34-39`) and is already imported in `src/`. The fix is one sentence of wording in Task 2, and no named acceptance check changes.
4. **It drops C-004, the strongest code-level defect, on a conditional.** V2 read `test_cli_contract.py:1110-1143` itself and saw the pin. Yet the test drives the real `collect`, and Task 6 gives every worktree facts, so the "depends on fixtures" doubt is weak. It then contradicts its own warning ("a real compatibility risk") by not counting it.
5. **It rejects C-005 as an "implementation obligation" while conceding the facts.** Its Notes (line 26) admit the failed-worktree path returns before the insertion point. A plan whose stated insertion point makes its own check fail is a plan defect. Both of V2's own principles ("required behaviour" and "a check as written") point that way.
6. **Its coverage is code-blind.** It reports no finding on `_read_worktree`, the render guard, the ledger markers or the lint check. The "Drift: 8 | Regression: 0" taxonomy line also mislabels pre-execution plan findings with a post-execution taxonomy. The saved card omits its Deviations table (card_note), which cuts into inspectability (S-001).
7. **Blanket blocking weakens the signal (S-002).** Eight of eight blocking is not a grading. C-003 and the `make` and acceptance-block findings (C-011, C-015) are over-blocked, and these are the ones the gate rules contradict.

## Concessions

- V2 is right on C-012. Spec 4.1 item 4 (`source.md:138`) lists the locator read of "the first five lines of `P/source.md` for each to-do package" and the `return-contract.yaml` status check. Task 8's allow-list (plan lines 137-143) names the plan, `source.md`, `return-contract.yaml` and `progress.md` "of a bound package" only. The wrapped-`open` test (line 143) would fail on correct locator code. This is a Blocking (Decision) finding.
- V2 is right on C-013. Task 2's acceptance criterion (line 50, "two complete, one blocked, one untouched yields ... open 2") requires an untouched task to count as open. `parse_ledger(text)` sees only ledger text, and `total` comes from plan headings in Task 3 (spec 4.3 item 2).
- V2 is right on C-014 as a real gap, with weaker grading force. `merged-requirements.md:211` has the older-observation and 30-second-ahead rules, and `source.md:17` says that file wins. No plan task, and no line of `source.md`, covers them (my search for `30 s`, `older` and `ahead` found no hits). It is a spec gap the plan inherits, so a plan fix would be a new acceptance criterion.
- V2 sharpens C-001 with the old-key contradiction (Task 9 line 158).
- My own finding F3 (V1) overclaims one half. It says Task 6 "cannot pass on its own" because binding first appears in Task 7. Task 7's rule starts from the existing `_package_active(pkg, changed)`, so a Task 6 fixture can bind by changed path. Only the early-return half survives.
- My quantification in item 3 above depends on fixture row size. The plan says "about 235 packages" per worktree and fixes no id length. A fixture with short ids would pass Task 9 without step 2. The missing step is still a required behaviour absent from the plan. The "cannot pass" half is conditional, and I did not re-measure with the fixture's own rows.
- V1's F6 and F7 are possibly under-graded. F7's own category label is `unpassable-check`, yet it is marked non-blocking. Under the "Broken plan check" rule (`reflect-reviewer.md:124`), both could be Blocking (Decision).
- UNVERIFIED: `archive_workspace.py:44-67`, `source.md:241`, V1's "2 of 9" (I confirmed only 2 markers), and the "48 callers" count (the `to_json(` grep gives 38 in `tests/sweep`, but that is not the plan's count).

## Per-point positions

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

## Shared assumptions

- **A-001: QUALIFY.** I opened every plan and spec range both cards cite, except the lines marked UNVERIFIED above, and the quoted text matched. That includes V1's code ranges: `test_cli_contract.py:1110-1132`, `test_render.py:2421-2447`, `probes.py:1402-1443`, `report.py:1119-1142`, `ledger.md:92-104` and `Makefile:520-523`. I cannot show the files equal an earlier snapshot, because the package is untracked (`??` in git status) and has no baseline.
- **A-002: QUALIFY.** The spec figure holds on the newest real sweep file I measured (about 22.1 KB per worktree against the spec's 22.2 KB). That puts 100 worktrees over 2 MiB at real row sizes. The conclusion that Task 9's check cannot pass depends on the fixture's row size, which the plan leaves open. The missing step 2 stands either way.
- **A-004: QUALIFY.** The written rule (`reflect-reviewer.md:119-124`) matches Decision and Missing but also has a Safety branch. It adds a Broken-plan-check rule and an exclusion: "a check that is absent, a check a wrong implementation could pass, or an expected value that depends on a choice the spec leaves open". C-011 and part of C-014 rest on an absent check. A-004 as worded drops the Safety branch and the exclusion.

I did not run any tests and I changed no file. The runtime claims in V1's F1, F3 and F6 are read from the code, not executed. My size arithmetic uses only the newest sweep file, not the plan's fixture.

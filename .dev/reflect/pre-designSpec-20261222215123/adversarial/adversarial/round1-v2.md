## Position summary

Variant 2 is right on the findings only it raised: the Task 2 parser count that cannot be met (C-013), the locator reads against Task 8's allow-list (C-012), and the reader time rules (C-014). It is wrong to grade all eight findings blocking, and its acceptance-block finding (C-015) is invalid. Variant 1 is right on the code-level traps and on the dropped spec clause (C-006), but it under-grades one of its own findings. The best result keeps Variant 1's C-004 to C-010 and Variant 2's C-012 to C-014. It drops C-015 and downgrades C-011.

## Steelman of Variant 1

Variant 1 read the code the plan will actually run into, and its code claims hold up when opened.
- `tests/sweep/test_cli_contract.py:1110-1132` asserts `set(payload) == {15 keys}` and `len(payload) == 15`. `_misfits` (line 1091) also demands an exact key set at the root. No task in the plan names this file. A grep of the plan for `GOLDEN_V1` and `test_cli_contract` finds nothing.
- `tests/observe/test_render.py:2421-2447` fails when `_framed_ledger` reads any `view.<name>` outside a 15-name list. Task 15 says this test "registers" the function, which is wrong.
- `ledger.md` has exactly two `ledger-grammar-block` markers (lines 92 and 100).
- `Makefile:519-523` scans only `src/superclaude/cli/` for names owned by `contracts/__init__.py`.
- It found the dropped spec clause at `source.md:166-169`, "or a bound spec run whose four milestones are not all present". Task 7 (plan line 121) covers only a bound package, and Tasks 4 and 10 never add the clause.
- It grades with discipline. Five findings block and five do not. It does not fall into the acceptance-block trap, and it does not call a gate-assigned job a plan defect.

## Strengths claimed (Variant 2)

1. **C-013 (Task 2 count that cannot be met).** Plan line 45 declares `parse_ledger(text) -> LedgerFacts`. The acceptance bullet at line 50 expects "four tasks (two complete, one blocked, one untouched) yields complete 2, blocked 1, open 2". An untouched task has no ledger record. Total and `open = total - done` appear only in Task 3 (line 60), and task ids from plan headings appear only in Task 3. As declared, the parser cannot reach "open 2". This is an unpassable named check, and Variant 1 missed it.
2. **C-012 (locator versus read allow-list).** Task 7 (line 121) has the locator read `source.md` and `return-contract.yaml` of candidate to-do packages. Task 8 (line 137) allows reads only of "a bound package", and its wrapped-`open` test (line 143) fails on anything off the allow-list. Spec line 138 lists the locator read as an input, so the plan's allow-list is narrower than the spec's. Variant 1 missed this too.
3. **C-001, second half.** Task 9 (line 158) says "with progress facts only the new `progress` key differs". Spec 4.6 step 2 (source.md:203-205) shrinks the existing `worktrees[].packages`. So the plan forbids the fallback the spec requires. Variant 1 states only that no task builds step 2.
4. **C-014 (reader time rules).** `merged-requirements.md:211` says "an older `observedAt` than the last accepted one is not shown as newer" and "A clock more than 30 s ahead is an error". A grep of the plan folder finds neither rule. `source.md:17` says the requirements win where the two differ.
5. **C-003, I/O angle.** Variant 2 ties the jsonschema conflict to spec 3.1, "pure, no I/O" (source.md:76). Applying a schema file is I/O. Variant 1 treated it as an import-list nit only.
6. **Calibration.** It explicitly declined F-09 and F-13 and refined F-05, instead of confirming everything.

## Weaknesses identified (Variant 1)

1. **Its F7 (ledger pin covers 2 of 9 patterns, C-008) is under-graded.** Variant 1 labels it `unpassable-check` but sets `blocking:false`. Plan line 22 forbids changing `src/superclaude/skills/sc-implement-protocol/`, so the missing markers cannot be added. The Task 2 bullet at line 53 ("fails when one pattern drifts") therefore cannot hold for most patterns. Under rule 4 this blocks.
2. **F3 (C-005) overreaches on "cannot pass alone".**
   - `_package_active` already exists (spec line 163, `probes.py:1315-1319`), so Task 6's conflict and unread-worktree acceptance bullets are testable without Task 7.
   - Task 6 line 114 states the unknown-worktree outcome in so many words.
   - The real gap is only that the insertion point at line 1429 skips the four early returns at `probes.py:1411, 1416, 1421, 1427`, so this is an implementation hint, not missing coverage.
3. **The "48 callers" claim is unverified.** Variant 1 calls the number a file count of an unscoped search. My grep of `to_json` across `tests/` found 44 files with 240 occurrences, which fits neither "48" nor Variant 1's description. The charge is UNVERIFIED. Its core point, that the CLI contract test pins the key set, stands anyway.
4. **It has no coverage of `merged-requirements.md` or the plan's tail.** It missed C-011 to C-014 entirely, and it never says whether F-08 holds.
5. **It leaves the jsonschema contradiction (C-003) at MINOR.** It misses the "no I/O" point.

## Concessions

- **C-004 and X-001: Variant 1 wins.** Variant 2's own notes say "real compatibility risk" and then decline to count it as "conditional". The second contract test builds a package in worktree `wt-a` (`test_cli_contract.py:1139`). A worktree with such a package gets progress facts, so a new root key breaks the exact-key checks at lines 1115-1132 and 1091. A plan that promises "pass unchanged" needs the fix named, and Variant 2 should have counted it.
- **C-006, C-007, C-008, C-009, C-010: Variant 1 wins on existence.** I opened the lines and the claims are true. C-006 is the most serious. Variant 2 raised none of them.
- **C-015 and X-004: Variant 2 is wrong.** `quality-gates.md:30` says "no block ID appears on any other plan line". Plan line 261 carries `REQ-1099005` only on a `Covers:` line. Pasting the acceptance block into the plan would break the gate. The spec's own "carry unchanged" (source.md:392) is met by the snapshot plus the `Covers:` mechanism. Variant 2's recommended fix would make the plan fail its gate.
- **C-011 is over-graded.** `quality-gates.md:22` says "Final verification belongs to the executor: no status field, no checkbox, no verification-only task". WP8 has no files, so it cannot become a task. A fix would put `make test` or a fixture screen check into an existing task's acceptance bullets. That makes it a non-blocking note.
- **C-003 is arguable.** `jsonschema` is a runtime dependency (`pyproject.toml:39`, inside `dependencies` at line 34), and no acceptance bullet breaks. Blocking is defensible only as a self-contradicting plan sentence.
- **C-014's grade depends on A-003.** The time rule lives in the requirements file, not in `source.md`.
- **S-001: the "Adherence summary: Drift 8" line is misplaced.** Drift and the other categories belong to post-execution review, so this is out of place in a pre-execution card.

## Per-point positions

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

## Shared assumptions

- **A-001: ACCEPT.** I opened the cited plan lines (45, 90, 106-121, 137, 153-161, 255-268) and the spec lines (17, 76, 138, 166-169, 203-205, 297, 306, 312, 392-402), and the quotes match. The code cites I opened also match: `test_cli_contract.py:1110-1132`, `test_render.py:2421-2447`, `ledger.md:92-104`, `Makefile:519-523`, `probes.py:1402-1443`. One risk is that the plan folder is untracked and a later fix pass could shift its lines.
- **A-002: ACCEPT.** I measured the live `/home/coder/workspaces/IronClaude/.dev/sweeps/latest.json`, which is 1,209,821 bytes. It has 30 worktrees, and the `worktrees` key is 624,099 bytes compact or 667,184 with default separators. Scaled to 100 that is about 2.08 to 2.22 MB, against a 2 MiB cap of 2,097,152. The `rows` key adds another 480,089 bytes that do not scale with worktree count. So the conclusion holds. Task 9's fixture picks its own entry sizes, but realistic ones give the same result.
- **A-004: QUALIFY.** The rule is right as a default, but three additions are needed. A check that cannot pass as written (C-008, C-013) counts as one the fix would change. A finding whose fix would break the plan's own gate (C-015) is invalid. And a MINOR finding is never blocking, per `reviewer-spec.md` line 39.

Not checked: `report.py:1070-1142`, the 48-caller count, and which model each card actually ran on. I did not run any test or sweep.

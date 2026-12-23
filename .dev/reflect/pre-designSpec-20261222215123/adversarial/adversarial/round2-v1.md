## Rebuttals to the Variant 2 advocate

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

## Updated assessment of Variant 2

- Variant 2 is better than my Round 1 steelman credited on plan-internal consistency. C-013 is a clean unpassable check, which I now confirm by my own reading (item 8 under New evidence). C-012 is a real conflict between the Task 8 safety allow-list and the locator reads SPEC line 138 lists.
- Its blanket "all eight Blocking" is still wrong. C-011 and C-015 are not defects. C-003 and C-014 are Medium. Nothing in the saved card grades findings one by one.
- It under-counted C-004 and C-005. Its Notes line 27 admits the exact-key test is "a real compatibility risk" and then does not count it. Its own Notes line 26 admits the failed-worktree early return.
- It did not check any code outside one test file. It raised nothing on C-006, C-007, C-008, C-009 or C-010.
- The Variant 2 advocate's Round 1 already concedes C-004, C-011, C-015, and the existence of C-006 to C-010. The only live disputes left are the grades of C-005, C-008, C-003 and C-014, and the open questions below.
- Net: the right result is the union of both cards' real findings with Variant 1's grading discipline. Variant 1 gets the Blocking grade right on 4 of the 7 findings I now grade Blocking. Variant 2 gets 4 of 7 and blocks four more that are not blocking.

## New evidence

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

## Concessions

- C-008 is Blocking, not non-blocking (rebuttal 1).
- The "cannot pass alone" and Task 7 coupling half of C-005 is withdrawn (rebuttal 2).
- The "file count of an unscoped name search" description of the 48 callers is withdrawn (rebuttal 3).
- C-012 and C-013 are real plan defects that Variant 1 missed, and both are Blocking.
- C-014 is a real gap, but Medium and mostly an inherited spec gap.
- C-003 is Medium, not MINOR.
- C-009 moves from MINOR to Medium, because its rationale is false and not only unchecked.
- C-001 can fail on the size check only with realistic entry sizes. That half is conditional on the fixture. The missing behaviour (spec step 2) stands regardless. Task 9 (PLAN line 158) also forbids changing old keys, which the fallback needs.
- S-001: Variant 2's saved card omits its Deviations table because of the orchestrator's `card_note`, so that cannot be held against Variant 2. Its "Drift 8" line on a pre-execution card is still misplaced.

## Per-point positions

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

## Final grade proposal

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

## Shared assumptions

- **A-001: ACCEPT.** I re-read the PLAN ranges 22, 45-54, 106-121, 137-143, 153-161, 166-177, 243 and 255-267. I also re-read the SPEC ranges 17, 76, 100-104, 127, 138, 163-169, 203-205, 306-312 and 392-402. All quotes match, and so do the code ranges `probes.py:1270-1319, 1402-1443`, `test_cli_contract.py:1105-1145`, `test_render.py:2421-2447`, `ledger.md` and `Makefile:515-526`. The package is untracked, so there is no baseline to diff against. I cannot show the files equal an earlier snapshot.
- **A-002: QUALIFY.** The spec's 22 KB per worktree matches the live file. For 100 worktrees the `worktrees` part is about 2.1 to 2.2 MB, of which the package lists are about 2.02 MB at realistic entry size. That makes the "Task 9 cannot pass" conclusion hold for realistic fixtures and fail for fixtures with entries under about 57 bytes. The PLAN leaves the entry size open, so the conclusion is conditional while the missing step stays.
- **A-004: QUALIFY.** The written rule (grading text 119-124) also has a Safety branch. Line 122 adds a Medium to Blocking lift: following the text as written passes a named check while a stated behaviour is absent. Line 124 adds the Broken plan check, with an exclusion for a check that is absent, a check a wrong implementation could pass, and an expected value that depends on an open spec choice. A-004 as worded drops all of this. It also drops the rule that a defect of form only is a Note.

Not checked: whole-suite test behaviour, whole REQS test table, and any real sweep timing. The C-005 grade is a close call, as marked above.

# Round 2 rebuttal: advocate for variant 1 (reviewer 1)

## Updated assessment

Paths: PLAN = /home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md. SPEC = source.md in the same folder. Code and tests under /home/coder/workspaces/worktrees/IronClaude/issue-821/.

I re-read the plan, the spec and the code for the four open points. Two of my Round 1 positions move.

- X-001 moves from Note to Medium. In Round 1 I said the plan names `_warnings_of` and that helper takes `lines`, so the check is fine. That does not settle it: the helper takes a list, and neither the plan nor the spec says which list. The dominant idiom in the repo reads the audit file, and on this path the audit file is empty whatever the code does (details in (a)).
- AG-2 and A-001 stay at Medium (my Round 1 grade), but I now name the exact text to add, and I found that the plan carries the spec's clean-baseline rule nowhere except by a loose pointer in Task 6.
- U-004 stays DROP, with stronger evidence: the repo pins the lazy import, so a wrong patch target fails loudly.
- AG-1 stays Blocking (Decision). I state the rule for it and the one argument against it that I think is fair.

Two Tier 1 or card-adjacent items are not defects (see (e)): the `Start state:` line in Task 4 is a workflow-gate requirement, and Task 3's pin list is complete.

## Answers to (a) to (e)

### (a) X-001: grade Medium

What the plan and spec say. PLAN:88 lists `_warnings_of` among the helpers for the cycle tests. PLAN:95 says the failed-save test "keeps the old bytes, ends with `state_dir_unwritable` and logs no warning". PLAN:91 and PLAN:78 name `audit.jsonl` as the place to look for the warning on the success path. SPEC section 3.3 says only "the warning precedes the cycle line" because `_conclude` writes `self.lines` then the cycle line. SPEC section 6 (row "Save fails before the file replace") says "no warning". SPEC section 7.2 (the failed-save row) says "patch `write_prepared_bytes` to raise". SPEC section 7.1 lists `_warnings_of`. Nowhere does the plan or spec say which list the failed-save test reads.

What `_warnings_of` takes (tests/issue_watch/test_cycle.py:9585-9586): `_warnings_of(lines, reason)` filters a list of line dicts. It is a filter, not a reader. The one existing use (test_cycle.py:9667-9668) is `lines = _lines_of(tmp_state, res)` then `_warnings_of(lines, ...)`. `_lines_of` (test_cycle.py:3096-3101) reads `audit.jsonl`, filters by cycle id, and asserts `lines == list(res.lines)`.

What the failed-save path does (src/superclaude/cli/issue_watch/cycle.py:2218-2221, 2235): `_conclude` builds `lines = (*self.lines, cycle)`, and when `stop_reason == "state_dir_unwritable"` it raises `OSError` before any append. So `audit.jsonl` is empty. `res.lines` still carries every line in `self.lines`, including a warning added too early.

Consequences for the test author.
1. The dominant idiom `_warnings_of(_lines_of(tmp_state, res), ...)` raises AssertionError on this path (empty audit file against a non-empty `res.lines`), so the author must pick another source.
2. `_warnings_of(_audit_lines(tmp_state), "store_size_limit") == []` passes whether the warning code sits before or after `save`. It cannot fail on the defect the criterion exists to catch (spec invariant I7, "written after `save` returns").
3. `_warnings_of(res.lines, ...)` is the only form that can fail. The closest existing failed-save test (test_cycle.py:5910-5925) asserts both `_audit_lines(tmp_state) == []` and `res.lines[-1]["exit"] == 6`, so a copier of that test gets a vacuous warning check unless they add a `res.lines` check.

So this is not "no demonstrated broken check" as I wrote in Round 1. It is a criterion with a negative observable whose natural read location cannot fail, in the one test that pins I7 on the failure path. The code is still right if the implementer follows Task 4's body ("only after `save` returns", PLAN:73), so no behaviour is at risk; the risk is a test that proves nothing.

Rule I would accept: grade Medium when an acceptance criterion states a negative ("logs no warning") whose natural read location cannot fail on the defect it targets and neither plan nor spec names the right location; grade Note when the right location is the only natural one. Fix text: in PLAN:95 add "checked on `res.lines` (`_warnings_of(res.lines, "store_size_limit") == []`), because `audit.jsonl` is empty on this path".

### (b) U-004: DROP

Nothing in PLAN:95 ("patch `write_prepared_bytes` to raise") sends an implementer to the wrong module or exception type.

- Module: `record.py:450` imports `write_prepared_bytes` inside `save`. tests/issue_watch/test_record.py:694 asserts `not hasattr(record, "write_prepared_bytes")  # no module-level binding`, and tests/issue_watch/test_module_boundaries.py:344-390 pins the lazy import. So an implementer who patches `record.write_prepared_bytes` gets an AttributeError from `monkeypatch.setattr` at once, not a silent pass. The precedent patches `atomic` at test_record.py:704-714 (`monkeypatch.setattr(atomic, "write_prepared_bytes", boom)` with `boom` raising `OSError`); test_record.py:640-647, 686-693 and 2060-2067 do the same. The `atomic` import is `from superclaude.cli.swarm import atomic` (test_record.py:37).
- Error type: PLAN:95 says the cycle "ends with `state_dir_unwritable`". Only `OSError` reaches that stop (`_commit` catches only `OSError`, cycle.py:2147-2148). Any other type escapes, and the test fails on its own first assertion.
- Alternative: `FailingStore` is at tests/issue_watch/conftest.py:194 (variant 2 cited test_cycle.py:5930; that anchor is wrong). It raises `OSError` by default before anything is written (conftest.py:197-201). Either route meets PLAN:95.
- One extra check I made: a blanket patch on `atomic.write_prepared_bytes` would also hit an earlier save in a cycle with a launch. The test in PLAN:95 is a store over the limit with nothing launched, so the commit save is the only save (the migration save at cycle.py:1272 runs only on a lower schema version). No trap.

Rule: drop a point whose wrong implementation fails loudly in the same task and whose right implementation has a pinned precedent in the repo.

### (c) AG-2 and A-001: grade Medium

Given fact (1), the remedy cannot be a new task, so the defect is a missing carry in existing tasks. The grade is Medium for three reasons.

1. The format assigns final verification to the executor (quality-gates.md:22; 00_mdtm_template_simple_task.md:18). A plan with no final-gate task conforms to the format.
2. The executor is not blind to the gate. After each task `/sc:implement` detects and runs `make lint`, `ruff`, `make test` and `uv run pytest` as extras, scoped to the task where it can (sc-implement-protocol/SKILL.md:178-190); for managed packages the final review is "not advisory and never skipped" (SKILL.md:198) and judges the whole result against the spec. Extras are advisory only: "Extra `fail` does not change the spec verdict", but "if the AC required those tests, that is `missing`" (SKILL.md:190-192). That last clause is the lever: an acceptance line that names a passing run makes a red run gate-relevant.
3. The correction adds acceptance text and one Constraint line. It changes no decision and no named code form.

What is in the plan today (grep over the whole plan for `origin/integration`, `make lint`, `make test`, `ruff`, `lint`, `clean`, `baseline`, `identically`: no hit). The only run commands are PLAN:35 (Task 1), PLAN:63 (Task 3) and PLAN:79 (Task 4). Tasks 2, 5 and 6 add 22 tests plus the discover test with no run line. The one pointer to spec section 7 is Task 6's "See `./source.md` sections 5 and 7" (PLAN:103). Section 7 does contain 7.3 Gates, but the pointer is attached to the test list of Task 6 and says nothing about running anything, so I do not count it as a carry. Source.md:197's rule "a failure that remains must be shown to fail identically on a clean copy of `origin/integration`" is therefore carried nowhere in the plan.

Text a corrected plan adds (no REQ ids, so the `Covers:` gate is untouched, and no new task):

- Constraints, one line after PLAN:23: "Gates: the combined suites `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test`, must pass before the work is called done; a failure that remains must be shown to fail identically on a clean copy of `origin/integration` (`./source.md` section 7.3)."
- Task 2 acceptance, one bullet: "`uv run pytest tests/issue_watch/test_record.py -q` passes."
- Task 5 acceptance, one bullet: "`uv run pytest tests/issue_watch/test_cycle.py -q` passes with the six new tests."
- Task 6 acceptance, one bullet (Task 6 is the last code task; Tasks 7 and 8 change documents and an artifact only): "`uv run pytest tests/issue_watch tests/issue_pipeline -v`, `make lint` and `make test` pass, or each remaining failure is shown to fail identically on a clean copy of `origin/integration`."

Tasks 7 and 8 need no run line. The grade stays Medium, not Blocking, because the spec's rule is partly met by extras and by the managed-package final review, and because adding the lines costs nothing and moves no decision. If the merged verdict prefers Blocking because the spec states the gate three times (source.md:197, 208, 219), I would not fight it hard, but I would not accept the Tier 1 remedy of a Task 9.

### (d) AG-1: Blocking (Decision)

Facts I re-read. cycle.py:2164 is `self.doc = record.prune_consumed_log(doc, now)`; the local `doc` is not rebound. PLAN:73 says to call `doc, removed, size = record.trim_store(doc, keep, now)`, assign `self.doc = doc`, then save. When the store is at or below the limit `trim_store` returns the same object (SPEC:63), so on every ordinary saving cycle `self.doc` is overwritten by the unpruned document. The test at tests/issue_watch/test_cycle.py:4989-5001 seeds `consumed_log=(edge, kept)`, runs a cycle, and asserts `(kept,)`. It fails. PLAN:79 ("the existing cycle tests still pass: `uv run pytest tests/issue_watch/test_cycle.py -q`") cannot be met by the literal text at PLAN:73. SPEC:73 has the same form.

The argument for Medium is fair: PLAN:79 would catch the slip deterministically, in the same task, with a named test and a named command, and the phrase "directly after `record.prune_consumed_log`" can be read as "on its result". By catchability alone this is cheaper than AG-2, where new tests are not required to run.

I still hold Blocking (Decision), for this rule: grade by the plan text, not by whether a later gate would catch it. Blocking (Decision) applies when a named code form in the plan is false against the code it names, and the same false form sits in the source that the executor is told to follow ("as `./source.md` section 3.3 specifies", PLAN:73). Catchability sets the cost of leaving it (one failed attempt and a fix pass), not the grade of the text. `/sc:implement` refuses a plan with blockers precisely so a known-false instruction is not sent to a retry ladder. The fix is one sentence in two files: PLAN:73 and SPEC:70-73 say "assign the prune result to `doc` first (`doc = record.prune_consumed_log(doc, now)`), then `doc, removed, size = record.trim_store(doc, keep, now)`, then `self.doc = doc`". If the merged verdict grades by residual risk after the plan's own gates, Medium is the consistent answer, and then AG-2 should not be graded above Medium either.

### (e) Items either card or Tier 1 got wrong

Verified, not yet in the table: see "New evidence".

## New evidence

1. The `_lines_of` helper asserts `audit lines == res.lines` (test_cycle.py:3096-3101). On the failed-save path this assertion cannot hold, so the repo's standard way to feed `_warnings_of` breaks there. This is why PLAN:95 needs to name the observable (see (a)).
2. The lazy import of `write_prepared_bytes` is pinned twice: test_record.py:694 and test_module_boundaries.py:344-390. Task 1's refactor of `FileStore.save` must keep the import inside `save`; Task 1's own run line (PLAN:35, includes test_record.py) catches a mistake. Not a defect, and it closes U-004.
3. Task 4's `- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cycle.py:1605-1692` (PLAN:80) is not an oddity. quality-gates.md:32(a) requires a `Start state:` bullet on a task that changes a rule an agent reads or a launch path, with only two opt-outs, and PLAN:80 uses the second one verbatim. Nobody should flag it.
4. Task 3's pin list is complete as far as the repo shows. `approvers_stale` appears in audit.py:126, cycle.py:1183 and 1203 (a comment and the emit site), test_audit.py (lines 9, 121, 204, 967-1020), test_cycle.py:1219 and 9668, and docs/designs/issue-watcher-setup.md. Every one of those has a counterpart in Tasks 3, 5 or 7. The count 79 appears in tests/issue_watch only at test_audit.py:42, 259, 260, 263 (the other hits in test_cycle.py are unrelated discovery counts). No test under tests/docs reads the reason table or FU-11 or T-rows (grep of tests/docs/test_watcher_*.py found none), so Task 7 breaks no doc test.
5. Variant 2's U-003 (the name `test_reasons_pin_79_names__ac14_fr020_nfr006` at test_audit.py:258 keeps "79") is true and stays a Note. The plan edits the four lines that pin the number and no test pins the name.
6. The Tier 1 card's Task 9 remedy is wrong twice: a verification-only task is barred (00_mdtm_template_simple_task.md:18, quality-gates.md:22), and the one exception in quality-gates.md:22 is a final task that runs the shipped command unchanged in a named start state and writes only under `./artifacts/`; `make lint` and `make test` are not the shipped command.
7. Residual disagreement I do not resolve: whether the executor's per-task extras (SKILL.md:178-190) count as carrying SPEC:197. I read them as partial (they run, but advisory, and without the clean-baseline comparison). I did not verify the surrounding run's launch rules that diff-analysis A-001 mentions; I make no claim about them.
8. A-003 (the spec has the same false form) is accepted: SPEC:70-73 must be repaired with PLAN:73, or a regeneration copies it again.

## Final per-point table

| point | winner | grade | one-line evidence |
|---|---|---|---|
| X-001 failed-save check names no observable | V2 on grade, V1 on mechanism | Medium (moved from my Note) | PLAN:95 names none; `_lines_of` (test_cycle.py:3096-3101) fails on this path; `audit.jsonl` empty either way (cycle.py:2220-2221); only `res.lines` (cycle.py:2235) can fail; fix text: name `res.lines` in PLAN:95 |
| U-004 patch target and error type | V1 | DROP | record.py:450 lazy import pinned by test_record.py:694 and test_module_boundaries.py:344-390; precedent test_record.py:704-714; wrong target fails loudly; FailingStore is conftest.py:194 |
| AG-2 final gate not carried | TIE (both overgraded) | Medium | no `make lint`, `make test`, `origin/integration` or `clean` text in the plan (whole-plan grep); run lines only at PLAN:35, 63, 79; remedy is a Constraint line plus run bullets in Tasks 2, 5, 6, not a new task (quality-gates.md:22) |
| A-001 final lint and test must be in the plan | QUALIFY | Medium | same as AG-2; executor extras are advisory unless the acceptance line requires the run (SKILL.md:190-192); clean-baseline rule of source.md:197 is carried nowhere |
| AG-1 Task 4 drops the pruned document | TIE | Blocking (Decision) | cycle.py:2164 vs PLAN:73; test_cycle.py:4989-5001 fails; the same form is at SPEC:73; held on text-correctness, Medium if the verdict grades by residual risk |
| A-002 grade follows the consequence of the correction | ACCEPT with the Medium caveat above | Blocking (Decision) | as AG-1 |
| A-003 spec carries the same form | ACCEPT | repair SPEC:70-73 with PLAN:73 | source.md:70-73 |
| Task 4 `Start state:` line (PLAN:80) | none | no defect | quality-gates.md:32(a) opt-out text used verbatim |
| X-002 in-flight cap | V1 | Note, drop is also defensible | unchanged from Round 1 (dispatch.py:101, 236; SPEC:140; PLAN:19) |
| U-001 Task 8 checks miss the one-line and no-close-word rule | V2 | Medium | unchanged (PLAN:131 vs PLAN:134-136) |
| U-002 second follow-up not named | V2 | Medium | unchanged (SPEC:203 vs PLAN:131, 136) |
| C-001 and AG-3 Task 8 `Covers` line | V1 | no defect | quality-gates.md:30; PLAN:129 is the only line with REQ-821002 and 821003 |
| Tier 1 F-09 Task 9 gate task | V1 | reject | 00_mdtm_template_simple_task.md:18; quality-gates.md:22 |

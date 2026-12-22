# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2 (Round 1 parallel statements, Round 2 sequential rebuttals), plus Round 2.5 invariant probe (see invariant-probe.md)
- Convergence achieved: 100% (17 of 17 diff points agreed after Round 2; 15 of 17 = 88.2% after Round 1)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (variant 1 = reviewer 1, variant 2 = reviewer 2; both advocates ran as sonnet-class agents)

## Round 1: Advocate Statements

#### Round 1 advocate statement: variant 1 (reviewer 1)

Paths: PLAN = /home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md. SPEC = source.md in the same folder (real line numbers). Code under /home/coder/workspaces/worktrees/IronClaude/issue-821/ (src/superclaude/cli/issue_watch/, tests/issue_watch/).

### Position summary

Variant 1 is right on the one defect that clearly changes the plan (Task 4 drops the pruned document) and right to reject Tier 1 findings F-02, F-05 to F-09 as stated; variant 2 stayed silent on F-05 to F-08. Variant 2 found two things variant 1 missed that stand as Medium (Task 8 checks do not test the one-line and no-close-word rule; Task 8 names only one of the spec's two follow-ups). Both cards are wrong in the same direction on the final-verification finding (Blocking Missing) and on the `Covers:` tag, because the workflow's own rules forbid a verification-only task and require the `Covers:` line; I lower my own Blocking on the first to Medium.

### Steelman of variant 2

Variant 2 is the stricter, test-minded read. Its best points:

- R2-F3: the Task 8 body (PLAN:131) says the issue is named on exactly one line and that none of close, fix, resolve (and their forms) appears. The acceptance lines (PLAN:134-136) only check that the file "holds the `Refs` line, the verbatim sentence and the three limits". A body with `Fixes #821` plus a `Refs` line passes. That matters because a closing keyword would close issue 821 although two of its three criteria are not delivered (SPEC:201). I checked PLAN:134: it holds none of exactly, one, Fixes or close. Variant 2 is right.
- R2-F4: SPEC:203 names two follow-ups (a durable completion record, and per-issue audit lines if the owner wants them). PLAN:131 and PLAN:136 name only the first. Right.
- R2-F1 is right that the acceptance lines of Tasks 2, 5, 6, 7 and 8 have no run command (only Tasks 1, 3 and 4 have one: PLAN:35, 63, 79), and that SPEC:197 and SPEC:208 name `make lint`, `make test` and the combined suites. Both Makefile targets exist (Makefile:13-15 `test:` runs `uv run pytest`; Makefile:48-50 `lint:` runs `lint-architecture` then `uv run ruff check .`).
- R2-F5 is a fair point: on the failed-save path `_conclude` raises before any `audit.jsonl` append (cycle.py:2220-2221), so a check on the audit file alone cannot see a wrongly placed warning, and PLAN:95 does not say which observable proves "no warning".
- R2-F8 (the test name still says 79: tests/issue_watch/test_audit.py:258) is true.
- Its "checked and sound" list verified many pinned numbers, and it flagged its own unverified item honestly.

### Strengths of variant 1 (with evidence)

- R1-F1 is the one finding that changes code. cycle.py:2164 reads `self.doc = record.prune_consumed_log(doc, now)`; the local `doc` stays the pre-prune document. PLAN:73 says to call `doc, removed, size = record.trim_store(doc, keep, now)` and assign `self.doc = doc`. Followed literally, that overwrites the pruned document with the unpruned one. The existing test `test_a_saving_cycle_prunes_the_consumed_log__design_7_5` (tests/issue_watch/test_cycle.py:4989-5001) seeds `consumed_log=(edge, kept)` and asserts `(kept,)` after a saving cycle; it would fail. So PLAN:79 "the existing cycle tests still pass" cannot be met as written. The same wording sits in SPEC:73 (SPEC:70 says "keeps its steps"). Variant 1 cited all four anchors.
- Variant 1 ruled on all nine Tier 1 findings; variant 2 on five. Its rejections hold:
  - F-09 / X-002: no in-flight cap exists in the watcher code. In issue_watch the only hits for "in-flight" are a comment (audit.py:202) and `_OPEN_STATES = ("pending", "launched", "unknown")` at dispatch.py:101, used at dispatch.py:236 with `e.pending_at is not None`. A `failed` entry is not in `_OPEN_STATES` at all, and variant 1's own cited condition (non-null `pending_at`) also excludes every removable entry (PLAN:20: `pending_at` null). The spec already answers the watch-out for coordinator readers (SPEC:140: they read claimed, pending, launched and unknown only; none is removable), and PLAN:19 lists "no in-flight cap" as out of scope. A grep of docs/designs for "in-flight" finds nothing.
  - F-02 / X-001: the cycle returns `lines=lines` even when it writes no audit file (cycle.py:2235). The plan names the helper `_warnings_of` for its cycle tests (PLAN:88); that helper takes `lines` (tests/issue_watch/test_cycle.py:9585: `def _warnings_of(lines, reason)`), not the audit file. The closest existing failed-save test already checks both `_audit_lines(tmp_state) == []` and `res.lines[-1]["exit"] == 6` (test_cycle.py:5923-5925). Nothing says the new check will read only `audit.jsonl`.
  - F-05: the byte-exact builder is defined in Task 2 and reused in Task 5 (PLAN:43, 88). Nothing forbids an import; test_cycle.py already uses package-relative imports (`from .conftest import`, test_cycle.py:33 and 59).
  - F-07 and F-08: the spec asks for three document rows (SPEC:96-98) and chose no `status` key (PLAN:19); neither is an omission in the plan.
- R1-F3 was graded Note and the reviewer saw that Task 8's own text says the two items are not delivered (PLAN:135). See Concessions: the real situation is even more favourable to variant 1.

### Weaknesses of variant 2 (with evidence)

- R2-F6 (Medium, "no `Covers:` reader found"): it searched only the implement protocol. The reader is the workflow's own quality gate: src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:30 requires that, when the source has a criteria block, every `REQ-` ID of that block appears on a `Covers:` line inside a `## Task N:` body, and no block ID on any other plan line. The criteria block (SPEC:224-229) holds REQ-821001, 821002 and 821003. By grep, lines 41, 71, 86, 101 of the plan carry 821001 and line 129 carries 002 and 003 and nowhere else. Remove the tag from Task 8 and the plan fails its own gate. So this is not a Medium defect; it is the form the gate demands, and Task 8's body says the two items are not delivered.
- R2-F1 (Blocking, Missing): the remedy implied (a task that runs the gates) is barred by the template. src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:18: "No separate 'verify X' tasks; put the check in that task's acceptance criteria. Final whole-plan verification and archiving are executor-owned: no status field, checkbox, or verification-only task." quality-gates.md:22 says the same. The executor also runs lint and tests as extras (src/superclaude/skills/sc-implement-protocol/SKILL.md:184-186). The real gap is smaller: no acceptance line of Tasks 2, 5, 6, 7, 8 names a run command, and nothing carries the SPEC:197 rule "a failure that remains must be shown to fail identically on a clean origin/integration". That is a Medium (add acceptance bullets or one Constraint line), not a Blocking Missing of something the format forbids as a task.
- R2-F5 (Medium): overgraded. The plan names `_warnings_of(lines, ...)` (PLAN:88; test_cycle.py:9585) and the sibling test checks `res.lines`. The failure needs an implementer to choose the audit file alone, against the plan's own helper.
- R2-F7 (Medium): no in-flight cap exists, and no removable entry is in a counted state (dispatch.py:101, 236). Variant 2 itself says nothing breaks now.
- R2-F4 (Blocking): overgraded. A one-sentence omission in a draft file; nothing named rests on it. Medium.
- R2-F3 (Blocking, Decision): overgraded. The task body already states the rule (PLAN:131); the acceptance lines under-test it. Adding a bullet adds a check; it does not change a named decision or an acceptance line that cannot be met. Medium. It is not Safety-class either: following the task text produces a correct body.
- R2-F9: the "FailingStore at test_cycle.py:5930" anchor is wrong; the class is at tests/issue_watch/conftest.py:194. The patch-target point is true, but the repo already has the pattern: tests/issue_watch/test_record.py:704-714 sets `atomic.write_prepared_bytes` to a function raising `OSError` and checks the old file survives. No defect in the plan.
- R2-F10: its author marked it unverified. I computed serialized sizes with the helper's field set (indent 2, sorted keys, ASCII): a claimed-like entry is about 648 bytes, an eligible `failed` entry about 577. With 1,200 claimed plus 50 of each of the 5 other protected kinds PLAN:46 names (pending, launched, unknown, abandoned, tombstone), that is about 939,600 bytes, under the limit; with the 600 eligible entries (about 346,200) the store is about 1.29 MB before the trim, above it. Only at nine kinds does it reach about 1.07 MB. This is my estimate from a sample entry, not a run of the test; the point is that the claim is not shown, and a mis-sized store would fail loudly in the executor's run, not silently.

### Concessions

- Variant 2 is right on R2-F3 and R2-F4 (as Medium); variant 1 missed both. It is also right on R2-F8 (a Note) and that PLAN:95 does not name which observable proves "no warning"; that is a clarity Note, not a demonstrated broken check, and variant 1 itself said naming it "would improve clarity".
- My own R1-F2 Blocking (Missing) was too high. I had not seen the template rule at 00_mdtm_template_simple_task.md:18 and quality-gates.md:22. The honest grade is Medium, and the remedy is a Constraint line or acceptance bullets, not a new task.
- R1-F3: I called it a coverage-label error. It is not even that: PLAN:129 is what quality-gates.md:30 requires. Grade: no defect (at most Note); this also removes variant 2's Medium.
- On Task 4 (R1-F1 / R2-F2) the words "directly after `record.prune_consumed_log`" could be read by a careful implementer as "use the pruned doc", which is why the calibrator leaned Medium. I still keep Blocking (Decision): PLAN:79 cannot be met if PLAN:73 is followed literally, and the grading rule treats that as Decision-class.
- Variant 1 did not check Task 8's acceptance lines against the exactly-one-line rule, and did not rule on the second follow-up.

### Per-point table

| point | winner | final grade you would put in the merged verdict | evidence |
|---|---|---|---|
| S-001 card form | TIE | Note (form only, no content effect) | Two forms of the same findings; V2 spec lines are offset by 43 and the orchestrator already corrected them (variant-2-original.md:42) |
| S-002 nine Tier 1 findings adjudicated vs five | V1 | Note (coverage of the review, not a plan defect); V1 rulings on F-05 to F-08 hold (see C-002 to C-005) | V1 card lists F-01 to F-09 (variant-1-original.md:27-35); V2 card has no ruling on F-05 to F-08 (variant-2-original.md:31-38) |
| C-001 Task 8 `Covers` tag grade | V1 | No defect; at most Note. The tag is required by the workflow gate | quality-gates.md:30 (every criteria REQ id on a `Covers:` line in a task body, nowhere else); PLAN:129 is the only line with REQ-821002 and 821003 (grep); PLAN:135 says the two are not delivered |
| C-002 shared test helper (F-05) | V1 | Drop (not a defect) | PLAN:43 and 88; no rule forbids an import; test_cycle.py:33 and 59 use package-relative imports |
| C-003 FU-11 punctuation (F-06) | V1 | Note | PLAN:118 vs SPEC:97 differ only in comma versus colon; SPEC:97 and PLAN:118 carry the same meaning; no proof a table cell is lost |
| C-004 state diagram unchanged (F-07) | V1 | Drop; at most Note | docs/designs/issue-watcher.md:469-487 diagram (it does draw the reset removal arrow at 486, so a T-16 arrow would be consistent, but the spec chose three row changes); SPEC:96-98; PLAN:123 |
| C-005 where the warning shows (F-08) | V1 | Drop | PLAN:19 no `status` key; SPEC:160 repeated warning chosen on purpose |
| X-001 failed-save check (F-02, R2-F5) | V1 | Note (the plan does not name the observable; no demonstrated broken check) | cycle.py:2220-2221 and 2235 (both true); PLAN:88 names `_warnings_of`, which takes `lines` (test_cycle.py:9585); test_cycle.py:5923-5925 checks `res.lines` beside the audit file |
| X-002 in-flight cap watch-out (F-09, R2-F7) | V1 | Note (drop is also defensible) | no in-flight cap in code; dispatch.py:101 `_OPEN_STATES` has no `failed`; dispatch.py:236 needs non-null `pending_at`; SPEC:140 covers coordinator readers; PLAN:19 lists no in-flight cap as out of scope |
| U-001 Task 8 checks miss the one-line and no-close-word rule (R2-F3) | V2 | INCLUDE as Medium (not Blocking: the task body states the rule at PLAN:131; only the check is weak) | PLAN:131 vs PLAN:134-136 (no "exactly", "one" or "Fixes" in the acceptance lines); SPEC:201 |
| U-002 second follow-up missing in Task 8 (R2-F4) | V2 | INCLUDE as Medium (one sentence; nothing named rests on it) | SPEC:203 names two follow-ups; PLAN:131 and 136 name one |
| U-003 test name keeps 79 (R2-F8) | V2 | INCLUDE as Note | tests/issue_watch/test_audit.py:258 vs the lines the plan edits (42, 259, 260, 263) at PLAN:58 |
| U-004 patch target for `write_prepared_bytes` (R2-F9) | V1 | DROP (precedent exists; V2 anchor for FailingStore is wrong: conftest.py:194, not test_cycle.py:5930) | record.py:450 lazy import; test_record.py:704-714 already patches `atomic.write_prepared_bytes` to raise `OSError` |
| U-005 mixed-store size tight (R2-F10) | V1 | DROP (unverified by its author; a mis-sized store fails loudly in the executor run) | my estimate: claimed entry about 648 bytes, failed about 577; 5 other kinds gives about 939,600 under the limit; only 9 kinds goes over (about 1.07 MB); PLAN:46 names 5 other kinds |
| A-001 a final lint and full-test task must be inside the plan | QUALIFY | QUALIFY: the final run is executor-owned and a verification-only task is barred; the real gap is no run command in the acceptance lines of Tasks 2, 5, 6, 7, 8 and no carry of the clean-baseline rule; grade Medium, not Blocking | 00_mdtm_template_simple_task.md:18; quality-gates.md:22; sc-implement-protocol/SKILL.md:184-190 (lint and tests run as extras, advisory); Makefile:13-15 and 48-50; SPEC:197 and 208 |
| A-002 grade follows the consequence of the correction, not the failure cost | ACCEPT | ACCEPT: Task 4 stays Blocking (Decision) because PLAN:79 cannot be met as PLAN:73 is written; note the ambiguity of "directly after" | cycle.py:2151, 2164; test_cycle.py:4989-5001; PLAN:73 and 79 |
| A-003 the defect also sits in the spec, so the repair must reach source.md | ACCEPT | ACCEPT: the merged verdict should name SPEC:70 to 73 as needing the same fix, so a regenerate does not copy it again | SPEC:70-73 (read); cycle.py:2164 |
| AG-1 Task 4 drops the pruned document | TIE | Blocking (Decision) | both cards; cycle.py:2164; PLAN:73; test_cycle.py:4989-5001 |
| AG-2 no task runs the final gates | TIE (both overgraded) | Medium (acceptance bullets or one Constraint line; no new task) | 00_mdtm_template_simple_task.md:18; quality-gates.md:22; SPEC:197, 208; PLAN:35, 63, 79 are the only run commands |
| AG-3 Task 8 `Covers` label | TIE (both over-read it) | No defect (gate-required); drop or Note | quality-gates.md:30; PLAN:129 |

#### Round 1 statement: advocate for variant 2 (reviewer 2)

Base paths used below (all under /home/coder/workspaces/worktrees/IronClaude/issue-821):
- PLAN = .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md
- SPEC = .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md (real line numbers; variant 2's `SPEC:n` is n minus 43, and I checked that its quotes match at the corrected lines)
- CODE = src/superclaude/cli/issue_watch/ ; TESTS = tests/issue_watch/ ; SKILLS = /home/coder/.claude/skills/

### Position summary

Variant 2's two shared Blockings (Task 4 drops the pruned document; no task carries the spec's final lint and full-test gate) are true, and its two unique Task 8 findings (acceptance lines do not test the one-line and no-close-word rule; the second follow-up is not named) are true but are Medium, not Blocking: the required text sits in the Task 8 body, only the acceptance bullets and one sentence are short. Variant 1 is right on the grades of C-001 and X-002 and on the four Tier 1 rulings variant 2 skipped; variant 2 is right on X-001 (the failed-save check names no observable), U-001 and U-002. Four of variant 2's own items should be dropped or downgraded (R2-F6, R2-F7, R2-F10, and R2-F3 and R2-F4 from Blocking to Medium).

### Steelman of variant 1

Variant 1 is the more disciplined card. It makes two findings, both Blocking, both exactly right and both cited to the line. R1-F1: `CODE/cycle.py:2164` assigns the prune result to `self.doc`, not to the local `doc`, so plan line 73 (`trim_store(doc, ...)` then `self.doc = doc`) overwrites the pruned log with the unpruned one; the existing test at `TESTS/test_cycle.py:4989-5001` (it seeds `consumed_log=(edge, kept)` and asserts `(kept,)`) then fails. I re-read all three places and the mechanism holds. R1-F2: the spec's gate (`SPEC:197`, `:208`) is absent.

Then it keeps the card clean. It rules on all nine Tier 1 findings, not five, and each rejection has a reason that survives checking: F-07 (the 7.3 state diagram) and F-08 (no `status` key) are spec decisions, and the plan follows the spec (REQ-W13-021 at `.dev/brainstorms/20261222-063952-w13-dispatch-store-size-bound/merged-requirements.md:178`); F-09 is refuted from `CODE/dispatch.py:236` (`e.state in _OPEN_STATES and e.pending_at is not None`), and every removable entry has `pending_at` null by clause 2 of `trim_eligible`; F-05 asks for a defect that is only a missing import choice. It grades the `Covers` tag as a Note and does not ask for any code change. It says plainly what it did not run. Its F-02 rejection is a fair caution: no test exists yet, and `res.lines` can in fact detect a misplaced warning (`CODE/cycle.py:2218`, `:2235`). A reviewer who files fewer, true, well-graded findings is more useful to the merge than one who files more with several over-grades, and variant 1's calibration score (0.83 against 0.76) says the same.

### Strengths of variant 2 (with evidence)

1. R2-F1 names the gap precisely. Tasks 2, 5, 6, 7 and 8 have no run command (PLAN:37-52, 82-110, 114-136: I found none), so the 22 new tests of Tasks 2, 5 and 6 in `test_record.py` and `test_cycle.py`, plus the new test in `tests/issue_pipeline/test_discover.py`, are never required to run. The last `uv run pytest` line in the plan is PLAN:79, in Task 4, before Task 5 and Task 6 add any test. Both Makefile targets exist (`/home/coder/workspaces/worktrees/IronClaude/issue-821/Makefile:13-15` `test: uv run pytest`; `:48-50` `lint: lint-architecture` then `uv run ruff check .`). The spec names the gate three times (SPEC:197, 208, 219; the effort table budgets 1.0 hour for it) and adds a rule that a surviving failure must be shown to fail the same on a clean `origin/integration`. Variant 1 says the same thing in one line and does not name which tasks have no run command.
2. R2-F2 gives the consequence, not only the slip. `trim_store` returns the same object at or below the limit (SPEC:63), so on a small store the saved document is the unpruned one. That is what makes `test_a_saving_cycle_prunes_the_consumed_log__design_7_5` fail, and it happens on every ordinary saving cycle, not only over the limit. Variant 2 also reports that the spec has the same wording (section 3.3 step 2); variant 1 leaves that to its calibrator.
3. R2-F5 (X-001): in the failed-save path `_conclude` raises at `CODE/cycle.py:2220-2221` before it appends anything, so `audit.jsonl` is empty whether the warning code sits before or after `save`. Only `res.lines` (`cycle.py:2218`, `:2235`) carries `self.lines`. The sibling test at `TESTS/test_cycle.py:5910-5925` asserts both `_audit_lines(tmp_state) == []` (vacuous for placement) and `res.lines[-1]["exit"] == 6`. PLAN:95 says "logs no warning" and names neither.
4. R2-F3 and R2-F4 are real gaps variant 1 did not see: PLAN:134 asks only that the file "holds the `Refs` line, the verbatim sentence and the three limits", while the body text at PLAN:131 requires exactly one line naming the issue and none of nine words; SPEC:203 names two follow-ups and PLAN:131 and :136 name one.
5. Its "Checked and sound" list carries line checks that hold. I re-checked: `FileStore.save` at `CODE/record.py:448-456` with the import inside `save` at `:450`; the 79 pins at `TESTS/test_audit.py:259, 260, 263`; the `except OSError` at `CODE/cycle.py:2147`.

### Weaknesses of variant 1 (with evidence)

1. It skips the exact tasks that lack a run command. R1-F2 says "no task requires the combined suites" but does not say that Tasks 2, 5 and 6 add their tests with no run line at all, which is the sharper form of the defect.
2. It misses U-001 and U-002 (Task 8 acceptance and the second follow-up), and misses that PLAN:95 does not name its observable (X-001). Its own rejection of F-02 concedes that naming the observable "would improve clarity" (variant-1 card, line 28), and its calibrator says a Note would be safer (card line 52). That is a partial concession of variant 2's point.
3. Its reason for rejecting F-02, "no test implementation exists yet to prove the claimed broken check", applies to every acceptance line of a pre-execution review. The review exists to judge whether the line, as written, pins what the spec requires. The spec requirement is I7: the warning is "written after `save` returns" (SPEC:132).
4. R1-F3 asks, by implication, for the `Covers` label to be corrected. That would break the workflow gate: `SKILLS/sc-workflow-protocol/refs/quality-gates.md:30` requires every `REQ-` id of the criteria block to appear on a `Covers:` line inside a task body. REQ-821002 and REQ-821003 have no other home. The label is gate-driven, not a plan error; variant 1 graded it Note for a different reason, but even a Note misdirects the fix. (Variant 2's R2-F6 has the same flaw and is worse: it says it found no reader of `Covers:`, and the workflow gate is the reader.)
5. Its "Checked and sound" bullet says the plan includes "coordinator-reader checks" without noting that no test covers the `dispatch.py` reader. This is minor and I do not press it, because the reader cannot see a removable entry (see X-002).

### Concessions

- C-001 and R2-F6: variant 1 wins. The `Covers` tag is required by `quality-gates.md:30`; variant 2's claim that nothing depends on it is wrong, and its Medium (coverage counts overstate delivery) should be dropped to Note.
- X-002 and R2-F7: variant 1 wins. The spec already answers the watch-out at SPEC:140 ("Coordinator readers (`discover.py:396-403`, `dispatch.py:231-238`) read `claimed`, `pending`, `launched` and `unknown` only; none is removable"). The only code that counts entries is `CODE/dispatch.py:229-238` (`_opened_this_sweep`), and it needs `pending_at` not null; `trim_eligible` clause 2 (SPEC:60) requires `pending_at` null. I found no in-flight cap anywhere in `src/superclaude/cli/issue_watch/` (a grep for in_flight, inflight and in-flight over `src/superclaude/cli` returned only `eval/` and `observe/` hits). PLAN:19 states "no in-flight cap". Variant 2 itself said nothing breaks now.
- R2-F10 (U-005): dropped. I computed entry sizes with the `entry_raw` and `failed_entry_raw` shapes at `TESTS/test_record.py:88-130`: about 587 bytes for a protected entry and 533 for a failed one. With 1,200 claimed plus 50 each of 4, 5 or 9 protected kinds plus 600 eligible, the pre-trim size is 1.14 to 1.29 MB (above the limit) and the post-trim size is 0.82 to 0.97 MB (below). Even at variant 2's own 620 bytes, 9 kinds give about 1.02 MB, under 1,048,576. The test is not tight. (My numbers are an estimate: I did not build a `claimed` entry, which may add a few bytes.)
- R2-F3 (U-001) and R2-F4 (U-002) are over-graded Blocking. R2-F3: the required text is in the task body (PLAN:131), the acceptance line can be met as written, and a body that follows the task text cannot contain `Fixes`; the defect is that the acceptance bullets do not test a property the task states, so Medium. R2-F4: SPEC:203 is a delivery note, not a REQ (REQ-W13-021 forbids building per-issue audit lines), and the omission is one sentence, so Medium.
- R2-F9 (U-004): its citation is wrong. `FailingStore` is defined at `TESTS/conftest.py:194`, not at `test_cycle.py:5930`. The technical point stands (the import is inside `save` at `record.py:450`, so the patch target is `superclaude.cli.swarm.atomic`, and `_commit` catches only `OSError`, `cycle.py:2147`), as a Note.
- S-002: variant 1 ruled on all nine Tier 1 findings and variant 2 on five. Of the four variant 2 skipped (F-05, F-06, F-07, F-08), I find variant 1's rulings correct (see the C-002 to C-005 rows).
- C-003: variant 1 is right that the FU-11 difference is punctuation: PLAN:118 has "partly built by issue 821, launch-free" and SPEC:97 has "partly built by issue 821: launch-free". Neither says which cell of the three-cell row at `docs/designs/issue-watcher.md:905` the text replaces; that is a shared ambiguity, a Note, and I could not show it loses the trigger cell.
- A-002 and the grade of AG-1: the calibrator's doubt (variant 2's Blocking Decision "probably overgraded") is answered in the A-002 row; I hold Blocking.

### Per-point table

| point | winner | final grade you would put in the merged verdict | evidence |
|---|---|---|---|
| S-001 card form and citation offset | TIE | No finding (Note at most) | Variant 2's `SPEC:n` is n minus 43 and its own orchestrator note says so; I checked SPEC:208, 203, 201, 197, 226 and the quotes match. Variant 1 uses absolute paths. Form only. |
| S-002 adjudication of the nine Tier 1 findings | V1 | Note (process); the merge records F-05 to F-08 with variant 1's rulings | Variant 2 ruled on 5 of 9. For F-05, F-06, F-07, F-08 I find variant 1's rulings correct: see the C-002 to C-005 rows. |
| C-001 Covers tag on Task 8 | V1 | Note, and do not ask for the label to be removed | PLAN:129 `Covers: REQ-821002, REQ-821003`; `/home/coder/.claude/skills/sc-workflow-protocol/refs/quality-gates.md:30` requires every criteria REQ id on a `Covers:` line in a task body; PLAN:135 says they are not delivered. Variant 2's Medium (nothing reads the tag) is wrong because the workflow gate reads it. |
| C-002 shared byte-exact helper (T1 F-05) | V1 | Note | PLAN:43 puts the helper in `tests/issue_watch/test_record.py`; PLAN:88 has `test_cycle.py` reuse it. Tests in this folder import only from `.conftest` (a grep of `from .` and `from tests` imports found no `from .test_...` import), so there is no precedent, but nothing forbids an import or a move to `conftest.py`. An implementer can resolve it; not a defect that stops the task. |
| C-003 FU-11 text (T1 F-06) | V1 | Note | PLAN:118 comma against SPEC:97 colon. Meaning equal. Which cell of the row at `docs/designs/issue-watcher.md:905` is replaced is unclear in both spec and plan; no evidence the trigger cell is lost. |
| C-004 state diagram unchanged (T1 F-07) | V1 | DROP (Note at most) | SPEC:94-98 lists exactly three document changes; PLAN:123 says "No other line of either document changes". The diagram at `docs/designs/issue-watcher.md:469-488` shows only `reset` removing entries, so it will be incomplete, but the spec chose that and the plan follows it. |
| C-005 where the warning is seen (T1 F-08) | V1 | DROP | SPEC:160 (warning volume, no throttle) and REQ-W13-021 (merged-requirements.md:178) forbid a `status` key; PLAN:118 adds the setup-document row. Spec decision. |
| X-001 failed-save check can tell placement | TIE (V2 right on the mechanism, V1 right that it is not categorical) | Medium: name `res.lines` as the observable in PLAN:95 | `CODE/cycle.py:2220-2221` raises before any append, so `audit.jsonl` stays empty either way; `cycle.py:2218` and `:2235` put `self.lines` in `res.lines`; the sibling test `TESTS/test_cycle.py:5923-5925` checks both. PLAN:95 "logs no warning" names neither, so a check on `audit.jsonl` alone passes vacuously. Variant 1 concedes naming it would help. A Note is defensible if the merge treats an unnamed observable as wording. |
| X-002 in-flight cap watch-out | V1 | Note at most (no change to the plan needed; optionally one sentence pointing to SPEC:140) | SPEC:140 already answers it and cites `dispatch.py:231-238`; `CODE/dispatch.py:236` counts only entries with `pending_at` not None; SPEC:60 makes every removable entry `pending_at` null; no in-flight cap exists in `issue_watch/`. Variant 2 itself said nothing breaks now. |
| U-001 Task 8 acceptance does not test the one-line and no-close-word rule | INCLUDE | Medium (down from variant 2's Blocking) | PLAN:131 states the rule; PLAN:134-136 test only the `Refs` line, the sentence and the three limits; SPEC:201 says "exactly one line ... never `Fixes`". The acceptance lines can be met as written and the requirement is carried in the task body, so it is not a Decision or Missing finding. The risk is real (a closing keyword would close issue 821 although two of its three criteria are not delivered), so it stays in. |
| U-002 second follow-up (per-issue audit lines) not named | INCLUDE | Medium (down from Blocking) | SPEC:203 names two follow-ups; PLAN:131 and :136 name one. It is a delivery note, not a REQ (REQ-W13-021 forbids building per-issue audit lines). One sentence fixes it. |
| U-003 stale test name with 79 | INCLUDE | Note | `TESTS/test_audit.py:258` `def test_reasons_pin_79_names__ac14_fr020_nfr006` while the plan edits lines 42, 259, 260, 263 (PLAN:58). I read lines 258-263. A wrong label on a true statement. |
| U-004 patch target and error type for the failed-save test | INCLUDE | Note, with the citation corrected | `CODE/record.py:450` imports `write_prepared_bytes` inside `save`, so the patch must target `superclaude.cli.swarm.atomic`; `CODE/cycle.py:2147` catches only `OSError`. `FailingStore` is at `TESTS/conftest.py:194` (not `test_cycle.py:5930`) and raises before anything is written, so it is a ready alternative. |
| U-005 mixed-store test may be tight | DROP | DROP | My size estimate: about 587 bytes per protected entry, 533 per failed entry; 4, 5 or 9 protected kinds all give a post-trim size of 0.82 to 0.97 MB and a pre-trim size above 1.14 MB. Not tight even at variant 2's own 620 bytes. |
| A-001 final lint and full-test task must be in the plan although launch rules and `/sc:implement` may run them | QUALIFY | Blocking (Missing) stands, but the cure is a run line in the acceptance of the last tasks, not a new task | `quality-gates.md:22` says final verification belongs to the executor and bars a verification-only task, so the fix cannot be a new task. The executor's lint and test runs (`/home/coder/.claude/skills/sc-implement-protocol/SKILL.md:178-190`) are "Extras (after verdict, never the gate)", cheapest scoped command, and a fail "does not change the spec verdict", so they do not carry SPEC:197's combined suites or its clean `origin/integration` comparison. Tasks 2, 5, 6, 7 and 8 have no run line. This is the weakest of the shared Blockings: a strict reading of "deliverable" would make it Medium. I did not verify the launch rules the assumption mentions. |
| A-002 grade follows the consequence of correcting the text, not the cost of the failure | ACCEPT | Blocking (Decision) | That is the grading rule. Correcting PLAN:73 and SPEC:73 changes the named code form (`doc` must be the pruned document), and PLAN:79 ("the existing cycle tests still pass") cannot be met by the literal text because `trim_store` returns the same object on a small store (SPEC:63) and `TESTS/test_cycle.py:4989-5001` then fails. An acceptance line that cannot be met as written is Decision-class; that Task 4's own check would catch the slip does not make the text right. Reading "directly after `prune_consumed_log`" as "on its result" is possible, which is why it is a plan ambiguity, but the text names `doc`. |
| A-003 defect also in the spec, so repairing the plan alone lets a regenerate copy it | ACCEPT | Blocking (Decision), with the fix required in both PLAN:73 and SPEC:70-73 | SPEC:70 "keeps its steps and adds three lines"; SPEC:73 `doc, removed, size = record.trim_store(doc, keep, now)`; PLAN:73 says "as `./source.md` section 3.3 specifies" and repeats the same code form. |
| AG-1 Task 4 drops the pruned document | TIE (both Blocking) | Blocking (Decision) | `CODE/cycle.py:2164` `self.doc = record.prune_consumed_log(doc, now)` leaves local `doc` unpruned; PLAN:73 then passes `doc` and assigns `self.doc = doc`; `TESTS/test_cycle.py:4989-5001`. I re-read all three. Fix: assign the prune result to `doc` before the trim, in plan and spec. |
| AG-2 final gate missing | TIE (both Blocking) | Blocking (Missing), with the A-001 qualification on remedy form | SPEC:197, 208, 219; Makefile:13-15 and 48-50; no run line in Tasks 2, 5, 6, 7, 8. |
| AG-3 Task 8 Covers label | V1 on grade | Note (see C-001) | `quality-gates.md:30` makes the line mandatory; PLAN:135 already says the two items are not delivered. |

### Round 1 tally (per-point tracking)

Source: `round1-advocate-1.md`, `round1-advocate-2.md`. A point is AGREED when both advocates name the same winner or stance (2 of 2). Grades are tracked beside the stance; a grade difference on an agreed stance is listed under "Open grades".

| Point | Level | Advocate 1 | Advocate 2 | Status |
|-------|-------|------------|------------|--------|
| S-001 | L1 | TIE | TIE | AGREED: TIE |
| S-002 | L2 | V1 | V1 | AGREED: V1 |
| C-001 | L1 | V1 (no defect: gate-required) | V1 (Note, keep the label) | AGREED: V1 |
| C-002 | L2 | V1 (drop) | V1 (Note) | AGREED: V1 |
| C-003 | L1 | V1 (Note) | V1 (Note) | AGREED: V1 |
| C-004 | L2 | V1 (drop) | V1 (drop) | AGREED: V1 |
| C-005 | L2 | V1 (drop) | V1 (drop) | AGREED: V1 |
| X-001 | L3 | V1 (Note) | TIE (Medium) | UNRESOLVED (grade Note against Medium) |
| X-002 | L3 | V1 (Note) | V1 (Note at most) | AGREED: V1 |
| U-001 | L3 | INCLUDE Medium | INCLUDE Medium | AGREED |
| U-002 | L2 | INCLUDE Medium | INCLUDE Medium | AGREED |
| U-003 | L3 | INCLUDE Note | INCLUDE Note | AGREED |
| U-004 | L3 | DROP | INCLUDE Note | UNRESOLVED |
| U-005 | L3 | DROP | DROP | AGREED |
| A-001 | L2 | QUALIFY | QUALIFY | AGREED: QUALIFY (grade open, see below) |
| A-002 | L3 | ACCEPT | ACCEPT | AGREED |
| A-003 | L3 | ACCEPT | ACCEPT | AGREED |

Agreed: 15 of 17 = 88.2 percent. Threshold 0.80. Taxonomy coverage: L1 (S-001, C-001, C-003), L2 (S-002, C-002, C-004, C-005, U-002, A-001) and L3 (X-001, X-002, U-001, U-003, U-004, U-005, A-002, A-003) all covered.

#### Open grades on agreed or shared items (Round 2 must settle)

- AG-1 (Task 4 drops the pruned document): both advocates keep Blocking (Decision); the calibrator of card 2 leaned Medium.
- AG-2 (final gate absent): advocate 1 Medium, advocate 2 Blocking (Missing) "with the cure as a run line, not a new task".
- X-001: Note against Medium.

#### Facts both advocates established that change the Tier 1 and card findings

1. `quality-gates.md` (schema-min) requires every `REQ-` id of the criteria block on a `Covers:` line in a task body; the template bars a verification-only task. So Task 8's `Covers: REQ-821002, REQ-821003` is required (the Tier 1 F-04 and both cards' Covers findings are not defects, orchestrator checked `quality-gates.md` and `00_mdtm_template_simple_task.md:18`), and the Tier 1 recommendation "add a Task 9 that runs the gates" is not allowed by the plan format.
2. No in-flight cap exists in `src/superclaude/cli/issue_watch/`; `dispatch.py:236` belongs to `_opened_this_sweep`.
3. `FailingStore` is defined at `tests/issue_watch/conftest.py:194` (card 2 cited `test_cycle.py:5930`); `tests/issue_watch/test_record.py:704-714` already patches `atomic.write_prepared_bytes`.
4. Task 8's acceptance lines (plan `:134-136`) do not test the one-line issue rule or the banned words; the body (`:131`) states them.
5. The mixed-store size is not tight (both advocates estimated 0.82 to 0.97 MB after the trim, 1.14 to 1.29 MB before it).

## Round 2: Rebuttals

#### Round 2 rebuttal: advocate for variant 1 (reviewer 1)

### Updated assessment

Paths: PLAN = /home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md. SPEC = source.md in the same folder. Code and tests under /home/coder/workspaces/worktrees/IronClaude/issue-821/.

I re-read the plan, the spec and the code for the four open points. Two of my Round 1 positions move.

- X-001 moves from Note to Medium. In Round 1 I said the plan names `_warnings_of` and that helper takes `lines`, so the check is fine. That does not settle it: the helper takes a list, and neither the plan nor the spec says which list. The dominant idiom in the repo reads the audit file, and on this path the audit file is empty whatever the code does (details in (a)).
- AG-2 and A-001 stay at Medium (my Round 1 grade), but I now name the exact text to add, and I found that the plan carries the spec's clean-baseline rule nowhere except by a loose pointer in Task 6.
- U-004 stays DROP, with stronger evidence: the repo pins the lazy import, so a wrong patch target fails loudly.
- AG-1 stays Blocking (Decision). I state the rule for it and the one argument against it that I think is fair.

Two Tier 1 or card-adjacent items are not defects (see (e)): the `Start state:` line in Task 4 is a workflow-gate requirement, and Task 3's pin list is complete.

### Answers to (a) to (e)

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

### New evidence

1. The `_lines_of` helper asserts `audit lines == res.lines` (test_cycle.py:3096-3101). On the failed-save path this assertion cannot hold, so the repo's standard way to feed `_warnings_of` breaks there. This is why PLAN:95 needs to name the observable (see (a)).
2. The lazy import of `write_prepared_bytes` is pinned twice: test_record.py:694 and test_module_boundaries.py:344-390. Task 1's refactor of `FileStore.save` must keep the import inside `save`; Task 1's own run line (PLAN:35, includes test_record.py) catches a mistake. Not a defect, and it closes U-004.
3. Task 4's `- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cycle.py:1605-1692` (PLAN:80) is not an oddity. quality-gates.md:32(a) requires a `Start state:` bullet on a task that changes a rule an agent reads or a launch path, with only two opt-outs, and PLAN:80 uses the second one verbatim. Nobody should flag it.
4. Task 3's pin list is complete as far as the repo shows. `approvers_stale` appears in audit.py:126, cycle.py:1183 and 1203 (a comment and the emit site), test_audit.py (lines 9, 121, 204, 967-1020), test_cycle.py:1219 and 9668, and docs/designs/issue-watcher-setup.md. Every one of those has a counterpart in Tasks 3, 5 or 7. The count 79 appears in tests/issue_watch only at test_audit.py:42, 259, 260, 263 (the other hits in test_cycle.py are unrelated discovery counts). No test under tests/docs reads the reason table or FU-11 or T-rows (grep of tests/docs/test_watcher_*.py found none), so Task 7 breaks no doc test.
5. Variant 2's U-003 (the name `test_reasons_pin_79_names__ac14_fr020_nfr006` at test_audit.py:258 keeps "79") is true and stays a Note. The plan edits the four lines that pin the number and no test pins the name.
6. The Tier 1 card's Task 9 remedy is wrong twice: a verification-only task is barred (00_mdtm_template_simple_task.md:18, quality-gates.md:22), and the one exception in quality-gates.md:22 is a final task that runs the shipped command unchanged in a named start state and writes only under `./artifacts/`; `make lint` and `make test` are not the shipped command.
7. Residual disagreement I do not resolve: whether the executor's per-task extras (SKILL.md:178-190) count as carrying SPEC:197. I read them as partial (they run, but advisory, and without the clean-baseline comparison). I did not verify the surrounding run's launch rules that diff-analysis A-001 mentions; I make no claim about them.
8. A-003 (the spec has the same false form) is accepted: SPEC:70-73 must be repaired with PLAN:73, or a regeneration copies it again.

### Final per-point table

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

#### Round 2 rebuttal: advocate for variant 2 (reviewer 2)

### Updated assessment

Paths: PLAN = /home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md. SPEC = source.md in the same folder. Code and tests under /home/coder/workspaces/worktrees/IronClaude/issue-821/.

I re-read the plan, the spec, the code and the two skill files the other advocate cites, and I checked each new claim in round2-rebuttal-1.md that bears on a grade. Most hold. Two do not hold in full (the final review judging "against the spec", and Task 4's `Start state:` line being gate-required), and one placement in the other advocate's corrective text is wrong (the full-suite bullet belongs on Task 7, not Task 6).

Where I move:
- AG-2 and A-001 move from Blocking (Missing) to Medium. A new task is barred, the cure is one Constraint line plus run bullets, no decision or code form changes, and the executor already runs the same commands as extras. I do not keep Blocking.
- U-004 moves from Note to DROP. A wrong patch target or error type fails loudly in the same task, and the repo has a pinned precedent.
- X-001 stays Medium (the other advocate moved up to it from Note).

Where I hold: AG-1 stays Blocking (Decision). The plan names a code form that is false against the code it names, and the spec the plan tells the executor to follow carries the same false form. I do not adopt the other advocate's conditional ("Medium if the verdict grades by residual risk"): that is not the rule I would apply, and I explain why in the Final grades section.

One finding I add that changes the corrective text for AG-2: the managed final review reads the plan and its Constraints, not `source.md`. So a gate that lives only in the spec has no mandatory enforcement path. That does not raise the grade (the cure is still a line of text) but it fixes where the text must go: into `## Constraints` and into the acceptance bullets of the tasks.

### Verification of the other rebuttal

Verdict per claim: HOLDS, HOLDS WITH A CAVEAT, or DOES NOT HOLD. I read each line myself in this worktree; I ran no test.

1. test_record.py:694 pins that `record` has no module-level `write_prepared_bytes`: HOLDS. Line 694 is `assert not hasattr(record, "write_prepared_bytes")  # no module-level binding`. So `monkeypatch.setattr(record, "write_prepared_bytes", ...)` raises AttributeError at once (pytest's default `raising=True`; that is pytest behaviour, I did not run it). The precedent at test_record.py:704-714 patches `atomic.write_prepared_bytes` with a function that raises `OSError`.
2. test_module_boundaries.py:344-390 pins the lazy import: HOLDS WITH A CAVEAT. The file bans a module-level `from ...atomic import write_prepared_bytes` in `record` (rows at 348-350 of its list of violating snippets) and accepts the same import inside `def save` (the clean rows near 386-392). So it pins "no module-level import", which is the same constraint seen from the other side. The range 344-390 is approximate.
3. `_lines_of` at test_cycle.py:3096-3101 asserts audit lines equal `res.lines`: HOLDS. Line 3099 is `assert lines == list(res.lines)`, after filtering the audit file by cycle id.
4. `_warnings_of(lines, reason)` takes a list, and the one existing use (test_cycle.py:9667-9668) feeds it `_lines_of(...)`: HOLDS. Correction to the wording only: it is the only use of `_warnings_of` in the file, not a "dominant idiom". The conclusion stands because `_lines_of` is the standard reader of cycle lines in that file.
5. On the failed-save path `_conclude` raises before any append, so `audit.jsonl` is empty and `res.lines` still holds `self.lines` (cycle.py:2220-2221 and 2235): HOLDS. `_commit` catches only `OSError` (cycle.py:2147-2148): HOLDS. So `_lines_of` raises AssertionError there (empty audit file against a non-empty `res.lines`), and `_audit_lines(...) == []` passes whether the warning code sits before or after `save`. Only `res.lines` can fail. The closest existing test (test_cycle.py:5910-5925) checks both.
6. `FailingStore` is at tests/issue_watch/conftest.py:194 and raises `OSError` by default before anything is written: HOLDS (conftest.py:194-201). The card 2 anchor test_cycle.py:5930 is wrong, as already recorded.
7. SKILL.md:190-192, "Extra `fail` does not change the spec verdict" and "if the AC required those tests, that is `missing`": HOLDS (~/.claude/skills/sc-implement-protocol/SKILL.md:190 and 192). Caveat the other advocate omits: line 192 applies to red tests whose traceback includes the task's own files and only if the AC required those tests; the extras are scoped to the task where possible (line 188) and are "after verdict, never the gate" (line 178). So they carry the new-test runs partly and the full lint and full-suite runs hardly at all.
8. SKILL.md:198, managed final review "not advisory and never skipped": HOLDS. The follow-on claim that it "judges the whole result against the spec": DOES NOT HOLD. The managed FINAL gets the full plan, the full ledger, the delivery files and the plan's `## Constraints`, and it judges "WHAT against the plan" (~/.claude/skills/sc-implement-protocol/refs/qa.md line 311; refs/managed-workspace.md line 55). `source.md` is not among its inputs. It returns `issues` when an AC is unmet or "a plan `## Constraints` item is violated". Effect: a gate that sits only in `source.md` section 7.3 is enforced by nothing mandatory; a Constraints line and acceptance bullets in the plan would be.
9. The plan carries the clean-baseline rule of source.md:197 nowhere: HOLDS. The plan has no text for `origin/integration`, `identically`, `baseline`, `clean copy`, `make lint`, `make test`, `ruff` or `Gates`. The only run commands are PLAN:35, 63 and 79. Task 6's "See `./source.md` sections 5 and 7" (PLAN:103) points at a section that contains 7.3 but sits on a test list and tells nobody to run anything; I agree it is not a carry.
10. Task 4's `Start state:` line (PLAN:80) is gate-required: HOLDS WITH A CAVEAT. quality-gates.md:32(a) requires the bullet only for a task that adds or changes a CLI command or flag, an automation or its prompt, a hook, or a rule an agent reads at session start. Whether editing the watcher's commit step is "an automation" is a judgment, and `source.md` has no Launch contexts block (I searched it). The line uses the exact allowed opt-out text, `none, launch path unchanged: <file:line>`, and `_examine` does start at cycle.py:1605. So it is allowed and harmless; "required" is overstated; nobody should flag it. Agreed.
11. Task 3's pin list is complete: HOLDS. The number 79 sits in test_audit.py at lines 42, 258 (the test name), 259, 260 and 263; the plan edits 42, 259, 260 and 263. `approvers_stale` occurs in docs/designs/issue-watcher-setup.md (2), audit.py (1), cycle.py (2), test_audit.py (9) and test_cycle.py (2), and each has a counterpart in Task 3, 5 or 7.
12. No test under tests/docs reads the reason table, FU-11 or the T-rows: HOLDS WITH A CAVEAT. Two doc tests do open the two design documents (tests/docs/test_watcher_docs_wording.py and tests/docs/test_watcher_runbook_unified.py), but my search of both for FU-11, the T-row ids, `reason` and `approvers` found nothing in either; the first only checks that certain phrases are absent. Task 7's additions are unlikely to trip them, but `make test` is the only command that would show it (see the next section).
13. The Tier 1 Task 9 remedy is wrong twice (barred task; the one exception is a final task that runs the shipped command in a named start state): HOLDS (00_mdtm_template_simple_task.md:18, quality-gates.md:22). Their table labels it "Tier 1 F-09"; it is Tier 1 F-03 (F-09 is the in-flight-cap point). Label error only.
14. Task 8 `Covers:` line is gate-required: HOLDS (the schema-min `Covers:` bullet of quality-gates.md, cited as :30 in Round 1, and the `Covers:` paragraph of 00_mdtm_template_simple_task.md), already agreed in Round 1.

### Final grades

Grading rule I apply throughout: Blocking needs a Decision (the plan names a form or choice that is false or contradicted, so correcting it changes what the executor builds), a Missing item (a spec requirement with no carrier whose cure cannot be added as text), or a Safety hazard. A true requirement that is only under-stated, under-tested or absent as text, and whose cure is a line of text, is Medium. A wording or label point with no effect on behaviour is Note.

- AG-1 (Task 4 drops the pruned document): Blocking (Decision). One-sentence rule: when the plan names a code form that, followed literally, is false against the code it names (cycle.py:2164 assigns the prune result to `self.doc`, the local `doc` stays unpruned, and `trim_store` returns that same object on every store at or below the limit), and the spec the plan says to follow carries the same form (source.md:70-73), the grade follows the falsity of the text, not how cheaply PLAN:79 would catch the failure. The best argument for Medium is that `uv run pytest tests/issue_watch/test_cycle.py -q` (PLAN:79) fails on test_cycle.py:4989-5001 in the same task. I answer: that is the cost of leaving it, and the executor's retry ladder should not start from an instruction already known to be false. The cure changes a named code form in two files. I do not take the conditional "Medium if residual risk decides", because I apply residual risk to nothing else in this verdict.
- AG-2 and A-001 (final gate not carried): Medium. I move from Blocking (Missing). One-sentence rule: a spec gate that the plan format hands to the executor, that cannot become a task (00_mdtm_template_simple_task.md:18, quality-gates.md:22), whose cure is one Constraint line plus run bullets, that changes no decision or code form and that the executor already runs as extras (SKILL.md:184-186), is Medium. What would keep it Blocking is a cure that needs the barred task or that changes a decision; neither is true now. What I keep from Round 1: the gap is real and larger than the other advocate says. The extras are "never the gate" (SKILL.md:178, 190), Tasks 2, 5, 6, 7 and 8 have no run line, the clean-baseline rule of source.md:197 is carried nowhere (verified), and the managed final review reads the plan and its Constraints but not `source.md`. So the text must be in the plan, and in `## Constraints` so the final review can fail on it.
- X-001 (failed-save check names no observable): Medium. One-sentence rule: grade Medium when an acceptance line states a negative whose natural read location cannot fail on the defect it guards (here `audit.jsonl` is empty on the path, cycle.py:2220-2221) and neither plan nor spec names the location that can (`res.lines`, cycle.py:2235); grade Note only if the one natural location is also the right one. I agree with the other advocate's fix text. Add: the other half of PLAN:95, "keeps the old bytes", is trivially true when the patch raises before any write, so the whole strength of that bullet rests on the one clause that has no named observable.
- U-004 (patch target and error type): DROP. One-sentence rule: drop a point whose wrong implementation fails loudly in the same task and whose right implementation has a pinned precedent. A patch on `record.write_prepared_bytes` raises AttributeError (test_record.py:694), a non-`OSError` fails the plan's own `state_dir_unwritable` assertion (cycle.py:2147), and test_record.py:704-714 is the precedent. I concede my Round 1 Note.
- U-001 (Task 8 checks miss the one-line and no-close-word rule): Medium. Rule: the task body states a rule (PLAN:131) that the acceptance bullets (PLAN:134-136) do not test, and a body that breaks the rule would pass; no decision is wrong, so Medium. Cure: one acceptance bullet that the issue is named on exactly one line and the nine words are absent.
- U-002 (second follow-up not named): Medium. Rule: a sentence that the spec requires in the pull request body (source.md:203, "per-issue audit lines if the owner wants them") is absent from the task, with a one-sentence cure and no decision; it is above Note because section 8 says the body names both follow-ups, and below Blocking because REQ-W13-021 forbids building the second one, so nothing is left unbuilt.
- X-002 (in-flight cap watch-out): Note, and a drop is acceptable. Rule: a spec watch-out already answered at source.md:140, with no in-flight cap in the code (dispatch.py:236 needs a non-null `pending_at`; every removable entry has none), needs no plan change.

Where the other advocate's corrective text for AG-2 needs a change:
- Constraints: their one line is right and must stay in `## Constraints`, because that is the part of the plan the managed final review reads (verified above).
- Task 6 bullet: keep the combined suites `uv run pytest tests/issue_watch tests/issue_pipeline -v` there; Task 6 is the last task that adds tests.
- The full `make lint` and `make test` bullet belongs on Task 7, not Task 6. Task 7 is the last task that changes a tracked file (it edits `docs/designs/issue-watcher.md` and `docs/designs/issue-watcher-setup.md`), and two tests under tests/docs read those files for wording. A `make test` run placed on Task 6 happens before Task 7's edits and cannot see them. Task 8 only writes under `./artifacts/`, so it needs no run line. The other advocate's "Tasks 7 and 8 need no run line" is wrong for Task 7.
- The clean-baseline sentence should not name a method. CLAUDE.md allows creating a project worktree only through Orca, and the list of internal temporary checkouts does not include a baseline run, so a bullet that told the implementer to "add a worktree of `origin/integration`" would collide with it. Say "shown to fail identically on a clean copy of `origin/integration`" (the spec's own words, source.md:197) and leave the method open.

### Anything not yet recorded

Each item below was checked against the files. None changes a grade of the plan in the table; items 1 and 2 change the corrective text.

1. The managed final review reads the plan and its Constraints, not `source.md` (qa.md line 311; managed-workspace.md line 55). Not recorded in the diff analysis, the tally or either Round 1 statement. It is why the AG-2 cure must sit in `## Constraints`.
2. The full-suite bullet must sit on Task 7, not Task 6 (the docs edits come after Task 6, and two tests under tests/docs read those files). See the end of Final grades.
3. Round 1 of this advocate said no cross-test-module import precedent exists. That is wrong in one place: tests/issue_watch/test_security_invariants.py:1200 has `from tests.issue_pipeline.test_complete import World, call` (inside a function), as Tier 1 F-05 said. The C-002 outcome (drop or Note) stands; if anything it is firmer, because an import is demonstrably allowed.
4. Task 3 (PLAN:63) says "the 27 existing callers of `warning_line`". I count 29 call sites in tests (22 in test_audit.py, 4 in test_cycle.py, one each in test_github.py, test_no_text.py and test_audit_reader.py), plus `cycle.py:1054` and `cli.py:448` in the source, so the figure is off. Note only: all of them pass keywords, the two new parameters default to `None`, and the claim "need no edit" is true. Reported as a count error, not a defect.
5. Card 2 (variant 2) says "23 new tests in Tasks 2, 5 and 6 and the new test in test_discover". The plan has 10 plus 6 plus 6 = 22 tests in test_record.py and test_cycle.py in those tasks, plus 1 in test_discover.py. The count is off by one. No grade effect.
6. Tier 1 card, risk section: "`test_audit.py` pins move 79 to 80 at five places" is true only if the test name at line 258 counts; the plan edits four lines and the name keeps "79" (already recorded as U-003).
7. Nothing found wrong in the Tier 1 card's rulings beyond what the diff analysis lists. Its F-02 and F-03 are right on the mechanism; its Task 9 remedy is barred by the format (recorded).
8. Not checked and left open: whether `lint-architecture` (the first step of `make lint`, Makefile line 48) flags anything the plan adds; whether the migration save at cycle.py:1272 is the only other save a trimming test could meet (the other advocate asserted it; I did not need it once U-004 was dropped).

### Final per-point table

I agree with every row of the other advocate's final table on grade, with three exceptions listed after this table: (1) the AG-1 and A-002 rows carry a conditional "Medium if the verdict grades by residual risk" that I do not adopt; (2) the AG-2 row says TIE and the A-001 row says QUALIFY; I read both as a win for variant 1 on grade and for variant 2 on the form of the cure; (3) their Tier 1 row is labelled F-09 and should read F-03. Their AG-2 corrective text needs the Task 7 and no-method changes above.

| point | winner | grade | one-line evidence |
|---|---|---|---|
| S-001 card form and citation offset | TIE | no finding | variant 2 spec lines are 43 too high and its note says so; form only |
| S-002 nine Tier 1 findings ruled on versus five | V1 | Note | variant 1 ruled on F-01 to F-09, variant 2 on five; the rulings on F-05 to F-08 hold |
| C-001 and AG-3 Task 8 Covers line | V1 | no defect | the workflow gate requires every criteria id on a Covers line in a task body; PLAN:129 is the only line with 821002 and 821003 |
| C-002 shared test helper | V1 | drop | an import is allowed; test_security_invariants.py:1200 is a cross-module import precedent |
| C-003 FU-11 punctuation | V1 | Note | PLAN:118 comma against SPEC:97 colon; same meaning; cell ambiguity is shared |
| C-004 state diagram unchanged | V1 | drop | the spec asks for three document changes; PLAN:123 follows it |
| C-005 where the warning is seen | V1 | drop | the spec chose a repeated audit warning and no status key (REQ-W13-021) |
| X-001 failed-save check names no observable | TIE (V2 on grade, V1 on the point that res.lines can detect it) | Medium | cycle.py:2220-2221 leaves audit.jsonl empty; _lines_of (test_cycle.py:3096-3101) fails there; only res.lines (cycle.py:2235) can fail; name it in PLAN:95 |
| X-002 in-flight cap watch-out | V1 | Note, drop acceptable | no cap in the code; dispatch.py:236 needs a non-null pending_at; SPEC:140 answers it |
| U-001 Task 8 checks miss the one-line and no-close-word rule | V2 | Medium | PLAN:131 states the rule; PLAN:134-136 do not test it |
| U-002 second follow-up not named | V2 | Medium | SPEC:203 names two follow-ups; PLAN:131 and 136 name one |
| U-003 test name keeps 79 | V2 | Note | test_audit.py:258; a stale label on a true statement |
| U-004 patch target and error type | V1 | DROP | record.py:450 lazy import, test_record.py:694 pins it, wrong patch fails loudly, precedent at test_record.py:704-714 |
| U-005 mixed-store size tight | V1 | DROP | both advocates estimated 0.82 to 0.97 MB after the trim and 1.14 to 1.29 MB before |
| A-001 final lint and full-test gate must be in the plan | V1 on grade, V2 on the form of the cure | Medium | no task may be added (template line 18, quality-gates.md:22); put it in Constraints and run bullets; the plan carries nothing (verified) |
| A-002 grade follows the consequence of the correction | ACCEPT | Blocking (Decision) for AG-1 | the correction changes a named code form in two files; catchability by PLAN:79 sets the cost of leaving it, not the grade |
| A-003 same form in the spec | ACCEPT | repair SPEC:70-73 with PLAN:73 | source.md:70-73 carries the same words, so a regenerate would copy them |
| AG-1 Task 4 drops the pruned document | TIE (both Blocking) | Blocking (Decision) | cycle.py:2164 against PLAN:73; test_cycle.py:4989-5001 fails; same form at SPEC:73 |
| AG-2 final gate not carried | V1 on grade, V2 on the form of the cure | Medium | moved from Blocking (Missing): new task barred, cure is text; gate must be in Constraints because the managed final review reads the plan, not source.md |
| Task 4 Start state line (PLAN:80) | none | no defect | allowed opt-out text used verbatim; required only if Task 4 counts as an automation change |
| Tier 1 F-03 Task 9 gate task | V1 | reject | 00_mdtm_template_simple_task.md:18 and quality-gates.md:22 bar a verification-only task |

Exceptions to the other advocate's table, in full:
1. AG-1 and A-002 rows: I agree on Blocking (Decision) and reject the conditional about residual risk.
2. AG-2 and A-001 rows: I agree on Medium. I disagree with "Tasks 7 and 8 need no run line": Task 7 needs the full-suite bullet. I add that the final review is plan-based, not spec-based.
3. Tier 1 row label: "F-09" should be "F-03".
4. X-001 row: their "winner" cell says V2 on grade, V1 on mechanism. I agree on the grade; on the mechanism both advocates were partly right (V1 that `res.lines` can detect a misplaced warning, V2 that `audit.jsonl` cannot), and the fix text is the same.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 | TIE | 90% | Form only; the SPEC offset of 43 is documented in card 2's orchestrator note |
| S-002 | Variant 1 | 85% | V1 ruled on 9 of 9 Tier 1 findings, V2 on 5; the rulings on F-05 to F-08 hold under both advocates |
| C-001 | Variant 1 | 95% | quality-gates.md requires `Covers:` lines for every criteria id; no defect |
| C-002 | Variant 1 | 90% | An import is allowed (test_security_invariants.py:1200 precedent); drop |
| C-003 | Variant 1 | 90% | Comma against colon, same meaning; Note |
| C-004 | Variant 1 | 90% | Spec asks for three document changes; drop |
| C-005 | Variant 1 | 90% | Spec chose a repeated audit warning, no status key; drop |
| X-001 | Variant 2 (on grade), Variant 1 (on mechanism) | 85% | Both advocates settle on Medium: audit.jsonl is empty on that path, only res.lines can fail |
| X-002 | Variant 1 | 90% | No in-flight cap in the code; dispatch.py:236 is the sweep check; answered at source.md:140 |
| U-001 | Variant 2 | 90% | Acceptance lines do not test the one-line rule; Medium |
| U-002 | Variant 2 | 90% | Second follow-up not named; Medium |
| U-003 | Variant 2 | 95% | Stale test name; Note |
| U-004 | Variant 1 | 95% | Wrong patch target fails loudly; precedent pinned; drop |
| U-005 | Variant 1 | 90% | Both advocates measured: not tight; drop |
| A-001 | Variant 1 (grade), Variant 2 (form of the cure) | 85% | QUALIFY: Medium, cure is a Constraints line plus run bullets, no new task |
| A-002 | Both | 90% | ACCEPT: grade follows the consequence of the correction (Blocking Decision for Task 4) |
| A-003 | Both | 95% | ACCEPT: the same form sits at source.md:70-73, repair both |

## Convergence Assessment

- Points resolved: 17 of 17
- Alignment: 100%
- Threshold: 80%
- Status: CONVERGED (taxonomy levels L1, L2, L3 all covered; invariant-probe gate applied separately, see invariant-probe.md)
- Unresolved points: none

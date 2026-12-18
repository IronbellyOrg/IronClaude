# Refactoring Plan: Merge into Base (Variant 3, reviewer-3-card, opus:refactorer)

## Overview
- Base: Variant 3 (reviewer-3-card, opus:refactorer), selected by tiebreaker level 1 in base-selection.md.
- Incorporating strengths from: Variant 1 (reviewer-1-card) and Variant 2 (reviewer-2-card), plus three debate-derived findings (INV-003, INV-004, the ruff-pin Note).
- Output: one unified review verdict, `merged-verdict.md` (in the folder above this adversarial/ folder), plus `merge-log.md`.
- Planned changes: 9.
- Risk level: Low overall (document merge; every finding text below is fixed in Appendix A, so the executor copies and annotates, it does not decide grades).
- Grading rule (authoritative, applied to every merged grade): Blocking only for Decision, Missing or Safety, naming the affected action and evidence; Medium is a real defect in substance that nothing named rests on; Note is wording, formatting, a wrong label, citation or line number on a true statement. The label a reviewer used is information, never the grade.

## Planned Changes

### Change 1: Replace the base's grade vocabulary with one grading scheme (from the grading rule)
- **Source**: caller's grading rule; base cards R1 to R5.
- **Target**: Base structure, finding list (restructure).
- **Rationale**: the base used R2 Blocking, R3 Medium and R4, R5 Note; V1 used Note for the same two points; the debate settled them (debate-transcript.md scoring matrix, C-002/X-001, C-003/X-002).
- **Integration point**: every merged finding carries `grade`, `reason` (Decision, Missing or Safety for Blocking, otherwise none), `affected action`, `evidence` with file:line, `consequence if corrected`, `fix`, `source ids`, `dissent`.
- **Risk**: Low, mechanical.

### Change 2: MF-1 producer pin, using V1's repair route (from Variant 1, A1, plus V3's "stop and ask")
- **Source**: Variant 1 A1 (route), Variant 3 R1 (scope guard), Variant 2 Q1 (diagnosis).
- **Target**: Base R1 (replace its fix text; keep its evidence).
- **Rationale**: C-001 unanimous; INV-001 gates P1 to P5 pass; probe-lifecycle.py ran the exact call. V1's downgrade path was withdrawn (round-2-advocate-1.md:8).
- **Integration point**: Appendix A, MF-1.
- **Risk**: Low.

### Change 3: MF-2 acceptance-line contradiction (base R2 kept, now with the executor-halt evidence)
- **Source**: Base R2; Variant 1 A4 (dissent recorded); Round 2 V3 evidence (retry.md, qa.md).
- **Target**: Base R2 (extend evidence and fix wording).
- **Rationale**: C-002/X-001 majority V2 and V3; orchestrator verified retry.md:72, :107 and qa.md:281.
- **Risk**: Medium: the grade depends on reading "acceptance check" in the Decision clause literally; the dissent (V1, Medium) is recorded in the finding.

### Change 4: MF-3 scan() helper control (base R3 kept; widened by INV-013; A2 recorded as dissent)
- **Source**: Base R3; Variant 1 A2; fault-finder INV-013.
- **Risk**: Low.

### Change 5: MF-4 type-check gap (from Variant 2's checked note and debate C-007)
- **Source**: Variant 2 `checked` line (no finding id); debate points C-007.
- **Target**: new Medium finding (base had none).
- **Risk**: Low.

### Change 6: MF-5 and MF-6 new findings from the invariant probe (INV-003, INV-004)
- **Source**: round-2-5-fault-finder.md, orchestrator-verified on the probes path (probes.py:2318-2326).
- **Target**: new findings appended after the base's findings, graded Medium and Note.
- **Risk**: Medium: MF-5's effect is inferred from reading, not from a run; the finding says so.

### Change 7: MF-7 to MF-10 Notes (base R4, R5; Variant 1 A3; Variant 2 Q2, Q3; ruff pin)
- **Source**: R4 = A3 = Q2 (merged into MF-7); Q3 (MF-8, regraded from the Tier 1 card's Medium to Note); R5 (MF-9); debate ruff-pin Note (MF-10).
- **Risk**: Low.

### Change 8: Union of verified_ok (from all three cards plus the fault-finder's gate tables)
- **Source**: V1 15 items, V2 4 items, V3 10 items, INV-001 to INV-013.
- **Target**: Base verified_ok (append de-duplicated items; keep the orchestrator's citation only where it was Read, else tag [INFERRED]).
- **Risk**: Low.

### Change 9: Overall verdict and id mapping table
- **Source**: scoring and grades above.
- **Target**: Base verdict header and a closing mapping table (merged id to source ids A, Q, R, INV).
- **Rationale**: FAIL because MF-1 (Missing) and MF-2 (Decision) survive scrutiny.
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-001 route | R1's world-fixture override route | V3 conceded it (round-2-advocate-3.md:23); V1's route is proven by a run and sits in an allowed file |
| C-001 grade | A1 downgrade to Medium if the fallback is accepted | withdrawn by V1; all three advocates reject it; source.md:45 says stop and ask |
| C-002 grade | A4 Note and V1's Medium | two of three advocates plus the executor-halt evidence support Blocking (Decision); the dissent is recorded |
| C-003 grade | A2 Note, V2's Note | V1 and V3 both argue Medium; evidence that two named inputs can drop silently while checks stay green |
| C-005 grade | Tier 1 card Medium for Q3 | no sc:issue:criteria block exists (grep count 0), so quality-gates.md:30 does not apply; content covered |
| C-006 first half | R5 "no named way to get the unread count" | conceded by V3: complete = True implies zero unread (observation.py:273) |
| Self-confidence values (S-003) | none carried | calibration numbers are not findings |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 3 | Medium | a wrong Blocking on MF-2 would not change the verdict (MF-1 alone gives FAIL) | regrade MF-2 to Medium in the merged file; verdict stays FAIL |
| 6 | Medium | MF-5 effect is inferred | the finding is tagged [INFERRED] and graded Medium, not Blocking |
| others | Low | wording only | edit the line |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-18T00:18:36Z

---

# Appendix A: authoritative content for merged-verdict.md (the merge-executor copies this and adds provenance; it does not change grades)

Conventions: `P` = the plan, `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/TASK-WF-remediationSourc-20261217-232437.md`; `S` = the spec, same folder, `source.md`; repo paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1443`. Citations marked [INFERRED] were not Read by the orchestrator. "Tag" in brackets after each finding lists source ids.

## Overall verdict: FAIL
Two findings survive as Blocking: MF-1 (Missing) and MF-2 (Decision). FAIL stands even if MF-2 were regraded, because MF-1 alone is sufficient. No Safety finding.

## MF-1 | Blocking | reason: Missing
- **Claim**: the spec requires that a settled Orca row run through the sweep's to_json carries lifecycle == "settled"; Task 3 has no step that does this and then lets the executor drop it.
- **Affected action**: marking Task 3 complete (P Task 3 acceptance, P:64-67) against the spec acceptance at S:30.
- **Evidence**: S:30. P:60 (the contract test reads the existing `payload` fixture and allows "settled, running or unknown"); P:62 (the classifier test asserts `row.lifecycle` and never calls to_json); P:66 (fallback: keep the classifier and contract tests "and the pull request says so"). tests/sweep/test_watch_contract.py:30-59 (the fixture is one person transcript session); src/superclaude/cli/sweep/classify.py:949-954 (_lifecycle returns "unknown" when there is no Orca observation); src/superclaude/cli/sweep/report.py:886-891 (to_json writes dimensions.lifecycle from the row); tests/sweep/test_classify.py:26 (report imported as report_module), :137-151 and :218-257 (make_ctx, orca, sweep_input, run exist). Orchestrator run of probe-lifecycle.py (same folder as this plan's adversarial artifacts) using only those helpers and report.to_json: outcome succeeded, partial, failed gave lifecycle "settled"; no outcome gave "unknown"; in_progress gave "running".
- **Why Missing**: a step named by the spec acceptance is absent from Task 3's steps, and the fallback's condition ("cannot be run through to_json with the existing helpers") is false: the route exists in an allowed file. The scope guard at S:45 says to stop and ask, not to record and continue.
- **Consequence if corrected**: Task 3's acceptance can only pass with a to_json assertion on a settled row; today every Task 3 check can pass while the spec's producer pin is absent.
- **Fix**: in tests/sweep/test_classify.py, in the lifecycle test that P:62 already asks for, use `ctx = make_ctx(now)` and `data = report_module.to_json(run(sweep_input(now, orca_rows=[orca(outcome=o)]), ctx), ctx, "")`; assert `detail.dimensions.lifecycle` of the row is "settled" for o in succeeded, partial, failed, "unknown" for no outcome, "running" for in_progress. Keep the field-presence pin in tests/sweep/test_watch_contract.py. Replace P:66 with: "If this cannot be built with the existing helpers, stop and ask before dropping it (S:45)." No file outside the plan's allowed set is needed. Unchecked: the collection side (probes turning Orca JSON into an outcome) is not covered by this pin, and S:30 does not ask for it.
- **Dissent**: none after Round 2 (V1 withdrew its "downgrade to Medium" hedge, round-2-advocate-1.md:8).
- **Tag**: A1, Q1, R1; INV-001.

## MF-2 | Blocking | reason: Decision
- **Claim**: Task 4's acceptance line "a grep of the diff shows no `startswith`, `in` or regular expression added for an exemption" (P:85), and the second sentence of Constraint P:20, cannot be satisfied by the code that Tasks 4 and 6 tell the executor to write.
- **Affected action**: verifying Task 4's acceptance (P:83-86) and the Task 6 line `cleaned=row_id in cleaned` (P:106).
- **Evidence**: P:20 ("Never use `startswith`, `in` or a regular expression for an exemption; the existing `startswith(UNREAD_NOTES)` rule stays as it is"). P:79 prescribes the comprehension `[n for n in row["notes"] if n.startswith(UNREAD_NOTES)]` and "the dispatch is in `gone_only`" and "in `contract_gaps` unless it is `settled` and in `gone_only`". P:106 prescribes `cleaned=row_id in cleaned`. Today's code has `any(note.startswith(UNREAD_NOTES) for note in row["notes"])` (src/superclaude/cli/coord_watch/observation.py:190) and `dispatch in cut_shows or dispatch in contract_gaps` (observation.py:192-195), so the prescribed lines are new diff lines carrying `startswith` and `in`. The executor's retry adviser answers `dispute` "when the AC is contradictory or infeasible" (~/.claude/skills/sc-implement-protocol/refs/retry.md:72), a dispute naming the AC stops with E-HALT-QA (retry.md:107), and "a disputed AC is a user decision" (~/.claude/skills/sc-implement-protocol/refs/qa.md:281).
- **Why Decision**: correcting the text changes a named acceptance check (P:85) and the named Constraint (P:20) that Task 4's completion rests on; as written a strict verifier fails correct code or the executor halts for a user decision, and a lenient one waives the only mechanical guard for the exact-equality boundary.
- **Consequence if corrected**: the check becomes runnable on the prescribed code, and it keeps the guard that no prefix, substring or regex match is applied to lifecycle, note or reason text.
- **Fix**: rewrite P:20's second sentence and P:85 to: "No prefix, substring or regular-expression match on a lifecycle, note or reason text in the new exemption code; exact equality only. Exact membership of a dispatch id in `gone_only`, `cut_shows`, `contract_gaps` or `cleaned`, matching `contract <dispatch>` source names, and the unchanged `startswith(UNREAD_NOTES)` trigger are allowed."
- **Dissent**: Variant 1 argues Medium (the intent is already fixed by P:20; correcting one bullet changes no behaviour, test or number; round-2-advocate-1.md:30-32, :75). The reviewer's own closing note calls the fix "a one-line rewording" (variant-3-original.md:54). No advocate argues Note. If MF-2 were Medium the overall verdict stays FAIL.
- **Tag**: R2 (Variant 3, Blocking Decision), A4 (Variant 1, Note).

## MF-3 | Medium
- **Claim**: Task 2 extends scan() with lifecycle, notes, sources and observed_at but gives no way to set a row's rule or result, while its cases need rule `terminal_ask` (P:51), rule `fallback` (P:96) and "result unknown" (P:94, P:96).
- **Affected action**: building the Task 2 and Task 5 tick cases as written.
- **Evidence**: tests/coord_watch/test_module.py:41-61 (rows are `(row_id, cls, kind)` tuples; `"rule": "running"` at :53; `"detail": {"dimensions": {"result": None}}` at :56; `"sources": []` at :47); P:49, P:51, P:94, P:96. `rule` is a fingerprint field (observation.py:52-59) and the decision set reads it (observation.py:76-83). Precedent for an after-call edit: test_module.py:328.
- **Why Medium**: a real defect in substance that nothing named rests on: with the rule or result dropped, both cases still seed and every acceptance line stays green, so the named inputs can vanish silently. It is recoverable (the after-call edit exists).
- **Fix**: add `rules` (row id to rule, default "running") and `results` (row id to result, default None) to Task 2's scan() keyword list, or say in Task 2 that the case sets them on the returned row as test_module.py:328 does. The terminal-ask case in test_observation.py needs nothing new (its row() takes `rule`, test_observation.py:42-54).
- **Dissent**: Variant 2 argues Note (the mutable return value and the existing pattern supply the values without a new interface, round-2-advocate-2.md:7).
- **Tag**: R3, A2; INV-013.

## MF-4 | Medium
- **Claim**: the spec requires "No new lint or type errors introduced" (S:33) but no plan step checks types: Task 4 and Task 6 run ruff and `make lint` only (P:86, P:111), and `make lint` has no type checker.
- **Affected action**: closing the acceptance line S:33.
- **Evidence**: Makefile:48-50 (`lint: lint-architecture` then `uv run ruff check .`); pyproject.toml:55 (mypy in the dev extra) and :210-218 (`[tool.mypy]` configured); the Tier 2 advocate round reports mypy is not installed in this worktree (`uv run --no-sync mypy` failed to spawn, round-2-advocate-3.md:43) [INFERRED, not re-run by the orchestrator]. Task 6 changes `_unread_rows` to return two sets and adds a dataclass field (P:106; observation.py:170-172 returns one set today).
- **Why Medium, not Blocking**: S:33 is a no-regression property, not a named deliverable; the repository's own lint gate does not check types; no type error has been shown; the baseline is unmeasured.
- **Fix**: add to Task 6 acceptance: run `make install` once (so the pinned dev tools exist), then run `uv run mypy src/superclaude/cli/coord_watch/observation.py` before Task 4 and after Task 6 and record both error counts in ./artifacts/.
- **Tag**: Variant 2 `checked` note (variant-2-original.md:32; no finding id), debate point C-007.

## MF-5 | Medium (new, from the invariant probe)
- **Claim**: Part B's `cleaned` flag means "the removed-worktree exemption applied", not "the contract was unreadable", so it can swallow a real change on a row whose contract was read or that carries a conflict note.
- **Affected action**: Task 6's guard (P:106) returning `[]` from diff_fields for a cleaned row against a `finished` baseline.
- **Evidence**: src/superclaude/cli/sweep/probes.py:2318-2326 (when a contract candidate was read, `found` is true, the kept-copy branch is skipped and `held` keeps both the read source and the unscanned gone source); observation.py:162-167 (only unscanned texts are collected, so such a dispatch looks gone-only); classify.py:521-522 (a kept-copy conflict forces unknown with NOTE_KEPT_CONFLICT, which is not in UNREAD_NOTES, observation.py:37-48); P:106 ("a row is cleaned only when it is settled, its dispatch is in gone_only ... and nothing else keeps it unread"); changes.py:305-308 (an empty diff pops the candidate). NOTE_DUPLICATE_DISPATCH at classify.py:80, 1069-1070 [INFERRED].
- **Effect (inferred from reading, no run)**: a genuine result_changed or class_changed on such a row is quietly suppressed (a false negative, not a false wake). It needs a `finished` baseline first.
- **Why Medium**: a real defect in substance; nothing named rests on it, and S:28 only demands the cleaned-after-finished case.
- **Fix**: set `cleaned` only when the row also has the cleanup shape (class "could not determine" and the result of P:94), or restrict the guard to the class and result fields going to that exact pair; add a Task 5 case with a read contract plus a gone source on the same dispatch that must still report its change.
- **Tag**: INV-003 (fault-finder, round-2-5-fault-finder.md:37-48); no card raised it.

## MF-6 | Note (new, from the invariant probe)
- **Claim**: no planned case pins "the same gone reason twice for one dispatch", which the live payload contains (three dispatches have two gone sources); a list-compare or count-based implementation would pass every planned unit case and fail only the one-off Task 4 replay.
- **Evidence**: P:30-34, P:51, P:119 (no such case); P:79 (reasons are a set); variant-1-original.md:80 (V1 counted three dispatches with duplicated sources); live-payload-reduced.json lines per the fault-finder (round-2-5-fault-finder.md:56) [INFERRED, not recounted by the orchestrator].
- **Why Note**: the replay at P:84 catches it once before merge and the design already uses a set (P:79); nothing named is absent.
- **Fix**: add one Task 1 case: a settled row, NOTE_CONTRACT_UNREADABLE, two identical gone(d) sources, expect read and complete True; list it in the Task 7 coverage file.
- **Tag**: INV-004.

## MF-7 | Note
- **Claim**: Task 5 says the existing direct `Row(...)` keyword construction is at the diff_fields tests near lines 291 to 326 of test_observation.py; those tests build rows through `as_row()` and the file does not import `Row`.
- **Evidence**: P:94; tests/coord_watch/test_observation.py:14-22 (imports, no Row), :286-288 (as_row), :291-327; tests/coord_watch/test_changes.py:37-48 and tests/coord_watch/test_pending.py:40-51 (direct Row(...) construction).
- **Fix**: point Task 5 to test_changes.py:38 and say to import `Row` from observation.
- **Tag**: A3, Q2, R4.

## MF-8 | Note
- **Claim**: the plan carries none of the REQ-1443001 to REQ-1443005 tokens that the spec names, so the deterministic requirement coverage is 0 of 5, although all five are covered in substance.
- **Evidence**: S:24-27; artifacts/reflect-pre-1/artifacts/coverage-matrix.md:9-19 (0 of 5 by token; content covered). The workflow quality gate that requires REQ ids on a `Covers:` line applies only when source.md holds an `sc:issue:criteria` block (~/.claude/skills/sc-workflow-protocol/refs/quality-gates.md:30); the package has none (grep count 0).
- **Why Note, not Medium**: traceability labels only; no gate applies; nothing named is absent. The Tier 1 card graded this Medium; the debate and this verdict regrade it.
- **Fix**: add the requirement ids beside the matching acceptance bullets.
- **Tag**: Q3.

## MF-9 | Note
- **Claim**: Task 4 asks for "the unread count of the same payload is 0 of 23" but replay_tick.py prints only `complete` and the tick outcome; Task 5 pins candidate dropping with a diff_fields test although the drop happens in changes.detect.
- **Evidence**: P:84, P:96; artifacts/replay_tick.py:13 and :24; observation.py:273 (`complete = not unread and not gap`, so complete = True implies no unread row); changes.py:305-308.
- **Fix**: say "complete = True (which implies no unread row)" and put the candidate-drop pin in the test_module.py sequence that Task 5 already adds.
- **Tag**: R5 (first half conceded as implied by complete = True, round-2-advocate-3.md:21).

## MF-10 | Note (new, from Round 2)
- **Claim**: the repository pins ruff exactly because `ruff format` output is version-sensitive, and Task 6 runs `uv run ruff format --check`; the Round 2 advocate reports the local ruff differs from the pin.
- **Evidence**: pyproject.toml:50-54 (`ruff==0.15.20` pinned, with the comment that format output is version-sensitive); P:111; local version 0.17.6 reported at round-2-advocate-3.md:45 [INFERRED, not re-run by the orchestrator].
- **Why Note**: an environment risk on a true acceptance line; no plan text is wrong.
- **Fix**: run `make install` once before Task 1 (the same step as MF-4).
- **Tag**: debate, round-2-advocate-3.md New evidence 3.

## verified_ok (union that survived scrutiny)
VO-01 Unread rule today: trigger notes first, then cut_shows or contract_gaps, then the transcript rule (src/superclaude/cli/coord_watch/observation.py:187-198); Task 4 keeps that order. [A]
VO-02 `_parse_row` builds `result` from dims (observation.py:127-159); adding lifecycle outside the `ok` clause leaves `Row.fields()`, FINGERPRINT_FIELDS (observation.py:52-59) and the Unusable checks untouched. [A]
VO-03 `Row(...)` is built with explicit keywords in observe (observation.py:260-270); a defaulted `cleaned: bool = False` after `unread` is valid and the keyword-built test helpers stay valid (tests/coord_watch/test_changes.py:37-48, tests/coord_watch/test_pending.py:40-51). [A, R]
VO-04 The exit-note premise: `fenced_evidence` defaults to "unreadable" (src/superclaude/cli/sweep/models.py:185) and `_exit_proof` attaches the exit note when it is "unreadable" or the transcript is unreadable (classify.py:272-275); that no code under src/superclaude/cli assigns it is the cards' and fault-finder's grep [INFERRED]. [A, R; INV-009]
VO-05 The exit-note exemption cannot hide an unreadable transcript: classify.py:523-524 adds NOTE_TRANSCRIPT_UNREADABLE, which stays in UNREAD_NOTES (observation.py:37-48). [A; INV-009]
VO-06 A contract source left unscanned forces "could not determine" (classify.py:981-992, :1131-1132 [INFERRED]), which is why a finished row flips class after cleanup and why Part B is required. [A]
VO-07 WORKTREE_GONE_REASON is `"worktree removed: contract gone"` (probes.py:2133), produced by `_outside_reason` (probes.py:2136-2144); sources of one dispatch can be duplicated or mixed (probes.py:2280-2326), which the set-equality `gone_only` rule handles. [A, R]
VO-08 Reduced live payload: 23 rows, 11 settled gone rows (3 with duplicated sources), 2 settled exit-note rows, 3 unscanned git status sources; unread 13 today and 0 under the plan; all fifteen gates from observe to pending.tick pass (round-2-5-fault-finder.md gate table G1-G15). Not re-counted or replayed by the orchestrator [INFERRED]. [A; INV-002, INV-006]
VO-09 Interaction with changes.detect: a cleaned row is not unread so unread_ticks is popped (changes.py:266-271); new_decision runs before diff_fields (changes.py:298-302); an empty diff pops the pending candidate while an unread row freezes it (changes.py:303-308); diff_fields has one production caller (changes.py:305). [A, R, Q; INV-011]
VO-10 terminal_ask rows: the unread count runs before the terminal_ask `continue` (changes.py:266-271 versus :288), so the exit-note exemption only stops ticks accruing on that row. [A]
VO-11 HYSTERESIS_S is 240 (changes.py:36-38) so scans 300 s apart confirm; STUCK_TICKS is 6 (changes.py:39) so "more than STUCK_TICKS scans" is stricter and harmless. [A; INV-007]
VO-12 pending.tick returns a quiet seed for a first complete scan and NOT_SEEDED for an incomplete missing state (pending.py:374-377, :433-438 [INFERRED]); the replay witnesses match. [A; INV-002]
VO-13 `lifecycle` is absent from WATCH_CONSUMED_FIELDS and QUIET_FINGERPRINT_FIELDS (contract.py:44-67 [INFERRED]); the watcher still receives the full to_json payload; the local pin must not add a TYPES entry (tests/sweep/test_watch_contract.py:127-130), and the plan does not. [A; INV-010]
VO-14 Task 7's thirteen members add up (2 notes + 5 reasons + 4 notes that stay unread + cut worker-show + transcript rule = 13, P:119). Wording nit: the member "absent" is not a source (probes.py:2293-2299). [A, R; INV-006]
VO-15 The helpers named in the plan exist: row(), payload(), source() at tests/coord_watch/test_observation.py:42-77; sweep helpers at tests/sweep/test_classify.py:137-261 and tests/sweep/test_watch_contract.py:62-95. [A]
VO-16 Every file the plan edits is in the issue's allowed set; not editing probes.py, classify.py or test_probes_allowlist.py is allowed (P:19; S:45). [R]
VO-17 Task order is not circular: 1 -> 2 -> 4, 3 -> 4, 4 -> 5 -> 6 -> 7; the equality pin of Task 1 fails until Task 4 adds the constant (P:38, :41, :73, :92, :104, :117). [R]
VO-18 Part B is required by the spec, not added scope (S:10, S:28); putting the guard in diff_fields leaves changes.py unedited (changes.py:305-308). [R, A, Q]
VO-19 No test pins wording this change touches: the gone text is pinned only through probes.WORKTREE_GONE_REASON (test_probes_allowlist.py:4185 and others [INFERRED]), the exit note text at test_classify.py:93 [INFERRED]. [R]
VO-20 Existing unread tests keep passing because the new `lifecycle` key defaults to absent (test_observation.py:170-191 and :223-229 [INFERRED]). [R]
VO-21 Keep-incomplete cases already pass: the worker-list gap rule (observation.py:251-254) and ASK_SOURCE_PREFIXES = ("claude project ", "transcript ") (report.py:88 [INFERRED]). [R]
VO-22 Lifecycle values: settled for succeeded, partial and failed; unknown with no outcome; running otherwise (classify.py:106, :121-122, :949-954), confirmed by the orchestrator run of probe-lifecycle.py. [R, A]
VO-23 The cleaned-row tests distinguish a finished baseline from a working baseline and keep new_decision (P:94-100); the replay script calls the production observe and pending.tick with a temporary state folder and a recording sender (artifacts/replay_tick.py:8-24). [Q]
VO-24 The observation test plan covers both exemptions, invalid lifecycle values, mixed reasons, look-alike sources, other unread notes, cut worker output, transcript and worker-list gaps and unscanned git status sources (P:30-41). [Q]
VO-25 First-scan seeding, repeated healthy scans and refusal to seed over an outside-root gap are all required (P:49-56). [Q]

## Mapping of merged ids to source ids
| Merged id | Grade | Source finding ids | Source grades |
|-----------|-------|--------------------|---------------|
| MF-1 | Blocking (Missing) | A1, Q1, R1 (+ INV-001) | Blocking(Missing), Blocking(Missing), Blocking(Missing) |
| MF-2 | Blocking (Decision) | R2, A4 | Blocking(Decision), Note |
| MF-3 | Medium | R3, A2 (+ INV-013) | Medium, Note |
| MF-4 | Medium | Q checked-note (no finding id), debate C-007 | none |
| MF-5 | Medium | INV-003 | new |
| MF-6 | Note | INV-004 | new |
| MF-7 | Note | A3, Q2, R4 | Note, Note, Note |
| MF-8 | Note | Q3 | Note |
| MF-9 | Note | R5 | Note |
| MF-10 | Note | debate (round-2-advocate-3.md) | new |

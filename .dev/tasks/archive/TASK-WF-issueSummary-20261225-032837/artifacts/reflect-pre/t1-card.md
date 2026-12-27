# Tier 1 reflection card (mode pre)

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md` (called "plan" below)
Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md` (called "spec" below)

## Deviation section (analyzer)

- T1-F1. A second user guide keeps the statement that Task 6 corrects. `docs/user-guide/orchestrator-mode.md` line 105 says "it is a skeleton: only Wave 0 is built" and "the other nine wave bodies arrive with later items". Plan line 179 says "Change no other paragraph and no other document" and plan line 186 requires `docs/user-guide/commands.md` to be the only changed file under `docs/`. After the plan is built, that guide still says only Wave 0 is built, while the skill then holds Wave 0, the Run rule step, the Decide step and the result block. Spec line 114 (finding M7 of the first review) asked for both guide lines of `commands.md` and the command file line; it did not name this second file, so the plan follows the spec and the gap is in the spec's list. No test pins the sentence (a Grep over `tests/` for "only Wave 0 is built" finds nothing). Suggested grade: Medium (a real wrong statement left in a user document; no task or check rests on it).
- T1-F2. Task 2 gives two rules for the same observable state. Plan line 62 says "first start with a Run bound: reuse that Run"; plan line 63 says after every restart or resume the session rebinds with `run-use` "also when `run-current` shows a Run bound". The step text gives the session no way to tell a first start from a resume other than its own context. The safe reading (always rebind) does no harm, and the acceptance check at plan line 79 pins only the resume sentence, so no check fails on either reading. Suggested grade: Note.
- T1-F3. Task 3's proxy clause (plan line 99) tells the coordinator to read the port from the `ANTHROPIC_BASE_URL` of the worker session's own process and to read "that one value only". It does not say how that value is read (for example from the process environment of the worker session). The clause already forbids printing any other value, which is the safety-relevant part; the missing "how" is left to the reader of the rule. Suggested grade: Note.
- No contradiction between tasks was found. The counts of plan line 44 (15 done, 2 partly done, 9 dropped, 1 moved) add up to 27 and match the nine dropped items of plan line 47.
- The thirteen findings of the first review (spec lines 105 to 123) each have a task that names them: M1 and M7 in Task 6 (plan line 173) and Task 4 (plan line 123), M2, M5, M6, M8, M10, M12 in Task 2 (plan line 57), M3 and M13 in Task 4, M4, M9, M11 in Task 3 (plan line 95).

## Coverage section (qa)

- Parsed requirement ids in the spec: 27 (REQ-716001 to REQ-716027, spec lines 70 to 96). Every id appears on exactly one `Covers:` line of the plan (lines 38, 55, 93, 121). coverage_pct = 27/27 = 1.0.
- Inferred rows (Pass 2, by a separate requirements agent): 25 rows from spec lines 50, 69, 101 to 127; every quote is an exact substring of its cited line (checked by script, `artifacts/coverage-union.json`). 20 of 25 match one task at word containment 0.6 or more.
- Unmapped by the containment rule: INF-002 (spec line 69, a data-handling note on the quoted issue text, no work asked), INF-003 (spec line 101, a framing sentence), INF-023 and INF-024 (spec line 127, build nothing for the `--take` option and write nothing on the spec home until the owner answers), INF-025 (spec line 127, name `~/.claude/WORKER-CONTRACT.md` and not the source path). INF-023, INF-024 and INF-025 are met by the Constraints section, which the containment rule does not search because it is no task: plan lines 22 to 24 and plan line 28. So no asked behaviour is missing; the five rows are unmapped only in the mechanical sense.
- coverage_pct_union = 47/52 = 0.9038 (floor 0.90). S_dev_density = 5/52 = 0.0962. inferred_count 25 is below parsed_count 27, so the parse-density guard does not fire.
- Acceptance checks are runnable: each task names test files, a Grep or a diff, and a saved log under `./artifacts/`.
- The two `Start state:` bullets of Task 2 (plan lines 85, 86) expect evidence files that say "not run" (plan line 87), because a worker cannot open a coordinator session. Both start states stay unproven by a live run; spec line 106 says no live restart test is needed.

## Structure section (refactorer)

- S_scope = 6 tasks. S_domains = 3 (product source under `src/superclaude/`, tests, docs).
- Order and blast radius: Task 4 depends on Task 2 (both edit `SKILL.md` and `tests/skills/test_coordinator_protocol.py`), Task 5 on Task 4 (both edit `refs/merge-gate.md`), Task 6 on Task 5. Task 3 touches a different file pair and has no dependency.
- Checked against the code: `SKILL.md` holds "go to Wave 1" at line 48 and `refs/orca-guide.md` at line 13, the only two places (Grep), as plan lines 68 and 70 say. `SKILL.md` line 74 holds the sentence "Run commands that issue 786 adds become rows when they land." that plan line 68 replaces. The allowed table has 3 rows (lines 78 to 80), so 6 after Task 2, under the cap of 12.
- Checked against the code: `tests/skills/test_coordinator_protocol.py` `_deny_reason` (lines 297 to 307) refuses `run-create` without the owner's line and judges `task-create` and `worker-start` only inside a command that starts with the lowercase tool name; a verb written alone in the step text is not judged. `MAX_SKILL_LINES` is 200 and `SKILL.md` has 118 lines, so the new section fits.
- Checked against the code: `templates/entry.md` is referenced only at `SKILL.md` lines 34 and 68, `refs/return-contract.md` line 7 and `tests/skills/test_coordinator_protocol.py` lines 23 and 465 (Grep over `src`, `tests`, `docs`, `scripts`, `plugins`), as plan line 127 says. The file count assertion is at line 369 (`== 14`).
- Checked against the code: all seven placeholder refs hold "later child of issue 716" on line 3, and `refs/watch.md` does not (Grep).
- Checked against the code: `src/superclaude/commands/coordinator.md` line 16 holds both sentences that `docs/user-guide/commands.md` line 555 quotes.

## Recommendations

- Proceed to build. In Task 6, also correct the one sentence of `docs/user-guide/orchestrator-mode.md` line 105 that says only Wave 0 is built, and widen the acceptance line that names `commands.md` as the only changed file under `docs/` (target: plan lines 179 and 186; check: a Grep for "only Wave 0 is built" over `docs/user-guide/` finds nothing).
- In Task 2, make the first-start and resume rules one rule or say how the session tells them apart (target: plan lines 62 and 63).

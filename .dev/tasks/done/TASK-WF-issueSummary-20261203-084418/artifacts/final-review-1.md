# FINAL review 1 (archive gate, first attempt)

Result: issues. State digest at review: 9cb5cb8c56a424e971e677fb6be3af994a6d4bf9533f6aeca53b0f6d46437850

Per task: T1 to T9 all met at the end state (the reviewer cited the delivered files and the logs of this package).

F1 (blocking, false-claim): `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md:6` says `superclaude coordinator report-entry` is a "verb built on master". No `coordinator` command group and no `report-entry` verb exist in `src/superclaude/cli/main.py` (the closeout script calls `superclaude orchestrator report-entry`, which is absent too), and `.dev/issues/782/plan-sources/SPEC.md:178` marks the FR-26 verbs "NOT BUILT". `SKILL.md:39` says a verb marked "not built" does not exist yet, so the unmarked `superclaude coordinator state` in `refs/start-worker.md:6` and `refs/pull-request.md:6` reads as an existing verb as well.
Fix named by the reviewer: say "verb not built yet" in `refs/return-contract.md:6`, and add the same mark to `superclaude coordinator state` in `refs/start-worker.md:6` and `refs/pull-request.md:6`.

Notes (all answers n, cited as noted): N1 the HOW-WE-WORK row says "a person opens it, never a worker" while the command also allows a script-started session on recorded authorization (the row follows the plan's wording); N2 `orca orchestration` check and wait is in `refs/watch.md:6` but not in the wave 5 Commands cell (a column owned by issue 787); N3 the T6 note about the project-path substring (closed by the Task 9 line-level test); N4 `refs/orca-guide.md` line 6 is required by Task 2's AC.

Saved prompts of T1 to T9: line 1 equals the start sha; no difference from the closed template outside the slots.

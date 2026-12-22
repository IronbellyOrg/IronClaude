# Round 1: Advocate for Variant 2 (reviewer 2, qa lens)

**Position**
Variant 2 should be the base for coverage: it finds the defects a wrong implementation could slip through (launcher behaviours, the circular VG-4 bullet, unformatted Python edits, the staging gap). Variant 1 should win on grading: three of my Medium grades are wrong under the reviewer's own rule, and my row 2 is wrong outright once the executor's start snapshot is read. The right merge is V2's rows with V1's grades and V1's row-2 reasoning.

**Steelman of Variant 1**
V1 is short because it is disciplined. Every row is a check the plan states that cannot run, or a step the spec's verification table names (spec:140-155) that the plan leaves out, and it grades each by the reviewer rule rather than by gut. It read the executor: `/sc:implement` snapshots the tree at each task start (sc-implement-protocol SKILL.md:129-136) and diffs with `git diff "$start"` (SKILL.md:145-146), so "`git diff --stat` for this task" (plan:209) has a task-relative baseline, and tasks run sequentially in source order unless marked independent (SKILL.md:118), so a missing redundant `Depends on:` does not break anything (V1 notes, line 52). It also catches that plan:77 asks for a pull-request job log while no pull request exists, which is a stated check that cannot run at Task 3: Blocking (Decision) under "Broken plan check". Its calibration (C 0.73, citation grounding 0.9) is higher than mine (0.70, 0.75).

**Key strengths claimed**
- The VG-4 bullet is circular (row 3, U-004): plan:166 proves "the fallback still runs" from the fact that the text is unchanged; a wrong quoting of `uvx "ruff@$(cat .ruff-version)"` (plan:157) passes every Task 8 bullet (plan:164-166). V1 sees the missing gate run but not that the existing bullet proves nothing.
- Launcher behaviours with no check (row 6): spec:43 (no `cd`), spec:44 (40-character message), spec:45 and spec:123 (exit 127), spec:125 (symlink root). Task 2's bullets (plan:57-60) test only the version file values and pass-through; a launcher that changes into the root passes them all.
- Python edits of Tasks 6 and 8 (plan:126-128, plan:159) are never format-checked, while Task 11 formats only seven listed paths (plan:203) yet requires `format --check src/ tests/` to exit 0 (plan:208). No task owns that failure (row 8).
- Staging gap (U-006, from my calibrator, plan:203): "Stage only `src/` and `repro/` paths" means `scripts/ruff.sh` and `.ruff-version` are never staged, so the spec's mode row `git ls-files -s scripts/ruff.sh` (spec:150) prints nothing. That makes the mode finding worse than either card graded it.
- Task 5's early hook run also reformats `SKILL.md` before Task 8 edits it (row 1): the hook's `files: '^(src|tests)/.*\.(py|pyi|md)$'` (plan:107) matches it, breaking DD-7's edit-first, format-last order (spec:96).
- Per-criterion delivery list (S-001) and smaller true findings V1 omits: spec:16 says "four documentation files" but spec:81-83 lists three (row 14).

**Weaknesses identified in Variant 1**
- It misses findings where a wrong implementation passes every stated check (C-006 circularity, C-008, C-010, U-006). The reviewer rule says to ask exactly that question before grading (reflect-reviewer.md "Review severity rule", "Before you write `Medium:`"); V1 applies it to absent checks but never looks for weak ones.
- Its row 2 overstates: plan:77 asks for the job log to show `scripts/ruff.sh` and 0.17.7, not a green format step (V1 calibrator note). The "cannot be green until Task 11" claim is not what the bullet requires.
- Its mode row does not notice that the plan never stages the launcher (plan:203), so even a later mode check would print nothing.
- Every row carries the label MEDIUM while its text says Blocking (V1 rows 1-5); labels are information only, but it reads as unsure.

**Concessions**
- Row 2 (C-002) is wrong as graded. The executor takes a start snapshot including uncommitted prior-task edits (SKILL.md:131-132) and reviews `git diff "$start"` (SKILL.md:145-146); "for this task" (plan:209) then means that increment, which holds only the seven paths (`make sync-dev` writes ignored `.claude/`). The check runs. At most a Note: the literal command lacks `"$start"`. My "could not check" note (V2 line 76) was the gap.
- Rows 4, 5 and 9 are under-graded. The full-suite row (spec:153) and the mode row (spec:150) are steps the spec's verification table names and the plan omits: Blocking (Missing), as V1 says. Plan:77 is a stated check that cannot run when Task 3 completes: Blocking (Decision) under "Broken plan check". I applied that rule to row 1 and should have applied it to row 9.
- By the same "pass a named check while a stated behaviour is absent" test, my row 6 arguably should be Blocking (Missing) too; I graded it Medium.
- Row 7 (C-009) is real only under dependency-order execution; the executor runs in source order (SKILL.md:118), so Task 5 always precedes Task 7. Note at most.
- Row 4's citation `tests/skills/test_worker_contract.py:3433-3481` is weak: those entries pin prose bullets of the skill that carry `gh`/`git` verbs (read at :3433-3483), not the VG-4 line, and ruff touches only Python code blocks in Markdown. The full-suite gap stands without it.
- Row 12's `python -m` half is weak: plan:210 runs through `uv run`, as do plan:76 and plan:115. Only "no command for the token stream" survives, as a Note.
- Row 13's nine false negatives were not verifiable by my calibrator.

**Shared assumptions**
- A-001: ACCEPT. SKILL.md:118 runs tasks sequentially in source order and Q3 (SKILL.md:149-151) reviews every `Ti.ACk` at the end of its own task against the Q0 baseline, which keeps C-001 alive and dissolves C-009.
- A-002: QUALIFY. Drift is the least-wrong of the four post-execution categories for a plan defect, but it lumps unrunnable checks, missing checks and ordering errors into one count, so the grade cell, not the category, must carry the meaning.

**Per-point positions**
- S-001 to S-003: winner=EITHER; confidence=55%; V2's per-criterion list and wider coverage offset V1's tighter grading and higher calibration (0.73 against 0.70).
- C-001: winner=V2; confidence=60%; both grade Blocking (Decision), and V2 adds the verified consequence that the hook pattern (plan:107) reformats `SKILL.md` before Task 8 edits it.
- C-002: winner=V1; confidence=80%; SKILL.md:131-132 and :145-146 give each task a start-tree baseline, so plan:209 is runnable as a task-relative diff.
- C-003: winner=V1; confidence=85%; plan:77 needs a pull-request log that cannot exist when Task 3 completes, a broken stated check, so Blocking (Decision).
- C-004: winner=V1; confidence=80%; spec:153 names the full-suite step and no task runs it (plan:149, 211), which is Blocking (Missing), and my extra citation is weak.
- C-005: winner=V1; confidence=75%; spec:150 names the mode check and plan:57 omits it, Blocking (Missing), though V2's staging detail (plan:203) should be merged in.
- C-006: winner=V2; confidence=65%; both Blocking (Missing), and only V2 shows plan:166 is circular, so a wrong VG-4 quoting passes Task 8.
- C-007: winner=V1; confidence=60%; plan:210 runs under `uv run`, so the project-rule complaint is weak; only the missing token-stream command is a Note.
- C-008: winner=V2; confidence=75%; spec:43-45, 123, 125 state behaviours that no bullet of plan:57-60 checks.
- C-009: winner=V1; confidence=65%; plan:146 does need Task 5's edit (`.pre-commit-config.yaml:131` still holds `rev: v0.15.20`), but source-order execution (SKILL.md:118) runs Task 5 first, so it cannot fail.
- C-010: winner=V2; confidence=70%; plan:203 formats seven named paths while plan:208 requires all of `src/ tests/` to pass, and Tasks 6 and 8 edit Python outside that list.
- C-011: winner=V2; confidence=60%; spec:182 names the literal command and no bullet runs it, though spec:129 explains why it is deferred.
- C-012: winner=V2; confidence=55%; spec:10 requires owner confirmation before merge, and plan:223 checks only for an "open items" heading, not that this item is in it.
- C-013: winner=V1; confidence=55%; both agree REQ-1 and REQ-13 are reference tokens (spec:3), and V2's extra mapping list is unverified.
- C-014: winner=V2; confidence=80%; spec:16 and spec:30 say four documentation files while spec:81-83 lists three.
- C-015: winner=V2; confidence=55%; the "Start state" lines (plan:61, 118, 167) sit under acceptance criteria but state nothing checkable, though plan:39 is checkable against the start snapshot.
- C-016: winner=EITHER; confidence=70%; both use Drift for every row, see A-002.
- X-001: winner=V1; confidence=80%; same evidence as C-002, the executor's start snapshot (SKILL.md:131-132).
- X-002: winner=V1; confidence=80%; a required step named in the spec's verification table (spec:153) and absent from the plan is Blocking (Missing) under the severity rule.
- X-003: winner=V1; confidence=80%; same rule for spec:150, and plan:203 makes it worse because the launcher is never staged.
- X-004: winner=V1; confidence=85%; under "Broken plan check" a stated check that cannot run as written at its task (plan:77) is Blocking (Decision).
- X-005: winner=V1; confidence=60%; `uv run python -m` goes through uv, and the plan uses `uv run python -c` elsewhere without complaint (plan:76, 115).
- A-001: winner=V1; confidence=70%; V1 reasoned from the executor's source-order rule and baseline, which V2 left unchecked (V2 line 76).
- A-002: winner=EITHER; confidence=60%; both made the same choice and neither justified it.

**Rows I would withdraw**
- Row 2: withdraw as Blocking; keep only a Note that the command should read `git diff --stat "$start"`.
- Row 7: downgrade to a Note (add Task 5 to Task 7's `Depends on:` for honesty), since source order prevents the failure.
- Row 12: withdraw the `python -m` half; keep the missing token-stream command as a Note.
- Row 4: drop the `test_worker_contract.py` citation; keep the row, regraded Blocking (Missing).
- Rows 5 and 9: keep, regraded Blocking (Missing) and Blocking (Decision). Row 13: withdraw the unverified mapping list if no one can verify it.

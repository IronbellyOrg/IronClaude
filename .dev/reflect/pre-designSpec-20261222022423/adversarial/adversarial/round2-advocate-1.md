# Round 2 rebuttal: advocate for Variant 1

`plan:N` is a line of the plan, `spec:N` a line of source.md. I re-opened plan:100-227, spec:120-182, the "Review severity rule" and "Broken plan check" in reflect-reviewer.md (lines 117-124), and the executor protocol lines 100 and 116-118.

**C-001 (Task 5 hook run before the reformat): MOVE to V2 on detail, grade unchanged.**
Evidence: plan:116 runs `pre-commit run ruff-format --all-files` "after the reformat task", but the reformat is Task 11 (plan:199). The hook pattern at plan:107 covers `src/**/*.md`, and plan:157 requires the SKILL.md edit before any reformat, so an early run also reformats SKILL.md. Blocking (Decision) under Broken plan check: a check the plan states fails as written, and the plan step that causes it is Task 5's placement.

**C-004 / X-002 (full suite absent): HOLD Blocking (Missing).**
Evidence: spec:153 names `make test`; the plan names it nowhere (plan:149 runs `tests/cli/eval/` only). spec:173 says an unknown ruff caller "would fail only in `make test`", so a wrong plan passes every stated check while that behaviour stays broken. That is the rule's "pass a named check while a stated behaviour is wrong" test, so it is not Medium. V2's `test_worker_contract.py` pointer is weak, as its own advocate conceded, and I do not rely on it.

**C-005 / X-003 (mode check; the staging claim): HOLD my withdrawal, V2's Medium wins.**
Evidence: plan:45 creates the file at mode 755 "so that `git add` records 100755", and plan:57 tests `test -x`. A wrong launcher would have to pass `test -x` and still commit as 100644, which is a behaviour that would happen anyway. On staging: plan:203 says "Stage only `src/` and `repro/` paths" inside Task 11, which describes that task's own output. No task in the plan commits or stages anything, because Tasks 1 to 10 all create or edit files without staging them. The commit is made by the launch step (`/sc:pr-submit` and the `.dev/tasks` staging rule), so the missing staging of `scripts/ruff.sh` and `.ruff-version` is a defect of the launch step, not of the plan. At most the plan sentence is ambiguous, which is a Note. The absent `git ls-files -s` bullet is a real but Medium gap.

**C-006 (VG-4 gate never exercised): MOVE to V2.**
Evidence: both grade Blocking (Missing). plan:164-166 only grep text, and plan:166 proves the fallback from "unchanged text", so a wrongly quoted `uvx "ruff@$(cat .ruff-version)"` (plan:157) passes every Task 8 bullet. spec:155 asks for a run in both forms. The circularity point is V2's alone.

**C-009 (Task 7 grep needs Task 5): CONCEDE the grade, keep V2 as the finder.**
Evidence: plan:146 greps `.pre-commit-config.yaml`, and plan:139 lists only Task 6. But the executor ignores `Depends on:` fields (SKILL line 100) and runs tasks in source order (line 118), so Task 5 always runs first and the check cannot fail. A real but harmless form defect: Note, not Medium. V2 found it and I missed it.

**C-011 (literal command never run): HOLD for V1.**
Evidence: spec:129 and spec:165 route the literal `uv run ruff format --check src/ tests/` to the section 7 text and an amended criterion, and plan:175 and plan:218 carry that text. Running a command the spec says is not the gate is not a missing step.

**C-012 (owner confirmation): HOLD for V1.**
Evidence: plan:218 tells the author to record "the direction of the version flow needs the owner's confirmation" as an open item, so the content is delivered. plan:223 only checks the "open items" heading, which is a thin bullet (form), not a missing deliverable.

**C-015 (uncheckable bullets): CONCEDE to V2 as a Note.**
Evidence: plan:118 and plan:167 read "Start state: none, reads no runtime id at start: <path>", which states nothing a reader can run. Form only, so Note.

**A-001: MOVE to V1.** The executor protocol (line 100: depends-on ignored; line 118: source order; Q0 baseline per task) is what makes C-001 real, C-009 harmless and C-002 runnable. V1 checked it; V2 listed it as unchecked.

**A-002: HOLD EITHER.** reflect-reviewer.md line 122 and 124 put plan defects in the Deviations table and make the grade, not the category, drive the gate. Drift is the closest of the four classes.

Final list
C-001: winner=V2; confidence=60%
C-004: winner=V1; confidence=70%
C-005: winner=V2; confidence=65%
X-003: winner=V2; confidence=65%
C-006: winner=V2; confidence=65%
C-009: winner=V2; confidence=55%
C-011: winner=V1; confidence=58%
C-012: winner=V1; confidence=60%
C-015: winner=V2; confidence=55%
X-002: winner=V1; confidence=70%
A-001: winner=V1; confidence=65%
A-002: winner=EITHER; confidence=65%

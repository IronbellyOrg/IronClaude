# Round 2 rebuttal: advocate for Variant 2

`plan:N` is a line of the plan, `spec:N` a line of source.md. Re-opened this round: plan:40-227, spec:1-30 and 120-184, reflect-reviewer.md:117-124, sc-implement-protocol SKILL.md:98-119 and 129-147.

**C-001: HOLD, V2 wins, grade agreed.** plan:116 (Task 5) requires the hook run to pass "after the reformat task", which is Task 11 (plan:199), and the hook pattern at plan:107 matches `src/**/*.md`, so an early run also reformats SKILL.md before Task 8 edits it (plan:157): Blocking (Decision) under "Broken plan check".

**C-004 / X-002: HOLD my Round-1 concession, V1 wins.** spec:153 names `make test` and no task runs it (plan:134, 149 and 211 run only named test files); spec:173 says an unknown ruff caller "would fail only in `make test`", so a wrong plan passes every stated check while that behaviour is broken, which the "Before you write `Medium:`" test (reflect-reviewer.md:122) grades Blocking (Missing). I drop the `test_worker_contract.py` citation.

**C-005 / X-003: MOVE to V2's Medium (I conceded Blocking in Round 1; I reverse that).** plan:45 requires mode 755 on disk and plan:57 checks `test -x`, and git records the disk exec bit when the file is added, so 100755 is "a behaviour that would happen anyway" (reflect-reviewer.md:122); the spec row (spec:150) is still a named step left out, so Medium, not Note.
Staging question: I withdraw my Round-1 claim (U-006) that the staging gap makes this worse. No task commits, and plan:203 is the plan's only staging sentence; every plan check reads the working tree, so the unstaged `scripts/ruff.sh` and `.ruff-version` fail no plan check. Getting them into the commit is the launch step's job (whoever commits must `git add` every changed path), so it is a defect of the launch step, not the plan.
Can plan:203 "Stage only `src/` and `repro/` paths" give a wrong result if followed literally? Inside Task 11 it is correct: Task 11's seven paths are six under `src/` and one under `repro/`. Its word "only" leaves a half-staged index (Tasks 2-7, 9 and 10 unstaged), and a commit of the index alone would drop the launcher, CI, Makefile and pyproject edits; it would also skew a literal `git diff --stat` at plan:209 (index-relative), but not the executor's `git diff "$start"` (SKILL.md Q2, tree-relative). Both harms need a step outside the plan, so this is a Note: reword to "never stage `.claude/`; the launch step stages all changed paths".

**C-006: HOLD, V2 wins.** plan:166 proves the fallback from "unchanged text", so a wrongly quoted `uvx "ruff@$(cat .ruff-version)"` (plan:157) passes plan:164-166, and spec:155 asks for a run in both forms: Blocking (Missing).

**C-009: MOVE to V2 as finder, grade Note.** plan:146 greps `.pre-commit-config.yaml` while plan:139 lists only Task 6, but SKILL.md:100 ignores `depends-on` and SKILL.md:118 runs in source order, so Task 5 always precedes Task 7: an incomplete field, form only, Note. V1 did not raise it.

**C-011: CONCEDE to V1.** spec:165 routes the literal command to "section 7" text, spec:129 says it equals the gate only while the PATH ruff equals `.ruff-version`, and plan:175 and plan:218 carry that text, so not running it follows the spec.

**C-012: HOLD V2, grade Medium.** plan:218 tells the author to record the direction item, but plan:223 checks only that an "open items" heading exists, so a record that drops the item passes; spec:10 needs that confirmation "before merge". Not form only (it changes what the owner is shown), yet the plan text itself includes the item and the confirmation is an owner act at merge, not a plan behaviour, so Medium rather than Blocking.

**C-015: HOLD, V2 wins (Note), now agreed.** plan:61, plan:118 and plan:167 ("Start state: none, reads no runtime id at start: <path>") sit under acceptance criteria and state nothing a reader can run.

**A-001: HOLD, V1 wins.** SKILL.md:100 and 118 (depends-on ignored, source order) and the Q0 snapshot (SKILL.md:129-136) are what make C-001 real and C-009 harmless; V1 checked them, V2 left them unchecked.

**A-002: HOLD EITHER.** reflect-reviewer.md:122 makes the grade at the start of the "What diverged" cell drive the gate, so Drift on every row is the closest category and neither card justified it.

Final list
C-001: winner=V2; confidence=65%
C-004: winner=V1; confidence=75%
C-005: winner=V2; confidence=70%
X-003: winner=V2; confidence=70%
C-006: winner=V2; confidence=70%
C-009: winner=V2; confidence=55%
C-011: winner=V1; confidence=60%
C-012: winner=V2; confidence=55%
C-015: winner=V2; confidence=60%
X-002: winner=V1; confidence=75%
A-001: winner=V1; confidence=70%
A-002: winner=EITHER; confidence=65%

convergence note: after this round the advocates still disagree only on C-012 (V1 says no bullet is needed because plan:218 carries the item; V2 says Medium because plan:223 cannot catch its omission). The staging gap is agreed as a launch-step matter, with plan:203's wording a Note.

# Tier 1 reflection card: pre-execution review of the regenerated plan for issue 618

Plan: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/TASK-WF-designSpecRev1-20261222-030727.md` (238 lines, cited as `plan:N`). Source: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/source.md` (cited as `spec:N`). This is the second plan for the spec; the first plan failed review with 4 blocking, 7 Medium and 8 Note findings (`.dev/reflect/pre-designSpec-20261222022423/REPORT.md`). The spec now ends with a Revision 1 section (spec:186-213) that says what the regenerated plan must change.

## Coverage

- Parsed requirement ids: 8 (6 matched a task through `Covers:` lines; REQ-1 and REQ-13 are reference tokens at spec:3).
- Inferred rows: 101 (82 matched by containment). `coverage_pct` 0.75, `coverage_pct_union` 0.8073, `S_dev_density` 0.1927, `coverage_degraded: parsed-sparse`. The unmatched union rows are listed in `artifacts/coverage-summary.yaml`.
- Revision 1 requirements and the plan lines that carry them (checked against the plan): B1 (spec:192) to plan:122-124 (Task 5) and plan:220 (Task 11); B2 (spec:193) to plan:83 (Task 3); B3 (spec:194) to plan:223 (Task 11); B4 (spec:195) to plan:173 (Task 8, exact quoted command) and plan:221 (Task 11, both forms); M5 (spec:199) to plan:59; M6 (spec:200) to plan:62-64; M7 (spec:201) to plan:144 and plan:174; M8 to M11 (spec:202-205) to the decision-record task, body plan:229 and open-items check plan:235; the notes at spec:209-213 to plan:218, plan:148, plan:219, plan:212.

## Candidate deviations (analyzer view)

- F1. Contradiction inside the plan: the Constraints bullet at plan:28 says "No task stages or commits anything", while Task 2's first acceptance bullet at plan:59 runs `git add scripts/ruff.sh` to prove the recorded mode (spec:199 itself asks for that `git add` check, and spec:213 only says the reformat task stages nothing). Either the constraint or the check has to give way. Grade candidate: Medium.
- F2. Task 8 (plan:164) depends only on Task 1, but its acceptance bullet at plan:174 runs `scripts/ruff.sh format --check src/superclaude/pr_submit/fsm.py`, which needs the launcher of Task 2. Source order saves it; the dependency line is incomplete. Grade candidate: Note.
- F3. Task 6's bullet at plan:142 states an environment fact as an acceptance claim (`command -v uvx` prints `/usr/local/bin/uvx` here); on another machine the path differs. Grade candidate: Note.
- F4. Task 11 bundles seven checks (plan:217-223) including the full suite; a failure of `make test` at plan:223 leaves no partial path for the earlier six. This is a sizing remark, not a defect: the spec's verification plan puts them together (spec:145-153). Grade candidate: Note.
- F5. Task 2's check for exit 127 (plan:64) asks for "a temporary directory with symlinks only to the executables the script itself calls" without naming them; the executor has to read the script to know. Grade candidate: Note.
- F6. The reformat task's placeholder guard at plan:218 greps only `*.py` files for `SC_PLACEHOLDER`; Markdown skills or templates that rely on the exact old text `{{SC_PLACEHOLDER:data_model_code}}` (spec:11, spec:116) are not searched. Grade candidate: Medium (a consumer of the changed text may exist; the first review did not raise it).

## Risk surface

- Order: every check was read against the position of its task; none needs a later task's result as far as the card could see, but the claim holds only if tasks run in number order (F2 shows one dependency line is incomplete).
- Network: the checks at plan:60-61 and plan:221 need the package index to be reachable.
- Safety: no task reads or writes a secret; no task edits the Coder repository; `.claude/` is never staged (plan:19 and plan:28).

## Recommendations

- R1. Reword plan:28 to "No task commits anything; Task 2 stages `scripts/ruff.sh` once to prove its recorded mode" (resolves F1).
- R2. Add `Depends on: Task 2` to Task 8 (resolves F2).
- R3. Drop the machine-specific path from plan:142 (resolves F3).
- R4. Search the whole `src/` and `tests/` trees (not only `*.py`) for the exact old placeholder text, and name the result in the Task 11 check (resolves F6).

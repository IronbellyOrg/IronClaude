model_observed: claude-sonnet-5-6
## Position summary

Variant 1 is right on the two real blockers, gives usable fixes and finds two risks Variant 2 missed. It graded the unassigned fresh-install check too low, missed the gap in the test-isolation rule, and one of its two filter fixes does not work.

All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1766/`. "Plan", "source", "tests" and "installer" mean the plan file, `source.md`, `tests/cli/test_install_user_setup.py` and `src/superclaude/cli/install_user_setup.py`.

## Steelman of Variant 2

Variant 2 checks the plan clause by clause against the source and asks which task delivers each requirement. Reading only the code cannot catch that kind of gap. It correctly sees that the plan's by-hand run (plan:169) is a settings merge, not the fresh install the source requires (source:66, 90). It also sees that "pass a temporary home" (plan:23) is weaker than "temporary HOME and every path override, set before import" (source:83).

## Strengths claimed

1. The broken opt-out test is real. It switches off two pinned plugins (tests:309-311), then asserts no catalogue folder exists (tests:323). A third enabled pinned plugin makes the installer write it (installer:474-478).
2. It gives the fix: also switch off the new plugin at tests:307-311. Variant 2 gives none.
3. The filter word `pin` (plan:105) selects the new browser-version test (plan:73), which cannot pass before the browser task (plan:139-140).
4. "Already installed" depends on the recorded commit equalling the pin (installer:462-469). This is unverified for a plugin taken from a subfolder.
5. Two documents will keep saying the Orca check crashes: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:2075` and `docs/designs/issue-watcher.md:106` (also :640).

## Weaknesses identified in Variant 2

1. It states no fix for any finding.
2. It counts the notice test, caught by `unpinned`, as part of the filter defect, but plan:105 already allows that failure.
3. Its fifth finding is about the review's own requirements table, not the plan.
4. Its table says "Drift, MEDIUM" for findings its text calls Blocking.
5. It misses strengths 4 and 5.

## Concessions

- Variant 1 missed the isolation rule entirely.
- It under-graded the fresh-install check.
- Its first filter fix (Variant 1 line 33) is wrong as written (see E1). Its alternative, naming the test as a second expected failure, works.
- Its labels disagree (rows 4 and 5 say "Medium" in text and LOW in the table), and it gives no verdict.

## Per-point positions

- **S-001 (verdict):** Variant 2. FAIL is correct, though its count of four blockers is one too high; Note.
- **S-002 (labels, fixes):** Variant 1. Both label inconsistently, but only Variant 1 states fixes; Note.
- **C-001 (fresh-install check):** Variant 2. The plan records that it was not run (plan:34) but gives nobody the job before closing; Blocking (Missing).
- **C-002 (isolation):** QUALIFY. The gap is true, but I grade it Medium: the planned new tests replace program calls (plan:63), the browser fixture clears both overrides (tests:1122-1123), and the by-hand function reads none (installer:243-307).
- **C-003 (method):** QUALIFY. Variant 1 is stronger against code and Variant 2 against source clauses; this is not a finding, so no grade.
- **X-001 (is the check blocking):** Variant 2. It is a named acceptance check (source:66) whose result is needed to close (source:90); Blocking (Missing). Variant 1 is right that no build task on this machine can run it, so the fix is a named closing step.
- **X-002 (extent of filter defect):** Variant 1. Only the browser test makes the task unpassable; Blocking (Decision: the plugin task's acceptance check).
- **A-001 (shared assumption):** ACCEPT. Case 0 holds only the old Ponytail key as false (tests:287). The settings merge adds the new plugin as `true`, since its old id is absent and `None is False` is false (installer:267-271). The second run changes nothing, only TypeSafe is switched off afterwards, and test line 323 will fail; Blocking (Decision: source acceptance check 3, source:65).

## Extra points

**E1.** The calibrator is right. Without parentheses, `not playwright` applies only to `skill_creator`, so `pin` still selects the browser test. Correct filter:

`-k "(defaults or opt_out or pin or plugins or skill_creator) and not playwright"`

The notice test remains selected and remains the allowed failure.

**E2.** This is a real gap that neither card raised. I grade it Medium. The tests are still re-run (plan:31); only naming them in the pull request is missing (plan:34). Source:87 ties the rule to editing a shared file writer or program starter, and I see no planned task that does.

**E3.**
- **At import time:** the installer file reads neither the home nor an override (installer:40-74 are constants).
- **With a home passed explicitly:** yes, it can.
  - The browser folder lookup lets `PLAYWRIGHT_BROWSERS_PATH` or `XDG_CACHE_HOME` override that home (installer:563-566).
  - The two Orca program calls set no environment, so the child gets the real `HOME` (installer:321-327, 359-365).
  - The plugin and browser calls replace `HOME` but pass other overrides through (installer:533-534, 599).

So Variant 2's concern has substance beyond wording: passing a home is not full isolation. The planned tests fence these paths by replacing the calls.

Not checked: I ran nothing, and I did not trace what else the package loads when the installer is imported. Test-failure predictions come from reading the code.

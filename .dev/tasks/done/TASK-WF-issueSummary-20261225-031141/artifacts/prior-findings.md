review: 2 of 4

<!-- Saved by the coordinator from the reflect-reviewer's returned text. The reviewer's evidence block copied the changed lines of `diff -w` verbatim; this saved copy points to that diff instead of repeating it: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-024451/artifacts/plan.diff`. Everything else is the reviewer's text. -->

Candidate: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-024451/TASK-WF-issueSummary-20261225-024451.md` (sha256 1f7be3c4744fb859336150442e21307e7fb850201230109e0a36ef74eb0229c7)
Baseline: `.dev/tasks/archive/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md` (sha256 6a5745080b7983cdad73772a0aec773c19f31eaa44c0680c021a3096feb89f00)
Prior: `.dev/reflect/pre-issue-1247-20261225020635/REPORT.md` (sha256 5d2c2bf283ca925e93148559d92bac45367df9d27801ebb242906434dc43cd73)

The revised plan passes. The three earlier blocking faults are fixed, and I found no new blocking fault. There are two medium findings and two notes.

## Evidence block

BEFORE (baseline) and AFTER (candidate): the changed lines of the supplied `diff -w` output (12 baseline lines, 15 candidate lines), see the note at the top.

## Earlier blocking findings

**F1, the list of checks was read from a possibly stale copy of the base branch: resolved.**
- Line 66 now fetches the base branch first.
- A failed fetch fails validation and nothing is pushed (lines 20, 66 and 80).
- The merge-conflict path inherits this through "same base-branch reads" (line 100).

**F2, only a root `pyproject.toml` marked a repository as Python: resolved.**
- Lines 19 and 66 now count a root `pyproject.toml` or any `.py` file on the base branch.
- A failed file listing also fails validation.
- A `setup.py` project or a project kept in a subfolder now keeps the Python checks. The new side effect is N1 below.

**F3, the component-sync check was skipped when a repository declares its own checks: resolved.** This check (`make verify-sync`, called VG-5) confirms that the source files and their generated copies agree.

Both required wordings from the earlier report are met:
- **Judged in every mode:** repositories with a declared list (line 68), repositories with neither a list nor Python files (line 69), and the merge-conflict path (lines 102 and 112).
- **Passing without checks:** a cycle is marked `validated` with no command only when no rule matches and the sync check does not apply (lines 21, 70 and 105).

## New findings

**N1 (Medium, origin=changed): a non-Python repository with one helper script still cannot push.**
- **What happens:** under lines 19 and 66, a single `.py` file selects the Python checks. A repository without that tooling fails them, as it does today.
- **Missing guidance:** the temporary instruction for the Coder repository (run its own checks and record it) is printed only for repositories with no Python marker (line 70).
- **Why it does not block:** it stops the push rather than letting unchecked work through, the plan states the trade-off openly, and adding a check list cures it. How to recognise a Python repository is still an open decision.
- **What to put to the decision:** whether Coder holds any `.py` file is unverified. At the least, a failed run of the default checks with no declared list should also print the temporary instruction.

**N2 (Medium, origin=changed): one new test assertion cannot fail.**
- Line 108 asserts that section 6 of the merge-conflict instructions contains `VG-5`.
- That section already contains it twice (`conflict-mechanical.md` lines 135 and 136).
- The test therefore passes even if the new every-mode rule is never written. Lines 102 and 112 still require the rule.
- **Fix:** assert a phrase that only the new rule has, such as "Every mode, both tiers".

**N3 (Note, origin=changed): the temporary instruction is dropped when only the sync check ran.** It now sits inside the "nothing selected" bullet (line 70). A repository with no check list where the sync check did run never sees it. That combination is unlikely outside a Python repository.

**N4 (Note, origin=changed): two neighbouring merge-conflict lines read slightly at odds.** Line 101 says the Python path's status calculation is "unchanged". Line 102 adds that a missing sync-check result fails it. The existing function does not fail on a missing result, so line 101 should say "plus the rule below".

## Follow-up candidates

- N1 (Medium)
- N2 (Medium)
- N3 (Note)
- N4 (Note)

## What I covered

- **Read in full:** the revised plan, the earlier report, the requirements file and the supplied diff.
- **Checked against the real files:** the validation section of `SKILL.md`; section 6 and the publish steps of `conflict-mechanical.md`; `run_validation_gates` in `fsm.py`; searches of `tests/pr_submit/` for text the new fetch line could break (none found); a search of `finish-merge.sh` showing it compares against the recorded base commit, so the added fetch does not disturb a merge in progress.
- **Quotes:** I confirmed the changed lines by search in both the earlier and revised plans. The slug and decision lines matched by line number but were too long for the search to print. I read the revised ones in full, and the earlier ones come from the supplied diff.
- **Not done:** I ran no commands or tests and did not use the code graph. I did not recheck the earlier medium findings or notes. The fix map was used only as context.

verdict: PASS

scoped PASS: changed lines + prior blockers; 2 critical or major finding(s) deferred, demoted or withdrawn

The count of 2 is N1 and N2, which carry the MAJOR label but do not block.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"id": "N1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "one with only a stray `.py` helper keeps the gate list until it declares checks (F2).", "refs": ["REQ-1247003", "REQ-1247006"], "claim": "A non-Python repository with one helper .py file and no declaration still runs the Python gates, cannot push, and is not shown the interim rule."}
{"id": "N2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "`conflict_validation_status`, `no_applicable_command`, `VG-5` (F3), \"every command of the declaration\"", "refs": [], "claim": "The new conflict test's VG-5 assertion already passes on today's section 6, so it cannot detect a missing every-mode sync rule."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "In mode `none` the report adds: \"This repository declares no checks", "refs": ["REQ-1247006"], "claim": "A repository with no declaration where VG-5 ran never sees the interim rule sentence."}
{"id": "N4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "in `python_default` a failed or missing VG-5 result makes the status `failed`.", "refs": [], "claim": "The line saying the python_default status calculation is unchanged sits beside an added failure rule that the named function does not apply."}
```

# Reflect report (mode pre): plan for part 11 of issue 1766

## In plain words

Background: the plan moves the installers' "keep, or save a copy and replace" step into one function. It was reviewed before any code.
What each answer does: No answer needed; the two blocking findings go to the repair step.
Risks: built as written, one acceptance check could never pass and one small behaviour change would slip in.

Verdict: FAIL. Tier 2, two reviewers, adversarial merge (convergence 1.00). Calibrated card scores: Tier 1 0.37, reviewer 1 0.76, reviewer 2 0.59.

## Findings

| ID | Grade | Finding | Evidence |
|---|---|---|---|
| F1 | Blocking (Decision) | Plan line 56 requires `backup_if_differs` to be called only in `install_keep.py`; the hook installer also calls it and the plan forbids editing that file. | plan line 56; `src/superclaude/cli/install_hooks.py:307` |
| F2 | Blocking (Decision) | Plan lines 49 and 51 move the target-exists check inside each caller's `except`, so an error from it becomes a per-file failure, against plan line 19. | plan lines 19, 49, 51; `src/superclaude/cli/install_core.py:75`; `src/superclaude/cli/install_user_setup.py:112` |
| F3 | Medium | A non-`OSError` from the save step would be reported per file in four installers; the approver should accept that knowingly. | plan line 19 |
| F4 | Medium | The Task 2 test run omits `tests/cli/test_install_failures.py`. | plan line 57 |
| F5 | Medium | The plan never says `make test` passes before the commit. | `source.md` line 48; plan line 24 |
| F6 | Note | `_copy_tree` allows no saved-copy list; both callers pass one. | `src/superclaude/cli/install_user_setup.py:120` |
| F7 | Note | The pull request wording is missing from the plan. | `source.md` line 48 |

## Coverage

The source holds no requirement ids; 11 requirement spans were inferred by the plan's author and each was matched to a task (`reflection-card.yaml`). The reviewers found the pre-commit test run (F5) and the pull request wording (F7) under-delivered.

## Limits of this review

- The author of the plan and reviewer 1 run the same model (Sonnet 5.6); the executor class was not set by flag, environment or log.
- The calibrator ran on the same model class as reviewer 1 (calibrator diversity degraded); Opus was not used, on the owner's preference.
- Reviewer 2's reply was cut off after its second findings-block line; its three findings were taken from its table.
- The panel's collect and cluster stages were not run.
- The Tier 1 card was written by the plan's author and missed F1.

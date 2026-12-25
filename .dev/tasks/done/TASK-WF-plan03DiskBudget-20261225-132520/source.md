# The disk budget watcher survives a vanished folder, and its advice can be followed

## In plain words

Background: While evaluations run, a background watcher measures how much disk space the run folder uses and stops the run when it goes over the budget. Today, if a folder disappears while the watcher is measuring (which is normal, because temporary folders are removed), the watcher stops for good and the budget is no longer enforced. The advice it prints also names an option in a form the command does not accept (`--keep-home False`). This is part 3 of seven of issue 1763.
What each answer does: No answer needed.
Risks: Low. A run that goes over the budget and ends before the next measurement still exits 0; that is unchanged and recorded as not done.

Parent: issue 1763. Audit findings: C-0424, C-0515. Estimated size: about 2 hours (an estimate, not measured).
Full requirements: `.dev/brainstorms/20261225-053020-issue-1763-eval-harness/merged-requirements.md`, "Deliverable 3". Interfaces: `.dev/issues/1763/design-spec.md`, section 2.3.

## What it delivers

1. `_compute_usage` in `src/superclaude/cli/eval/disk_budget.py` walks the folder with `os.walk`, which skips a folder that vanishes, and reads each file's size inside one `try` together with the check whether the entry is a link. It still counts regular files only and does not follow links.
2. The advice text says to run without `--keep-home`. `docs/eval/retention.md` (line 138) changes in the same commit, because an existing test compares the two texts.

## Acceptance checks

- After a folder vanishes during a measurement, a later measurement still reports a run that is over the budget.
- The advice contains no plain option followed by `True` or `False`.
- `uv run pytest tests/cli/eval -q` and `make lint` pass. Only allowed files changed.
- The pull request has one line each for C-0424 and C-0515 and says "Refs" with this sub-issue's number.

## Tests that fail before the change (all in `tests/cli/eval/test_disk_budget.py`)

| Test | It asserts | Why it fails today |
|---|---|---|
| `test_poller_survives_a_vanished_folder_and_still_reports_a_later_breach` | The real watcher thread runs with a short interval. `os.scandir` fails once for one subfolder and `Path.rglob` raises. The oversize file is written only after the first failure, and a later measurement records the breach. | The old walk uses `Path.rglob`, so the thread ends and no breach is recorded |
| `test_usage_skips_only_the_vanished_folder` | With `os.scandir` failing for one subfolder, files elsewhere are still counted | Guard for the new walk; today's result depends on the Python version |
| `test_advice_gives_no_value_to_a_plain_flag` | No plain option of `eval run` is followed by `True` or `False` in the advice | The text contains `--keep-home False` |

The first test patches both functions on purpose: the test pipeline runs Python 3.10, where a patch of `os.scandir` alone would not notice a return to the old walk.

## Needs first

Nothing to build it.

## Parallel or not

It may be built beside every other part. If the owner's answer for part 1 is ERRORED, part 1 also edits `docs/eval/retention.md`; part 1 then merges first and this part is updated onto it. It merges after part 1.

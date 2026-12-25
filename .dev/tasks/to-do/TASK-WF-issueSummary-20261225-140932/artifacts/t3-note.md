# Task 3 note: the real claim run has not been observed

## In plain words

Background: issue 1796 asks, as its third acceptance criterion, that a real claim run whose estimator starts with a placeholder ends with estimate pieces. This work proves that sequence only with a test against the source scripts.
What each answer does: No answer needed.
Risks: until the installed guard on a machine is replaced, a real claim on that machine behaves as before the fix.

## What was shown here

- `tests/hooks/test_estimate_agent_guard.py::test_a_placeholder_written_first_can_be_replaced_by_the_finished_pieces` replays the sequence against the three source scripts (the guard, the read-before-overwrite check and the read recorder): placeholder written, second Write blocked, Read allowed and recorded, second Write allowed, finished pieces in `output.md`.
- The same test shows that without the guard's Read exception the sequence stops at the Read step with `outside-allowlist`.

## What was not done

- The real claim run on a machine was not run in this task and has not been observed.
- It needs a reinstall of the installed guard (the copy under the user's home folder), which only the coordinator may do. This work never edits the installed copy and never runs the installer.

## What a later real run must show to count

- `guard.log` in the run folder holds a line `Read allow` for the run's `output.md`, followed in the folder by an `output.md` with finished pieces (piece lines and one `- Total:` line).
- A run in which the estimator writes `output.md` once, complete, never reads the file, so it does not exercise the fix and does not count as this proof.

## How the coordinator makes the estimator start with a placeholder

- After the script that prepares the run folder has finished and before the estimator is started, the coordinator writes a one-line placeholder into the run's `output.md` by hand.
- The estimator's first Write is then a replacement of an existing file: the read-before-overwrite check refuses it until the estimator has read the file, and the guard must allow that read.
- Asking the estimator to write a placeholder itself does not work once Task 4 is merged, because its instructions then forbid a placeholder.

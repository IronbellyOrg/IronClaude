pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 7: Candidate S-03, the large-command speed cases
Acceptance criteria:
- T7.AC1: With the change applied the four cases and the slow control pass as described; local seconds before and after are in the note; the patch passes `git apply --check`.
- T7.AC2: The note says this reduces a test and needs the owner's yes.
Steps:
1. From the checkout root, before any edit, run `uv run pytest tests/hooks/test_launch_level_guard.py -k "test_speed_large_commands or test_speed_large_limit_catches" -q --durations=0 -p no:cacheprovider`. Save the output as `S-03-before.txt`.
2. Change only `LARGE_RUNS` (line 1032) to 10 and replace the two comment lines above it. Make no claim there about what the test asserts or how long a run takes.
3. Run the command of step 1 again, save it as `S-03-after.txt` and confirm 8 passed.
4. Save the patch with `git diff` of the test file, then remove it with `git apply -R`.
5. From the checkout root run `git apply --check --verbose` with the patch's full path, then `git status --short` on the test file; record each command as run, its output, exit code and the pytest summary lines in `S-03-check.txt`.
6. Recreate `S-01-check.txt` the same way (apply `S-01.patch`, run `uv run pytest tests/identity/test_ci_trial_workflow.py -q`, remove it, check, status). Do not change `S-01.patch` or `S-01.md`.
7. Write `S-03.md` with figures copied from steps 1 and 3; add unrounded control times first, then round.
8. Risk line: "A rare slow run has fewer chances to be seen: 10 timed runs instead of 100 per case. The time check fails only when the slowest timed run reaches 3.5 s. A guard that is slower on every run but stays under 3.5 s passes the time check, with 100 runs as well as with 10."
9. Slow control: the four control cases pass because each requires a deliberately slow wrapper to take longer than 3.5 s; they do not run the shortened loop. Expected saving: the three longest hosted cases took 45, 44 and 32 s (`artifacts/timing-evidence.md:26`); 101 to 11 runs, warm-up included, removes about 108 s of that plus an unmeasured share for the fourth case; unverified; the longest shard stays about the same because the two heaviest files are recorded at 484 and 483 s.
10. Before review, match every sentence of the note and the patch comment to its source or output line; fix or cut any that do not match.
differs-by: every factual sentence in the note and the patch comment is written from a named source line or saved output line, and a sentence with no such line is cut.

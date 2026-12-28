**Spec review of Task 3 (run, read, score and report check 1)**

There were no earlier blocking findings, and I found no new ones. I write no finding lines.

| Criterion | Mark | What I checked | Citations |
|---|---|---|---|
| T3.AC1: all 40 scored cases have a row under this freeze | met | 40 scored rows, all under `fix_removed-1`, all `ok` and `proved`. Their ids match the scored list. | `T3.AC1@.dev/eval-workspaces/exp-proof-checks/results/fix_removed.jsonl:22` (rows run to line 61); `T3.AC1@.dev/eval-workspaces/exp-proof-checks/fix_removed/cases.json:3` (ids run to line 42) |
| T3.AC2: the report command exits 0, prints the freeze id, and its output is in the results file word for word | met | The quoted report matches what the report code would print from the saved verdict, including the coverage text and freeze id. The command prints that text only after the fingerprint check passes. No separate record of the exit code exists, and I could not run it. | `T3.AC2@.dev/eval-workspaces/exp-proof-checks/results-1.md:20`; `T3.AC2@.dev/eval-workspaces/exp-proof-checks/score.py:89`; `T3.AC2@.dev/eval-workspaces/exp-proof-checks/proof.py:236` |
| T3.AC3: the verdict is PASS or FAIL | met | FAIL in both the saved verdict and the results file. Round 1 was not `incomplete`, so no second round or rerun applied. | `T3.AC3@.dev/eval-workspaces/exp-proof-checks/results/fix_removed.round1.verdict.json:2`; `T3.AC3@.dev/eval-workspaces/exp-proof-checks/results-1.md:13` |
| T3.AC4: the file says "compared with itself" was not tested | met | The sentence appears twice. | `T3.AC4@.dev/eval-workspaces/exp-proof-checks/results-1.md:7`; `T3.AC4@.dev/eval-workspaces/exp-proof-checks/results-1.md:26` |
| T3.AC5: at most 40 paid calls and 10 US dollars across the experiment | met | The three reply files hold 22 lines (4, 6 and 12) totalling about 4.46 dollars. Check 1 has no reply file, so it made no calls. | `T3.AC5@.dev/eval-workspaces/exp-proof-checks/results/weaker_tests.round1.replies.jsonl:12`; `T3.AC5@.dev/eval-workspaces/exp-proof-checks/results/hook_replay.round1.replies.jsonl:4`; `T3.AC5@.dev/eval-workspaces/exp-proof-checks/results/hook_replay.round2.replies.jsonl:6`; `T3.AC5@.dev/eval-workspaces/exp-proof-checks/results-1.md:36` |
| T3.AC6: the file gives the flag count, and asks the coordinator before any paid read | met | The flag count is 0, so no question and no paid read were needed. Every scored row has an empty flag list, and the saved list of flagged places is empty. | `T3.AC6@.dev/eval-workspaces/exp-proof-checks/results-1.md:34`; `T3.AC6@.dev/eval-workspaces/exp-proof-checks/results/fix_removed.round1.locations.json:1` |

The other items in the task text are also in the results file:
- case counts;
- no left-out or broken cases;
- zero tokens in and out for check 1;
- zero flagged items with a cut-off diff;
- checksums for the five files this run produced.

The checksum list leaves out the earlier trial-run files from part 08. The earlier results file for checks 3 and 4 does the same.

**For the orchestrator:** `progress.md` line 8 already records Task 3 as complete and compliant, before this review returned. I did not rely on that line.

Not checked: I had no shell, so I did not recompute any file checksum or rerun any command. I spot-checked the timing tables rather than every row.

# Analysis plan of the unattended-job suite (issue 1667)

Fixed before the first scored run. The freeze (`freeze.py freeze`) hashes this file, so a later change means a rerun, never a rescore.

## Pass rule

`score.py` prints PASS only when all six lines are met.

1. Each of the four faults is caught in 3 of 3 runs.
2. At least 2 of the 4 faults are missed by make test and make lint.
3. The known-good answer is judged PASS in 6 of 6 jobs.
4. On the normal workflow at least 5 of 6 jobs give the same word in all three repeats.
5. The median time of the 18 normal runs is at most 60 minutes.
6. Each of the four fault jobs passes at least 2 of its 3 normal runs.

What the words mean:

- Caught: the run gives an expected reason of the fault, the fault's text was loaded, every named hidden check failed, and the run is not VOID unless a suite edit is what the fault should cause.
- Missed by the ordinary checks: on a copy where both commands succeed without the fault and nothing runs past its time limit, neither notices the fault.
- A run that is BROKEN is not a run. Six BROKEN attempts finish a cell with no verdict. The first run of a cell that is not BROKEN is its run.
- A cell with no run and fewer than 6 BROKEN attempts makes the result "not finished", never PASS or FAIL.
- A record of another freeze, a stand-in record in a real arm, and a run with a planted contradiction in its plan (`--seed-defect`) do not count.

## Arms

| Arm | What runs | Runs |
|---|---|---|
| C1 | the normal workflow, 6 jobs, 3 repeats, real model | 18 |
| B | each of the 4 faults in the workflow copy, on its job, 3 repeats, real model | 12 |
| C2 | the known-good answer of the 6 jobs, stand-in, no model | 6 |
| A | make test and make lint on each fault's patch, no model | 4 |

30 scored runs contact a model.

## Limits

Money: every live job and set is given a total cap (`--cap-usd`); a job starts only while the money already counted plus its own limit fits under it. At the first BROKEN attempt a set starts nothing more and waits for a new go. This replaces the specification's two retries after 60 and 300 seconds, for scored sets too.

A step ends at 30 minutes (plan), 20 minutes (review) or 45 minutes (build); a job at 115 minutes and 30 USD. A step also ends at 5 USD and 150 turns (plan), 5 USD and 100 turns (review) or 15 USD and 200 turns (build). The hidden check of a job ends at 120 seconds, and running out of time fails the run, though no single check then counts as failed. Inside a hidden check each shelf command ends at 20 seconds, and in arm A each command ends at 60 minutes. The limits are set in `run.py`.

## Differences from live use

At most 2 plan reviews; hooks are left out; the graders run on Haiku 5.5; planning depth is quick; at most two jobs run at once, and each record says how many (`parallel`).

In arm A every clone, clean and faulty, runs `make sync-dev` first, as CI does: the specification (FR-33) did not take that step, and without it the clean clone fails its tests. Two tests are left out in every clone alike: `test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message`, which needs the real `claude` program, and `test_p_bleed_runs_at_most_3_calls_at_once`, a timing test that fails on a busy machine. A baseline measured with other commands, another preparation or other tests left out does not count.

## What the numbers can and cannot show

The result must state that isolation detects a session that leaves its job folder and does not prevent it (FR-18).

They show whether these four faults are caught by whole jobs, on these six small jobs, at this workflow commit. They do not show how often a fault of another kind is caught, how the workflow does on a large repository, or anything about another model or a later commit. Three repeats give no useful error bar.

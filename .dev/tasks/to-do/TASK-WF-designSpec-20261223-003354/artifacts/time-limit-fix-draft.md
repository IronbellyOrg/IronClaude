# Time-limit fault: fix design (not applied)

Blocks the final lock and the pilot (finding F32B.2). Apply after Stage 0 ends, never while it runs: no code is edited in this worktree before then. Ruling: coordinator, q-91eff9 and the correction to it, 2026-12-23.

## The rule

| A reply is refused as too late | Then |
|---|---|
| because of our own reruns | a fault: the run is INVALID, left out of the means, never scored 0 |
| because the model was too slow in its own try | a real result: it counts against the model, as now |

## Change (all in `eval/runner.py`; `eval/score.py`, `accept.py` and the command are not touched)

1. `_call` notes each job it launched more than once:

```python
        for tried in range(MAX_TRIES):
            if tried:
                unit.rerun.add(job.key)   # key: (role, subject, attempt, reviewer)
```

`_Unit` gains `rerun: set[tuple] = field(default_factory=set)`.

2. After each `accept` in `_map`, `_write` and `_review`:

```python
    def _judge_lateness(self, unit, job, done, row) -> None:
        """A reply our reruns made late is a fault; a try that was itself too slow counts."""
        if done["code"] != "timed_out" or job.key not in unit.rerun:
            return
        budget = Budget(**load(unit.run_dir).budget)
        if job.role == "reviewer":
            limit = budget.a_retry if job.attempt > 1 else budget.a_review
        else:
            limit = accept_mod.allowance(budget, job.role, job.subject, job.attempt)
        if row["seconds"] is not None and row["seconds"] <= limit:
            raise _Invalid(["late-rerun"])
```

3. The run's own wall limit (30 minutes) can also be used up by reruns. When a unit ends, if the run state holds a `deadline` budget event and `unit.rerun` is not empty, the run is INVALID (`deadline-after-rerun`).

If the change ever touches `eval/score.py`, the Stage 0 scorer check is repeated.

## Tests (`tests/review/test_review_handoff_eval_runner.py`)

A fake clock replaces `accept_mod.utcnow` and `runner.time.monotonic`; the fake client moves it.

1. First chunk launch fails after 600 s, the rerun replies at once: the run is INVALID with `late-rerun`; no score of 0.
2. One launch that itself takes 600 s and replies: no `late-rerun`; the refusal counts as now.
3. A rerun that is itself over the limit: counts as the model's result, no `late-rerun`.
4. The same as test 1 for the assembler's draft and for a reviewer.
5. A run that hits the wall limit after a rerun is INVALID; one that hits it with no rerun is not.

## Analysis plan

The locked plan of study `handoff-1402-20261223b` says, under "Time limit of a rerun", that the limit counts from the start of the try that gave the reply. That is the other repair, and it is not editable now (the file is in the preliminary lock). After Stage 0 and before the final lock, replace that section with:

> A reply that is refused as too late because of the eval's own reruns is a fault: the run is INVALID. A model that is too slow in its own try is a real result and counts against it.

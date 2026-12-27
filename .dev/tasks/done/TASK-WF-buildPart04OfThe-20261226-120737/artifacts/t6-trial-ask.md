# Ask for the real trial calls of part 04 (issue 1670)

## In plain words

Background: part 04 built the command `trial`, which makes one very short call to each model the experiment plans to use. It was tested only with stand-in replies; no real call has been made. The coordinator decides whether the real calls are started.

What each answer does:
- Yes: the coordinator has the command below run once; six paid calls of one turn each are made and their results are recorded.
- No: no call is made, and acceptance check 4 of the part file (one real call per model id) stays open.

Risks: six small paid calls. A model id that cannot be started is reported and is not replaced by another id.

## The six ids and their seats

| Seat (the job the model holds) | Model id |
|---|---|
| helper (the removal helper of side B) | claude-fable-5-2 |
| adviser a | gpt-6.3-astra |
| adviser b | claude-opus-5-5 |
| executor (the fixer shares this id) | claude-sonnet-5-6 |
| reviewer | gpt-6.1-terra |
| judge | qwen4-max |

The fallback id for adviser b, `muse-wonder-1.0`, is not tried by this command. It is tried only when it is named: `uv run python .dev/eval-workspaces/exp-subtract-first/run.py trial --id muse-wonder-1.0`.

## The exact command

```
uv run python .dev/eval-workspaces/exp-subtract-first/run.py trial
```

Run from the root of the checkout. It reads the ids from the plan values of `.dev/eval-workspaces/exp-subtract-first/PLAN.md` (key `seats`).

## Number of calls

6 calls, one per id, one after the other. Each call has the prompt `Reply with the one word: ready`, no tool, a limit of 1 turn and a limit of 120 seconds.

## What is recorded

- `.dev/eval-workspaces/exp-subtract-first/private/trial.json`: one entry per id with the id asked for (`requested`), the id that answered (`served`), the four token kinds (`tokens`), whether the tokens are only a lower bound (`partial`), the seconds, the names in the result record's `modelUsage` table (`models`) and whether the result record held a `duration_ms` (`timed`). A call that is broken has `broken` with the cause and the detail instead.
- `.dev/eval-workspaces/exp-subtract-first/private/trial/<n>.jsonl` and `<n>.stderr.log`: the transcript of call n with every known credential value replaced.
- `private/` is never committed.
- The command prints one line per id and returns 0 only when every id was served by itself with all four token kinds from a result record; otherwise 1.

## What the trial is meant to confirm

1. Each id can be started through the cleaned environment (the allow-listed environment of `sides.child_env`).
2. The result record of each planned model, the adviser models included, holds the four token kinds.
3. Whether the `modelUsage` table of each model names one model.

An id that cannot be started is reported and not replaced. In particular, when `claude-opus-5-5` (adviser b) cannot be started, the question goes back to the coordinator; no other model is put in its place by the command or by the worker.

## State

This plan started no real call. The folder holds no `private/trial.json`.

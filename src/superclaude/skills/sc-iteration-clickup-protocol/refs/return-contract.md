# S9 and the result block

Read at S9, and at every stop of a `--plan-run` start.

## After each verb

- Read the `ITERCLICK` line the verb printed.
- On a stop or wait, relay the block's `stop`, `escalations` and `next` to the person unchanged. Never Read a file that `next` names.

## finish

`finish --run <run folder>` ends a run: it scans for duplicates, writes `receipt.json` and the result block, and on a `--plan-run` start the contract file.

- A task made twice is `E-CLK-DUPLICATE-FOUND`, a finding: the outcome is `partial`. The person closes the extra task by hand with a comment and does not delete it.
- `result.md` and the record line name the path of `receipt.json`; the person copies it beside the published handoff.

## resume and status

For `--resume`, run `resume --run-id <run id>`, then the verb its `next=` names with `--run <run folder>` (with `--prepare` for `next=texts`) and the later verbs in table order, ending with `finish`. For `next=intake`, S0 did not finish, so start again with `--plan-run` (`refs/intake.md`).

For `--status`, run `status --run-id <run id>`: it reads live ClickUp again, writes one new `status/<stamp>.md` and prints the block.

## The result block

A verb that stops or waits, and `finish` and `status` when they end well, print one block last (a usage error prints none). Root key `iteration_clickup_return`, ten keys:

`run`; `step` (the last step recorded as ended, or null); `outcome`; `preview` (absolute path of `preview.md`, or null); `codes`; `counts`; `waits` (the decisions only a person can make); `escalations` (plain sentences for the person); `stop` (a code or null); `next` (what the person does next).

`outcome` is `awaiting-approval`, `complete`, `partial`, `skipped` or `stopped`.

## The contract file

The driver writes `<planning run dir>/clickup/return-contract.yaml` on a `--plan-run` start; the session reads and writes nothing there. Its fields are in `scripts/lib/state.py` and pinned by `tests/skills/test_iteration_clickup_return_contract.py`.

# S9 and the result block

Read at S9, and at every stop of a `--plan-run` start.

## After each verb

- Read the `ITERCLICK` line the verb printed.
- On a stop or wait, relay the block's `stop`, `escalations` and `next` to the person unchanged. Never Read a file that `next` names.

## finish

`finish --run <run folder>` ends a run. It takes one fresh listing of the search scope (a listing that stops at the page cap is a note in `result.md`, not a stop), writes `receipt.json`, sets the first line of `record.md` (`Status: complete` for the outcome `complete`, else `Status: incomplete`) and runs the planning driver's cleanup form once.

- A task made twice is `E-CLK-DUPLICATE-FOUND`, a finding: the outcome is `partial`. The person closes the extra task by hand with a comment and does not delete it.
- `result.md` and the record line name the path of `receipt.json`; the person copies it beside the published handoff.
- `ITERCLICK finish <ok|wait> outcome=<word> created=<n> closed=<n> changed=<n> duplicates=<n> unknown=<n> scan=<complete|incomplete>`

## resume and status

`resume --run-id <run id>` finds the run under the state root (the team file must be the run's own, else `E-CLK-CONFIG-INVALID`; no run is `E-CLK-RUN-NOT-FOUND`), takes `run.lock` (a held lock is `E-CLK-RUN-LOCKED`; `--take-over` with the person's quoted words moves it) and refuses a changed planning plan with `E-CLK-PLAN-NOT-READY` (start a new `--plan-run`). It marks the first unfinished or stale step and the later recorded ones unfinished, and makes no request: `ITERCLICK resume ok run=<id> next=<verb|none> stale=<steps|none> refresh=<true|false>`, plus `mode=prepare` when `next=texts`. For `next=intake`, S0 did not finish, so start again with `--plan-run` (`refs/intake.md`). For any other verb, run it with `--run <run folder>` (with `--prepare` for `next=texts`), then the later verbs in table order, ending with `finish`.

`status --run-id <run id>` reads live ClickUp again, writes one new `status/<stamp>.md` and prints the block. It makes no GitHub call and records no step.

## The result block

A verb that stops or waits, and `finish` and `status` when they end well, print one block last (a usage error prints none). Root key `iteration_clickup_return`, ten keys:

`run`; `step` (the last step recorded as ended, or null); `outcome`; `preview` (absolute path of `preview.md`, or null); `codes` (`push`, `rollover`, `handmade`: 12 hex characters or null); `counts` (nine counts: `create`, `unchanged`, `update`, `close`, `comment`, `reassign`, `leave`, `handmade`, `unknown`; `reassign` and `leave` stay 0 in this version); `waits`; `escalations` (plain sentences for the person); `stop` (a code or null); `next`.

`outcome` is `awaiting-approval`, `complete`, `partial`, `skipped` or `stopped`.

## The contract file

`<planning run dir>/clickup/return-contract.yaml` is written whole (temporary file, then rename). Keys: `worker_contract_version` (`"1"`), `worker_status`, `command` (the start command), `report_path` (absolute `preview.md`, else `result.md`, else null; null for the iteration-key stop), `artifacts` (an empty list), `blocked_question` (null), `reason`, then the block above.

| outcome | stop | `worker_status` | `reason` |
|---|---|---|---|
| `complete` | none | `succeeded` | null |
| `awaiting-approval` or `partial` | none | `partial` | null |
| `skipped` | `E-CLK-NO-TOKEN` | `failed` | `no_token` |
| `skipped` | `E-CLK-CONFIG-MISSING` | `failed` | `config_missing` |
| `stopped` | `E-CLK-ITERATION-KEY` | `partial` | null |
| `stopped` | any other code | `failed` | the code |
| `stopped` | none (an unexpected end) | `failed` | `unexpected` |

`worker_status` is `succeeded`, `partial` or `failed`.

## What this skill reads of a planning run

The planning run folder is read, except for the one file this skill writes there, `clickup/return-contract.yaml` (see `## The contract file`). The read contract is `iteration-plan-read/1`; its single source is the table `READ_CONTRACT` in `scripts/lib/inputs.py`, and every file and key below is taken from that table and from the readers that use it (`intake_test`, `plan_projection`, `plan_hash`). A run that fails the intake test is `E-CLK-PLAN-NOT-READY` (the detail names the first failed condition); a file whose shape the contract does not know is `E-CLK-PLAN-SHAPE`.

Each file has one block of two bullets. "read" lists every key the code reads from that file; a key marked "(plan hash only)" is not looked up by name and only enters the plan hash, and every other key is looked up by name. "not read" lists the keys that `inputs.py` does not look up, because the planning skill's first increment does not write them (`READ_CONTRACT` flags them False and `unwritten_keys()` lists them) or because another part of this skill, named in that file's block, handles the file itself. A key appears in exactly one of the two bullets of its file's block, and a file name that appears in several blocks (`plan/map.json` and `plan/*`) is judged per block.

### `state.json`

- read: `waves.<n>.status`, `qa.plan`
- not read: `waves.<n>.ended`, `plan_hash`

### `record.md`

- read: `first line`, `wave <n> not built in this version`
- not read: none

### `facts.json`

- read: `iteration.id`, `iteration.title`, `iteration.start`, `iteration.end`
- not read: none

### `approvals.tsv`

- read: `plan_hash`, `line`
- not read: none

### `config.lock.json`

- read: `people[].id`, `people[].name`, `people[].role`, `features[].id`, `features[].name`, `time_zone`, `clickup_skill`
- not read: none

The keys of this file that feed the waves up to the plan approval also enter the plan hash.

### `keys.tsv`

- read: `key`, `repo`, `number`
- not read: none

The whole file also enters the plan hash.

### `plan/map.json`

- read: `schema`, `features[].id`, `features[].stories`, `tasks[].id`, `tasks[].feature`, `tasks[].person`, `tasks[].themes[].stories`, `stories.<key>.title`, `stories.<key>.task`, `iteration` (plan hash only)
- not read: `iteration id`, `iteration start`, `iteration end`

The iteration's title and dates come from `facts.json`, not from this file. The whole file also enters the plan hash through `plan/*`.

### `handoff/features/*.md`

- read: `text between BUILT-START and BUILT-END` (plan hash only)
- not read: `the feature's text for the S3 worker`

`inputs.py` does not look the feature files up. The driver checks, for each feature item, whether `handoff/features/<feature id>.md` exists, and the S3 text worker is given the path of each file that exists; a missing file is the usual case and is no error. The text between `BUILT-START` and `BUILT-END` of each file also enters the plan hash through `handoff/*`.

### `rulings.tsv`

- read: `whole file` (plan hash only)
- not read: none

Its `config-change` rows are left out of the hash.

### `apply-plan.tsv`

- read: `whole file` (plan hash only)
- not read: none

### `cards/*`

- read: `whole file` (plan hash only)
- not read: none

A file whose name starts `.tmp-` is left out of the plan hash (`_files_under` in `inputs.py`).

### `plan/*`

- read: `whole file` (plan hash only)
- not read: none

A file whose name starts `.tmp-` is left out of the plan hash (`_files_under` in `inputs.py`).

### `handoff/*`

- read: `text between BUILT-START and BUILT-END` (plan hash only)
- not read: none

A file whose name starts `.tmp-` is left out of the plan hash (`_files_under` in `inputs.py`).

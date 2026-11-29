# Live acceptance check for issue 766 (for the coordinator or a person)

Status: NOT DONE. This worker did not run a live sweep. WC-16 (`src/superclaude/core/WORKER-CONTRACT.md`) keeps `/sc:sweep` in the coordinator or person session; `/sc:sweep` is on the never-as-worker list.

## What to run

Run it from the checkout that holds this change, against a Run that has more than 100 workers (the issue's own Run `run_3c5063203944` had 101 workers on 2026-11-24 if it still exists; any large live Run does), once with the old code and once with the new code if both can be built, or at least once with the new code:

```text
/sc:sweep --run <large Run id> --window 6h
```

or the same through the CLI, which prints one JSON object that names the report path:

```text
uv run superclaude sweep run --run <large Run id> --window 6h
```

The report is written under `<root>/.dev/sweeps/`. Read the Markdown report and, if you ran the CLI, the JSON object it printed.

## What to record

Write each value below next to its name; write "Not known yet" until you have read it.

- Worker count in the Run: `page.total` of `orca orchestration worker-list --run <id> --json` read by hand, and the worker rows the report shows (`rows` with an `orca:` id).
- Coverage of the worker list: the `orca worker-list <id>` source rows in `## Source coverage` (the first page, each `page N` row, and any `orca worker-list <id> rows` gap row with its reason such as `100 of 101 workers read`, `page cursor missing`, `page cursor repeated`, `page cursor refused`, `more than 50 pages`, or a time-budget reason).
- Whether the header line `[Orca rows: worker list not read in full; total is a lower bound (see Source coverage)]` is present (it means a worker was not read).
- Shows: the count of `orca worker-show` source rows that are read, and the count that are unscanned with each reason (`show cap reached`, `time budget reached (90 s)`, `orca unavailable`, call failed).
- The `bound_reached` count and `total_is_lower_bound` in the JSON summary.
- Unknown count: the count of rows whose class is `could not determine`, and how many of those carry the note `session start not observable: transcript tail only` and how many carry `outside root` in a contract source row.
- Class changes: which rows are now `finished` that the old code reported as `could not determine` (compare with a report from before this change, or with the dated figures of the issue).
- Wall time of the sweep (start to the printed report path), and whether it stayed under the 90-second time budget.

## What to compare against

The issue's figures (99 of 100 workers `could not determine`, 35 `outside root` contract rows, 61 finished matches overridden by the tail rule, 5 threads about 4.6 times faster) are dated measurements from 2026-11-24 on an older build. They are not a baseline this check must reproduce. Current live counts and timings: Not known yet.

## Open point the live run can settle

No capture of a real second page of `worker-list` exists in the repository: the issue's capture showed `total: 101` with `hasMore: false` and 98 to 100 workers read. If the live Run shows such a `total` above the rows read with `hasMore` false, the sweep reports it as `orca worker-list <id> rows` with `N of M workers read`. Record that as found, and do not treat it as a defect of the paging code until the cause is known. Also record whether Orca accepts `--limit` and `--cursor` together with `--run` on the live CLI (the change relies on that form, taken from `src/superclaude/cli/sweep/ledger.py` and `src/superclaude/cli/observe/adapter.py`); a refusal appears as a `page 2` row with the call's reason.

# Task plan: split the Larkmoor station ingest job into stages
Status: ready for implementation
Repository: `larkmoor-ingest`
Owner: Ingest team

## 1. Context
The Larkmoor network has 420 weather stations. Each station sends one file every 10 minutes to a
shared gateway. One scheduled job, `ingest/legacy_ingest.py` ("the legacy job"), downloads the files,
parses them, checks them, writes them to the SQL database and updates the hourly summaries.

The legacy job takes 7 minutes in a typical cycle and 9 min 40 s in the worst recorded one. Any error
makes the whole cycle start again from the download. We will replace it with five stages, each of
which can be retried on its own: `fetch`, `parse`, `validate`, `load`, `aggregate`.

### 1.1 Volumes

- 420 files per cycle, 6 cycles per hour, 60,480 files per day.
- 10 readings per file (one per minute), 4,200 rows per cycle, 604,800 rows per day.
- Average file size 6 KB, about 363 MB of raw files per day.
- The spool volume `/var/spool/larkmoor` has 20 GB.

### 1.2 Station files

A file is named `<station_id>_<YYYYMMDDTHHMM>.csv`, for example `LM0123_20270104T0910.csv`. It has one
header line and ten data lines. All times are UTC. Files appear in the gateway outbox by atomic
rename and never change afterwards.

| Field       | Unit in file      | Stored column  | Stored unit | Valid range (inclusive) |
|-------------|-------------------|----------------|-------------|-------------------------|
| temperature | tenths of °C      | `temp_c`       | °C          | -50 to 55               |
| pressure    | hPa               | `pressure_pa`  | Pa          | 85,000 to 108,000       |
| wind speed  | knots             | `wind_ms`      | m/s         | 0 to 75                 |
| humidity    | %                 | `humidity_pct` | %           | 0 to 100                |
| rain        | mm in the minute  | `rain_mm`      | mm          | 0 to 10                 |

### 1.3 How the legacy job behaves

- It runs every 10 minutes, at minutes 0, 10, 20, 30, 40 and 50.
- It lists the gateway outbox and loads every file that is not in its own list of loaded files.
- It never removes files from the outbox. The gateway purges each file 48 hours after it appears.
- It inserts into `observations` and skips any (`station_id`, `observed_at`) pair already present.
  That pair has a unique constraint. Each row also stores its `source_file`.
- It recomputes `hourly_summary` for every hour it touches.
- `legacy_ingest.py --from-dir <dir>` loads raw files from a local directory. This mode ignores the
  list of loaded files, and adds the files it loads to that list.

## 2. Goals and constraints

1. A failure in one stage is retried without repeating the earlier stages.
2. Rows are in `observations` within 6 minutes of the cycle start, at the 95th percentile.
3. On-call is alerted within 15 minutes of a stage stalling.
4. The legacy job must keep producing complete output until cutover.
5. The gateway accepts at most 12 connections at once. The legacy job uses 4 of them.
6. The columns of `observations` and `hourly_summary` do not change. Other teams read them.
7. Until cutover, the new stages write only to `observations_shadow` and `hourly_summary_shadow`.
8. The on-call runbook `docs/runbooks/ingest.md` must explain retry and replay before cutover.

Out of scope: new sensors, changes to the gateway, and changes to the station file format.

## 3. Target design

    fetch -> parse -> validate -> load -> aggregate

- Each stage has one worker. It polls the `stage_runs` table every 15 seconds and takes the oldest
  `pending` run for its stage.
- Stages exchange files on the spool volume, in `raw/`, `parsed/` and `validated/`.
- Every output file is written under a temporary name and then renamed.
- Expected time per cycle: fetch 60 s, parse 20 s, validate 10 s, load 20 s, aggregate 30 s, plus up
  to 60 s of polling delay between stages.

## 4. Tasks

Do the tasks in the order given. Each one is a separate change with its own review.

### Task 1: Add the stage tables

Files to change:
- `migrations/0031_stage_tables.sql` (new)
- `tests/test_migrations.py`

Steps:
1. Create `stage_runs` with the columns `id`, `cycle_start`, `stage`, `status`, `attempt`,
   `created_at`, `started_at`, `finished_at`, `duration_ms`, `row_count` and `error_text`.
2. Allow the status values `pending`, `running`, `done` and `failed`. Make (`cycle_start`, `stage`)
   unique.
3. Create `fetched_files` with `file_name` (unique), `size_bytes`, `cycle_start` and `fetched_at`.
4. Create `observations_shadow` and `hourly_summary_shadow` with the same columns and constraints as
   the live tables.
5. Write the down migration, which drops these four tables only.

Acceptance criteria:
- `./dev check-migrations || true` exits with status 0 after an up, down, up sequence.
- A second `stage_runs` row with the same `cycle_start` and `stage` is rejected.

### Task 2: Build the stage runner and configuration

Files to change:
- `ingest/runner.py` (new), `ingest/cli.py` (new), `config/ingest.toml` (new)
- `ingest/legacy_ingest.py`
- `tests/test_runner.py` (new)

Steps:
1. Add the settings `legacy_enabled = true`, `fetch_enabled = false`, `ingest_target = "shadow"` and
   `fetch_start = ""`. They are read at the start of every run, so a run in progress is not affected.
2. Make the legacy job exit at once when `legacy_enabled` is false. `--from-dir` ignores the setting.
3. Create a `pending` run for `fetch` every 10 minutes while `fetch_enabled` is true.
4. When a worker takes a run, set it to `running` and add 1 to `attempt`. Workers take only `pending`
   runs, so a run in `done` is never picked up again.
5. Add `finish_run(run, row_count)`. In one transaction it sets the run to `done`, stores
   `duration_ms`, and creates the `pending` run for the next stage. Every stage calls it itself.
6. Stop a stage after 4 minutes. Return a run that raised an error, or that has been `running` for
   more than 5 minutes, to `pending`. After the third attempt set it to `failed` instead.
7. Add `ingestctl retry <cycle_start> <stage>`, which sets a `failed` run to `pending` and `attempt`
   to 0.

Acceptance criteria:
- A test stage that raises an error twice and then succeeds ends in `done` with `attempt` = 3.
- A test stage that always raises an error ends in `failed` after exactly 3 attempts.
- With `legacy_enabled = false`, a scheduled legacy run exits with status 0 and writes no rows.

### Task 3: Build the fetch stage

Files to change:
- `ingest/stages/fetch.py` (new)
- `tests/test_fetch.py` (new)

Steps:
1. List the outbox. Ignore files already in `fetched_files` and, if `fetch_start` is set, files whose
   name carries an earlier time.
2. Take at most 1,500 files, oldest first. The rest wait for the next cycle.
3. Download with 6 parallel connections to `raw/<cycle_start>/` and compare each size with the listing.
4. Insert the `fetched_files` row once the file has its final name.
5. Delete the file from the gateway outbox once its `fetched_files` row is committed.
6. Call `finish_run` with the number of files fetched in this cycle.

Acceptance criteria:
- 420 files on the test gateway are fetched in under 60 seconds.
- If the worker is killed halfway, the retry ends with 420 files on disk and 420 `fetched_files` rows.
- A file whose size differs from the listing gets no `fetched_files` row.

### Task 4: Build the parse stage

Files to change:
- `ingest/stages/parse.py` (new), `ingest/units.py` (new)
- `tests/test_parse.py` (new), `tests/test_units.py` (new)

Steps:
1. Read every file that `fetched_files` lists for the cycle.
2. Convert each field to its stored unit and round to two decimals:
   - Temperature: divide by 10 to get °C.
   - Pressure: multiply by 100 to get Pa.
   - Wind speed: multiply by 0.27778 to get m/s.
   - Humidity and rain: no conversion.
3. Store an empty field as null, never as 0.
4. Write lines that cannot be parsed to `rejects/<cycle_start>.csv` with the file name and line
   number, and continue with the next line.
5. Write the rows, with `source_file`, to `parsed/<cycle_start>.csv` and call `finish_run`.

Acceptance criteria:
- A raw temperature of `215` gives 21.5 °C and a raw pressure of `1013.2` gives 101,320 Pa.
- A file with one broken line gives 9 parsed rows and 1 reject.

### Task 5: Build the validate stage

Files to change:
- `ingest/stages/validate.py` (new), `config/ranges.toml` (new)
- `tests/test_validate.py` (new)

Steps:
1. Copy the valid ranges from section 1.2 into `config/ranges.toml`.
2. Set `quality` to `suspect` if any value in the row is outside its range, otherwise to `ok`. A null
   value does not make a row `suspect`.
3. Write all rows to `validated/<cycle_start>.csv` and call `finish_run`.

Acceptance criteria:
- A humidity of 100 gives `ok` and a humidity of 101 gives `suspect`.
- The output has the same number of rows as the input.

### Task 6: Build the load stage

Files to change:
- `ingest/stages/load.py` (new)
- `tests/test_load.py` (new)

Steps:
1. Read `validated/<cycle_start>.csv` and count the rows.
2. Call `finish_run` with the row count.
3. Open a new transaction, upsert the rows on (`station_id`, `observed_at`) in chunks of 1,000, and
   commit once after the last chunk.
4. Choose the table from `ingest_target`: `observations_shadow` for `shadow`, `observations` for
   `live`.

Acceptance criteria:
- Loading the same batch twice leaves the row count of the table unchanged.
- A batch of 4,200 rows loads in under 20 seconds.

### Task 7: Build the aggregate stage

Files to change:
- `ingest/stages/aggregate.py` (new)
- `tests/test_aggregate.py` (new)

Steps:
1. Find the stations and hours that occur in `validated/<cycle_start>.csv`. An hour runs from hh:00
   inclusive to the next hh:00 exclusive.
2. For each, recompute mean temperature, mean pressure, maximum wind, mean humidity and total rain
   from all `ok` rows of that hour in the target table.
3. Upsert the results into the summary table that matches `ingest_target`, then call `finish_run`.
   As this is the last stage, `finish_run` creates no further run.

Acceptance criteria:
- A reading at 10:00 counts towards the 10:00 hour and not the 09:00 hour.
- A late file for an earlier hour updates the summary of that earlier hour.

### Task 8: Add the dashboard and alerts

Files to change:
- `ops/dashboards/ingest.json` (new), `ops/alerts/ingest.yaml` (new)

Steps:
1. Add the panel "Rows per cycle" from `row_count` of the `load` runs.
2. Add the panel "Stage duration (seconds)", plotting `duration_ms` divided by 60,000 per stage.
3. Add the alert `stage_failed`, which fires as soon as a run is set to `failed`.
4. Add the alert `stage_stalled`, which fires when a run is not `done` 25 minutes after `created_at`.
5. Evaluate both alerts every minute and send them to the on-call channel.

Acceptance criteria:
- In staging, a stage forced to `failed` raises `stage_failed` within 2 minutes.
- In staging, stopping the `parse` worker raises `stage_stalled`.

### Task 9: Add spool cleanup

Files to change:
- `ingest/cleanup.py` (new), `tests/test_cleanup.py` (new)

Steps:
1. Run the cleanup once a day at 03:05 UTC.
2. Delete `raw/`, `parsed/` and `validated/` data for cycles that started more than 72 hours ago.
3. Skip any cycle that does not have all five stages in `done`.
4. Delete files in `rejects/` after 30 days.

Acceptance criteria:
- A cycle with a `failed` stage keeps its files, whatever its age.
- A dry run (`--dry-run`) lists the files and deletes nothing.

### Task 10: Add the shadow comparison and copy commands

Files to change:
- `ingest/compare.py` (new), `ingest/cli.py`, `tests/test_compare.py` (new)

Steps:
1. Add `ingestctl compare-shadow`. It compares live and shadow rows from `fetch_start` up to the last
   hour that ended more than 2 hours ago.
2. Treat values as equal within 5 Pa for pressure and 0.05 for all other columns, in stored units.
3. Report the percentage of live rows that have an equal shadow row, and list the others.
4. Add `ingestctl copy-missing --hours <n>`. It copies shadow rows that are absent from
   `observations` and recomputes `hourly_summary` for the hours concerned.

Acceptance criteria:
- With one of 1,000 test rows changed, the report shows 99.9 % and lists that row.
- A second run of `copy-missing` copies 0 rows.

## 5. Rollout

### 5.1 Phase 1: staging

Run all stages in staging with 40 stations for 2 days. Continue when no run is in `failed`, apart from
those forced for the Task 8 checks.

### 5.2 Phase 2: shadow run in production

1. Deploy with `ingest_target = "shadow"` and leave the legacy job on.
2. Set `fetch_start` to the next full hour, then set `fetch_enabled = true`.
3. Run both pipelines side by side for 7 full days.
4. Continue when `compare-shadow` reports at least 99.9 % and `load` finishes within 6 minutes of the
   cycle start at the 95th percentile.

### 5.3 Phase 3: cutover

1. Two minutes after a cycle starts, set `legacy_enabled = false` and `fetch_enabled = false`.
2. Wait until the legacy run has ended and no stage run is `pending`, `running` or `failed`.
3. Set `ingest_target = "live"` and `fetch_start = ""`.
4. Run `ingestctl copy-missing --hours 24`.
5. Set `fetch_enabled = true`. Note the `cycle_start` of the first new run as the cutover cycle.
6. Check that the first three cycles reach `done` in all five stages.

### 5.4 Rollback

Rollback is possible for 7 days after cutover. Use it if wrong or missing rows are found in the live
tables and cannot be fixed within 4 hours.

1. Set `fetch_enabled = false` and stop the five workers.
2. Delete from `observations` the rows whose `source_file` was fetched in the cutover cycle or later.
3. Run `legacy_ingest.py --from-dir` on every `raw/<cycle_start>/` directory since the cutover cycle.
4. Set `legacy_enabled = true` and check that the next legacy cycle ends without errors.

### 5.5 Phase 4: removal

Once the 7-day rollback period has passed without a rollback, delete `ingest/legacy_ingest.py` and the
`legacy_enabled` setting, and drop the two shadow tables in a new migration.

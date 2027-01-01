# Ferry Timetable Service: Move from Flat Files to a Database
Status: ready for implementation. Owner: timetable service team.

## 1. Context and constraints
### 1.1 Current state
- `timetable-api` is a web service with 4 instances. It answers timetable requests from
  CSV files held in memory and checks for replaced files every 60 seconds.
- There are 14 routes and 3 seasons (2026S, 2026W, 2027S), with one file per route and season.
  That is 42 files in `data/timetables/`, for example `R07_2027S.csv`, with about 63,000 sailings.
- A summer season runs from 1 April to 30 September, a winter season from 1 October to 31 March.
  No season is added or removed while this plan is being carried out.
- The publish job `jobs/publish.py` runs daily at 04:30 local time and on demand. It reads a full
  export of 42 files from `data/incoming/` and replaces the files in `data/timetables/`.
- Port, route and vessel names are in `data/reference/`: 9 ports, 14 routes and 11 vessels. These
  files are changed through the repository, not by the publish job.

Columns of a timetable file, with one example row:

```
route_code,service_date,departs_local,arrives_local,vessel_code,note
R07,2027-07-16,23:40,00:25,V03,
```

- `service_date` is the local calendar date of departure. `note` has at most 200 characters.
- Departures run from 04:30 to 00:50, and every sailing has arrived by 01:45. No time falls into
  the hour in which the clocks change.
- On peak days a relief vessel leaves on the same route at the same minute as the scheduled vessel.
  Each of the two has its own row, and passengers must see both.

### 1.2 Goal
The API answers every request from a relational database. The timetable files and the code that
reads them for the API are gone. The editors keep delivering their export to `data/incoming/`.

Out of scope: fares, live vessel positions and the editors' own tools.

### 1.3 Constraints
- **C1 Same answers.** Status codes, response bodies and order stay as they are. Sailings are
  sorted by departure time, then by vessel code.
- **C2 Local dates.** All ports use one local time zone (UTC+1 in winter, UTC+2 in
  summer). Dates and times in requests and responses are local.
- **C3 Speed.** The 95th percentile (p95) of response time is at most 120 ms at 80 requests per
  second.
- **C4 Freshness.** A published change is visible in the API within 5 minutes of the job starting.
- **C5 Way back.** Until stage 4 starts, reads can be switched back to the files within 10 minutes,
  and the files then hold the timetable of the latest publish.
- **C6 Quiet hours.** No deployments or setting changes from 06:00 to 09:00 or from 15:00 to 18:00
  local time, when passenger traffic peaks. Rollbacks are exempt.
- **C7 Connections.** The service and its jobs together use at most 60 database connections, also
  during a rolling deployment, which adds 1 extra instance.

### 1.4 Settings
| Setting                     | Values          | Default | Meaning                              |
|-----------------------------|-----------------|---------|--------------------------------------|
| `TIMETABLE_DB_WRITE`        | `on`, `off`     | `off`   | Publish job also writes the database |
| `TIMETABLE_SHADOW`          | `on`, `off`     | `off`   | Compare file and database answers    |
| `TIMETABLE_DB_READ_PERCENT` | integer 0 - 100 | `0`     | Share of requests read from database |

## 2. Tasks
Tasks are done in number order, and each one is merged and accepted in staging before the next one
starts. Tasks 1 to 8 are finished before the rollout begins. Task 9 is stage 4 of the rollout.
Staging holds a copy of the production files.

### Task 1: Create the schema

**Files:** `migrations/0001_timetable_up.sql`, `migrations/0001_timetable_down.sql`,
`timetable/db.py`, `tests/test_schema.py`

**Steps**

1. Create the tables below in the up migration and drop them in the down migration.

   | Table      | Columns                                                                     |
   |------------|-----------------------------------------------------------------------------|
   | `ports`    | `port_code` (unique), `name`                                                |
   | `routes`   | `route_code` (unique), `name`, `from_port`, `to_port`                       |
   | `vessels`  | `vessel_code` (unique), `name`                                              |
   | `sailings` | `route_code`, `departs_at`, `arrives_at`, `vessel_code`, `note`             |

2. Store `departs_at` and `arrives_at` as `timestamptz`. The service date is not stored, because it
   follows from `departs_at`. Limit `note` to 200 characters.
3. Let `routes` refer to `ports`, and let `sailings` refer to `routes` and `vessels`. The database
   refuses a row that refers to a code that does not exist.
4. Add a unique constraint on `sailings (route_code, departs_at)`. Its index also serves the reads.
5. Add a check that `arrives_at` is later than `departs_at`.
6. In `timetable/db.py`, create a pool of at most 10 connections per API instance. All jobs
   together use at most 5, so the peak is 5 x 10 + 5 = 55 connections.

**Acceptance criteria**

- Running up, down and up again on an empty database gives the 4 tables and no errors.
- A sailing that arrives before it departs is refused, and so is one with an unknown vessel code.

### Task 2: Share one CSV parser

**Files:** `timetable/csv_reader.py` (new), `timetable/loader.py`, `tests/test_csv_reader.py`

**Steps**

1. Move the parsing code from `timetable/loader.py` to `timetable/csv_reader.py`.
2. Return one record per row, with departure and arrival converted from local time to UTC.
3. If `arrives_local` is earlier than `departs_local`, place the arrival on the next local day.
4. Reject a row with a missing field other than `note`, a malformed date or time, or equal
   departure and arrival times. Report the file name and line number.

**Acceptance criteria**

- The example row in section 1.1 gives departure `2027-07-16T21:40Z` and arrival
  `2027-07-16T22:25Z`.
- All 42 files parse without a rejected row, and the existing API tests still pass.

### Task 3: Import the existing files

**Files:** `jobs/import_files.py` (new), `tests/test_import_files.py`

**Steps**

1. Read every file in `data/timetables/` with the parser from Task 2.
2. Write each file in one transaction. If a sailing already exists under the unique constraint,
   update it, so that the job can be run again.
3. Write any row that the database refuses to `import_rejects.csv` with the reason, and go on.
4. Print the number of files, rows read, rows written and rows rejected. Exit with 1 if any row was
   rejected, otherwise with 0.

**Acceptance criteria**

- A run in staging reports 42 files and 0 rejected rows, and exits with 0.
- For each route and season, the number of rows in `sailings` equals the number of data rows in the
  matching file.
- A second run leaves the row counts unchanged.

### Task 4: Read sailings from the database

**Files:** `timetable/store_files.py` (new), `timetable/store_db.py` (new), `timetable/api.py`,
`tests/test_store_db.py`

**Steps**

1. Define one function, `sailings_for(route_code, date)`, and implement it in both stores. The file
   store wraps the present `timetable/loader.py`.
2. In the database store, select the sailings of the route with `departs_at` from 00:00 UTC on the
   requested date up to, but not including, 00:00 UTC on the following day.
3. Sort by `departs_at`, then `vessel_code`, and convert times to local time for the response.
4. Hash the route code and date of each request to a number from 0 to 99. Use the database if the
   number is lower than `TIMETABLE_DB_READ_PERCENT`, otherwise the files.
5. Do not cache database answers. If the database cannot be reached, return status 503, as the API
   does today when a file cannot be read.

**Acceptance criteria**

- With the setting at 0 all requests use the files, and with 100 all use the database.
- A request for `R07` on 2027-07-16 through the database includes the 23:40 sailing with vessel V03.
- An unknown route gives 404 from both stores. A known route without sailings on the date gives 200
  and an empty list from both.
- A 10-minute staging load test at 80 requests per second and a setting of 100 meets C3.

### Task 5: Load the reference data

**Files:** `jobs/load_reference.py` (new), `timetable/store_db.py`, `timetable/api.py`,
`tests/test_load_reference.py`

**Steps**

1. Write `jobs/load_reference.py` to fill the empty `ports`, `routes` and `vessels` tables from
   `data/reference/`, in that order and in one transaction.
2. Insert new codes and update the names of existing ones, so that the job can be run again.
3. Serve `GET /v1/routes` from the database for the share of requests set by
   `TIMETABLE_DB_READ_PERCENT`. This request has no date, so hash its request number instead.

**Acceptance criteria**

- After one run and after a second run, the tables hold 9 ports, 14 routes and 11 vessels.
- `GET /v1/routes` gives the same body from the files and from the database.

### Task 6: Let the publish job write the database

**Files:** `jobs/publish.py`, `tests/test_publish.py`

**Steps**

1. Parse the whole export first. If any row is rejected, stop before anything is changed.
2. Replace the files in `data/timetables/` as today. Then, if `TIMETABLE_DB_WRITE` is `on`, run the
   reference load from Task 5 and write all 42 files of the export to the database.
3. For each file, use one transaction that deletes the sailings of that route and season and inserts
   the new rows. The season runs from 00:00 local time on its first day up to, but not including,
   00:00 local time on the first day of the next season.
4. Write all files on every run, changed or not, so that a new run repairs a failed one.
5. Once `TIMETABLE_DB_READ_PERCENT` is 100, skip the replacement of files in `data/timetables/`.
6. If a database write fails, exit with 1 so that the on-call engineer is alerted.

**Acceptance criteria**

- With the read setting at 0, a publish that moves an `R07` sailing from 09:10 to 09:25 shows 09:25
  in both the file and the `sailings` table.
- An export with one malformed time changes neither the files nor the database.
- A full run of 42 files takes at most 3 minutes in staging.

### Task 7: Compare answers and add monitoring

**Files:** `timetable/shadow.py` (new), `jobs/mismatch_report.py` (new), `monitoring/alerts.yaml`,
`tests/test_shadow.py`

**Steps**

1. If `TIMETABLE_SHADOW` is `on`, take each request answered from the files, run it against the
   database after the response has been sent, and compare status and body.
2. Skip comparisons for 5 minutes after a publish starts, because an instance may still hold the old
   files. The publish job already records its start time in `data/publish_started`.
3. Send each mismatch, with route, date and both bodies, to the log stream `shadow_mismatch`.
   Set the retention of this stream to 7 days.
4. Export the metric `shadow_mismatch_ratio`: mismatches divided by comparisons over the last
   15 minutes, as a number from 0 to 1. Metrics are kept for 90 days.
5. Alert the on-call engineer in these cases:
   - `shadow_mismatch_ratio` is greater than 1 for 10 minutes;
   - p95 response time is above 120 ms for 10 minutes;
   - more than 0.1 % of responses have a 5xx status over 10 minutes;
   - the publish job exits with a code other than 0.
6. Let `jobs/mismatch_report.py --days N` list the mismatches of the last N days by route and date.

**Acceptance criteria**

- After one vessel code is changed by hand in the staging database, a request for that sailing's
  route and date adds one entry to `shadow_mismatch` within 1 minute.
- With the setting `off`, no comparison is made.
- The p95 response time with comparison `on` still meets C3.

### Task 8: Add backups and the runbook

**Files:** `jobs/backup.sh` (new), `deploy/schedule.yaml`, `docs/runbooks/timetable-database.md` (new)

**Steps**

1. Schedule a full database backup daily at 05:15 local time, after the publish job. Keep each
   backup for 30 days.
2. Write the runbook. It covers switching reads back to the files, repeating a failed publish, and
   restoring a backup and then running the publish job.
3. Carry out a restore drill in staging, using only the runbook.

**Acceptance criteria**

- An engineer who did not write the runbook restores a backup in staging within 60 minutes.
- After the drill, the row counts of all 4 tables equal those at the time of the backup.

### Task 9: Remove the file path

**Files:** `timetable/store_files.py`, `timetable/loader.py`, `timetable/shadow.py`,
`jobs/import_files.py`, `jobs/mismatch_report.py` (all deleted), `timetable/api.py`,
`jobs/publish.py`, `monitoring/alerts.yaml`, `docs/runbooks/timetable-database.md`, related tests

**Steps**

1. Start only when the exit criteria of stage 3 are met.
2. Remove the three settings from section 1.4. The API always reads the database, and the publish
   job always writes the database and nothing else.
3. Remove the mismatch alert and the runbook section on switching back to the files.
4. Pack `data/timetables/` into one archive, check that it holds 42 files, keep it for 12 months,
   and then delete the directory. Keep `data/incoming/` and `data/reference/`.

**Acceptance criteria**

- A search of the repository for the three setting names finds nothing outside this plan.
- All API tests pass, and a publish in staging is visible in the API within 5 minutes.

## 3. Rollout

### 3.1 Stages

| Stage | Name     | DB write | Shadow | Read percent         | Duration                 |
|-------|----------|----------|--------|----------------------|--------------------------|
| 0     | Prepare  | off      | off    | 0                    | until exit criteria hold |
| 1     | Compare  | on       | on     | 0                    | 14 days                  |
| 2     | Partial  | on       | on     | 10, then 50          | 3 days, then 4 days      |
| 3     | Full     | on       | off    | 100                  | 14 days                  |
| 4     | Clean up | removed  | removed | removed             | one release (Task 9)     |

Stages 1 to 3 take 35 days if no stage is repeated. In stage 0, run the migration and then the jobs
from Tasks 3 and 5 in production, in task order.

Stage 1 starts on a Tuesday, so that every later change falls on a working day.
Make each setting change at 08:30 local time, and watch the dashboards for 60 minutes afterwards.

### 3.2 Exit criteria

- **Stage 0:** the row counts in production meet the acceptance criteria of Tasks 3 and 5.
- **Stage 1:** `shadow_mismatch_ratio`, averaged over the 14 days, is below 0.001. The team has run
  `jobs/mismatch_report.py --days 14` and explained every mismatch of the stage.
- **Stage 2:** at both percentages, p95 is at most 120 ms and fewer than 0.1 % of responses are 5xx.
- **Stage 3:** the limits of stage 2 hold for 14 days in a row, and every daily publish succeeded.

### 3.3 Rollback

Roll back in stages 2 and 3 if a limit in section 3.2 is broken for more than 10 minutes, or if a
wrong sailing is reported and confirmed.

1. Set `TIMETABLE_DB_READ_PERCENT` to 0 on all 4 instances. Leave `TIMETABLE_DB_WRITE` on.
2. Follow the detailed steps and checks in `docs/ops/timetable-rollback.md`.
3. Confirm within 10 minutes that all requests are answered from the files.
4. Fix the cause, then repeat the stage from its first day.

In stage 1 no passenger sees database answers, so it is enough to turn `TIMETABLE_SHADOW` off.
From stage 4 there is no return to the files. Recovery is then a restore from backup.

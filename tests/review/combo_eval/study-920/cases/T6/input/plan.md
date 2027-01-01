# Implementation plan: metrics export for the `seedstock` inventory tool
Target release: 4.7.0 (current release: 4.6.2)
## 1. Context
`seedstock` records seed lots, the vaults that hold them and their germination tests. Staff now
learn about low stock and overdue retests by running reports by hand. This plan adds a command that
writes inventory figures to a text file, so the existing monitoring collector can chart them.
### 1.1 Current state
- One production host (`seeds-prod-1`) and one staging host (`seeds-stage-1`).
- Staging holds a copy of the production data.
- Data size: 3 vaults, 48,000 lots and 120,000 germination tests.
- The database is an embedded SQL file in write-ahead mode, so readers do not block writers.
- The latest schema migration is 0016.
- `germination_tests` has no index on `lot_id`.
- A monitoring collector already runs on both hosts. It can read a local metrics file every 60 s.
Tables used by the export:
| Table               | Columns used                                    |
|---------------------|-------------------------------------------------|
| `vaults`            | `vault_id`, `code`                              |
| `lots`              | `lot_id`, `vault_id`, `status`, `seed_count`    |
| `germination_tests` | `lot_id`, `tested_on` (`YYYY-MM-DD`, not null)  |
A check constraint limits `lots.status` to `active`, `quarantined` or `exhausted`. Vault codes
contain only lowercase letters, digits and hyphens, so label values need no escaping.
### 1.2 Goals
- Export the six metrics in section 2 every 300 s.
- Collect them in at most 2.0 s at the current data size.
- Raise an alert when three consecutive runs fail to produce a new file.
### 1.3 Non-goals
- No HTTP endpoint, no history stored in `seedstock`, and no per-lot or per-species metrics.
- No alerts on stock levels or retest backlog; those can follow once the figures are trusted.
### 1.4 Constraints
- The export opens the database read-only and reads everything in one transaction.
- The output holds vault codes, statuses and numbers only. It never holds lot identifiers.
- The output file is replaced atomically. A failed run leaves the previous file unchanged.
- No new third-party packages.
## 2. Metric definitions
All six metrics are gauges.
| Metric                              | Labels            | Meaning                              |
|-------------------------------------|-------------------|--------------------------------------|
| `seedstock_lots`                    | `vault`, `status` | Number of lots                       |
| `seedstock_seeds`                   | `vault`           | Sum of `seed_count`, active lots     |
| `seedstock_lots_below_minimum`      | `vault`           | Active lots under the minimum count  |
| `seedstock_lots_retest_due`         | `vault`           | Active lots due for a retest         |
| `seedstock_export_timestamp_seconds`| none              | Run time, s since 1970-01-01 UTC     |
| `seedstock_export_duration_seconds` | none              | Collection time in seconds           |
Rules:
- **Below minimum:** `seed_count` is less than 500. A lot with exactly 500 seeds is not counted.
- **Retest due:** the latest test is more than 1,825 days before the run's UTC date, or the lot has
  no test. For a run on 2027-03-01 the cutoff date is 2022-03-02. A lot last tested on 2022-03-02
  is not due; a lot last tested on 2022-03-01 is due.
- **Zeros:** every vault and status combination is written, even when its value is 0.
- **Size:** with V vaults there are 6V + 2 samples. Three vaults give 20 samples. Adding one HELP
  and one TYPE line per metric (12 lines) makes a 32-line file.
Example lines:
```text
# HELP seedstock_lots Number of lots by vault and status.
# TYPE seedstock_lots gauge
seedstock_lots{vault="vault-a",status="active"} 3
seedstock_lots{vault="vault-a",status="quarantined"} 1
seedstock_lots{vault="vault-a",status="exhausted"} 0
```
## 3. Tasks
Complete the tasks in order. All automated tests run through the existing `./run-tests` script.
### Task 1: Add test fixtures
**Files:** `tests/fixtures/metrics_small.sql` (new), `tools/make_large_fixture.py` (new),
`tests/test_metrics_fixtures.py` (new)
**Steps**
1. Write the small fixture with vaults `vault-a`, `vault-b` and `vault-c`, and these seven lots.
   `vault-c` has no lots.
   | Lot | Vault     | Status        | Seeds | Test dates               |
   |-----|-----------|---------------|-------|--------------------------|
   | L1  | `vault-a` | `active`      | 1,200 | 2026-05-10               |
   | L2  | `vault-a` | `active`      | 499   | 2022-03-02               |
   | L3  | `vault-a` | `active`      | 500   | 2022-03-01               |
   | L4  | `vault-a` | `quarantined` | 300   | none                     |
   | L5  | `vault-b` | `active`      | 80    | none                     |
   | L6  | `vault-b` | `exhausted`   | 0     | 2019-06-01               |
   | L7  | `vault-b` | `active`      | 2,500 | 2020-01-15, 2025-09-30   |
2. Write the large fixture generator: 3 vaults with 16,000 lots each. Give even-numbered lots 2
   tests and odd-numbered lots 3 tests. Derive all values from the lot number, not at random.
**Acceptance criteria**
- The small fixture loads into an empty migrated database: 3 vaults, 7 lots and 6 tests.
- The generator produces 48,000 lots and 120,000 tests, and two runs produce identical rows.
### Task 2: Add the germination test index
**Files:** `migrations/0017_germination_test_index.up.sql` (new),
`migrations/0017_germination_test_index.down.sql` (new), `tests/test_migration_0017.py` (new)

**Steps**
1. In the up file, create index `idx_germination_tests_lot_tested` on
   `germination_tests (lot_id, tested_on)`.
2. In the down file, drop that index.
3. Test the query plan of `SELECT MAX(tested_on) FROM germination_tests WHERE lot_id = ?`.

**Acceptance criteria**
- The query plan names the new index at schema version 17 and does not name it at version 16.
- Migrating up, down and up again succeeds and leaves all table rows unchanged.
- On `seeds-stage-1`, the up migration takes less than 5 s on the large fixture.

### Task 3: Add the metrics settings
**Files:** `src/seedstock/config.py`, `tests/test_metrics_config.py` (new)

**Steps**
1. Add an optional `[metrics]` section with these whole-number settings:

   | Setting             | Default | Allowed range  | Unit  |
   |---------------------|---------|----------------|-------|
   | `min_seed_count`    | 500     | 1 to 1,000,000 | seeds |
   | `retest_after_days` | 1,825   | 1 to 36,500    | days  |
   | `timeout_s`         | 10      | 1 to 30        | s     |
2. Validate the section only when the export command runs, so that a mistake in it cannot stop the
   main service. Reject unknown setting names within the section.

**Acceptance criteria**
- With no `[metrics]` section, the three defaults apply.
- Both ends of each range are accepted; one below and one above each range are rejected.
- An error message names the setting that was rejected.

### Task 4: Collect the figures
**Files:** `src/seedstock/metrics/__init__.py` (new), `src/seedstock/metrics/collect.py` (new),
`tests/test_metrics_collect.py` (new)

**Steps**
1. Add `collect(conn, now, settings, clock)`, which returns a `Snapshot` with all metric values.
   `now` is the UTC run time and `clock` is a monotonic clock; tests can replace both.
2. In one read transaction, run four queries in this order: vault codes; lot counts by vault and
   status; seed sum and below-minimum count by vault; retest-due count by vault.
3. Use this retest query, where `:cutoff` is the run's UTC date minus `retest_after_days`:

   ```sql
   SELECT l.vault_id, COUNT(*)
   FROM lots l
   WHERE l.status = 'active'
     AND COALESCE((SELECT MAX(t.tested_on) FROM germination_tests t
                   WHERE t.lot_id = l.lot_id), '0001-01-01') < :cutoff
   GROUP BY l.vault_id;
   ```
4. Fill in 0 for every vault and status combination that a query did not return.
5. Check elapsed time before each query and, through the database progress callback, during it.
   Raise `CollectTimeout` once elapsed time exceeds `timeout_s`.

**Acceptance criteria**
- With the small fixture and `now` set to 2027-03-01T12:00:00Z, the values are:

  | Vault     | Active | Quarantined | Exhausted | Seeds | Below minimum | Retest due |
  |-----------|--------|-------------|-----------|-------|---------------|------------|
  | `vault-a` | 3      | 1           | 0         | 2,199 | 1             | 1          |
  | `vault-b` | 2      | 0           | 1         | 2,580 | 1             | 1          |
  | `vault-c` | 0      | 0           | 0         | 0     | 0             | 0          |
- If a second connection commits a new lot just after the vault query returns, the snapshot still
  matches the table above.
- With a test clock that jumps 11 s before the second query, `CollectTimeout` is raised.
- On `seeds-stage-1`, the slowest of 10 consecutive runs on the large fixture takes at most 2.0 s.

### Task 5: Render the text format
**Files:** `src/seedstock/metrics/render.py` (new), `tests/test_metrics_render.py` (new),
`tests/fixtures/metrics_small.expected` (new)

**Steps**
1. Add `render(snapshot)`, which returns UTF-8 text ending in a newline.
2. Write metrics in the order of section 2, vaults by code in ascending order, and statuses in the
   order `active`, `quarantined`, `exhausted`.
3. Write the timestamp as whole seconds, the duration with three decimals, and counts as integers
   without separators.
4. Write the expected file by hand from the Task 4 table, with timestamp `1803902400`
   (2027-03-01T12:00:00Z) and duration `0.250`.

**Acceptance criteria**
- A snapshot built in the test from those same values renders byte for byte as the expected file.
- The expected file has 32 lines, 20 of which are samples.

### Task 6: Add the export command
**Files:** `src/seedstock/metrics/writer.py` (new), `src/seedstock/cli.py`,
`tests/test_metrics_command.py` (new)

**Steps**
1. Add a writer that creates `<name>.tmp` in the target directory with mode 0644, flushes it to
   disk and renames it over the target. If any step fails, remove the temporary file.
2. Add `seedstock metrics export --out PATH`. `--out` is required.
3. Open the database read-only, so that a missing database file is an error and is not created.
4. Let the command's entry function accept `now` and `clock`, for use in tests.
5. On success, print one line such as `wrote 20 samples, collected in 0.412 s`. On failure, print
   one line to standard error and return the matching exit code:

   | Code | Meaning                                                |
   |------|--------------------------------------------------------|
   | 0    | File written                                           |
   | 2    | Invalid arguments or settings                          |
   | 3    | Database could not be opened or read                   |
   | 4    | Output file could not be written                       |
   | 5    | Collection exceeded `timeout_s`                        |

**Acceptance criteria**
- With the small fixture and the Task 4 run time, the output equals the Task 5 expected file on
  every line except the duration sample.
- Tests produce each of the five exit codes.
- When the rename is made to fail, the command returns 4, the previous file is unchanged and no
  temporary file remains.
- While another connection holds an uncommitted write, the command returns 0 and exports only
  committed values.

### Task 7: Package the scheduled job
**Files:** `packaging/metrics-export.job` (new), `packaging/install.sh`

**Steps**
1. Add the job definition below. It is installed disabled; rollout enables it on each host.

   ```yaml
   name: metrics-export
   command: seedstock metrics export --out /var/lib/seedstock/metrics/seedstock.metrics
   schedule: "*/5 * * * *"
   run_as: seedstock
   enabled: false
   ```
2. In the install script, create `/var/lib/seedstock/metrics` with owner `seedstock` and mode 0755.

**Acceptance criteria**
- After a fresh install on staging, the job is listed as disabled and the directory exists.
- After `jobctl enable metrics-export`, a new file appears within 310 s.
- Reinstalling the package on a host where the job is enabled leaves it enabled.

### Task 8: Add the collector source and the staleness alert
**Files:** `monitoring/collector.yaml`, `monitoring/alerts.yaml`, `monitoring/tests/stale.yaml` (new)

**Steps**
1. Add the metrics file as a collector source, read every 60 s, with a per-host on/off switch that
   is off by default.
2. Add alert `SeedstockExportStale`, evaluated every 60 s, with a host list that starts empty. It
   fires when the current time minus `seedstock_export_timestamp_seconds` is more than 1,000 s, or
   when that metric has been absent for more than 1,000 s.
3. Record the reason for 1,000 s beside the rule. After two missed runs, the age peaks at about
   970 s (900 s of schedule, 10 s time limit, 60 s read interval), so the alert stays quiet. At the
   highest allowed `timeout_s` of 30 the peak is about 990 s. After a third missed run, the age
   passes 1,000 s before the next run is due at 1,200 s.

**Acceptance criteria**
- In the rule tests, an age of 1,000 s does not fire and an age of 1,001 s does.
- In the rule tests, a metric absent for 1,001 s fires for a listed host and not for an unlisted one.

### Task 9: Write the documentation
**Files:** `docs/metrics.md` (new), `docs/runbook.md`, `tests/test_metrics_docs.py` (new)

**Steps**
1. In `docs/metrics.md`, describe the six metrics, the three settings and the exit codes.
2. In the runbook, add a `SeedstockExportStale` entry: check the job state, read the last job log
   line, then act on its exit code. State that manual runs must use a different `--out` path, so
   that they never share a temporary file with the scheduled job.
3. Copy the rollback steps from section 4.4 into the runbook.

**Acceptance criteria**
- A test fails if any metric name written by `render.py` is missing from `docs/metrics.md`.
- A team member who did not write the runbook entry follows it on staging with the job disabled and
  restores a fresh file.

## 4. Rollout
Start only when Tasks 1 to 9 meet their acceptance criteria. Each stage must pass its gate before
the next one begins.

### 4.1 Stage 1: staging
1. Install 4.7.0 on `seeds-stage-1`, run `seedstock migrate up` and restart the service.
2. Enable the job. Once the first file exists, switch on the collector source, then add the host to
   the alert's host list.
3. Leave it running for 24 h, which is 288 scheduled runs.
4. After the 24 h, disable the job to test the alert, then enable it again.

**Gate:** all 288 runs return 0; no collection takes longer than 2.0 s; the alert fires within
1,120 s of the last exported timestamp and clears within 430 s of the job being enabled again.

### 4.2 Stage 2: production, file only
1. Take a database backup and confirm that it opens.
2. Install 4.7.0 on `seeds-prod-1`, run `seedstock migrate up` and restart the service. Creating the
   index blocks writes for up to 5 s. The service waits up to 10 s for a write lock, so saves made
   in that time are delayed, not refused.
3. Enable the job. Leave the collector source off and the host out of the alert's host list.
4. Leave it running for 48 h, which is 576 scheduled runs.
5. Export to `/tmp/check.metrics` and at once run `seedstock report lots --by vault,status`. Compare
   the 9 lot counts and the 3 active seed totals. Repeat if a lot was saved between the two.

**Gate:** at least 574 of 576 runs return 0, with no two consecutive failures; no collection takes
longer than 2.0 s; all 12 compared figures match; and the 95th percentile lot save time over the
48 h is at most 132 ms, which is 10% above the current 120 ms.

### 4.3 Stage 3: production, monitored
1. Switch on the collector source for `seeds-prod-1`.
2. Confirm that all 20 samples appear in monitoring within 120 s.
3. Add `seeds-prod-1` to the alert's host list.

**Done when:** seven days pass with the alert firing only for genuine gaps in the export.

### 4.4 Rollback
Roll back if a gate fails in production or if the export disturbs normal inventory work.
1. Remove `seeds-prod-1` from the alert's host list, if it is there.
2. Switch off the collector source, if it is on.
3. Run `jobctl disable metrics-export`.
4. Delete `/var/lib/seedstock/metrics/seedstock.metrics`.

These steps stop the export and are normally enough. To remove the release as well:
5. Optionally run `seedstock migrate down --to 16`. Do this before step 6, because 4.6.2 does not
   include the migration 0017 files. Release 4.6.2 also works with the index in place.
6. Reinstall 4.6.2 and restart the service. It ignores the `[metrics]` section.

The export never writes to the database, so rollback needs no data repair.

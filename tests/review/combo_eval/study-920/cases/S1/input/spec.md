# Greenhouse Irrigation Scheduling Service: Specification
Status: draft 3, for build and test. Applies to one greenhouse site per installed service.

## 1. Purpose and scope
1.1 The service decides when each irrigation zone is watered, sends the matching commands to the
valve controller, and records what happened.

1.2 In scope: zones, weekly schedules, manual runs, moisture checks, water limits, run history,
alerts, and recovery after a restart.

1.3 Out of scope: fertiliser dosing, climate control, valve wiring, controller firmware, leak
detection, and the visual design of the operator console.

## 2. Terms

| Term      | Meaning                                                                  |
|-----------|--------------------------------------------------------------------------|
| Zone      | A planted area fed by exactly one valve                                  |
| Schedule  | A weekly rule that waters one zone at a set time for a set duration      |
| Run       | One planned or actual watering of one zone                               |
| Tick      | The periodic step in which the service starts and stops runs             |
| Site time | Local wall-clock time at the greenhouse, including clock changes         |
| Journal   | An append-only file on local disk that records run state changes         |

## 3. System context

### 3.1 Parts

| Part             | Role                                                              |
|------------------|-------------------------------------------------------------------|
| Service          | The software described in this document                           |
| Valve controller | Existing field unit that opens and closes valves                  |
| Sensor gateway   | Existing unit that sends one moisture reading per zone every 5 min |
| Operator console | Screen on which staff edit schedules and watch runs               |

### 3.2 Valve controller behaviour

The controller is existing equipment. Its behaviour is fixed and the service must work with it.

| Command      | Effect                                                               |
|--------------|----------------------------------------------------------------------|
| `OPEN zone`  | Opens the valve and starts the safety timer of that zone             |
| `HOLD zone`  | Restarts the safety timer of an open valve; no other effect          |
| `CLOSE zone` | Closes the valve; harmless if it is already closed                   |
| `STATUS`     | Returns the list of zones whose valves are open                      |

- The controller acknowledges every command, normally in less than 1 s.
- The controller closes a valve on its own when its safety timer reaches 90 s.
- All valves close when the controller loses power.

## 4. Data

### 4.1 Zone

| Field                | Type    | Unit  | Allowed values                    |
|----------------------|---------|-------|-----------------------------------|
| `zone_id`            | integer | -     | 1 to 48                           |
| `name`               | text    | -     | 1 to 40 characters                |
| `nominal_flow_lpm`   | decimal | L/min | 2.0 to 40.0                       |
| `moisture_limit_pct` | integer | %     | 10 to 90                          |
| `daily_cap_l`        | integer | L     | 10 to 5000                        |
| `enabled`            | boolean | -     | true or false                     |

Zones are not deleted. A zone that is no longer used is disabled.

### 4.2 Schedule

| Field         | Type    | Unit | Allowed values                                  |
|---------------|---------|------|-------------------------------------------------|
| `schedule_id` | integer | -    | Assigned by the service, never reused           |
| `zone_id`     | integer | -    | An existing zone                                |
| `start_time`  | text    | -    | `HH:MM` in site time, 00:00 to 23:59            |
| `days`        | list    | -    | One or more of MON, TUE, WED, THU, FRI, SAT, SUN |
| `duration_s`  | integer | s    | 30 to 3600, both ends included                  |
| `active`      | boolean | -    | true or false                                   |

### 4.3 Run

| Field           | Type      | Notes                                                    |
|-----------------|-----------|----------------------------------------------------------|
| `run_id`        | integer   | Assigned by the service, never reused                    |
| `schedule_id`   | integer   | Empty for a manual run                                   |
| `zone_id`       | integer   | Zone being watered                                       |
| `planned_start` | timestamp | UTC                                                      |
| `duration_s`    | integer   | Copied from the schedule or the manual request           |
| `state`         | text      | See 4.5                                                  |
| `opened_at`     | timestamp | UTC, time of the `OPEN` acknowledgement                  |
| `closed_at`     | timestamp | UTC, time at which the valve was confirmed closed        |
| `volume_l`      | decimal   | Litres delivered, see 6.4; 0 if the valve never opened   |
| `reason`        | text      | Reason code from 10.2; empty for a normal finish         |

### 4.4 Moisture reading

A reading holds `zone_id`, `moisture_pct` (0.0 to 100.0) and `taken_at` (UTC). Only the latest
reading per zone is held, in memory. A zone with no reading since service start counts as stale.

### 4.5 Run states

| State   | Meaning                              | Next states      |
|---------|--------------------------------------|------------------|
| PLANNED | Start time is in the future          | QUEUED           |
| QUEUED  | Start time reached, waiting to start | RUNNING, SKIPPED |
| RUNNING | Valve commanded open                 | DONE, FAILED     |
| DONE    | Finished as intended or by operator  | none             |
| SKIPPED | Never started                        | none             |
| FAILED  | Started but did not finish correctly | none             |

### 4.6 Storage

- Zones and schedules are written to the database before a change request is answered.
- Runs are held in memory. The full run table is written to the database every 10 minutes.
- Every run creation, removal and state change is appended to the journal and flushed to disk before
  any resulting command is sent. Between table writes the journal is the only lasting record.
- After a table write succeeds, the journal entries it covers are removed.
- Each day at 04:00 site time, runs whose planned start is more than 90 days ago are deleted.

## 5. Planning

5.1 The planner creates runs for the next 24 h. It works at service start, at minute 0 of every
hour, and within 5 s of any accepted change to a zone or schedule.

5.2 For each active schedule of an enabled zone, the planner creates one PLANNED run per matching
start in the window, unless a run with the same `schedule_id` and `planned_start` already exists.

5.3 When a schedule is changed or deleted, or its zone is disabled, its PLANNED runs are removed
before the planner works. Runs that are already QUEUED or RUNNING continue with their old values.

5.4 Clock changes: a start time that does not exist on a given day moves to the first valid minute
after the gap. A start time that occurs twice is used only the first time.

5.5 Two active schedules of the same zone must not overlap. The check covers the whole week,
including runs that pass midnight. A schedule may start at the exact moment another one ends.

## 6. Run execution

### 6.1 Tick

A tick happens every 10 s and performs these actions in order:

1. Stop RUNNING runs that have reached their end (6.6).
2. Move PLANNED runs whose `planned_start` is now or earlier to QUEUED.
3. Go through the queue and start every run that passes the checks in 6.3.

### 6.2 Queue order

The queue is ordered by `planned_start`, then by lower `zone_id`. A run that has to wait does not
block the runs behind it; they are still tried in the same tick.

### 6.3 Checks before a start

The checks are made in this order. The first one that ends or holds the run stops the list.

1. Lateness: if more than 30 min have passed since `planned_start`, skip with reason LATE.
2. Reading age: if the latest reading is more than 15 min old, leave out check 3, raise a warning
   alert and carry on with check 4, so that plants are not left dry by a broken sensor.
3. Moisture: if `moisture_pct` is at or above `moisture_limit_pct`, skip with reason WET.
4. Daily cap: if the volume used by the zone today plus the planned volume of this run is greater
   than `daily_cap_l`, skip with reason CAP.
5. Capacity: the run stays QUEUED if its zone is already being watered, if 4 valves are open, or if
   the nominal flows of all open zones plus this zone would exceed 100 L/min.

### 6.4 Volume

There is no flow meter, so volumes are calculated from the nominal flow of the zone:

    planned volume (L) = nominal_flow_lpm * duration_s

`volume_l` of a finished run uses the same formula with the actual open time in seconds in place of
`duration_s`. The volume used today is the sum of `volume_l` over the runs of the zone whose
`opened_at` falls on the current site date.

### 6.5 Starting a run

1. Set the run to RUNNING and write the journal entry.
2. Send `OPEN` for the zone.
3. On acknowledgement, set `opened_at`.
4. If there is no acknowledgement within 2 s, send `OPEN` again, up to 3 attempts in total. After the
   third, send `CLOSE` once and set the run to FAILED with reason NO_OPEN.

### 6.6 Stopping a run

1. At the first tick at or after `opened_at` plus `duration_s`, send `CLOSE` for the zone. A valve may
   therefore stay open up to one tick longer than requested; this is accepted.
2. On acknowledgement, set `closed_at` and `volume_l`, and set the run to DONE.
3. If there is no acknowledgement within 2 s, send `CLOSE` again, up to 3 attempts in total. After the
   third, set the run to FAILED with reason NO_CLOSE and raise a critical alert.
4. After NO_CLOSE, repeat `CLOSE` every 10 s until it is acknowledged, then set `closed_at` and
   `volume_l`. Until then the zone counts as open for the capacity check.

### 6.7 Valve comparison

Every 60 s the service sends `STATUS` and compares the reply with its own run list.

- RUNNING run, valve closed: set the run to FAILED with reason CLOSED_EARLY.
- Valve open without a RUNNING run: send `CLOSE` and raise a warning alert.

### 6.8 Manual runs

An operator can start a run for an enabled zone with a duration in the range of 4.2. It enters the
queue at once with `planned_start` set to now. Checks 2 and 3 of 6.3 do not apply to it. An operator
can also stop a run: a RUNNING run is closed at once by 6.6 and ends as DONE with reason STOPPED; a
QUEUED run becomes SKIPPED with reason STOPPED.

## 7. Start-up, shutdown and recovery

7.1 At start-up the service performs these steps in order:

1. Load zones, schedules and the run table from the database.
2. Create an empty journal file, replacing the one left by the previous process.
3. Apply the journal entries to the loaded run table, oldest first.
4. Send `STATUS`, repeating every 10 s until the controller answers, and apply the rules of 6.7.
5. Run the planner.
6. Begin ticks. Runs that came due while the service was down go through 6.3 as usual.

7.2 With a reachable controller, ticks begin no later than 60 s after the process starts.

7.3 On an orderly shutdown the service closes all open valves, sets their runs to FAILED with reason
SHUTDOWN, writes the run table to the database and exits.

## 8. Console interface

8.1 The console can create and edit zones; create, edit and delete schedules; start and stop runs;
and read the status feed, the alert list and the history. A rejected request changes nothing.

8.2 Example of a request to create a schedule, answered with the stored record and its new id:

    {"zone_id": 7, "start_time": "06:30", "days": ["MON", "THU"], "duration_s": 480, "active": true}

8.3 Status feed: the service publishes the state of all zones every 15 s. The console shows the last
published state and has no other source for it.

8.4 History: the operator may choose any period within the last 120 days, and the view lists every
run planned in that period with its state, volume and reason.

## 9. Limits

| Item                                     | Limit                       |
|------------------------------------------|-----------------------------|
| Zones                                    | 48                          |
| Schedules per zone, active or not        | 8 (384 in total)            |
| Valves open at the same time             | 4                           |
| Total nominal flow of open zones         | 100 L/min                   |
| Answer time for change requests          | 500 ms for 95% of requests  |
| Work done in one tick, excluding waiting for the controller | 1 s      |

## 10. Errors and faults

### 10.1 Rejected requests

| Code | Condition                                                                     |
|------|-------------------------------------------------------------------------------|
| E101 | The zone, schedule or run does not exist                                      |
| E102 | `duration_s` is missing, is less than 30, or is 3600 or more                  |
| E103 | Any other field is missing or outside the values in section 4                 |
| E104 | The schedule overlaps another active schedule of the zone (5.5)               |
| E105 | The request would exceed the number of zones or schedules in section 9        |
| E106 | Stop requested for a run that is neither QUEUED nor RUNNING                   |
| E107 | Manual run requested for a disabled zone                                      |

### 10.2 Run outcomes and faults

| Reason or fault | Handling                                                           |
|-----------------|--------------------------------------------------------------------|
| LATE            | Run is SKIPPED; warning alert                                      |
| WET             | Run is SKIPPED; no alert                                           |
| CAP             | Run is SKIPPED; warning alert                                      |
| STALE           | Latest reading older than 15 min: run is SKIPPED; warning alert    |
| STOPPED         | Ended by an operator; no alert                                     |
| NO_OPEN         | Run is FAILED; critical alert                                      |
| NO_CLOSE        | Run is FAILED; critical alert; `CLOSE` repeated (6.6)              |
| CLOSED_EARLY    | Run is FAILED; warning alert                                       |
| SHUTDOWN        | Run is FAILED; no alert                                            |
| Link down       | 3 `STATUS` in a row unanswered: critical alert; no starts until one is answered |

## 11. Acceptance criteria

Tests use a simulated controller and sensor gateway. Unless stated otherwise, readings are fresh and
below the moisture limit, and daily caps are not reached.

- A1. A schedule for zone 3 at 06:00 with 600 s sends `OPEN` between 06:00:00 and 06:00:11, and
  `CLOSE` between 600 s and 611 s after the `OPEN` acknowledgement.
- A2. With a limit of 40% and a 3 min old reading of 40.0%, the run is SKIPPED with reason WET.
- A3. Zone 5 has 12 L/min and a cap of 100 L. Of two 300 s runs on one day (60 L each), the first is
  DONE and the second is SKIPPED with reason CAP.
- A4. Valve limit: three zones of 10 L/min each are due at 06:00. At no time during the test are
  more than 4 valves open.
- A5. Flow limit: three zones of 40 L/min with 600 s runs are due together. Two open; the third stays
  QUEUED until one of them has closed, and then opens.
- A6. The service is shut down at 05:50 and started at 06:45. The 06:00 run is SKIPPED, reason LATE.
- A7. The process is killed 60 s into a 600 s run and restarted 5 s later. The run is still RUNNING
  after start-up and its valve closes at the originally due time, within 11 s.
- A8. The controller ignores `CLOSE`. After 3 attempts the run is FAILED with reason NO_CLOSE, a
  critical alert exists, and `CLOSE` is repeated every 10 s.
- A9. Every change of a zone's state is visible on the console within 5 s of the change, in 100 of
  100 trials spread evenly over one hour.
- A10. A schedule at 06:05 is rejected with E104 if the zone has one at 06:00 for 600 s on that day.
  A schedule at 06:10 is accepted.
- A11. On a day when clocks move from 02:00 to 03:00, a 02:30 schedule runs once, at 03:00.
- A12. With 48 zones and 8 schedules per zone, the planner finishes within 5 s and every tick stays
  within the limit in section 9.

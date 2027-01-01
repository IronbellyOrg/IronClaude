# Larkmere Cycles: Rebalancing Planner Specification

Version 1.4. Owner: Planning Tools team. Status: ready for build.

## 1. Purpose and scope

1.1 Larkmere Cycles is a bike-share scheme with one depot, fixed docking stations and a small
van fleet. Some stations run empty while others fill up. The Rebalancing Planner ("the planner")
decides how many bicycles each van collects and delivers, and in which order.

1.2 In scope:

- reading station, van, travel, status and forecast data;
- computing a target number of bicycles for each station;
- building one route per van per planning cycle;
- publishing the plan to the dispatch screen and as printable route sheets.

1.3 Out of scope:

- repairing or collecting faulty bicycles;
- tracking vans on the road or recording completed stops;
- starting a cycle by hand. The planner runs only at the scheduled times in 4.1.

## 2. Terms

| Term | Meaning |
|---|---|
| Station | A place with a fixed number of docks, each holding at most one bicycle |
| Usable docks | Station capacity minus docks occupied by faulty bicycles |
| Need | Target minus usable bicycles present; positive means the station is short |
| Pick-up | A stop where bicycles are loaded from a station onto a van |
| Drop-off | A stop where bicycles are unloaded from a van into a station |
| Cycle | One complete run of the planner, from loading data to writing the run log |
| Plan in force | The single published plan that crews are working from |

All times in this document, in stored data and on screen are UTC.

## 3. Data

### 3.1 Station list

| Field | Type | Rule |
|---|---|---|
| `station_id` | text | `S-` and three digits, unique, for example `S-014` |
| `name` | text | 1 to 60 characters |
| `capacity` | integer | 5 to 60 docks |
| `lat`, `lon` | decimal | degrees, used only to draw the map |
| `active` | boolean | inactive stations are ignored by the planner |

### 3.2 Status feed

The feed issues one batch covering all stations every 15 minutes, at 00, 15, 30 and 45 minutes
past the hour. Every reading in a batch carries the issue time of that batch.

| Field | Type | Rule |
|---|---|---|
| `station_id` | text | matches the station list |
| `bikes_ok` | integer | usable bicycles, 0 or more |
| `bikes_faulty` | integer | faulty bicycles, 0 or more |
| `read_at` | timestamp | issue time of the batch |

A reading is valid when `bikes_ok + bikes_faulty` is not greater than the station's `capacity`
and neither count is negative.

### 3.3 Forecast

The forecast gives `net_outflow` for each station: expected departures minus expected arrivals
in the 6 hours after the cycle start. It is an integer from -60 to 60 and is delivered at least
10 minutes before each cycle starts.

### 3.4 Vans

| Field | Type | Rule |
|---|---|---|
| `van_id` | text | `V-` and two digits, unique, for example `V-03` |
| `capacity` | integer | 1 to 30 bicycles |
| `available` | boolean | only available vans receive a route |

Every van leaves the depot empty and returns to the depot empty. No bicycles are stored at the
depot.

### 3.5 Travel table

One row for each ordered pair of places. The depot appears under the identifier `DEPOT`.

| Field | Type | Rule |
|---|---|---|
| `from_id`, `to_id` | text | a `station_id` or `DEPOT` |
| `duration` | integer | driving time in seconds, 0 to 7,200 |

## 4. Planning cycle

4.1 A cycle starts every day at 04:10, 10:10 and 16:10. Crews leave the depot 20 minutes after
the cycle start.

4.2 Each cycle performs these steps in order:

1. Load the station list, van list and travel table.
2. Fetch the latest batch from the status feed.
3. Exclude stations without a usable reading (4.3) and check coverage (4.4).
4. Load the forecast.
5. Compute targets and needs (5.1 to 5.3).
6. Balance pick-ups against drop-offs (5.4).
7. Build the routes (5.5 to 5.7).
8. Validate and publish the plan (6.1 and 6.2).
9. Write the run log entry (6.5). This step also runs when the cycle is abandoned.

4.3 A reading is usable when it is present, valid (3.2) and, at the cycle start, not older than
the maximum reading age in section 7. A station without a usable reading gets no stops in this
cycle.

4.4 If fewer than 80 % of active stations have a usable reading, the cycle is abandoned with
E03. At exactly 80 % the cycle continues.

## 5. Planning rules

### 5.1 Target

`usable_docks = capacity - bikes_faulty`

`target = 0.5 x usable_docks + 0.5 x net_outflow`

Halves are rounded up to the next integer. The result is then limited to the range from 2 to
`usable_docks - 2`. A station with fewer than 5 usable docks is skipped with W02.

### 5.2 Need

`need = target - bikes_ok`

If the absolute need is 2 or less, it is set to 0 and the station gets no stop.

| Station | Capacity | Faulty | Net outflow | Target | Usable bicycles | Need |
|---|---|---|---|---|---|---|
| `S-014` | 24 | 2 | 6 | 14 | 5 | +9 (drop-off) |
| `S-027` | 30 | 0 | -8 | 11 | 26 | -15 (pick-up) |

### 5.3 Priority label

Each station with a non-zero need carries a label that sets its colour on the map. The label has
no effect on targets, balancing or routes.

| Label | Absolute need |
|---|---|
| Low | 3 to 5 bicycles |
| Medium | 5 to 10 bicycles |
| High | 11 bicycles or more |

### 5.4 Balancing

1. Add up all pick-up needs (P) and all drop-off needs (D) as positive numbers.
2. Set M to the smaller of P and D. If M is 0, publish a plan with no routes.
3. On each side, serve stations in descending order of absolute need until M is reached. Ties go
   to the lower `station_id`.
4. The last station served may receive a partial quantity. Stations after it are set to 0.

### 5.5 Assigning stops to vans

Handle available vans in ascending order of `van_id`. For each van:

1. Sort the remaining pick-ups and the remaining drop-offs by quantity, largest first. Ties go
   to the lower `station_id`.
2. Take pick-ups from the top until the van capacity or 6 pick-up stops is reached. The last
   quantity may be split, and the rest stays in the list.
3. Take drop-offs from the top until the quantity from step 2 or 6 drop-off stops is reached,
   splitting the last quantity in the same way.
4. If the two totals differ, reduce the larger one, starting from its last stop, until they are
   equal. Return the difference to its list.

A station may be served by several vans, but appears at most once in any one route. Quantities
left over after the last van count as unmet.

### 5.6 Order of stops

1. Start at the depot and visit all drop-off stops of the route, then all its pick-up stops.
2. Within each group, always go next to the unvisited stop with the shortest travel time from
   the current place. Ties go to the lower `station_id`.
3. After the last stop, return to the depot.

### 5.7 Route duration

The length of a route in minutes is:

`route_minutes = sum of duration over all legs + 3 x stops + 0.5 x bicycles_handled`

Legs include the drive from the depot to the first stop and from the last stop to the depot. A
bicycle counts once when loaded and once when unloaded.

If `route_minutes` is greater than 240, take one bicycle off the last pick-up and one off the
last drop-off, return both to their lists, remove any stop whose quantity is now 0, and repeat
5.6 and 5.7. A route with no stops left is dropped.

## 6. Plan and publication

6.1 A draft plan passes validation when all of these checks hold:

- V1: the load after every stop is from 0 to the van capacity, and is 0 on return to the depot;
- V2: no route is longer than 240 minutes;
- V3: no station loses more than its `bikes_ok` or gains more than its free usable docks;
- V4: no station has both pick-ups and drop-offs in the same plan;
- V5: no route has more than 12 stops.

6.2 Publication runs in this order:

1. Delete the plan in force from the plan store.
2. Write the new plan to the plan store with status `draft`.
3. Run checks V1 to V5 on the draft.
4. If all checks pass, set the status to `published`. The draft becomes the plan in force.
5. If any check fails, set the status to `rejected` and raise E05.

6.3 A plan holds the cycle identifier (for example `C-20270315-0410`), its status, and for each
route the `van_id`, `route_minutes` and the ordered stops with `station_id`, action and quantity.

6.4 The dispatch screen shows the plan in force, its cycle identifier, the map with labels, and
the unmet share. The screen reloads its data every 60 seconds and has no manual reload. Route
sheets can be printed from the screen, one page per van.

6.5 The run log receives one entry per cycle: cycle identifier, start and end time, result (`OK`
or an error code), warnings, number of routes, bicycles wanted, bicycles moved, unmet share.

6.6 Unmet share is calculated as follows:

- bicycles wanted is D from 5.4, and bicycles moved is the sum of all pick-ups in the plan;
- `unmet_share = 100 x (1 - moved / wanted)`, or 0 when bicycles wanted is 0;
- the result is rounded to a whole percent, and any value outside 0 to 100 is set to the nearer
  end of that range before it is stored or shown.

## 7. Limits

| Item | Limit |
|---|---|
| Stations in the station list | 400 |
| Vans in the van list | 12 |
| Stops per route | 12 (6 pick-ups and 6 drop-offs) |
| Route duration | 240 minutes |
| Maximum reading age | 5 minutes |
| Time from cycle start to published plan | 300 seconds |
| Run log retention | 90 days |
| Rejected draft retention | 14 days |

An input list above its limit is treated as unreadable (E01).

## 8. Errors and warnings

8.1 Errors end the cycle. The next scheduled cycle starts as normal.

| Code | Condition | Behaviour |
|---|---|---|
| E01 | Station list, van list or travel table missing or unreadable | Abandon the cycle |
| E02 | Status feed gives no answer | Try 3 more times, 10 seconds apart, then abandon |
| E03 | Usable readings below 80 % of active stations | Abandon the cycle |
| E04 | No van is available | Abandon the cycle |
| E05 | Draft plan fails validation | Reject the draft; the previous plan stays in force |
| E06 | No published plan 300 seconds after the start | Abandon the cycle |

8.2 After any error the dispatch screen shows the code and the cycle identifier of the plan in
force. Crews finish the open routes of that plan and do not repeat finished ones.

8.3 Warnings are written to the run log and do not stop the cycle.

| Code | Condition | Behaviour |
|---|---|---|
| W01 | No forecast for a station | Use a `net_outflow` of 0 |
| W02 | Fewer than 5 usable docks | Skip the station |
| W03 | A pair is missing from the travel table | Use a `duration` of 1,800 |
| W04 | Reading missing or too old | Exclude the station |
| W05 | Reading not valid | Exclude the station |

## 9. Operation

9.1 A clean-up job runs daily at 23:00. It removes run log entries older than 60 days and
rejected drafts older than 14 days. It never touches the plan in force.

9.2 The same input data must always give the same plan. The planner uses no random choices.

9.3 Changes to the station list, van list or travel table take effect at the next cycle start.

## 10. Acceptance criteria

Tests use prepared input files and a simulated clock unless stated otherwise.

- AC-01 Targets: the two stations in 5.2 give targets 14 and 11 and needs +9 and -15.
- AC-02 Small needs: a station with target 10 and 8 usable bicycles gets no stop.
- AC-03 Balancing: pick-up needs of 15 and 6 with drop-off needs of 9 and 4 give M = 13. The
  first pick-up station is cut to 13 and the second to 0.
- AC-04 Coverage: with 40 active stations, 32 usable readings let the cycle continue and 31 end
  it with E03.
- AC-05 Old readings: with 36 readings 2 minutes old and 4 readings 20 minutes old, the 4
  stations are excluded with W04 and the cycle continues.
- AC-06 Feed failure: when the feed never answers, the planner makes 4 attempts in total, logs
  E02 and leaves the plan in force unchanged.
- AC-07 Validation: a draft altered to contain a 13-stop route is given status `rejected` and
  E05 is logged.
- AC-08 Speed: with 400 stations and 12 available vans, a plan is published within 300 seconds.
- AC-09 Repeatability: two runs on the same input files give identical routes and quantities.
- AC-10 Screen: a newly published plan is visible on every open dispatch screen within 30
  seconds of publication.
- AC-11 Unmet share: the calculation is accepted as correct when the stored value for each of 50
  test cycles lies from 0 to 100.
- AC-12 No work: when every need is 0, a plan with no routes is published and the result is `OK`.

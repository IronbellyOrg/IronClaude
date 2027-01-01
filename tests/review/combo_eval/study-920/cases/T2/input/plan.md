# Implementation Plan: Waste-Collection Route Planner for the Alderwick Town Dashboard
## 1. Context
The Alderwick town dashboard shows panels for traffic, water and street lighting. Waste collection
still runs on fixed paper round lists kept by the depot office. This plan adds a route planner that
proposes daily truck routes, lets a dispatcher approve them and shows progress during the day.

### 1.1 Current situation
- 2,400 collection points are split into 5 zones of 480 points. Each zone has one service day a week.
- Two waste streams are collected on each service day: `residual`, and either `recycling` or
  `organic`, as listed in the calendar. One stop is one point and one stream, so a day has 960 stops.
- The depot runs 6 trucks. With an even split, a truck serves 160 stops of about 40 kg (6,400 kg).
- The existing table `collection_points` holds `point_id`, `zone_id`, `name`, `lat` and `lon`.
- The existing table `collection_calendar` holds `service_date`, `zone_id` and `stream`.
- The table `pickup_rounds` was filled by an earlier reporting tool. It holds about 290,000 weighed
  collections from 1 October 2025 to 30 November 2026. Nothing writes to it any more.

### 1.2 Goals
1. Produce a complete route plan for the next service day without manual sorting.
2. Give the dispatcher a map, a route list and an approval button.
3. Give crews an ordered stop list on the depot tablets, which already open the dashboard.
4. Show collection progress and warn about missed stops.

### 1.3 Out of scope
- Moving single stops between routes by hand.
- Live truck positions and turn-by-turn navigation.
- Changes to the calendar or to the assignment of points to zones.

## 2. Constraints
### 2.1 Operating rules
- The shift runs from 06:00 to 14:00 (480 min) and includes a 45 min break.
- A route may last up to and including 435 min (26,100 s), measured from depot to depot.
- A truck may carry up to and including 9,000 kg on a route and serves one stream per day.
- Each route starts at the depot, ends its collection at the transfer station and returns to the depot.
- Service time is 75 s per stop. Unloading at the transfer station takes 900 s.

### 2.2 Data rules
- Stop weights are in kilograms, distances in metres and durations in seconds.
- Timestamps are stored in UTC. Service dates and job times use the town's local time.
- The estimated weight of a stop is the mean of its last 8 recorded weights. A stop with fewer than
  3 recorded weights uses the default of 40 kg.
- Plans and collection history are kept for 24 months.

### 2.3 Plan states
| State       | Meaning                                                       |
|-------------|---------------------------------------------------------------|
| `draft`     | Created by the planning job, visible to dispatchers only      |
| `approved`  | Checked and accepted by a dispatcher                          |
| `published` | Released to the crews, visible on the depot tablets           |

A plan passes through the states in this order. There is one plan per service date and zone.

### 2.4 Quality targets
- The planning job finishes one service day within 120 s on the 4-core application server.
- The progress figure on the dashboard is never more than 60 s behind the last tap received.
- The plan for a service day is ready for review at 12:05 on the previous service day and is approved
  by 16:00 on that same day.

### 2.5 Accepted limits
- After a re-plan, routes are still computed from the depot. Crews join their new route at its first
  open stop.
- When a truck is missing, some stops may not fit. They are listed as unassigned, never hidden.

## 3. Tasks
Tasks are implemented, merged and deployed in numeric order. Each task ends with a green test run.

### Task 1: Database schema and vehicle list
**Files**
- `server/migrations/0042_route_planner.sql` (new)
- `server/models/route_plan.py` (new)
- `config/vehicles.csv` (new)

**Steps**
1. Create the table `vehicles` with `vehicle_id`, `label`, `payload` and `in_service`. The column
   `payload` holds the figure from the vehicle plate in tonnes, for example `9.0`.
2. Create `route_plans` with `plan_id`, `service_date`, `zone_id`, `status`, `version` and
   `created_at`. Make it unique on `service_date` and `zone_id`. New plans have `version` 1.
3. Create `route_stops` with `plan_id`, `vehicle_id`, `position`, `point_id`, `stream`,
   `estimated_weight_kg`, `collected_at` and `collected_weight_kg`. Make it unique on `plan_id`,
   `point_id` and `stream`. The last two columns stay empty until a crew marks the stop.
4. Create `unassigned_stops` with `plan_id`, `point_id`, `stream` and `reason`.
5. Create `collection_history` with `point_id`, `stream`, `service_date` and `weight_kg`, unique on
   the first three columns, and `stop_estimates` with `point_id`, `stream` and
   `estimated_weight_kg`, unique on the first two.
6. Create `travel_matrix` with `zone_id`, `from_node`, `to_node`, `distance_m` and `duration_s`.
7. Drop the table `pickup_rounds`, which the new tables replace.
8. Load the 6 trucks from `config/vehicles.csv` into `vehicles`, all with `in_service` set to true.

**Acceptance criteria**
- The migration runs without errors on a copy of the production database.
- `vehicles` holds 6 rows and all other new tables are empty.
- Deleting a row in `route_plans` also deletes its `route_stops` and `unassigned_stops` rows.

### Task 2: Travel matrix
**Files**
- `server/jobs/build_matrix.py` (new)
- `data/roads.graphml` (existing road graph, read only)
- `tests/test_build_matrix.py` (new)

**Steps**
1. Snap every collection point, the depot and the transfer station to the nearest road node.
2. For each zone, compute the fastest truck route between all 482 locations (480 points, the depot
   and the transfer station), in both directions. A location to itself has distance 0 and duration 0.
3. Write the results to `travel_matrix`, replacing the rows of that zone in one transaction.
4. Stop with an error that names the point if a point lies more than 150 m from any road.

**Acceptance criteria**
- The table holds 232,324 rows per zone and 1,161,620 rows in total.
- A test with a one-way street gives different distances for the two directions.
- Running the job twice leaves the row count unchanged.

### Task 3: Collection history and weight estimates
**Files**
- `server/jobs/import_history.py` (new)
- `server/jobs/refresh_estimates.py` (new)
- `tests/test_estimates.py` (new)

**Steps**
1. Read all rows of `pickup_rounds` in batches of 5,000 and write them to `collection_history`. The
   source column `weight_kg` is already in kilograms.
2. Skip rows without a weight or with an unknown `point_id`, and log the number skipped.
3. In `refresh_estimates.py`, compute the estimate of every point and stream by the rule in
   section 2.2 and write it to `stop_estimates`, replacing the earlier value.
4. Run the import once, then run the estimate refresh once.

**Acceptance criteria**
- Rows imported plus rows skipped equals the number of source rows.
- The weights 38, 42, 40, 44, 36, 40, 41 and 39 kg give an estimate of 40.0 kg.
- A stop with 2 recorded weights gets 40 kg, whatever those weights are.
- `stop_estimates` holds 7,200 rows (2,400 points and 3 streams).

### Task 4: Route solver
**Files**
- `server/planner/solver.py` (new)
- `config/route_planner.yaml` (new)
- `tests/fixtures/reference_day.json` (new)
- `tests/test_solver.py` (new)

**Steps**
1. Put the service time (75 s), unloading time (900 s), iteration limit (20,000) and random seed (17)
   in `config/route_planner.yaml`. Add `enabled_zones: []` for use in Task 5.
2. Take the stops of the day, the vehicles in service, the estimates and the zone's matrix as input.
3. Divide the vehicles between the two streams in proportion to total estimated weight, with at least
   one vehicle per stream. On a normal day this gives 3 and 3.
4. Build the first routes by cheapest insertion. For each candidate insertion:
   - reject it when the sum of `estimated_weight_kg` on the route would exceed `vehicles.payload`;
   - reject it when the route duration would be 26,100 s or more.
5. Count driving, service and unloading time in the route duration. The break is not counted.
6. Improve the routes by swapping and reversing sections until the iteration limit is reached. Apply
   the checks of step 4 to every change.
7. Return the routes, plus a list of unassigned stops with the reason `weight` or `duration`.
8. Build the reference day from zone 1: 480 points, `residual` and `recycling`, 960 stops, 40 kg per
   stop, and the 6 vehicles from `config/vehicles.csv`.

**Acceptance criteria**
- The reference day is solved in under 90 s with 0 unassigned stops.
- Every stop of the input appears exactly once, on a route or in the unassigned list.
- Two runs with the same input give identical routes.
- No vehicle carries more than one stream.

### Task 5: Planning job and API
**Files**
- `server/jobs/plan_routes.py` (new)
- `server/api/plans.py` (new)
- `tests/test_plans_api.py` (new)

**Steps**
1. In `plan_routes.py`, find the next date after today in `collection_calendar`, run the solver for its
   zone and save the result as a `draft` plan. Skip zones that are not in `enabled_zones`.
2. If a `draft` already exists for that date and zone, replace it. If the plan is in a later state,
   leave it unchanged and log a notice.
3. Add the option `--dry-run --zone N`, which solves and prints a summary without saving. It ignores
   `enabled_zones`.
4. Add `GET /api/plans?date=YYYY-MM-DD`, which returns the plan with routes and unassigned stops, or
   404 if there is none or its zone is not enabled. Read `enabled_zones` again on every request.
5. Add `POST /api/plans/{plan_id}/approve`, which sets a `draft` plan to `approved`. Return 409 for
   any other state, and also when stops are unassigned unless the body has `accept_unassigned: true`.
6. Add `POST /api/plans/{plan_id}/replan` for use when a truck breaks down during the shift. The body
   lists `unavailable_vehicle_ids`. In one transaction:
   - delete all `route_stops` and `unassigned_stops` rows of the plan;
   - solve the day again with the remaining vehicles and an iteration limit of 4,000;
   - insert the new rows, raise `version` by 1 and keep the plan state.
7. Add `GET /api/plans/{plan_id}/progress`, which returns collected and total stops per route.
8. Allow approve and re-plan only for the existing dashboard role `dispatcher`.

**Acceptance criteria**

- Approving a plan twice returns 200 and then 409.
- A re-plan without vehicle 4 assigns no stop to vehicle 4 and answers within 30 s.
- A dry run leaves the row counts of all tables unchanged.
- A request with the role `crew` to approve or re-plan returns 403 and changes nothing.

### Task 6: Dispatcher panel
**Files**

- `web/src/panels/RoutePlanner.tsx` (new)
- `web/src/hooks/usePlanProgress.ts` (new)
- `web/src/panels/index.ts` (add the panel to the list)
- `web/tests/RoutePlanner.test.tsx` (new)

**Steps**

1. Draw each route on the existing map component in its own colour, with one marker per stop. Two
   stops at the same point are drawn side by side.
2. List the routes with truck label, stop count, weight in kg, duration in h and min, and distance in
   km with one decimal. Example: 48,320 m is shown as `48.3 km`.
3. Show unassigned stops in a separate list above the routes, with their reason.
4. Add the buttons "Approve" and "Re-plan". Both ask for confirmation. If stops are unassigned, the
   approval dialog shows their number and sends `accept_unassigned: true` when confirmed.
5. In `usePlanProgress.ts`, request the progress endpoint every 120 s and update the progress bar.
6. Show "Planner not active for this date" when the API returns 404.

**Acceptance criteria**

- For the reference day, the number of markers drawn is between 0 and 960.
- With 240 of 960 stops collected, the progress bar shows 25 %.
- Cancelling a confirmation dialog sends no request.

### Task 7: Crew view
**Files**

- `web/src/pages/CrewRoute.tsx` (new)
- `server/api/crew.py` (new)
- `tests/test_crew_api.py` (new)

**Steps**

1. Add `GET /api/crew/route?date=YYYY-MM-DD&vehicle=N`. It returns the ordered stops of that vehicle
   if the plan is `published`. For any other state it returns 404 with "No route released yet".
2. Show the stops in order with point name, stream and a "Collected" button. Reload the route every
   60 s so that a new plan version appears without action by the crew.
3. On "Collected", ask for the weight shown by the lift scale, a whole number from 0 to 500 kg.
4. Add `POST /api/plans/{plan_id}/stops/{point_id}/{stream}/collected` with `collected_at` (tablet
   time in UTC) and `weight_kg`. Save them in `collected_at` and `collected_weight_kg`.
5. If the stop is already marked, return 200 and keep the first values.
6. Hold taps on the tablet while it has no connection and send them in order when it returns.

**Acceptance criteria**

- The crew endpoint returns 404 for a `draft` plan and the stop list for a `published` plan.
- Sending the same tap twice leaves one record with the first time and weight.
- Ten taps made offline all reach the server within 30 s of reconnecting.
- A weight of 501 kg is refused with a message; 0 kg and 500 kg are accepted.

### Task 8: Scheduled jobs and alerts
**Files**

- `config/schedule.yaml` (add entries)
- `server/jobs/daily_close.py` (new)
- `server/jobs/check_missed.py` (new)
- `tests/test_daily_close.py` (new)

**Steps**

1. Schedule `plan_routes.py` at 12:00 local time on every date in `collection_calendar`.
2. Schedule `daily_close.py` at 22:00 every day. It copies the collected stops of the last 7 days to
   `collection_history`, updating rows that exist, and then runs the estimate refresh. Last, it
   deletes plans and history older than 24 months.
3. Schedule `check_missed.py` at 14:30 on every service day of an enabled zone. It raises the
   missed-stop alert when more than 5 % of the stops on routes have no `collected_at`.
4. At 16:00, show a warning on the dispatch office display if the next plan is still a `draft`.
5. Send the missed-stop alert to the dispatch office display and by e-mail to the developer on call.
6. Send an e-mail to the developer on call when any scheduled job fails.

**Acceptance criteria**

- Running `daily_close.py` twice on the same day leaves the same history rows as running it once.
- A tap that arrives at 23:00 is in the history after the next evening's run.
- A plan 23 months old is kept and a plan 25 months old is deleted.
- A forced job failure in the test environment produces one e-mail.

## 4. Rollout
### 4.1 Preparation
1. Deploy with `enabled_zones: []`, so that no plan is created and no panel shows routes.
2. Confirm that the matrix, history and estimate tables are filled as described in Tasks 2 and 3.
3. Run `plan_routes.py --dry-run --zone N` for each of the 5 zones and review the summaries with the
   depot office.
4. Show dispatchers and crews the new screens before the first service day of stage 1.

### 4.2 Stages
| Stage | Zones   | Length  | Condition to continue                                       |
|-------|---------|---------|-------------------------------------------------------------|
| 1     | 1       | 2 weeks | Both plans approved by 16:00, at least 98 % of stops served |
| 2     | 1 to 3  | 2 weeks | All 6 plans approved by 16:00, at least 98 % of stops served |
| 3     | 1 to 5  | ongoing | Weekly review for the first 4 weeks                         |

Add a zone to `enabled_zones` before 12:00 on the service day that precedes its first planned day.
Zones that are not enabled keep using the paper round lists. If a condition is not met, the stage is
repeated.

### 4.3 Rollback
- Roll back when more than 2 % of the stops on routes are missed on any service day. The missed-stop
  alert is the only signal for this; nobody checks the figure by hand.
- To roll back, set `enabled_zones` to `[]`. This takes effect on the next request, without a restart.
- Crews return to the paper round lists, which the depot office keeps up to date until the end of the
  4 weekly reviews in stage 3.
- Leave the new tables in place. No other panel reads them, and the collected weights stay useful.

### 4.4 Completion
The work is complete when stage 3 has passed its 4 weekly reviews without a rollback and the depot
office has confirmed that the paper round lists are no longer needed.

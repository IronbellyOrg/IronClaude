# Kerbside Tariff Calculator: Software Specification

Status: draft for review. Audience: developers, testers and the parking operations team.

## 1. Purpose and scope

The Kerbside Tariff Calculator (the "calculator") works out the price and the end time of a parking
stay at an on-street meter. The meter program calls it and shows the result to the driver.

In scope:

- Quote by minutes: the driver chooses a length of stay and the calculator returns the price.
- Quote by amount: the driver offers a sum and the calculator returns the minutes it buys.
- Loading and checking the tariff file.

Out of scope: taking payment, returning coins, printing tickets, permits, fines and enforcement.

## 2. Terms

- **Chargeable minute**: a minute that lies in a zone's charging window on a charging day.
- **Charging day**: a weekday listed for the zone that is not a holiday.
- **Charging window**: the time from `open` up to, but not including, `close` on a charging day.
- **Peak period**: a part of the charging window with a higher rate.
- **Free time**: every minute that is not chargeable.
- **Maximum stay**: the most chargeable minutes one quote may contain. Free time does not count.

A minute is named by its start. A window of 08:00 to 20:00 holds the minutes 08:00 to 19:59, which
is 720 minutes.

## 3. Units and time

1. All money values are whole cents. 100 cents make 1.00 currency unit.
2. Rates are in cents per hour. Every rate is a multiple of 60, so each minute costs whole cents.
3. Times are local wall-clock times to the minute. The meter program drops any seconds.
4. The calculator never reads a clock. The start time always comes from the request.
5. Seasonal clock changes are assumed to happen between 00:00 and 05:00. Charging windows may only
   lie between 06:00 and 22:00, so a clock change never alters the count of chargeable minutes.

## 4. Tariff data

### 4.1 File structure

The tariff file is one UTF-8 JSON object with two fields:

- `holidays`: a list of dates (`YYYY-MM-DD`) that are free all day in every zone.
- `versions`: a list of tariff versions.

Each version has `version` (name), `effective_from` (date) and `zones` (a list of zone records).

| Zone field      | Type            | Meaning                                        |
|-----------------|-----------------|------------------------------------------------|
| `zone`          | text            | Zone identifier                                |
| `days`          | list of text    | Charging weekdays, `MON` to `SUN`              |
| `open`          | `HH:MM`         | Start of the charging window                   |
| `close`         | `HH:MM`         | End of the charging window                     |
| `standard_rate` | integer         | Cents per hour outside the peak period         |
| `peak_start`    | `HH:MM`         | Start of the peak period (optional)            |
| `peak_end`      | `HH:MM`         | End of the peak period (optional)              |
| `peak_rate`     | integer         | Cents per hour in the peak period (optional)   |
| `max_stay`      | integer         | Maximum stay in chargeable minutes             |

The peak period, if present, applies on every charging day of the zone. It includes the minute
`peak_start` and excludes the minute `peak_end`.

### 4.2 Validation rules

The rules are checked in numeric order. The first one that fails is reported.

- **V1** The file can be read and is at most 1,048,576 bytes (1 MiB).
- **V2** The file is valid UTF-8 JSON with the fields of 4.1, the right types and no other fields.
- **V3** There are 1 to 20 versions. Version names have 1 to 16 characters and are unique. Each
  `effective_from` is a real calendar date and no two versions share one.
- **V4** There are 0 to 100 holidays, each a real calendar date, with no repeats.
- **V5** Each version has 1 to 50 zones. Zone identifiers have 1 to 8 characters from `A`-`Z` and
  `0`-`9` and are unique within the version.
- **V6** `days` holds 1 to 7 different weekdays.
- **V7** `open` is 06:00 or later, `close` is 22:00 or earlier, and `close` is at least 60 minutes
  after `open`.
- **V8** Each rate is a multiple of 60 from 60 to 600.
- **V9** The three peak fields are all present or all absent. If present, `open` <= `peak_start` <
  `peak_end` <= `close`, and `peak_rate` is higher than `standard_rate`.
- **V10** `max_stay` is from 60 to 720.

### 4.3 Reference tariff file

The examples and acceptance criteria use this file. It has one holiday, 2027-03-10 (a Wednesday),
and two versions. Version `2027-A` is effective from 2027-01-01:

| Zone | Days    | Window      | Standard | Peak period | Peak | Max stay |
|------|---------|-------------|----------|-------------|------|----------|
| `Z1` | MON-SAT | 08:00-20:00 | 240      | 16:00-19:00 | 360  | 120 min  |
| `Z2` | MON-SAT | 08:00-18:00 | 180      | 16:00-18:00 | 240  | 240 min  |
| `Z3` | MON-FRI | 09:00-17:00 | 60       | none        | none | 480 min  |

Version `2027-B` is effective from 2027-07-01. It differs only in zone `Z1`, where the standard
rate is 300 and the peak rate is 420.

### 4.4 Loading

1. The meter program asks the calculator to load a file at start-up and whenever a new file arrives.
2. The calculator checks the whole file before using any part of it.
3. If the file passes, it replaces the previous data in one step. The result is `{"loaded": true}`.
   A quote already in progress finishes with the previous data.
4. If the file fails, the previous data, if any, stays in use. The result names the rule, for
   example `{"loaded": false, "rule": "V8"}`.

## 5. Quote request and response

### 5.1 Request

| Field          | Type               | Rule                                               |
|----------------|--------------------|----------------------------------------------------|
| `zone`         | text               | Required                                           |
| `start`        | `YYYY-MM-DDTHH:MM` | Required; a date from 2000-01-01 to 2099-12-31     |
| `minutes`      | integer            | Chargeable minutes wanted, 1 to the maximum stay   |
| `amount_cents` | integer            | Sum offered, 50 to 10,000, a multiple of 10        |

A request holds exactly one of `minutes` and `amount_cents`, and no fields other than these four.

### 5.2 Response

| Field             | Meaning                                                               |
|-------------------|-----------------------------------------------------------------------|
| `zone`            | Zone from the request                                                 |
| `tariff_version`  | Name of the version used                                              |
| `charge_from`     | Start of the first chargeable minute bought                           |
| `paid_until`      | End of the last chargeable minute bought                              |
| `minutes`         | Number of chargeable minutes bought                                   |
| `cost_cents`      | Sum of the minute costs, before rounding                              |
| `price_cents`     | Sum to be charged                                                     |
| `excess_cents`    | Part of the offered sum not charged; always 0 for a quote by minutes  |

Example request and response (example E2 in section 7):

```json
{"zone": "Z1", "start": "2027-03-02T15:30", "minutes": 60}
```

```json
{"zone": "Z1", "tariff_version": "2027-A", "charge_from": "2027-03-02T15:30",
 "paid_until": "2027-03-02T16:30", "minutes": 60, "cost_cents": 300,
 "price_cents": 300, "excess_cents": 0}
```

## 6. Calculation rules

### 6.1 Common rules

1. **Version.** Use the version with the latest `effective_from` that is not after the start date.
   That version applies to the whole quote, even if the stay runs past a later version's start.
2. **Minute cost.** A chargeable minute costs `peak_rate` / 60 cents in the peak period and
   `standard_rate` / 60 cents otherwise.
3. **Order.** Chargeable minutes are bought in time order, beginning with the first one at or after
   `start`. Free time is skipped at no cost, including nights, holidays and non-charging weekdays.
4. **Search limit.** Only dates from the start date to 31 days after it, both included, are
   searched. If a rule needs another chargeable minute and none is left, return `NO_CHARGING_TIME`.
5. **Rounded price.** The rounded price is `cost_cents` rounded up to a multiple of 10 cents, or
   50 cents if that is higher. The 50 cents are the minimum charge.
6. **End at closing time.** If the last minute bought is the last of a window, `paid_until` is the
   `close` time of that day, not the opening time of the next window.

### 6.2 Quote by minutes

1. Buy exactly the number of chargeable minutes requested.
2. Set `price_cents` to the rounded price and `excess_cents` to 0.

A quote by minutes never grants more than the requested minutes, even when the minimum charge applies.

### 6.3 Quote by amount

1. Set the remaining sum to `amount_cents` and the minutes bought to 0.
2. If the remaining sum is 0 or the maximum stay is reached, go to step 5.
3. Find the next chargeable minute. If it costs more than the remaining sum, go to step 5.
4. Buy the minute, subtract its cost from the remaining sum and return to step 2.
5. If the maximum stay was reached, set `price_cents` to the rounded price and `excess_cents` to
   `amount_cents` minus `price_cents`. Otherwise set `price_cents` to `amount_cents` and
   `excess_cents` to 0.

Below the maximum stay, a remainder too small to buy the next minute is charged and not reported as
excess. What the meter does with an excess is decided by the meter program.

The steps define the result. An implementation may use a faster method that gives the same result.

## 7. Worked examples

All dates are in 2027 and are written `MM-DD HH:MM` for brevity. All rows use version `2027-A`.
In the "Ask" column, "min" is a quote by minutes and "c" is a quote by amount in cents.

| ID  | Zone | Start       | Ask     | Charge from | Paid until  | Min | Cost | Price | Excess |
|-----|------|-------------|---------|-------------|-------------|-----|------|-------|--------|
| E1  | Z1   | 03-02 10:00 | 60 min  | 03-02 10:00 | 03-02 11:00 | 60  | 240  | 240   | 0      |
| E2  | Z1   | 03-02 15:30 | 60 min  | 03-02 15:30 | 03-02 16:30 | 60  | 300  | 300   | 0      |
| E3  | Z2   | 03-02 10:00 | 25 min  | 03-02 10:00 | 03-02 10:25 | 25  | 75   | 80    | 0      |
| E4  | Z3   | 03-02 10:00 | 20 min  | 03-02 10:00 | 03-02 10:20 | 20  | 20   | 50    | 0      |
| E5  | Z1   | 03-02 19:30 | 60 min  | 03-02 19:30 | 03-03 08:30 | 60  | 240  | 240   | 0      |
| E6  | Z1   | 03-06 19:50 | 100 c   | 03-06 19:50 | 03-08 08:15 | 25  | 100  | 100   | 0      |
| E7  | Z1   | 03-07 10:00 | 50 c    | 03-08 08:00 | 03-08 08:12 | 12  | 48   | 50    | 0      |
| E8  | Z1   | 03-02 10:00 | 600 c   | 03-02 10:00 | 03-02 12:00 | 120 | 480  | 480   | 120    |
| E9  | Z2   | 03-09 17:30 | 200 c   | 03-09 17:30 | 03-11 08:26 | 56  | 198  | 200   | 0      |
| E10 | Z3   | 03-05 16:00 | 120 min | 03-05 16:00 | 03-08 10:00 | 120 | 120  | 120   | 0      |
| E11 | Z2   | 03-02 17:00 | 60 min  | 03-02 17:00 | 03-02 18:00 | 60  | 240  | 240   | 0      |
| E12 | Z2   | 03-02 13:59 | 900 c   | 03-02 13:59 | 03-02 17:59 | 240 | 839  | 840   | 60     |

Notes:

- E2: 30 standard minutes at 4 cents (120) plus 30 peak minutes at 6 cents (180) make 300.
- E6: 6 March is a Saturday. 10 minutes run to 20:00 and 15 minutes follow on Monday.
- E9: 30 peak minutes at 4 cents (120) run to 18:00. The next day is the holiday. On 11 March,
  26 minutes at 3 cents (78) are bought; the remaining 2 cents do not buy another minute.
- E12: 121 standard minutes at 3 cents (363) plus 119 peak minutes at 4 cents (476) make 839.

## 8. Errors

A failed quote returns only an `error` field with one code, for example `{"error": "BAD_AMOUNT"}`.
The checks run in the order of this table and the first failure is returned.

| Order | Code               | Condition                                                          |
|-------|--------------------|--------------------------------------------------------------------|
| 1     | `NOT_READY`        | No tariff file has been loaded successfully                        |
| 2     | `BAD_REQUEST`      | Field missing, extra or of the wrong type; `start` not valid;      |
|       |                    | or not exactly one of `minutes` and `amount_cents`                 |
| 3     | `NO_TARIFF`        | The start date is before the earliest `effective_from`             |
| 4     | `UNKNOWN_ZONE`     | The zone is not in the version that applies                        |
| 5     | `BAD_AMOUNT`       | `amount_cents` is outside 50 to 10,000 or not a multiple of 10     |
| 6     | `BAD_MINUTES`      | `minutes` is below 1 or above the zone's maximum stay              |
| 7     | `NO_CHARGING_TIME` | The search limit in 6.1 rule 4 is reached                          |

## 9. Performance limits

Reference hardware is a meter board with one 400 MHz processor core and 64 MB of memory. The
load-test file has 20 versions of 50 zones each and 100 holidays, and passes all rules in 4.2.

- **P1** At least 99% of quotes return within 50 ms.
- **P2** Loading the load-test file, including validation, takes at most 2 s.

## 10. Changing a tariff

1. The operations team prepares the new file, keeping the versions that are still in force.
2. A tester loads it on a test meter and confirms the result `{"loaded": true}`.
3. The tester compares at least 5 quotes per changed zone with prices worked out by hand.
4. The team sends the file to the street meters, and each meter program loads it.
5. The team checks the load result of every meter. A meter that reports a failed rule keeps its
   previous tariff until a corrected file has been loaded.

## 11. Acceptance criteria

Unless stated otherwise, the reference tariff file of 4.3 is loaded.

- **AC1** Each request E1 to E12 returns exactly the values in section 7 and version `2027-A`.
- **AC2** `Z1`, start 2027-06-30T19:30, 60 minutes returns version `2027-A`, price 240 and
  `paid_until` 2027-07-01T08:30. The same request with start 2027-07-01T08:00 returns version
  `2027-B`, price 300 and `paid_until` 2027-07-01T09:00.
- **AC3** Starting from the valid request `Z1`, 2027-03-02T10:00, 60 minutes, each change below
  returns the code shown:
  - `amount_cents` 100 added: `BAD_REQUEST`
  - start 2027-02-30T10:00: `BAD_REQUEST`
  - start 2026-12-31T10:00: `NO_TARIFF`
  - zone `Z9`: `UNKNOWN_ZONE`
  - `minutes` replaced by `amount_cents` 40, 55 or 10,010: `BAD_AMOUNT`
  - zone `Z9` and `minutes` replaced by `amount_cents` 55: `UNKNOWN_ZONE`
  - `minutes` 0 or 121: `BAD_MINUTES`
- **AC4** Before any file has been loaded, request E1 returns `NOT_READY`.
- **AC5** A copy of the reference file with the `Z1` standard rate of `2027-A` set to 250 is rejected
  with rule `V8`. Request E1 then still returns price 240.
- **AC6** With every date from 2027-03-02 to 2027-04-02 set as a holiday, request E1 returns
  `NO_CHARGING_TIME`. With 2027-04-02 removed from that list, it returns `charge_from`
  2027-04-02T08:00, `paid_until` 2027-04-02T09:00 and price 240.
- **AC7** For each zone, each start minute from 2027-03-01T00:00 to 2027-03-07T23:59 and each of 1,
  30, 60 and 120 minutes (120,960 cases), request a quote by minutes. Then request a quote by
  amount for the returned `price_cents`. The second quote grants at least as many minutes.
- **AC8** On the reference hardware with the load-test file, at least 9,900 of 10,000 valid quote
  requests, spread over all versions and zones, return within 50 ms each.
- **AC9** On the reference hardware, each of 10 loads of the load-test file takes at most 2 s.

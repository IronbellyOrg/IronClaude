# Larch Monitor: Cold-Storage Temperature Monitoring Specification

Version 1.0. Status: for build. Owner: Warehouse Systems Team.

## 1. Purpose and scope

Larch Monitor watches air temperature in a food warehouse with six storage zones. It records
readings, warns staff when food is at risk, and produces a daily report for the quality team.

In scope:

- collecting readings from 26 fixed wireless sensors through one gateway;
- raising, notifying, acknowledging and closing alarms;
- a dashboard on a wall screen and on desk computers in the site network;
- a daily report, and storage of past readings.

Out of scope: control of cooling machinery, humidity, vehicles, and more than one site.

### 1.1 Terms

- **Reading**: one temperature value from one sensor at one time.
- **Accepted reading**: a reading that passed every check in section 5.1.
- **Late reading**: an accepted reading received more than 5 minutes after it was measured.
- **Run**: consecutive accepted readings from one sensor, ordered by measuring time.
- **Local time**: site time, fixed at UTC+01:00 all year. The site has no seasonal clock change.

## 2. Requirements

| ID | Requirement |
|------|-----------------------------------------------------------------------------------|
| R-01 | Every sensor is read once every 60 seconds. |
| R-02 | A new reading appears on the dashboard within 15 seconds of receipt by the service. |
| R-03 | Each reading is classed as normal, warning or critical using the limits in section 3. |
| R-04 | The first text for a critical alarm is sent within 60 seconds of the alarm opening. |
| R-05 | A silent sensor and a silent gateway are both detected and reported to staff. |
| R-06 | The report for the previous local day is on the dashboard by 05:30 local time. |
| R-07 | A link outage of up to 12 hours between gateway and service loses no readings. |
| R-08 | Readings are kept for 730 days in total: first online, then in archive files. |
| R-09 | Every acknowledgement records who made it and when. |

## 3. Zones and limits

All temperatures are in degrees Celsius (°C).

| Zone | Use | Sensors | Critical low | Low | High | Critical high |
|------|-----------------|----|-------|-------|-------|-------|
| F1 | Frozen goods | 6 | -30.0 | -26.0 | -18.0 | -15.0 |
| F2 | Frozen goods | 6 | -30.0 | -26.0 | -18.0 | -15.0 |
| C1 | Chilled dairy | 4 | -1.0 | 0.0 | 4.0 | 7.0 |
| C2 | Chilled produce | 4 | 0.0 | 2.0 | 8.0 | 11.0 |
| C3 | Chilled meat | 4 | -2.0 | -1.0 | 3.0 | 6.0 |
| D1 | Loading dock | 2 | 0.0 | 2.0 | 10.0 | 14.0 |

Sensors are named by zone and number, for example `F1-03` or `D1-02`.

Classing of a reading:

- **Normal**: from Low to High, both ends included.
- **Critical**: below Critical low or above Critical high.
- **Warning**: every other value. A reading exactly at a critical limit is a warning.

Limits and contacts are held in one settings file, read when the service starts. The service
refuses to start if any zone breaks the rule Critical low < Low < High < Critical high, and it
prints the name of the zone. A restart takes at most 60 seconds.

## 4. Data

### 4.1 Reading message

The gateway stamps each reading with the time it arrived from the sensor. The gateway clock is
kept within 1 second of the site time server. Fields:

| Field | Type | Meaning |
|---------------|---------|----------------------------------------------|
| `sensor_id` | text | Sensor name from section 3 |
| `measured_at` | text | UTC time in whole seconds |
| `temp_raw` | integer | Temperature in tenths of a degree Celsius |
| `battery_pct` | integer | Battery charge, 0 to 100 |

Example:

    {"sensor_id": "F1-03", "measured_at": "2026-03-14T09:26:00Z",
     "temp_raw": -214, "battery_pct": 87}

### 4.2 Stored records

- **Reading**: `sensor_id`, `measured_at`, `temp_c` (one decimal), `battery_pct`, `late` (yes/no).
  The pair `sensor_id` and `measured_at` is unique.
- **Alarm**: `alarm_id`, `kind` (temperature, no-data, gateway), `level` (warning, critical),
  `status` (open, acknowledged, closed), `sensor_id` (empty for gateway alarms), `opened_at`,
  `closed_at`.
- **Acknowledgement**: `alarm_id`, `acked_at`, `initials` (2 to 4 letters), `note` (optional,
  up to 200 characters).
- **Contact**: `zone_id`, `shift`, `name`, `phone`. There is exactly one contact record for each
  zone and shift, so the list has 18 records.
- **Rejected reading**: the message as received, the time of receipt and the reason.

Shifts in local time are early (06:00 to 14:00), late (14:00 to 22:00) and night (22:00 to 06:00).
A shift includes its start time and excludes its end time.

All times are stored in UTC and shown in local time.

## 5. Collecting readings

### 5.1 Processing order

The service handles each reading in this order:

1. Check that all four fields are present and of the right type.
2. Check that `sensor_id` is one of the 26 known sensors.
3. Check that `measured_at` is not more than 120 seconds ahead of the service clock.
4. Divide `temp_raw` by 100 to get `temp_c`.
5. Check that `temp_c` is from -40.0 to 60.0, both ends included.
6. If the same `sensor_id` and `measured_at` are already stored, skip steps 7 and 8.
7. Set `late` and store the reading.
8. If the reading is not late, apply the alarm rules in section 6.
9. Confirm the reading to the gateway.

A reading that fails a check is stored as a rejected reading and is then confirmed, so that the
gateway does not send it again.

### 5.2 Gateway behaviour

- The gateway forwards each reading within 10 seconds of receiving it from the sensor.
- It sends at least one message every 60 seconds, empty if there are no readings to send.
- It keeps each reading in its buffer until the service confirms it.
- After an outage it sends new readings first, then buffered readings from oldest to newest, in
  messages of up to 500 readings, at one message per second.

## 6. Alarms

### 6.1 Opening

| Kind | Level | Opens when |
|-------------|----------|--------------------------------------------------------------|
| Temperature | Warning | 10 readings in a run are all warning or critical |
| Temperature | Critical | 3 readings in a run are all critical |
| No-data | Warning | a sensor has had no accepted reading for 5 minutes |
| Gateway | Critical | no message of any sort has come from the gateway for 3 minutes |

Rules:

1. A sensor has at most one alarm of each kind that is not closed. There is at most one gateway
   alarm that is not closed.
2. If a warning temperature alarm exists and the critical condition is met, that alarm is raised to
   critical and its status returns to open, even if it was acknowledged. It is then treated as a
   newly opened critical alarm for notification.
3. A critical alarm is never lowered to warning.
4. Missing, rejected and late readings neither extend nor reset a run.
5. No new no-data alarm opens while a gateway alarm is not closed. When the gateway alarm closes,
   the 5-minute timer of every sensor starts again from zero.
6. When the service starts, it rebuilds runs from the readings of the last 30 minutes that are not
   late, and all silence timers start from zero. Alarms that are not closed are kept.

### 6.2 Closing

- A temperature alarm closes after 5 normal readings in a run.
- A no-data alarm closes at the next accepted reading from that sensor that is not late.
- A gateway alarm closes at the next message from the gateway.

Closing is automatic and applies to open and acknowledged alarms alike.

### 6.3 Acknowledging

Any member of staff can acknowledge an open alarm at the dashboard by typing their initials and, if
useful, a note. The status changes to acknowledged. Each acknowledgement is a separate record.

## 7. Notifications

1. When an alarm opens, one text message goes to the contact of the zone for the current shift.
   Gateway alarms use zone D1, where the gateway is mounted.
2. If a critical alarm is still open 15 minutes after it opened, a text goes to the backup contact
   of the zone.
3. After that, both people get a repeat text every 30 minutes until the alarm is acknowledged or
   closed.
4. Warning alarms send only the first text.
5. The warehouse buzzer sounds while at least one critical alarm has the status open.

A text has at most 160 characters. Example:

    CRITICAL F1-03: -14.2 C, limit -15.0 C, since 10:26

## 8. Dashboard and daily report

### 8.1 Dashboard

- One row for each zone, with the latest reading of each sensor and its class.
- The page refreshes every 10 seconds.
- A sensor whose latest reading is more than 5 minutes old is shown in grey with its age.
- A battery mark is shown when `battery_pct` is below 20. It does not raise an alarm.
- Alarms that are not closed are listed above the zones, critical first, then oldest first.

### 8.2 Daily report

The report job starts at 06:00 local time and covers the previous local day, from 00:00 up to but
not including 24:00. It finishes within 5 minutes. For each zone it shows:

- the lowest, highest and average temperature, to one decimal;
- the number of alarms opened, by kind and level;
- compliance: normal readings divided by accepted readings, as a percentage to one decimal.

Compliance is coloured using the rounded figure:

- green: 98.0 % or more;
- amber: from 95.0 % to 98.0 %, both ends included;
- red: below 95.0 %.

A zone with no accepted readings shows "no data" and no colour. Late readings are counted. If late
readings arrive for a day already reported, the report is rebuilt within 10 minutes and marked
"revised". Gateway alarms are listed once, below the zones.

## 9. Storage and retention

Readings stay online for the current local day and the 90 local days before it. The storage job
runs at 01:00 local time each night:

1. Set the cutoff to 00:00 local time on the day 90 days before today.
2. Delete all readings measured before the cutoff from the online table.
3. Write all online readings measured before the cutoff to archive files, one file for each local
   day, named `readings-YYYY-MM-DD.csv`.
4. Reopen the files and check that their row count equals the count of online readings measured
   before the cutoff.
5. Delete archive files for days more than 730 days ago.
6. Delete alarms, acknowledgements and reports more than 730 days old, and rejected readings more
   than 90 days old.

If a step fails, the job stops, the dashboard shows "Storage job failed" with the step number, and
the job runs again the next night.

## 10. Limits and capacity

| Item | Value |
|-----------------------------|--------------------------------------------------------|
| Readings per day | 37,440 (26 sensors, 1,440 each) |
| Online readings | about 3.4 million, 218 MB at 64 bytes each |
| Archive size | about 1.5 MB per day |
| Service disk | 20 GB |
| Gateway buffer | 6,240 readings; when full, the oldest is overwritten |
| Dashboard screens at once | 10 |

## 11. Errors

| Situation | Behaviour |
|------------------------------|-------------------------------------------------------|
| Reading fails a check | Stored as rejected with the reason; no alarm rule is applied |
| Reading cannot be stored | Not confirmed, so the gateway keeps it and sends it again |
| Text cannot be sent | 3 more tries, 60 seconds apart; then banner "Text not sent" |
| Free disk below 2 GB | Dashboard banner "Disk space low"; recording continues |
| Initials missing or invalid | Not saved; message "Enter 2 to 4 letters" |
| Note over 250 characters | Not saved; message "Note too long"; typed text is kept |
| Alarm closed before saving | Not saved; message "Alarm already closed" |
| Dashboard loses the service | Banner "No connection" with the time of the last refresh |

## 12. Acceptance criteria

Tests run on the installed system, with a simulated gateway where values must be controlled.
Each test starts with no open alarms.

| ID | Test and expected result |
|-------|----------------------------------------------------------------------------------|
| AC-01 | Send `temp_raw` -214 for F1-03. The dashboard shows -21.4 °C, normal, within 15 s. |
| AC-02 | Send 9 readings of 4.1 °C for C1-01: no alarm. Send a tenth: a warning alarm opens. |
| AC-03 | Send 3 readings of -14.9 °C for F1-01: critical alarm, buzzer, and text within 60 s. |
| AC-04 | Send 3 readings of exactly -15.0 °C for F1-01: no critical alarm opens. |
| AC-05 | After AC-02, send 5 readings of 3.0 °C for C1-01: the alarm closes at the fifth. |
| AC-06 | Stop sensor C2-04 only: one no-data alarm opens 5 minutes after its last reading. |
| AC-07 | Cut the gateway link for 12 hours, then restore it: all 18,720 readings are stored. |
| AC-08 | Leave a critical alarm open for 15 minutes: the backup contact receives one text. |
| AC-09 | Acknowledge a critical alarm: buzzer stops, initials and time are stored. |
| AC-10 | Open the daily report: each zone with data shows compliance from 0.0 % to 100.0 %. |
| AC-11 | Load a full day from 91 days ago, run the storage job: its file has 37,440 rows. |
| AC-12 | Send a reading stamped 121 seconds ahead: it is rejected and raises no alarm. |
| AC-13 | Send the same reading twice: one record is stored and both messages are confirmed. |
| AC-14 | Block the text sender: after 4 failed tries the banner "Text not sent" appears. |

The system is accepted when all 14 tests pass in one continuous test period of 5 working days.

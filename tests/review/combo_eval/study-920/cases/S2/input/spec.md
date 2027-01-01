# Branch Transfer Service: Software Specification

Version 1.0. Owner: Transfer Team, Larkmere Public Library.

## 1. Purpose and scope

1.1 The Branch Transfer Service ("the service") moves books between the five branches of the
library. It records each request, guides packing, follows the van and confirms arrival.

1.2 The branches are Northgate, Millbrook, Harbour, Orchard and Eastfield.

1.3 In scope: transfer requests, picking, totes, runs, receiving, missing books, daily summary, reports.

1.4 Out of scope: loans to readers, van trip planning, book purchase, and the rules on which staff may
use which device.

1.5 Expected volume is 600 transfers per working day. Working days are Monday to Saturday.

## 2. Terms

- **Item**: one physical book with its own item number, for example `IT-0048213`.
- **Transfer**: the movement of one item from its origin branch to its destination branch.
- **Tote**: a reusable box with a number, for example `TT-0117`. A tote has one destination at a time.
- **Run**: one planned van delivery from one origin branch to one destination branch.
- **Manifest**: the list of totes and items that belong to one run.
- **Handheld**: the scanning device used by branch staff.
- **Catalogue**: the existing library system that knows every item, its branch and its loan status.

Every ordered pair of branches has one run per working day, so there are 20 runs per working day. One
van trip may serve several runs. Planned departures lie between 08:00 and 15:00.

## 3. Data

### 3.1 Transfer

| Field | Type | Rule |
|---|---|---|
| `transfer_id` | integer | assigned by the service, never reused |
| `item_no` | text | item number from the catalogue |
| `origin` | branch | copied from the catalogue when the request is made |
| `destination` | branch | must differ from `origin` |
| `priority` | `HOLD` or `STOCK` | `HOLD` means a reader is waiting |
| `weight_g` | integer, grams | 20 to 9,000; 400 is used if the catalogue has no weight |
| `note` | text | optional, at most 200 characters |
| `state` | see 3.2 | starts as `REQUESTED` |
| `tote_no` | text | set while the item is packed, kept after departure |
| `received_branch` | branch | set when the state becomes `RECEIVED` |
| `created_at` | time | set by the service |

### 3.2 Transfer states

| From | To | Cause |
|---|---|---|
| (new) | `REQUESTED` | request accepted (4.1) |
| `REQUESTED` | `PICKED` | pick scan at the origin (4.3) |
| `REQUESTED`, `PICKED` | `CANCELLED` | staff cancel, or expiry of a `REQUESTED` transfer (4.4) |
| `PICKED` | `PACKED` | pack scan (5.2) |
| `PACKED` | `PICKED` | unpack scan from an open tote (5.4) |
| `PACKED` | `IN_TRANSIT` | departure of the run (6.3) |
| `IN_TRANSIT` | `RECEIVED` | receive scan (7.2) |
| `IN_TRANSIT` | `MISSING` | run finished without a scan of the item (7.4) |
| `MISSING` | `RECEIVED` | later receive scan at any branch (7.5) |

`RECEIVED` and `CANCELLED` are closed states. All other states are active. An item can have at most
one active transfer. Any change not listed above is refused with `WRONG_STATE`.

### 3.3 Tote

A tote has a number, a current branch, a destination and a state: `EMPTY`, `OPEN`, `CLOSED` or `ON_VAN`.
Its contents are the transfers in state `PACKED` that carry its number.

### 3.4 Run

A run has an origin, a destination, a planned departure time and a state: `PLANNED`, `DEPARTED`,
`ARRIVED`, `FINISHED` or `CANCELLED`.

### 3.5 History

Each change of transfer state writes one history row: transfer, old state, new state, time, branch and
staff number. Changes made by the service itself use staff number 0.

### 3.6 Time

Times are stored in UTC. Planned times and times on screen use the local time of the library.

## 4. Requests and picking

4.1 Staff create a request with an item number, a destination, a priority and an optional note. The
service performs these steps in order:

1. Read the item from the catalogue. If it does not exist, refuse with `ITEM_UNKNOWN`.
2. Refuse with `SAME_BRANCH` if the item is already at the destination.
3. Refuse with `ITEM_ALREADY_MOVING` if the item has an active transfer.
4. Refuse with `ITEM_NOT_AVAILABLE` if the item is on loan or withdrawn.
5. Refuse with `TOO_MANY_REQUESTS` if the destination is at its limit (section 9).
6. Store the transfer as `REQUESTED` and ask the catalogue to mark the item as reserved for transfer.

4.2 Each branch has a pick list of its `REQUESTED` transfers. `HOLD` comes before `STOCK`; within one
priority the oldest request comes first.

4.3 Staff take the book from the shelf and scan it. The transfer becomes `PICKED`.

4.4 Staff may cancel a transfer that is `REQUESTED` or `PICKED`. A request that is still `REQUESTED` at
the end of the third working day after the day it was created is cancelled by the nightly job at 02:00,
with the reason "not found on shelf". Example: a request made on Monday is cancelled on Friday at 02:00.

4.5 On cancellation the service asks the catalogue to remove the reserved mark. If the item had been
picked, it is shown on the branch's return-to-shelf list until staff tick it off.

## 5. Packing

5.1 Staff scan an `EMPTY` tote at its current branch and choose a destination. The tote becomes `OPEN`.
Choosing the tote's own branch is refused with `SAME_BRANCH`.

5.2 To pack, staff scan the tote and then the item. The service checks, in order:

1. The tote is `OPEN`; otherwise `TOTE_NOT_OPEN`.
2. The transfer is `PICKED`; otherwise `WRONG_STATE`.
3. The transfer and the tote have the same destination; otherwise `WRONG_DESTINATION`.
4. The tote holds fewer than 30 items; otherwise `TOTE_FULL`.
5. The sum of `weight_g` in the tote, including the new item, is at most 12; otherwise
   `TOTE_TOO_HEAVY`.

5.3 If all checks pass, the transfer becomes `PACKED` and receives the tote number.

5.4 An unpack scan takes an item out of an `OPEN` tote. The transfer returns to `PICKED` and its tote
number is cleared. An `OPEN` tote with no items can be set back to `EMPTY`.

5.5 Staff close a tote when it is ready. A tote without items cannot be closed (`TOTE_HAS_NO_ITEMS`).
A closed tote cannot be reopened at the origin.

5.6 On closing, the tote is assigned to the next run to its destination whose cut-off has not passed.
The cut-off is 30 minutes before planned departure, and a tote closed exactly at the cut-off is in time.
Example: for a departure at 14:00, a tote closed at 13:30 travels on that run and a tote closed at 13:31
is assigned to the run of the next working day.

## 6. Runs and departure

6.1 The service builds the manifest once, 45 minutes before planned departure, from the totes that
are assigned to the run at that moment. The manifest is not changed afterwards. For a departure at 14:00
it is built at 13:15. A run without totes follows the same steps with an empty manifest.

6.2 The van driver loads all closed totes assigned to the run. Staff then press **Depart**, which is
possible from 10 minutes before the planned departure time.

6.3 When Depart is pressed, the service performs these steps in one transaction:

1. Set the run to `DEPARTED` and record the actual departure time.
2. Set every tote assigned to the run to `ON_VAN`.
3. Set every transfer in those totes to `IN_TRANSIT` and write the history rows.
4. Delete the manifest of the run and all its lines, so that the store stays small.

6.4 If Depart is not pressed within 4 hours after planned departure, the run becomes `CANCELLED`. Its
totes stay `CLOSED` and are assigned to the next run to the same destination.

## 7. Receiving

7.1 Staff at the destination press **Arrive**, and the run becomes `ARRIVED`. If they forget, the first
receive scan for the run has the same effect.

7.2 Staff scan each tote and then each item in it. The tote scan sets the tote to `EMPTY` and its current
branch to the scanning branch. For each item, the service looks up the item in the manifest of the run.
If it is there, the transfer becomes `RECEIVED`.

7.3 An item that is not in the manifest, and whose transfer is not `MISSING`, is refused with
`NOT_ON_MANIFEST`. Staff keep it at the desk. If it belongs to another run, they scan it again when that
run is finished and rule 7.5 applies. If it has no active transfer, they create a new request for it.

7.4 Staff press **Finish** when all totes are unpacked. Every item in the manifest that was not scanned
becomes `MISSING`, and the run becomes `FINISHED`. A run that is still `ARRIVED` 24 hours after arrival
is finished by the service in the same way.

7.5 When a `MISSING` item is scanned at any branch, its transfer becomes `RECEIVED` with that branch as
`received_branch`. If that branch is not the destination, the service then creates a new transfer
from that branch to the original destination with the same priority. The limit on open requests does
not apply to this new transfer.

7.6 A tote that was not scanned stays `ON_VAN`. A later scan at any branch sets it to `EMPTY` there.

7.7 On `RECEIVED` the service sends the new branch to the catalogue and removes the reserved mark. On
`MISSING` it tells the catalogue that the item is missing. If the catalogue does not answer, the message
is stored and sent again every 5 minutes until it is accepted, in the original order.

## 8. Handhelds, summary and reports

### 8.1 Working without a connection

8.1.1 A handheld that loses its connection keeps scanning. It stores pick, pack, unpack, tote and receive
scans for up to 8 hours and sends them, oldest first, when the connection returns.

8.1.2 Each scan carries a unique `scan_id` and the time `scanned_at`. If the service gets the same
`scan_id` again, it returns the first result and changes nothing.

8.1.3 Opening or closing a tote, Depart, Arrive and Finish need a connection. These buttons are disabled
while the handheld still has unsent scans.

8.1.4 A refused scan is removed from the queue and shown in a list on the handheld with its error code.

### 8.2 Reports

A report shows, for each branch, the number of transfers sent, received, cancelled and missing, and
the mean number of days from request to receipt. Staff choose a first and a last day, both included.
The first day may be up to 36 months before today.

### 8.3 Daily summary

At 07:00 every day the service sends each branch a summary by e-mail. It lists the branch's transfers
that became `MISSING` or expired between 00:00 and 24:00 on the day of sending. It also lists totes
that have been `ON_VAN` for more than 24 hours and runs that departed over 24 hours ago without arrival.
The branch screen shows the current state of all these records at any time.

## 9. Limits and service levels

| Subject | Limit |
|---|---|
| `REQUESTED` transfers per destination branch | 200 |
| Items in one tote | 30 |
| Weight of the contents of one tote | 12 kg |
| Unsent scans on one handheld | 500; the handheld then stops scanning and says why |
| Response to a scan | 95% within 500 ms at 20 scans per second |
| Availability from 07:00 to 20:00 | 99.5% per calendar month |
| Data loss after a failure of the store | at most the last 15 minutes |

Retention: the nightly job at 02:00 deletes transfers that have been closed for more than 24 months,
together with their history rows. Active transfers are never deleted.

## 10. Errors

Every refusal returns a code, a short text for staff and the number of the item or tote. A refused action
changes no data.

| Code | Status | Returned when |
|---|---|---|
| `ITEM_UNKNOWN` | 404 | the catalogue has no such item |
| `SAME_BRANCH` | 400 | origin and destination are the same |
| `NOTE_TOO_LONG` | 400 | the note has more than 250 characters |
| `PERIOD_NOT_VALID` | 400 | the report period breaks 8.2 or its first day is after its last day |
| `ITEM_ALREADY_MOVING` | 409 | the item has an active transfer |
| `ITEM_NOT_AVAILABLE` | 409 | the item is on loan or withdrawn |
| `WRONG_STATE` | 409 | the change is not listed in 3.2, or the tote is not in the needed state |
| `WRONG_DESTINATION` | 409 | the item and the tote have different destinations |
| `TOTE_NOT_OPEN` | 409 | an item is packed into or taken from a tote that is not open |
| `TOTE_FULL` | 409 | the tote already holds 30 items |
| `TOTE_TOO_HEAVY` | 409 | the weight check in 5.2 fails |
| `TOTE_HAS_NO_ITEMS` | 409 | staff close a tote without items |
| `NOT_ON_MANIFEST` | 409 | rule 7.3 applies |
| `SCAN_TOO_OLD` | 422 | `scanned_at` is more than 2 hours before the time the service gets the scan |
| `SCAN_IN_FUTURE` | 422 | `scanned_at` is more than 5 minutes ahead of the service clock |
| `TOO_MANY_REQUESTS` | 429 | the destination already has 200 `REQUESTED` transfers |
| `CATALOGUE_UNAVAILABLE` | 503 | the catalogue does not answer a new request within 5 seconds |

While the catalogue is unavailable, only new requests are refused. Scans continue as normal, because all
data they need was copied when the request was made.

## 11. Acceptance criteria

- **AC1** A request for an available item at Harbour with destination Orchard is stored as `REQUESTED`
  and appears on the Harbour pick list. A second request for the item gives `ITEM_ALREADY_MOVING`.
- **AC2** With 200 `REQUESTED` transfers to Orchard, the next one is refused with `TOO_MANY_REQUESTS`.
- **AC3** A request made on Monday at 10:00 and never picked is still `REQUESTED` on Thursday at 23:00
  and is `CANCELLED` after the nightly job on Friday.
- **AC4** A tote with 29 light items accepts one more item and refuses the next with `TOTE_FULL`.
- **AC5** An item for Orchard scanned into a tote for Millbrook is refused with `WRONG_DESTINATION`, and
  the transfer stays `PICKED`.
- **AC6** For a run at 14:00, a tote closed at 13:31 is assigned to the run of the next working day.
- **AC7** A run leaves with 20 items; 18 are scanned at the destination and Finish is pressed. The
  test passes if the number of transfers set to `MISSING` is not greater than 20.
- **AC8** A `MISSING` item with destination Orchard is scanned at Eastfield. Its transfer is `RECEIVED`
  at Eastfield, and a new transfer from Eastfield to Orchard exists with the same priority.
- **AC9** A handheld is offline for 60 minutes and makes 40 valid pick scans. After it reconnects, all 40
  transfers are `PICKED`. Sending the same 40 scans again adds no history rows.
- **AC10** With the catalogue stopped, a new request gives `CATALOGUE_UNAVAILABLE` and a pick scan
  succeeds. A new branch sent on receipt reaches the catalogue within 6 minutes of its restart.
- **AC11** At 20 scans per second for 10 minutes, at least 95% of the scans are answered within 500 ms.

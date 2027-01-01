# Seat Reservation System: Software Specification

Client: Fernlight Community Theatre
Status: ready for build
Version: 1.0

## 1. Purpose and scope

1.1 The system sells numbered seats for performances in the theatre's single hall. Customers book
on the public website. Volunteers at the front desk book on the desk screen.

1.2 In scope: performance set-up, seat map, holds, payment, confirmation, cancellation, refunds,
waiting list, email, reports, backup and data removal.

1.3 Out of scope: season tickets, gift vouchers, bar sales, and the choice of who may work at the
desk. The desk screen is reachable only from the two desk computers inside the building.

## 2. Terms

- **Performance**: one showing of a production at one start time.
- **Hold**: a temporary claim on one or more seats while the customer completes a booking.
- **Booking**: a paid set of seats for one performance, known by its booking reference.
- **Zone**: a part of the hall with its own prices, either Stalls or Balcony.
- **Local time**: the time shown on a clock at the theatre.

## 3. Hall, prices and booking period

3.1 The hall has 180 seats.

| Zone    | Rows   | Seats per row | Seats |
|---------|--------|---------------|-------|
| Stalls  | A to J | 14            | 140   |
| Balcony | K to N | 10            | 40    |

3.2 A seat is named by row and number, for example `C7`. Numbers start at 1 on the left as seen
when facing the stage.

3.3 Seats A1, A2, A13 and A14 are wheelchair spaces and are included in the 180. The customer must
tick a box confirming that the space is needed. Without the tick the hold is refused with E-04.

3.4 Default prices per seat are below. Staff may change them for a performance until its booking
period opens, and not afterwards.

| Zone    | Standard | Concession | Child (under 16) |
|---------|----------|------------|------------------|
| Stalls  | £14.00   | £11.00     | £7.00            |
| Balcony | £10.00   | £8.00      | £5.00            |

3.5 Booking opens at 10:00 local time, 90 days before the date of the performance.

3.6 Online booking closes 60 minutes before the start. Desk booking closes at the start time. A
hold placed before closing may still be paid for after closing, while the hold lasts.

3.7 An attempt to hold seats outside the booking period is refused with E-05.

3.8 One booking covers 1 to 10 seats, online and at the desk. Any other number is refused with E-03.

## 4. Seat map and holds

4.1 The seat map shows every seat of the chosen performance in one of four states:

- `FREE`: can be selected.
- `HELD`: claimed by a hold that has not expired.
- `SOLD`: part of a confirmed booking.
- `BLOCKED`: taken out of sale by staff, for example because a camera stands there.

4.2 An open seat map fetches the seat states again every 10 seconds. There is no other way for a
change made by someone else to reach an open map.

4.3 When the customer presses "Hold these seats", all selected seats change from `FREE` to `HELD`
in one transaction. If any seat is not `FREE`, none is held and the customer sees E-01 with the
names of the seats that were taken.

4.4 A hold lasts 10 minutes from the moment it is placed. The page shows the time remaining.

4.5 A hold whose expiry time has been reached is treated as `FREE` on every read and on every new
hold attempt. No separate clean-up job is needed for this.

4.6 The customer may give up a hold early. Its seats become `FREE` at once.

4.7 Staff may block a `FREE` seat and unblock a `BLOCKED` seat. They cannot block a seat that is
`HELD` or `SOLD`.

## 5. Booking and payment

5.1 Online booking follows these steps:

1. The customer chooses a performance and holds seats (section 4).
2. The customer picks a price type for each seat: standard, concession or child.
3. The customer enters a name, an email address and, if they wish, a phone number. Invalid entries
   are refused with E-10 and the hold continues.
4. The page shows the total. The customer presses "Pay".
5. If less than 5 minutes of the hold remain, the hold is extended to 5 minutes from now.
6. The system places the total, as the whole number of pence described in 7.1, in the `amount`
   field of the payment request and sends the request.
7. On approval, one transaction creates the booking and its seat rows and sets the seats to `SOLD`.
8. The system shows the booking reference and sends the confirmation email.

5.2 If the payment is declined, the customer sees E-06. The seats stay held for the time that
remains, and the customer may try again.

5.3 If no answer arrives within 180 seconds, the system withdraws the payment request and shows
E-07. If an approval arrives after that, the system refunds it in full and creates no booking.

5.4 A hold allows 3 payment attempts. After the third failure its seats become `FREE` at once.

5.5 If the system restarts while a payment attempt is open, it withdraws that attempt. If the
attempt had been approved, it is refunded in full, and the customer is told by email.

5.6 If the hold has expired when the customer presses "Pay", no payment is requested and the
customer sees E-02.

5.7 At the desk, staff follow steps 1 to 4, then take cash or use the separate card terminal. They
press "Paid" and the system carries out steps 7 and 8. The desk sends no payment request.

5.8 A booking reference has 8 characters, taken from the letters A to Z without I and O and the
digits 2 to 9. Example: `K7M2QX9D`. If a new reference is already in use, another is generated.

## 6. Cancellation, refunds and waiting list

6.1 A customer may cancel a whole booking online until the start of the performance by giving the
booking reference and the email address. Single seats cannot be cancelled. If no confirmed booking
matches, the customer sees E-08. After the start, the customer sees E-05.

6.2 Desk staff may cancel a booking for a customer under the same rules.

6.3 The refund depends on the time between the cancellation and the start of the performance:

| Time before start                  | Refund |
|------------------------------------|--------|
| 48 hours or more                   | 100%   |
| 24 to 48 hours, both ends included | 50%    |
| Less than 24 hours                 | 0%     |

6.4 Cancellation follows these steps:

1. The system shows the booking and the refund percentage, and the customer confirms.
2. The booking status becomes `CANCELLED` and the cancellation time is stored.
3. The booking's `booking_seat` rows are deleted and its seats are set to `FREE`.
4. The refund is worked out as the percentage from 6.3 applied to the booking total (see 7.1).
   Half a penny is rounded up. The result is stored in `refund_pence`.
5. If the refund is above zero, the refund request is sent in the form given in 8.1.
6. The cancellation email is sent and the waiting list is processed (6.8).

6.5 If the payment service does not accept a refund, the booking status becomes `REFUND_DUE` and
the desk screen shows E-09 with the reference. Staff repay by hand and press "Repaid", which sets
the status to `CANCELLED`.

6.6 Refunds for desk sales are always repaid by hand. They pass through `REFUND_DUE` in the same way
but without E-09.

6.7 If the theatre cancels a performance, no new holds are accepted for it. Every confirmed booking
is cancelled by steps 2 to 5 with a refund of 100%, whatever the time. Customers and people on the
waiting list are told by email. The waiting list is not offered the seats.

6.8 When a performance has fewer `FREE` seats than a customer wants, the customer may join its
waiting list with a name, an email address and a number of seats from 1 to 10.

- The list holds at most 50 entries per performance. A further entry is refused with E-11.
- When seats become `FREE` through a cancellation or unblocking, every entry that wants no more
  than the number of `FREE` seats is sent one email and marked `NOTIFIED`.
- The email reserves nothing. Seats go to whoever holds them first, and the email says so.
- An entry is notified once only. The customer may join again.

## 7. Data

7.1 All money is stored as a whole number of pence. £14.00 is stored as `1400`. The booking total is
the sum of `price_pence` over the booking's `booking_seat` rows. It is not stored separately.

7.2 All times are stored in UTC and shown in local time on screens, in emails and in reports. Time
differences are calculated on the UTC values.

7.3 Records:

| Record             | Fields                                                               |
|--------------------|----------------------------------------------------------------------|
| `performance`      | id, title, starts_at, status (`PLANNED`, `CANCELLED`), six prices    |
| `performance_seat` | performance id, seat name, state, hold id, hold_expires_at           |
| `booking`          | reference, performance id, name, email, phone, channel, status,      |
|                    | payment_ref, created_at, cancelled_at, refund_pence                  |
| `booking_seat`     | booking reference, seat name, price type, price_pence                |
| `payment_attempt`  | id, hold id, email, status, started_at                               |
| `waiting_entry`    | id, performance id, name, email, seats wanted, status, created_at    |

7.4 `channel` is `ONLINE` or `DESK`. Booking `status` is `CONFIRMED`, `CANCELLED` or `REFUND_DUE`.

7.5 Creating a performance creates its 180 `performance_seat` rows, all `FREE`. The start time
cannot be changed once booking has opened. Staff cancel the performance and create a new one.

7.6 The seats-sold figure of a performance is not stored. Each time it is needed, it is counted from
the `performance_seat` rows in state `SOLD`.

7.7 `price_pence` is copied from the performance when the booking is created.

## 8. Interfaces

8.1 Payment service. Payment and refund requests carry these fields:

| Field       | Meaning                                                                      |
|-------------|------------------------------------------------------------------------------|
| `kind`      | `PAY` or `REFUND`                                                            |
| `reference` | the payment attempt id for `PAY`, the stored `payment_ref` for `REFUND`      |
| `amount`    | pounds, read as a decimal number: `35.00` or `35` is thirty-five pounds      |

The answer is `APPROVED` with a `payment_ref`, or `DECLINED`. Card details are typed on the payment
service's own page and never reach this system.

8.2 Email. The system sends these messages:

| Message      | When                                                                       |
|--------------|----------------------------------------------------------------------------|
| Confirmation | at once after a booking is created                                         |
| Reminder     | 24 hours before the start; not sent for bookings made later than that      |
| Cancellation | at once after a cancellation, stating the refund                           |
| Waiting list | when seats become free (6.8)                                               |

8.3 If an email cannot be sent, the system tries again 3 times, 5 minutes apart. After that the
message appears in a list on the desk screen. A booking stays valid when its email fails.

8.4 Reports on the desk screen, on demand:

- Door list: reference, name and seats of each confirmed booking, sorted by name.
- Sales report: seats sold and income per performance, with income split by price type.

## 9. Operation and limits

9.1 Limits:

| Item                                           | Limit                                |
|------------------------------------------------|--------------------------------------|
| Performances per calendar year                 | 120                                  |
| Visitors using the website at the same time    | 100                                  |
| Page response time at that load                | 2 seconds or less for 95% of requests |
| Delay until a seat change shows on all open maps | 5 seconds or less                  |
| Restore after a failure                        | finished within 4 hours              |
| Data lost in a failure                         | the last 5 minutes at most           |

9.2 Nightly jobs run in this order, in local time:

1. 03:00: full backup to a second site. Backups are kept for 14 days. Between full backups, the
   change log is copied to the same site every 5 minutes.
2. 03:30: seat check. For each future performance the job compares the seats-sold figure with the
   number of `performance_seat` rows in state `SOLD`. Any difference is listed on the desk screen
   so that staff can find lost or doubled sales.
3. 04:00: data removal as described in 9.3.

9.3 Personal data is kept no longer than needed. The data removal job deletes:

- each `booking`, with its `booking_seat` rows, 30 days after its `created_at`;
- each finished `payment_attempt`, 30 days after its `started_at`;
- each `waiting_entry`, on the night after its performance.

## 10. Errors

10.1 Every refusal shown to a user carries a code and the text from this table. The system shows no
code that is not listed here.

| Code | Situation                                | Text shown                                     |
|------|------------------------------------------|------------------------------------------------|
| E-01 | A selected seat is not free              | "Some seats have just been taken: {seats}."    |
| E-02 | The hold has expired                     | "Your hold has ended. Please choose again."    |
| E-03 | Number of seats outside the limit        | "Please choose between 1 and 10 seats."        |
| E-04 | Wheelchair space not confirmed           | "Please confirm that you need this space."     |
| E-05 | Outside the permitted period             | "This is not possible at this time."           |
| E-06 | Payment declined                         | "The payment was declined."                    |
| E-07 | No payment answer in 180 seconds         | "The payment took too long. Nothing is booked." |
| E-08 | No confirmed booking matches             | "We cannot find that booking."                 |
| E-09 | Refund not accepted (desk screen only)   | "Repay booking {reference} by hand."           |
| E-10 | Name, email or phone invalid             | "Please check the marked fields."              |

## 11. Acceptance criteria

The system is accepted when all of the following pass on the test installation.

1. Two visitors press "Hold these seats" for C7 at the same moment. One gets the hold, the other
   sees E-01, and C7 is held once.
2. A hold is placed and left alone. After 10 minutes another visitor can hold the same seats.
3. A customer books C7 and C8 at standard price and C9 at child price. The page shows £35.00, the
   customer is charged £35.00, and an 8-character reference is shown.
4. A group organiser selects K1 to K10, L1 and L2 on the website, pays once, and receives one
   booking reference covering all 12 seats.
5. A payment is declined. The customer sees E-06, and the seats remain held for the time left.
6. The booking from criterion 3 is cancelled 30 hours before the start. The refund is £17.50 and
   C7, C8 and C9 are free again.
7. A performance has no free seats and one waiting entry for 2 seats. A booking of 2 seats is
   cancelled. The waiting customer receives one email.
8. The email service is stopped during a booking. The booking is confirmed, and the message appears
   on the desk list after the third repeat attempt.
9. Twenty minutes before the start, an online hold is refused with E-05 and a desk sale succeeds.
10. With 100 simulated visitors for 15 minutes, 95% of requests are answered within 2 seconds.
11. A restore from the second site finishes within 4 hours and lacks no more than 5 minutes of data.

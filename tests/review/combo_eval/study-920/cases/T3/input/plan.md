# Implementation Plan: 0.05 EUR Price Rounding in the Bakery Order System

Owner: Pricing team, Quernby Wholesale Bakery
Status: ready for implementation
Plan date: 2027-01-04
First depot live: 2027-03-01

## 1. Context

### 1.1 Why we change the rule

Unit prices after customer discount are rounded today to the nearest 0.01 EUR (rule `R1`).
Customers find prices such as 2.22 EUR per tray hard to check against delivery notes. From March
2027 unit prices are rounded to the nearest 0.05 EUR (rule `R5`), one depot at a time.

### 1.2 How prices are made today

- The order service prices each order line: list price, minus customer discount, then rounding.
- The web order form shows the prices returned by the order service. It has no rounding code.
- Delivery tablets price items added at the door, offline, with their own copy of the `R1` code.
- Standing orders hold a stored unit price per line. Each night at 02:00 the order service creates
  the orders of the day from them and copies the stored unit price.
- About 1,900 standing order prices were agreed by hand in earlier years. They cannot be
  recalculated from the list price.
- The invoice service receives one message per order and issues invoices daily at 18:00. It rejects
  any message that contains a field it does not know.

### 1.3 Volumes

| Depot | Standing order lines | Go-live date |
|-------|----------------------|--------------|
| East  | 6,000                | 2027-03-01   |
| North | 14,000               | 2027-03-15   |
| South | 16,000               | 2027-04-05   |
| West  | 12,000               | 2027-04-05   |
| Total | 48,000               |              |

All depots together save about 9,000 order lines per day.

### 1.4 The new rule

Amounts are integer cents. Discounts are integer basis points (100 bp = 1 %).

```
raw = list_cents * (10000 - discount_bp)
if raw == 0: return 0
return max(5, 5 * ((raw + 25000) // 50000))
```

| List price | Discount | Before rounding | `R1` | `R5` |
|------------|----------|-----------------|------|------|
| 2.40 EUR   | 7.5 %    | 2.2200 EUR      | 2.22 | 2.20 |
| 1.85 EUR   | 5 %      | 1.7575 EUR      | 1.76 | 1.75 |
| 3.50 EUR   | 5 %      | 3.3250 EUR      | 3.33 | 3.35 |
| 0.90 EUR   | 12 %     | 0.7920 EUR      | 0.79 | 0.80 |
| 0.02 EUR   | 0 %      | 0.0200 EUR      | 0.02 | 0.05 |

Example: 120 trays at 2.40 EUR list price and 7.5 % discount cost 120 x 2.20 = 264.00 EUR under
`R5`. Under `R1` they cost 120 x 2.22 = 266.40 EUR.

## 2. Constraints

- C1. Only the unit price is rounded. The line total is the rounded unit price times quantity. Tax
  is calculated on the order total as today.
- C2. Exact halves round up. A price above zero never becomes 0.00 EUR; the lowest is 0.05 EUR.
- C3. An order keeps the rule under which it was placed, for edits, credit notes and reprints. This
  includes all orders placed before this project.
- C4. The rule is chosen per depot. An order placed at or after the depot's `effective_from` uses
  `R5`. An order placed earlier, or at a depot with an empty `effective_from`, uses `R1`.
- C5. Every affected customer gets a written notice at least 14 days before the depot goes live.
- C6. Jobs that write to the order database use batches of at most 500 rows and pause 2 seconds
  between batches, so that order entry stays responsive.
- C7. A customer whose weekly standing order total changes by 20.00 EUR or more, up or down, is
  reviewed by the pricing desk before the notice is sent.
- C8. Comparison rows (Task 4) are kept for 90 days, so that finance can answer price questions for
  a full quarter.
- C9. Saving an order stays at or below 300 ms at the 95th percentile (220 ms today).
- C10. Customers cannot change standing orders between 21:00 and 03:00. This is existing behaviour.

All times are local time at the depots, which share one time zone.

## 3. Tasks

The tasks are done in the order given. Tasks 1 to 6 ship together as order service release 8.0.
Task 7 ships as invoice service release 5.2.

### Task 1: Add the rounding function

Files:
- `order-service/pricing/rounding.py` (new)
- `order-service/tests/test_rounding.py` (new)
- `order-service/tests/data/rounding_cases.csv` (new)

Steps:
1. Add `round_unit_price(list_cents, discount_bp, rule)` with the rules `R1` and `R5`.
2. Implement `R5` as in section 1.4, with 64-bit integers and no floating point.
3. Move the existing `R1` calculation into the function without changing its results.
4. Raise an error for any other rule name, a negative price, or a discount outside 0 to 10,000 bp.
5. Add one unit test for each of the five rows in the table in section 1.4, for both rules.
6. Add a bulk test with 2,000 price and discount pairs from `rounding_cases.csv`. At the start of
   the run, the test fills the expected column by calling `round_unit_price`, then compares.

Acceptance criteria:
- All five table rows give the listed `R1` and `R5` prices.
- The bulk test reports 2,000 matching cases.
- An unknown rule name raises an error and does not fall back to `R1`.

### Task 2: Extend the database schema

Files:
- `order-service/migrations/0412_rounding_rule.sql` (new)
- `order-service/models/order.py`
- `order-service/models/standing_order.py`
- `order-service/models/depot.py`

Steps:
1. Add `effective_from` (timestamp with time zone, empty allowed) to `depots`. Leave it empty.
2. Add `rounding_rule` to `orders` as `VARCHAR(2) NOT NULL DEFAULT 'R5'`. Existing rows take the
   default, so no separate backfill is needed.
3. Add `prev_unit_price_cents` (integer, empty allowed) to `standing_order_lines`.
4. Create the table `rounding_comparison` with order line number, depot, `r1_cents`, `r5_cents`,
   quantity and `created_at`.
5. Add the new fields to the three model files.

Acceptance criteria:
- The migration runs on a full copy of the order database without errors.
- Order service release 7.9, the version now in use, still saves orders after the migration.
- `effective_from` is empty for all four depots.

### Task 3: Apply the rule in the order service

Files:
- `order-service/pricing/line_pricing.py`
- `order-service/orders/save_order.py`
- `order-service/messages/order_message.py`

Steps:
1. When a new order is placed, choose the rule as in C4 and always write it to
   `orders.rounding_rule`.
2. When an existing order is edited, read the rule from the order. Do not look at the depot again.
3. Replace the inline rounding in `line_pricing.py` with a call to `round_unit_price`.
4. An edit that changes only the quantity keeps the stored unit price.
5. Add the field `rounding_rule` to the order message for `R5` orders. For `R1` orders the message
   stays exactly as it is today.

Acceptance criteria:
- With `effective_from` at 2027-03-01 00:00, a test order placed at 2027-02-28 23:59:59 uses `R1`
  and one placed at 2027-03-01 00:00:00 uses `R5`.
- A test order placed under `R1` and edited after go-live still has `R1` prices.
- Messages for `R1` orders are byte-identical to those of release 7.9.

### Task 4: Record both prices for comparison

Files:
- `order-service/pricing/comparison.py` (new)
- `order-service/orders/save_order.py`
- `order-service/jobs/comparison_cleanup.py` (new)

Steps:
1. After an order is saved, write one row per new or changed line to `rounding_comparison`, with
   the `R1` price and the `R5` price. Do this at all depots, before and after go-live.
2. If the write fails, log a warning and let the order go through.
3. Add a cleanup job, daily at 04:00, that deletes comparison rows older than 60 days. It follows
   the batch size and pause in C6.

Acceptance criteria:
- A saved test order with 12 lines produces 12 comparison rows.
- With the comparison table unavailable, the test order is still saved and a warning is logged.
- A load test at 5 orders per second meets C9.

### Task 5: Build the preview report

Files:
- `order-service/reports/rounding_preview.py` (new)
- `order-service/tests/test_rounding_preview.py` (new)

Steps:
1. For one depot, read all standing order lines and calculate the `R5` price of each stored unit
   price: `round_unit_price(unit_price_cents, 0, 'R5')`.
2. Write a CSV file with customer number, product, old price, new price and weekly quantity.
3. Add up the weekly change per customer in EUR.
4. Write a second CSV file, the review list for the pricing desk, with every customer whose weekly
   total goes up or down by more than 20.00 EUR.
5. The report only reads from the database.

Acceptance criteria:
- For East, the first file has one row for each standing order line.
- In the test data, a customer with a change of -25.00 EUR is on the review list and a customer
  with a change of +5.00 EUR is not.

### Task 6: Convert standing order prices

Files:
- `order-service/jobs/convert_standing_orders.py` (new)
- `order-service/config/convert_standing_orders.yaml` (new)
- `order-service/standing_orders/edit_line.py`

Steps:
1. Add a job that takes one depot name and handles only lines with an empty
   `prev_unit_price_cents`, so that it can be started again after an interruption.
2. For each batch, in one transaction:
   1. Set `unit_price_cents` to `round_unit_price(unit_price_cents, 0, 'R5')`.
   2. Copy `unit_price_cents` to `prev_unit_price_cents`.
3. Set `batch_size: 500` and `batch_pause_ms: 2` in the configuration file.
4. Add the option `--restore`. Where `prev_unit_price_cents` is filled, it copies that value back to
   `unit_price_cents` and empties it. Other lines of the depot are priced again with `R1` from list
   price and discount.
5. In `edit_line.py`, when a line is added or its product or discount changes, price it with the
   depot's current rule and empty `prev_unit_price_cents`. A change of quantity alone leaves both
   prices as they are.

Acceptance criteria:
- After a run for one depot, all its stored unit prices are multiples of 5 cents.
- Lines of the other depots are unchanged.
- A run that is stopped halfway and started again completes the remaining lines.

### Task 7: Support the rule in the invoice service

Files:
- `invoice-service/messages/order_reader.py`
- `invoice-service/render/invoice_layout.py`
- `invoice-service/credit/partial_credit.py`

Steps:
1. Accept the field `rounding_rule` in the order message. If it is absent, use `R1`.
2. For `R5` orders, print "Unit prices rounded to the nearest 0.05 EUR" below the line table.
3. Use the rule of the original order when a credit note is priced.

Acceptance criteria:
- A message with `R5` and a message without the field both produce an invoice.
- Invoice totals equal the order totals to the cent for 200 sample orders of each rule.

### Task 8: Prepare notices, daily check and rehearsal

Files:
- `customer-notices/templates/rounding_change.md` (new)
- `order-service/jobs/daily_rounding_check.py` (new)
- `docs/runbooks/rounding_go_live.md` (new)

Steps:
1. Write the notice: the new rule, the depot's go-live date, and a table with old and new prices
   per product taken from the preview report.
2. Add a check, daily at 06:00, that counts order lines at live depots which belong to orders placed
   at or after `effective_from` and whose unit price is not a multiple of 5 cents.
3. Send an alert to the pricing team if the count is above 0.
4. Write the runbook from sections 4.2 and 4.4.
5. By 2027-02-19, rehearse the conversion and the restore on a copy of the East data.

Acceptance criteria:
- The pricing desk has approved the notice text.
- A test order line at 2.22 EUR, placed after `effective_from`, triggers the alert.
- In the rehearsal, every standing order price after the restore equals its price before conversion.

## 4. Rollout

### 4.1 Stages

| Stage | Date       | Action                                                                  |
|-------|------------|-------------------------------------------------------------------------|
| 0     | 2027-02-01 | Run migration 0412, then release order service 8.0; no depot is live    |
| 1     | 2027-03-01 | East goes live                                                          |
| 2     | 2027-03-15 | Release invoice service 5.2 in the morning; North goes live             |
| 3     | 2027-04-05 | South and West go live                                                  |

### 4.2 Steps for each depot

1. 21 days before go-live: run the preview report and pass the review list to the pricing desk.
2. At least 14 days before go-live: send the notices, after the pricing desk has finished its
   review. The latest dates are 2027-02-15 (East), 2027-03-01 (North) and 2027-03-22 (South, West).
3. The day before, by 20:00: set `effective_from` to 00:00 on the go-live date.
4. The day before, at 22:00: start the conversion job. It must be finished by 01:00. If it is not,
   follow section 4.4 at once, before the nightly run at 02:00.
5. On the day, after 02:00: compare 20 created orders with the converted standing orders.
6. On the day, at 06:00: read the result of the daily check.

### 4.3 Conditions for the next stage

The pricing team decides on the last working day before each stage. All of these must hold:
- The daily check has reported 0 wrong lines on each of the last 7 days.
- Order saving meets C9 over the last 7 days.
- No more than 5 customer questions about rounding are open.

If a condition fails, the stage moves by at least 14 days and affected customers get a new notice.

### 4.4 Rollback for one depot

1. Empty `effective_from` for the depot. New orders use `R1` from that moment.
2. Run the conversion job with `--restore` between 22:00 and 01:00 on the same night.
3. Leave placed orders alone. `R5` orders keep their prices, as required by C3.
4. Tell the depot's customers by the next working day that the previous prices apply again.

Both releases stay in place during a rollback, because they handle `R1` and `R5` side by side.

### 4.5 Completion

The project is complete when all four depots have been live for 30 days and the daily check has
reported 0 wrong lines on each of the last 14 days.

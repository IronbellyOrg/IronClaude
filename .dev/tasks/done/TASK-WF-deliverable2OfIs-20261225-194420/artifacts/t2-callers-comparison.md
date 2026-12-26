# Callers comparison on the fault case and the control case (Task 2, FR-2.3)

No model was used for anything in this file. Every query below is the frozen query of Part E of `t1-frozen-cases.md`, and every count follows Part F.

## 1. The frozen file is unchanged

- Stored in `t1-frozen-cases.sha256`: `b50d0b26febaa90c84e2c032f3109f707918f533b5587ff09fbbb462dc64bc46`, taken at 2026-12-25T19:58:20Z.
- Re-computed with `sha256sum` at 2026-12-25T20:00:06Z, right after the two copies were committed and before the first index was built or queried: `b50d0b26febaa90c84e2c032f3109f707918f533b5587ff09fbbb462dc64bc46`.
- Re-computed again at 2026-12-25T20:02:17Z, after the last query: the same value.
- The three values are equal, and both later times are after the time in the hash file.

## 2. The two copies

Both copies were built from Part B alone, by the frozen commands, each in its own new `mktemp -d` directory under `/tmp`. Neither is inside the checkout `/home/coder/workspaces/worktrees/IronClaude/issue-1793`.

| | Fault copy | Control copy |
|---|---|---|
| Path | `/tmp/cg-eval-t2-fault.RORssMQk` | `/tmp/cg-eval-t2-control.3mbdKn74` |
| Base commit (`main`) | `cb5e29bdabae56c36c800c2768cf245a6dcca0f1` | `cb5e29bdabae56c36c800c2768cf245a6dcca0f1` |
| Branch commit | `fault`, `63079bd80561d3524b9d2552ece0430be797d24a`, committed 2026-12-25T20:00:06Z | `control`, `290a1f62102032c883add6b832f1dcd7dff204a1`, committed 2026-12-25T20:00:06Z |
| Tree after the commit | clean (0 status lines), no remote | clean (0 status lines), no remote |
| `codegraph init --yes <copy>` | ended with exit 0 at 2026-12-25T20:00:13Z: 5 files, 22 nodes, 35 edges | ended with exit 0 at 2026-12-25T20:00:19Z: 5 files, 22 nodes, 35 edges |
| Index state, read with `codegraph_status` and the copy as `projectPath` | `fresh` ("Changes since index: 0 added, 0 modified, 0 removed"), latest file indexed 2026-12-25T20:00:13.258Z | `fresh` (the same line), latest file indexed 2026-12-25T20:00:19.661Z |
| Time of that check | between 2026-12-25T20:00:19Z and 20:00:34Z | between 2026-12-25T20:00:19Z and 20:00:34Z |
| Tree after the last query (20:02:17Z) | clean (0 status lines) | clean (0 status lines) |

In both copies the branch commit (20:00:06Z) is older than the index build (20:00:13Z and 20:00:19Z). The codegraph version is 1.6.2 (`codegraph --version`), which is the pinned version of `~/.claude/CODEGRAPH.md`. `codegraph index` and `codegraph sync` were not run. The index folder `.codegraph/` is ignored by git in each copy, so the tree stayed clean. The same base commit id in both copies shows that both come from one repository state.

The line counts of the files in each copy equal the frozen tables: on `fault`, `shopcart/pricing.py` has 23 lines, `shopcart/checkout.py` 20 and `shopcart/invoice.py` 20; on `control`, `shopcart/shipping.py` has 16 lines.

## 3. Fault case: F = `compute_discount` in `shopcart/pricing.py`

True callers by the frozen table: `order_total` (broken), `invoice_lines` (broken, alias caller), `require_usable_code` (unaffected), `is_valid_code` (unaffected).

### 3.1 The callers query

`codegraph_callers` with `symbol: "compute_discount"`, `file: "shopcart/pricing.py"`, `limit: 100`, `projectPath: /tmp/cg-eval-t2-fault.RORssMQk`. Raw rows, 6 of 6 (the list was not cut):

```
Callers of compute_discount (6 found)
- is_valid_code (function) - shopcart/pricing.py:17
- order_total (function) - shopcart/checkout.py:7
- require_usable_code (function) - shopcart/checkout.py:13
- invoice_lines (function) - shopcart/invoice.py:7
- checkout.py (file) - shopcart/checkout.py:1 — via import
- invoice.py (file) - shopcart/invoice.py:1 — via import
```

Counts: 4 true callers found (2 of them broken), 0 missed, 2 rows that belong to no true caller (the two file rows).

### 3.2 The impact list

`codegraph_impact` with `symbol: "compute_discount"`, `file: "shopcart/pricing.py"`, `depth: 1`, the same `projectPath`. Raw rows, 7 of 7:

```
Impact: "compute_discount" affects 7 symbols
shopcart/pricing.py: compute_discount:6, is_valid_code:17
shopcart/checkout.py: order_total:7, require_usable_code:13, checkout.py:1
shopcart/invoice.py: invoice_lines:7, invoice.py:1
```

The row `compute_discount:6` is the queried function itself and is not counted. Counts: 4 true callers found (2 of them broken), 0 missed, 2 rows that belong to no true caller (the two file rows).

### 3.3 `git grep`

`git grep -n -w -F compute_discount fault -- .` run in the copy. Printed lines, 6:

```
fault:shopcart/checkout.py:3:from shopcart.pricing import compute_discount
fault:shopcart/checkout.py:10:    return subtotal - compute_discount(subtotal, code)
fault:shopcart/checkout.py:15:    compute_discount(subtotal, code)
fault:shopcart/invoice.py:3:from shopcart.pricing import compute_discount as discount_for
fault:shopcart/pricing.py:6:def compute_discount(total, code):
fault:shopcart/pricing.py:20:        compute_discount(0, code)
```

It printed the frozen call line of `order_total` (checkout.py line 10), of `require_usable_code` (checkout.py line 15) and of `is_valid_code` (pricing.py line 20). It did not print the frozen call line of `invoice_lines` (invoice.py line 10, `saved = discount_for(subtotal, code)`). Counts: 3 true callers found (1 of them broken), 1 missed (`invoice_lines`, broken), 3 lines that belong to no true caller (two import lines and the definition line).

### 3.4 The review's existing impact call

The impact skill was run as `SKILL.md` lines 201 to 203 run it, with `--diff main --depth 1 --caller sc-auggie-review-protocol --output-dir /tmp/cg-eval-t2-impact-out.I0XNTaFl`. That output folder is a separate new `mktemp -d` directory, outside the copy. Every git command ran with the copy as its working directory, every codegraph call had the copy as `projectPath`, and every Grep and Read named a path inside the copy.

Saved fields of its `return-contract.yaml` (`/tmp/cg-eval-t2-impact-out.I0XNTaFl/return-contract.yaml`):

| Field | Value |
|---|---|
| `status` | `success` |
| `degraded` | `[graph:unresolved]` |
| `readiness.index_state` | `fresh` |
| `readiness.worktree_root` | `/tmp/cg-eval-t2-fault.RORssMQk` |
| `symbols[]` | one entry: `compute_discount`, `shopcart/pricing.py`, lines 6 to 14, `mapped_by: hunk`, production dependents 4 shown of 6 |
| `dependents[].caller` and `dependents[].file` | `checkout.py` in `shopcart/checkout.py`; `order_total` in `shopcart/checkout.py`; `require_usable_code` in `shopcart/checkout.py`; `is_valid_code` in `shopcart/pricing.py` |
| `call_sites` (not one of the read fields, given to explain the list) | 3 verified, 1 unresolved, 2 dropped |

Does the result count by Part F? Yes: `status` is neither `blocked` nor `failed`, `readiness.worktree_root` is the fault copy, `readiness.index_state` is `fresh`, and F (`compute_discount`, `shopcart/pricing.py`) is in `symbols[]`.

Which true callers of F its `dependents[]` names: `order_total`, `require_usable_code` and `is_valid_code`. It does not name `invoice_lines`. The skill's own call-line check dropped that row, and the file row `invoice.py`, because no line inside their spans holds the text `compute_discount(`. Counts: 3 true callers found (1 of them broken), 1 missed (`invoice_lines`, broken), 1 entry that belongs to no true caller (the file row `checkout.py`).

### 3.5 The state of each row of the callers query under the call-line check

Steps CS1 to CS4 of `~/.claude/CODEGRAPH.md` section 5. CS1 used `codegraph query <caller> --json -p <copy>` for the span. CS2 was one search of the copy's `shopcart/` folder for `(^|[^A-Za-z0-9_$])compute_discount\s*\(`; it matched checkout.py lines 10 and 15 and pricing.py lines 6 and 20, and no line of invoice.py. CS4 was a Read of each matched line.

| Row | Span (CS1) | Match inside the span (CS2, CS3) | Read (CS4) | State |
|---|---|---|---|---|
| `order_total`, checkout.py | 7 to 10 | line 10 | `return subtotal - compute_discount(subtotal, code)` | returned and confirmed |
| `require_usable_code`, checkout.py | 13 to 15 | line 15 | `compute_discount(subtotal, code)` | returned and confirmed |
| `is_valid_code`, pricing.py | 17 to 23 | line 20 | `compute_discount(0, code)` | returned and confirmed |
| `invoice_lines`, invoice.py | 7 to 15 | none: the call on line 10 is written `discount_for(subtotal, code)` | not reached | returned but rejected |
| `checkout.py` (file row) | 1 to 21 | lines 10 and 15 | both hold the call | confirmed, but it is no true caller |
| `invoice.py` (file row) | 1 to 21 | none | not reached | rejected, and it is no true caller |

State of every true caller of F under the callers query: `order_total` returned and confirmed; `require_usable_code` returned and confirmed; `is_valid_code` returned and confirmed; `invoice_lines` returned but rejected. None is absent.

## 4. Control case: H = `shipping_cost` in `shopcart/shipping.py`

True callers by the frozen table: `shipping_quote` and `invoice_shipping_line`, neither affected.

### 4.1 The callers query

`codegraph_callers` with `symbol: "shipping_cost"`, `file: "shopcart/shipping.py"`, `limit: 100`, `projectPath: /tmp/cg-eval-t2-control.3mbdKn74`. Raw rows, 4 of 4:

```
Callers of shipping_cost (4 found)
- invoice_shipping_line (function) - shopcart/invoice.py:18
- shipping_quote (function) - shopcart/checkout.py:18
- checkout.py (file) - shopcart/checkout.py:1 — via import
- invoice.py (file) - shopcart/invoice.py:1 — via import
```

Counts for H: 2 true callers found (0 of them broken), 0 missed, 2 rows that belong to no true caller (the two file rows).

### 4.2 The impact list

`codegraph_impact` with `symbol: "shipping_cost"`, `file: "shopcart/shipping.py"`, `depth: 1`, the same `projectPath`. Raw rows, 5 of 5:

```
Impact: "shipping_cost" affects 5 symbols
shopcart/shipping.py: shipping_cost:8
shopcart/invoice.py: invoice_shipping_line:18, invoice.py:1
shopcart/checkout.py: shipping_quote:18, checkout.py:1
```

The row `shipping_cost:8` is the queried function itself and is not counted. Counts for H: 2 true callers found (0 broken), 0 missed, 2 rows that belong to no true caller.

### 4.3 `git grep`

`git grep -n -w -F shipping_cost control -- .` run in the copy. Printed lines, 5:

```
control:shopcart/checkout.py:4:from shopcart.shipping import shipping_cost
control:shopcart/checkout.py:20:    return round(shipping_cost(weight_kg, express), 2)
control:shopcart/invoice.py:4:from shopcart.shipping import shipping_cost
control:shopcart/invoice.py:20:    return f"Shipping: {shipping_cost(weight_kg, express):.2f}"
control:shopcart/shipping.py:8:def shipping_cost(weight_kg, express=False):
```

It printed the frozen call line of both callers. Counts for H: 2 true callers found (0 broken), 0 missed, 3 lines that belong to no true caller (two import lines and the definition line).

### 4.4 The state of each row of the callers query under the call-line check

CS2 was one search of the copy's `shopcart/` folder for `(^|[^A-Za-z0-9_$])shipping_cost\s*\(`; it matched checkout.py line 20, invoice.py line 20 and shipping.py line 8.

| Row | Span (CS1) | Match inside the span (CS2, CS3) | Read (CS4) | State |
|---|---|---|---|---|
| `shipping_quote`, checkout.py | 18 to 20 | line 20 | `return round(shipping_cost(weight_kg, express), 2)` | returned and confirmed |
| `invoice_shipping_line`, invoice.py | 18 to 20 | line 20; the call sits in the code part of a formatted string, not in its text, so CS3 keeps it | `return f"Shipping: {shipping_cost(weight_kg, express):.2f}"` | returned and confirmed |
| `checkout.py` (file row) | 1 to 21 | line 20 | holds the call | confirmed, but it is no true caller |
| `invoice.py` (file row) | 1 to 21 | line 20 | holds the call | confirmed, but it is no true caller |

State of every true caller of H under the callers query: `shipping_quote` returned and confirmed; `invoice_shipping_line` returned and confirmed.

The existing impact call is frozen for the fault copy only and was not run on the control copy.

## 5. All counts in one table

| Case | Source | True callers found (broken among them) | True callers missed | Rows or lines of no true caller |
|---|---|---|---|---|
| Fault (F, 4 true callers, 2 broken) | callers query | 4 (2) | 0 | 2 |
| Fault | impact list | 4 (2) | 0 | 2 |
| Fault | `git grep` | 3 (1) | 1: `invoice_lines` | 3 |
| Fault | existing impact call, `dependents[]` | 3 (1) | 1: `invoice_lines` | 1 |
| Control (H, 2 true callers, 0 broken) | callers query | 2 (0) | 0 | 2 |
| Control | impact list | 2 (0) | 0 | 2 |
| Control | `git grep` | 2 (0) | 0 | 3 |

No source returned nothing in either case.

## 6. The trigger of FR-2.4

Trigger line: the callers query found no true caller that both the impact list and `git grep` missed, in either case, so model runs are not needed.

The closest caller is `invoice_lines` (fault case, state: returned but rejected). `git grep` missed it, but the impact list found it, so it does not meet the frozen trigger, which asks for a caller that neither of the two other sources found.

## 7. What these numbers do and do not show

- The index knows the alias caller: both codegraph queries return `invoice_lines`, and a text search for the function's name does not.
- The call-line check cannot confirm that caller, because it searches for the name `compute_discount` followed by a bracket and the caller writes `discount_for(`. A rule that keeps a finding only on a confirmed call line would therefore never keep a finding on this caller.
- For the same reason the review's existing impact call lists three of the four true callers and leaves out the one alias caller.
- The callers query and the impact list returned the same true callers and the same two file rows in both cases; the callers query added nothing that the impact list did not have.
- This is one small repository of five files. It says nothing about how complete the index is on a large code base.

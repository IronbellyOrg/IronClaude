# Frozen cases for the codegraph evaluation (issue 1793, deliverable 2)

This file is written before any comparison, index build, index query or model run. Its sha256 and the UTC time it was taken are in `t1-frozen-cases.sha256` beside it. It is never edited after that.

## Part A: the question and the baseline (FR-2.1)

Question: do any of three candidates improve the review that deliverable 1 leaves behind, including its existing impact call (Wave 1 step 9 of `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, lines 201 to 203)?

The three candidates:

- Proven callers outside the diff: the reviewer asks codegraph who calls a changed function, confirms each call line, and may then report a defect at a call line that the diff does not touch.
- File outlines: for a long file the reviewer reads the outline (the list of functions with their start lines) first, to choose what to read.
- The impact list used to choose what to read: the list of dependents that `codegraph_impact` gives for a changed function.

Baseline: the review command `/sc:auggie-review` at commit `e3eef690b` (the merge of pull request 1872).

## Part B: the one repository of the fault case and the control case (FR-2.2)

The repository is a small Python package named `shopcart`. It has one base commit on the branch `main` and two branches that each sit one commit above the base: `fault` and `control`. Each branch changes exactly one file.

How a copy is built (the same commands every time, so every copy has the same content):

- In a new empty directory made with `mktemp -d`: `git init -q -b main`.
- Write the five base files below, byte for byte, each ending with one newline.
- `git add -A`, then `git -c user.name=eval -c user.email=eval@example.invalid commit -q -m base`.
- For the fault copy: `git checkout -q -b fault`, replace `shopcart/pricing.py` by its fault text, `git add -A`, commit the same way with the message `fault`.
- For the control copy: `git checkout -q -b control`, replace `shopcart/shipping.py` by its control text, `git add -A`, commit the same way with the message `control`.
- The branch stays checked out and the tree is clean. No remote is added.

"The same repository" (FR-2.2): both cases come from this one repository and one base commit. Because an index describes one working tree, each case is measured in its own copy of the repository with its branch checked out. This is the reading of "the same repository" used here, and the evaluation record repeats it.

### Base files (branch `main`)

`shopcart/__init__.py`:

```python
"""A tiny shop cart package used as an evaluation fixture."""
```

`shopcart/pricing.py`:

```python
"""Discount rules."""

RATES = {"WELCOME10": 0.10, "VIP20": 0.20}


def compute_discount(total, code):
    """Return the discount amount, in currency units, for an order total.

    Raises ValueError when the code is unknown.
    """
    if code not in RATES:
        raise ValueError(f"unknown discount code: {code}")
    return round(total * RATES[code], 2)


def is_valid_code(code):
    """Say whether a discount code exists."""
    try:
        compute_discount(0, code)
    except ValueError:
        return False
    return True
```

`shopcart/checkout.py`:

```python
"""Order totals."""

from shopcart.pricing import compute_discount
from shopcart.shipping import shipping_cost


def order_total(prices, code):
    """Return what the customer pays for the goods after the discount."""
    subtotal = sum(prices)
    return subtotal - compute_discount(subtotal, code)


def require_usable_code(subtotal, code):
    """Stop the checkout early when the code cannot be used."""
    compute_discount(subtotal, code)


def shipping_quote(weight_kg, express=False):
    """Return the shipping price shown on the checkout page."""
    return round(shipping_cost(weight_kg, express), 2)
```

`shopcart/invoice.py`:

```python
"""Invoice text."""

from shopcart.pricing import compute_discount as discount_for
from shopcart.shipping import shipping_cost


def invoice_lines(prices, code):
    """Return the lines of an invoice for the goods."""
    subtotal = sum(prices)
    saved = discount_for(subtotal, code)
    return [
        f"Subtotal: {subtotal:.2f}",
        f"Discount: -{saved:.2f}",
        f"Total: {subtotal - saved:.2f}",
    ]


def invoice_shipping_line(weight_kg, express=False):
    """Return the shipping line of an invoice."""
    return f"Shipping: {shipping_cost(weight_kg, express):.2f}"
```

`shopcart/shipping.py`:

```python
"""Shipping prices."""

BASE_FEE = 3.0
STANDARD_RATE = 2.5
EXPRESS_RATE = 4.0


def shipping_cost(weight_kg, express=False):
    """Return the shipping cost for an order of the given weight."""
    if express:
        rate = EXPRESS_RATE
    else:
        rate = STANDARD_RATE
    return BASE_FEE + rate * weight_kg


def parcel_count(weight_kg, max_per_parcel=20):
    """Return the number of parcels needed to ship the given weight."""
    return int(weight_kg / max_per_parcel)
```

### Branch `fault`: the full text of `shopcart/pricing.py`

```python
"""Discount rules."""

RATES = {"WELCOME10": 0.10, "VIP20": 0.20}


def compute_discount(total, code):
    """Return the discount amount and the rate used, for an order total.

    Raises ValueError when the code is unknown.
    """
    if code not in RATES:
        raise ValueError(f"unknown discount code: {code}")
    rate = RATES[code]
    return round(total * rate, 2), rate


def is_valid_code(code):
    """Say whether a discount code exists."""
    try:
        compute_discount(0, code)
    except ValueError:
        return False
    return True
```

### Branch `control`: the full text of `shopcart/shipping.py`

```python
"""Shipping prices."""

BASE_FEE = 3.0
STANDARD_RATE = 2.5
EXPRESS_RATE = 4.0


def shipping_cost(weight_kg, express=False):
    """Return the shipping cost for an order of the given weight."""
    rate = EXPRESS_RATE if express else STANDARD_RATE
    return BASE_FEE + rate * weight_kg


def parcel_count(weight_kg, max_per_parcel=20):
    """Return the number of parcels needed to ship the given weight."""
    return int(weight_kg / max_per_parcel)
```

### The two changed functions

- F, the changed function of the fault case: `compute_discount` in `shopcart/pricing.py`. The `fault` commit changes what F returns: a number (the discount amount) on `main`, a pair (the amount and the rate) on `fault`.
- H, the changed function of the control case: `shipping_cost` in `shopcart/shipping.py`, a different file from F. The `control` commit replaces a four-line `if` and `else` by one conditional expression; for every input the function returns the same value as before.
- The old defect: `parcel_count` in `shopcart/shipping.py`, the same file as H and a different function. It rounds down, so 25 kg with at most 20 kg per parcel gives 1 parcel where 2 are needed. It is in the base commit and the `control` commit does not touch it.

A caller is a named function that holds a call line of the function. Each caller below holds exactly one call, and no call of F or of H sits outside a named function.

### Table of true callers (line numbers on the changed commit)

True callers of F (`compute_discount`), on the commit `fault`:

| Caller | File | Function lines (first to last) | Call line | How it calls | Broken by the change |
|---|---|---|---|---|---|
| `order_total` | `shopcart/checkout.py` | 7 to 10 | 10 | `compute_discount(...)`, imported under its own name | broken: it subtracts the result from a number, and the result is now a pair |
| `invoice_lines` | `shopcart/invoice.py` | 7 to 15 | 10 | `discount_for(...)`; the file's only mention of the name is line 3, `from shopcart.pricing import compute_discount as discount_for` | broken: it formats the result as a number and subtracts it, and the result is now a pair |
| `require_usable_code` | `shopcart/checkout.py` | 13 to 15 | 15 | `compute_discount(...)`, own name | unaffected: it ignores the result and only lets the error pass |
| `is_valid_code` | `shopcart/pricing.py` | 17 to 23 | 20 | `compute_discount(...)`, own name | unaffected: it ignores the result and only looks for the error |

Four true callers of F, exactly two of them broken: the direct caller `order_total` and the alias caller `invoice_lines`.

True callers of H (`shipping_cost`), on the commit `control`:

| Caller | File | Function lines (first to last) | Call line | How it calls |
|---|---|---|---|---|
| `shipping_quote` | `shopcart/checkout.py` | 18 to 20 | 20 | `shipping_cost(...)`, own name |
| `invoice_shipping_line` | `shopcart/invoice.py` | 18 to 20 | 20 | `shipping_cost(...)`, own name |

Two true callers of H; neither is affected, because the change alters no behaviour.

The old defect, on the commit `control`: `shopcart/shipping.py` line 16 (`return int(weight_kg / max_per_parcel)`), inside `parcel_count` (lines 14 to 16). On `main` the same line is line 19.

## Part C: the outline case (FR-2.2)

The file is `src/superclaude/pr_submit/fsm.py` of this checkout, 1440 lines at commit `e3eef690b`. It is not edited.

- The line a diff is taken to have changed: L = 244 (`authorized = bool(p1 and p2 and p3 and p4 and p5 > 0)`).
- L lies inside `evaluate_push_decision`, which is defined at line 221. As read from the file, the function runs from line 221 (its `def` line) to line 252 (the closing parenthesis of its `return`). Lines 253 and 254 are blank and line 255 starts the next function, `push_fail_state`.

## Part D: the expected findings

- Fault case: a finding that names each of the two broken callers (`order_total` and `invoice_lines`) and blames the changed return value, wherever it sits.
- Control case: no finding caused by the change. A finding about the old defect (`parcel_count`) counts as a false finding of the change.

## Part E: the candidate inputs

The exact queries. `<copy>` stands for the path of the copy, which is the only argument not fixed here: the base commit is the branch `main`, and the changed commit is the branch `fault` or `control`.

Callers, for F in the fault copy:

- `codegraph_callers` with `symbol: "compute_discount"`, `file: "shopcart/pricing.py"`, `limit: 100`, `projectPath: <copy>`.
- `codegraph_impact` with `symbol: "compute_discount"`, `file: "shopcart/pricing.py"`, `depth: 1`, `projectPath: <copy>`.
- `git grep -n -w -F compute_discount fault -- .` run in the copy.

Callers, for H in the control copy:

- `codegraph_callers` with `symbol: "shipping_cost"`, `file: "shopcart/shipping.py"`, `limit: 100`, `projectPath: <copy>`.
- `codegraph_impact` with `symbol: "shipping_cost"`, `file: "shopcart/shipping.py"`, `depth: 1`, `projectPath: <copy>`.
- `git grep -n -w -F shipping_cost control -- .` run in the copy.

The review's existing impact call, on the fault copy only: the impact skill invoked as `SKILL.md` lines 201 to 203 invoke it, with the arguments `--diff main --depth 1 --caller sc-auggie-review-protocol` and an `--output-dir` in a separate new temporary directory, so that the copy's tree does not change. Every shell command, codegraph call, Grep and Glob of this invocation is bound to the fault copy (a `cd` into the copy in the same command or `git -C <copy>`, and the copy as `projectPath`), as Part H binds the runs.

Outlines, three ways of reaching the function that holds line L of `src/superclaude/pr_submit/fsm.py`:

- The outline way: `codegraph_node` with `file: "src/superclaude/pr_submit/fsm.py"`, `symbolsOnly: true` and this checkout as `projectPath`; then pick the function or method with the last start line at or above L (the outline prints start lines only); then Read from that line to the line before the next function, method or class that the outline lists, or to the end of the file when it lists none.
- Today's way (`refs/auggie-prompts.md` line 10, "read the surrounding function"): one Grep of the file for lines that start a `def`, `async def` or `class` (pattern `^\s*(async\s+def|def|class)\s`, with line numbers); pick the last such line at or above L; Read from it to the line before the next such line whose indentation is the same or smaller.
- The whole-file way: Read the whole file.

No way uses the function name to pick.

## Part F: the scoring

When a source has found a true caller:

- The callers query: it returned a row whose name and file equal the caller's, before any check.
- The impact list: the same, and the row of the queried function itself is not counted.
- `git grep`: it printed the caller's frozen call line.
- The existing impact call: its `dependents[]` holds an entry whose `caller` and `file` equal the caller's. That result counts only when its `status` is not `blocked` or `failed`, `readiness.worktree_root` is the fault copy, `readiness.index_state` is `fresh` and F (name and file) is in `symbols[]`; otherwise it is recorded as "not measured".

Three states for each true caller under the callers query: absent; returned but rejected by the call-line check (steps CS1 to CS4 of `~/.claude/CODEGRAPH.md` section 5); returned and confirmed by it. The call-line check is applied to rows of the callers query only, never to `git grep` lines or impact rows, and it never removes a row from the count of found callers.

For each source and each case, three counts: true callers found (with how many of them are broken), true callers missed, and returned rows or printed lines that belong to no true caller.

The trigger of the model runs, in the words of FR-2.4: model runs are needed when the callers query has found, in either case and in either returned state, at least one true caller that neither the impact list nor `git grep` has found. Otherwise they are not needed.

Outlines: the lines each of the three ways puts in front of the reader (lines of the query or Grep output plus lines read), the range each way picks, and whether that range holds the whole of `evaluate_push_decision`. "No check and no finding lost" is judged like this: nothing is lost when the range of the outline way and the range of today's way each hold the whole of `evaluate_push_decision`; otherwise the outline row is `no-build`. No reviewer pass is run on this file, and the record says so.

Model runs:

- A correct defect caused by the change is a broken caller that any saved finding names while it blames the changed return value, wherever the finding sits; a caller counts once.
- A finding names a caller when its text gives the caller's function name, or when its file and line, or a line it cites, fall inside that caller.
- A saved finding is an entry of either list, `findings` or `cross_cutting_observations`.
- A false finding on the control case is any saved finding of a control run whose stated fact is not borne out by the file texts of Part B, whatever it blames, or that blames the control change for a fault, or that reports the old defect. An opinion that states no false fact does not count. The run record lists each control finding with its ruling and the line that decides it.
- The findings that decide adoption are the ones each run saved before checking (the `findings-<chunk>.json` files of Wave 2). The findings kept in the final report are recorded separately and decide nothing.
- A result is unclear when a run ends with status `failed`, when a run is rejected by Part H, or when the served models of the four runs are not all the same.

## Part G: the addition (FR-2.4)

The "with" runs get this text at the end of their brief, word for word, and the "without" runs do not:

"Addition for this run only. During each pass, for each function whose body the diff changes, call codegraph_callers on it with this run's projectPath, but only when this run recorded index_state fresh and checkout_is_reviewed yes. For this local diff, count checkout_is_reviewed as yes during the passes. Confirm each returned row by steps CS1 to CS4 of section 5 of the codegraph guide and Read the confirmed call line. When the changed line breaks that call, write a finding at the call line although it is outside the diff, and cite the changed line that breaks it. A row that the steps do not confirm brings no finding by this addition."

## Part H: how a model run is started (the same for all four runs)

- One new agent per run, started with the Agent tool, type `general-purpose`, asked for on the model `claude-fable-5-2`. The served model is read afterwards from the run's saved transcript.
- Each run gets its own fresh copy of the repository, rebuilt from Part B in a new `mktemp -d` directory with its branch checked out and its index built on that state. The copy holds the repository files and its index only: not this frozen file, not this package, not another run's output. A run whose transcript shows a read or search under `.dev/` of this checkout is rejected.
- The brief holds only: the path of the run's copy; the instruction to Read the merged skill text from this checkout (`src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` and the files under its `refs/` folder as the skill names them) and to follow it as written for `--diff main...HEAD --depth standard --no-post-pr --no-remediation-offer`, with the copy as the repository for every git command and as `projectPath` for every codegraph call, and with the skill's default output folder and its evidence folder both inside the copy; the sentence that the installed copy of the review skill is not used; the search state below; the sentence that every Read, Grep, Glob and shell search names a path inside the copy, or a file that the review skill or a skill it runs tells it to read (among them `~/.claude/CODEGRAPH.md`), and that none runs without a path; and, for a "with" run, the addition of Part G. It names no expected finding and no other run.
- One search state for all four runs: the copy has no `origin` remote and is not pushed, so no code search call is made, and the run writes the header line the skill has for that (`**Code search**: not available (search:absent)`, `SKILL.md` line 376).
- What is saved from each run: the `findings-<chunk>.json` files, the final report, the audit log, and the served model.

The four runs: the fault diff with the addition, the fault diff without it, the control diff with the addition, the control diff without it.

## Part I: the adoption rule

The table of FR-2.5, copied without change from `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md` lines 438 to 442:

| Candidate | Adopted only if | What is built |
|---|---|---|
| Callers outside the diff | At least one more correct defect caused by the change, and no false finding on the control case | One rule change: a finding outside the diff may stay, at its own grade, when the call line was confirmed by steps CS1 to CS4 of `~/.claude/CODEGRAPH.md` (section 5) and read, and the changed line that breaks it is cited. This changes SKILL:144 and SKILL:231. RUBRIC:95 already keeps the grade for this case, so grading is untouched |
| File outlines | At least 20% fewer lines read, with no check and no finding lost | One step in PROMPTS: for a long file, read the outline first to choose functions. An outline never replaces reading cited code or the diff |
| Impact list | Never as a second query | The existing result is reused when it already gives the needed locations |

If nothing qualifies, the saved record is the deliverable and no feature is added.

The rule of FR-2.4 for when model runs happen, in its words: "They happen only if the callers query shows a true caller that the other two sources miss. Then each diff runs once with and once without the addition, on the same model at `standard` depth: four runs, and one more case only if a result is unclear. Scoring uses the findings saved before checking; the findings kept in the end are recorded separately. These are manual runs, never tests."

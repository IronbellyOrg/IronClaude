"""Draft the back-test pre-registration and compute arm zero of the back-test (the recorded claim estimate).

Run from the repository root; every command prints one line and works on the latest snapshot under ``dataset/``:

    uv run python -I .dev/estimation/tools/backtest_baseline.py draft     # writes preregistration.draft.json
    uv run python -I .dev/estimation/tools/backtest_baseline.py report    # writes evidence/baseline-arm0.md, prints the verdict line
    uv run python -I .dev/estimation/tools/backtest_baseline.py check     # machine check of both files
    uv run python -I .dev/estimation/tools/backtest_baseline.py verdict   # prints the verdict line of the pre-registration only

Only arm zero is computed: the recorded claim estimate (``claim_estimate_hours``) against measured hours: elapsed hours at
the merge end and at the close end, active hours at each idle threshold, and active hours plus the three overhead
components (human wait, interruption, downtime; other idle time is not overhead) at each idle threshold. No other arm is
computed here, and no value that belongs to Clay is chosen.

The pre-registration file is a draft. ``verdict`` (and ``report``, which ends with it) prints ``draft: no verdict`` whenever
the file is not marked ``final`` or any acceptance field (margin M, confusion cap, minimum evaluable coverage, primary T)
has no ``value``; it then gives neither a pass nor a fail. A missing file stops the run.

Committed output uses the public records of the snapshot only (``dataset/<id>/dataset.jsonl``). Non-public repositories
appear as counts only. The markdown is written from ``TEMPLATE`` (prose without digits) plus computed text, and
``findings_figures.check`` (the lint of the findings file) is the machine check: it fails on any number the script did not
produce and on any figure without its n, its source file and its thin status at the floors.
"""
from __future__ import annotations

import json
import sys
from decimal import ROUND_HALF_UP, Decimal, localcontext
from pathlib import Path

try:
    from tools import active_time, build_dataset
    from tools import findings_figures as ff
    from tools import table as tb
except ImportError:  # run as a script
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from tools import active_time, build_dataset
    from tools import findings_figures as ff
    from tools import table as tb

PREREG_FILE = "preregistration.draft.json"
REPORT_FILE = "baseline-arm0.md"
ACCEPTANCE_FIELDS = ("margin_m", "confusion_cap", "minimum_evaluable_coverage", "primary_t")
DRAFT_VERDICT = "draft: no verdict"
FINAL_NOTE = "final pre-registration read; arm zero is the reference arm and no other arm is computed here, so no arm is judged"
LOG_Q = Decimal("0.000001")
FULL, WORKTREE = "full", "worktree"
WORDS = ("simple", "medium", "complex")
EXTRACTOR = "backtest_baseline-1"
POOLED = "All records"
ELAPSED_BASES = (("merge", "elapsed hours at merge"), ("close", "elapsed hours at close"))
ACTIVE_BASES = (("active", "active hours"), ("overhead", "active hours plus overhead"))
BASIS_LABEL = dict(ELAPSED_BASES + ACTIVE_BASES)


class BaselineError(Exception):
    """An input the baseline refuses to use."""


# ---- the measures (hand-checked in test_backtest_baseline.py) ----

def log2_factor(estimate, actual):
    """log2(estimate / actual) as a Decimal with six decimals; both hours must be above zero."""
    e, a = Decimal(estimate), Decimal(actual)
    if e <= 0 or a <= 0:
        raise ValueError(f"a factor error needs hours above zero: estimate {e}, actual {a}")
    with localcontext() as ctx:
        ctx.prec = 40
        value = ((e / a).ln() / Decimal(2).ln()).quantize(LOG_Q, rounding=ROUND_HALF_UP)
    return abs(value) if value == 0 else value  # no "-0.000000"


def within_factor(estimate, actual, factor):
    """True when the two hours differ by at most ``factor`` (the factor itself counts); exact, not from the rounded logarithm."""
    e, a = Decimal(estimate), Decimal(actual)
    return e <= factor * a and a <= factor * e


def measures(pairs):
    """n, the nearest-rank median of |log2 error|, the counts within a factor of 2 and of 4, and the median signed log2 (bias).

    ``pairs`` are (estimate hours, actual hours), both above zero.
    """
    logs = [log2_factor(e, a) for e, a in pairs]
    return {"n": len(pairs), "median_abs_log2": tb.stats([abs(x) for x in logs])["p50"],
            "within_2": sum(within_factor(e, a, 2) for e, a in pairs), "within_4": sum(within_factor(e, a, 4) for e, a in pairs),
            "median_signed_log2": tb.stats(logs)["p50"]}


def coverage(rows):
    """Coverage of a stated range: ``rows`` are (low, high, actual); n and how many actuals lie inside [low, high]."""
    inside = 0
    for low, high, actual in rows:
        if Decimal(low) > Decimal(high):
            raise ValueError(f"a range runs from low to high: {low}, {high}")
        inside += Decimal(low) <= Decimal(actual) <= Decimal(high)
    return {"n": len(rows), "inside": inside}


def launch_level(issue_type, word, hours):
    """Today's launch rule for a feature (merged requirements, launch rule section): complex gives worktree; simple or medium
    gives full at or under the line and worktree above it. None for anything that is not a feature with a known word."""
    if issue_type != "Feature" or word not in WORDS or hours is None:
        return None
    if word == "complex":
        return WORKTREE
    return FULL if ff.side(hours) == "under" else WORKTREE


def predicted_word(word):
    """The complex or not-complex key a recorded complexity word predicts (simple and medium give not-complex)."""
    return {"complex": "complex", "simple": "not-complex", "medium": "not-complex"}.get(word)


# ---- the snapshot ----

def latest_snapshot(root):
    """The snapshot folder that no other snapshot names as its input and whose raw data is newest (ties: the larger id)."""
    found = {}
    for path in sorted((Path(root) / "dataset").glob("*/manifest.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("snapshot_id") == path.parent.name and (path.parent / "dataset.jsonl").is_file():
            found[path.parent.name] = data
    inputs = {d.get("input_snapshot") for d in found.values()}
    leaves = [(d["raw_data_captured"], k) for k, d in found.items() if k not in inputs]
    if not leaves:
        raise BaselineError(f"no finalized snapshot under {Path(root) / 'dataset'}")
    return max(leaves)[1]


def estimate_of(rec):
    value = rec["claim_estimate_hours"]
    return None if value is None else Decimal(str(value))


def actual_of(fig, basis, idle):
    """Measured hours of one record on one basis (``tb.figures`` output), or None when it has none."""
    if basis in ("merge", "close"):
        return fig[basis]
    cell = fig["by_threshold"].get(idle)
    if cell is None:
        return None
    return cell["active_hours"] if basis == "active" else cell["active_hours"] + cell["overhead_hours"]


def pairs_of(recs, figs, basis, idle=None):
    """(estimate, actual, record) for records with both numbers above zero, and the count left out for a zero."""
    usable, zero = [], 0
    for r in recs:
        est, act = estimate_of(r), actual_of(figs[r["record_key"]], basis, idle)
        if est is None or act is None:
            continue
        if active_time.to_seconds(est) <= 0 or active_time.to_seconds(act) <= 0:
            zero += 1
            continue
        usable.append((est, act, r))
    return usable, zero


def class_groups(family, recs, thresholds):
    """(label, records) of each class of a family, in the order of table.py."""
    classes = tb.family_table(family, recs, thresholds)[0]
    groups = {}
    for r in recs:
        groups.setdefault(family["class_of"](r), []).append(r)
    return [(tb.label(c), groups[(c["issue_type"], c["complexity"])]) for c in classes]


# ---- the pre-registration draft ----

def read_lines(path):
    return [json.loads(ln) for ln in Path(path).read_text(encoding="utf-8").splitlines() if ln.strip()]


def reason_counts(rows, policy, allowed_repos=None):
    """Counts per reason of the fixed list of policy.json; an unknown reason, or a repository not in ``allowed_repos``, stops."""
    counts = dict.fromkeys([*policy["exclusion_reasons"], *policy["rejection_reasons"]], 0)
    for row in rows:
        if row["reason"] not in counts:
            raise BaselineError(f"reason {row['reason']!r} is not on the fixed list of policy.json")
        if allowed_repos is not None and row["record_key"].split("#")[0] not in allowed_repos:
            raise BaselineError("a rejects file lists a repository that is not public; it must hold counts only")
        counts[row["reason"]] += 1
    return counts


def json_text(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def owner_object(policy_item, **extra):
    """An owner value of policy.json copied as stored, plus the draft's own fields."""
    return {**policy_item, **extra}


def build_prereg(root, snapshot=None):
    """The draft pre-registration as a dict. It names no owner value: each acceptance field has ``"value": null``."""
    root = Path(root).resolve()
    snapshot = snapshot or latest_snapshot(root)
    folder = root / "dataset" / snapshot
    policy, policy_sha, _ = build_dataset.check_policy(root)
    manifest = ff.load_json(folder / "manifest.json")
    repos = manifest["repositories"]
    public = [r for r in repos if r["visibility"] == "public"]
    other = [r for r in repos if r["visibility"] != "public"]
    public_names = {r["repository"].lower() for r in public}
    public_counts = reason_counts(read_lines(folder / "rejects.jsonl"), policy, public_names)
    if sum(public_counts.values()) != sum(r["excluded"] for r in public):
        raise BaselineError("rejects.jsonl and the manifest disagree on the number of excluded public records")
    local = root / "local" / snapshot / "rejects.jsonl"
    other_excluded = sum(r["excluded"] for r in other)
    if local.is_file():
        other_counts = reason_counts(read_lines(local), policy)
        if sum(other_counts.values()) != other_excluded:
            raise BaselineError("the local rejects file and the manifest disagree on the number of excluded non-public records")
        non_public = {"counts_only": True, "repositories": len(other), "included": sum(r["included"] for r in other),
                      "excluded": other_excluded, "counts_by_reason": other_counts}
    else:
        non_public = {"counts_only": True, "repositories": len(other), "included": sum(r["included"] for r in other),
                      "excluded": other_excluded,
                      "counts_by_reason": "not available on this host: the local rejects file is not present"}
    queries = manifest["queries"]
    raw_hashes = {k: v for k, v in sorted(manifest["source_hashes"].items())
                  if k.startswith("raw/") and k[len("raw/"):].lower() in public_names}
    thresholds = policy["idle_thresholds_seconds"]
    unset = {"owner_value": True, "illustration": None, "value": None, "reason": "no source proposes a value"}
    return {
        "schema": "preregistration-draft/1",
        "status": "draft",
        "status_note": ("A draft for Clay. It is not a final pre-registration and it chooses no owner value. The measurement "
                       "script prints 'draft: no verdict' and gives neither a pass nor a fail while any acceptance field has "
                       "no value or this status is not 'final'. A change after measuring has started makes a new version with "
                       "a reason."),
        "snapshot": {"id": snapshot, "raw_data_captured": manifest["raw_data_captured"], "policy_sha256": policy_sha,
                     "dataset_sha256": build_dataset.file_hash(folder / "dataset.jsonl"),
                     "manifest_sha256": build_dataset.file_hash(folder / "manifest.json"),
                     "rejects_sha256": build_dataset.file_hash(folder / "rejects.jsonl")},
        "sample_rule": {
            "population": ("One record per closed issue of an in-scope repository (a repository with at least one claim "
                           "comment) that carries a claim comment with a parseable effort estimate."),
            "inclusion": ["the issue is closed and was not closed as not planned or as a duplicate",
                          "the issue has a claim comment that holds the claim marker and an effort estimate in hours",
                          "the repository is in scope: the claim survey found at least one claim comment there"],
            "exclusion_reasons_fixed_list": {"excluded": policy["exclusion_reasons"], "rejected": policy["rejection_reasons"]},
            "data_cutoff": {"basis": "the raw data capture date of the snapshot", "value": manifest["raw_data_captured"]},
            "replay_inputs": {"issue_list": f"dataset/{snapshot}/dataset.jsonl (record keys)",
                              "raw_data_hashes": raw_hashes,
                              "query_text_sha256": build_dataset.sha256_bytes(build_dataset.dumps(queries).encode("utf-8")),
                              "query_text": f"dataset/{snapshot}/manifest.json, field queries"},
            "records": {"included_public": sum(r["included"] for r in public), "excluded_public": sum(r["excluded"] for r in public)},
        },
        "exclusions": {
            "public_repositories": {"list_file": f"dataset/{snapshot}/rejects.jsonl",
                                    "list_sha256": build_dataset.file_hash(folder / "rejects.jsonl"),
                                    "counts_by_reason": public_counts},
            "non_public_repositories": non_public,
        },
        "arms": [
            {"id": "arm_0_recorded_estimate", "name": "the recorded claim estimate",
             "description": ("The effort hours that the claim comment states (after the switch: the estimate stored in the "
                             "launch entry). It is the reference every other arm is compared with. It states no range."),
             "can_ship": False, "role": "reference"},
            {"id": "arm_shipping_rule", "name": "the whole shipping rule, as one arm",
             "description": ("The class rule that would ship: the p50 of the most specific class key that reaches the sample "
                             "floor, then coarser keys, then the breakdown total. It is adopted for all classes or for none."),
             "can_ship": True, "role": "candidate"},
            {"id": "arm_class_median_alone", "name": "the class median alone",
             "description": "The median of the class with no fallback. It is reported only and cannot ship.",
             "can_ship": False, "role": "reported only"},
        ],
        "arms_in_requirements_not_named_here": ["the breakdown total as an arm of its own",
                                                "the probability form of the launch rule (reported only)"],
        "measures": [
            {"id": "median_abs_log2_error", "definition": ("The nearest-rank median over records of the absolute value of "
                      "log2(estimate / measured hours). Zero is a perfect estimate; one is a factor of two off.")},
            {"id": "share_within_2x", "definition": "The share of records whose estimate and measured hours differ by at most a factor of two, inclusive."},
            {"id": "share_within_4x", "definition": "The share of records whose estimate and measured hours differ by at most a factor of four, inclusive."},
            {"id": "signed_log2_bias", "definition": ("The nearest-rank median of log2(estimate / measured hours). Above zero means "
                      "estimates run high; below zero means they run low.")},
            {"id": "coverage_p25_p75", "definition": ("The share of records whose measured hours lie inside the stated p25 to p75 "
                      "range of the record's class. Only an arm that states a range has it; arm zero states none.")},
            {"id": "launch_agreement", "definition": ("For features only: the share whose launch level from the arm's estimate "
                      "equals the launch level computed from the measured hours under today's launch rule.")},
            {"id": "confusion_complex_not_complex", "definition": ("The predicted-versus-actual table on the key complex or "
                      "not-complex, with the disagreement share. On prospective records it is compared with the confusion cap; "
                      "on replay it is a sensitivity row only.")},
        ],
        "measure_reporting": ("Each measure is reported per arm, per class and at each idle threshold, with n and the thin status "
                              "at the sample floors that policy.json shows as an illustration."),
        "idle_thresholds": owner_object(thresholds),
        "threshold_sensitivity_rule": ("Every decision is computed at each idle threshold of policy.json. A decision that flips "
                                       "between thresholds is reported as 'threshold-sensitive', and the launch rule does not "
                                       "change on it."),
        "evaluation_order": [
            {"rank": 1, "evaluation": "prospective shadow records", "role": "primary"},
            {"rank": 2, "evaluation": "rolling-origin replay of past claims", "role": "secondary"},
            {"rank": 3, "evaluation": "leave-one-out", "role": "sensitivity row of the replay"},
        ],
        "evaluation_order_owner_decision": "O-8: the order is a recommendation that Clay decides",
        "acceptance_rule": ("An arm is adopted only if, at the primary T: its median absolute log2 error beats arm zero's by at "
                            "least margin M; its bias is closer to zero than arm zero's; its launch agreement is no lower than "
                            "arm zero's; the predicted-versus-actual disagreement share is at or below the confusion cap; and "
                            "the number of tested issues whose class reaches the floor meets the minimum evaluable coverage. "
                            "A missing field forbids a pass."),
        "acceptance_fields": {
            "margin_m": {"id": "O-9", **unset},
            "confusion_cap": {"id": "O-9", **unset},
            "minimum_evaluable_coverage": {"id": "O-9", **unset},
            "primary_t": {"id": "O-1", **unset, "choose_from": "idle_thresholds.illustration"},
        },
        "standard_allowance": owner_object(policy["standard_allowance"], value=None),
        "interruption_bound": owner_object(policy["interruption_bound_seconds"]),
        "sample_floor": owner_object(policy["sample_floor"]),
    }


def load_prereg(path):
    path = Path(path)
    if not path.is_file():
        raise BaselineError(f"the pre-registration file {path} is missing; the baseline refuses to run")
    return json.loads(path.read_text(encoding="utf-8"))


def unset_fields(prereg):
    """The acceptance fields that have no value (a missing field counts as unset)."""
    fields = prereg.get("acceptance_fields") or {}
    return [f for f in ACCEPTANCE_FIELDS if not isinstance(fields.get(f), dict) or fields[f].get("value") is None]


def is_draft(prereg):
    return bool(unset_fields(prereg)) or prereg.get("status") != "final"


def verdict_line(prereg):
    """One line, never a pass or a fail: arm zero is the reference arm, and a draft gets no verdict at all."""
    return DRAFT_VERDICT if is_draft(prereg) else FINAL_NOTE


# ---- the report text ----

TEMPLATE = """# Baseline of arm zero of the back-test

This file reports arm zero of the back-test design for snapshot `{{snapshot}}`. Arm zero is the recorded claim estimate: the effort hours that the claim comment states. Here it is set against the time the work measurably took. Every other arm has to beat arm zero, so this file is the baseline and nothing more. It computes no other arm and gives no verdict: arm zero is the reference, so there is nothing here to judge it against, and the last section says what state the pre-registration is in. It is evidence for Clay, not a decision. It chooses no owner value: the idle thresholds and the sample floors are shown as illustrations, side by side.

Every number in this file was written by `.dev/estimation/tools/backtest_baseline.py` from the snapshot files. The text is filled in from the computed figures by the same script, and a machine check fails on any number the script did not produce and on any figure that lacks its n, its source file or its thin status.

```text
uv run python -I .dev/estimation/tools/backtest_baseline.py draft
uv run python -I .dev/estimation/tools/backtest_baseline.py report
uv run python -I .dev/estimation/tools/backtest_baseline.py check
```

## Scope and how to read the figures

- Population: the records of the snapshot that belong to public repositories. Records of non-public repositories are never in a figure and appear only as a count, next with its n.
{{population}}
- Every figure states n (the number of records or rows behind it), the file or table it was computed from, and its thin status at the illustration floors {{floors}}, in the same sentence or bullet, or in the n, Source and Thin status columns of its table. For a share written as x of y, n is y. A figure is "thin at" the floors that its n is below. "not thin" means n reaches all three floors. "n only" means n is {{n_only}} or less, and no figure of the measures is printed for it. The floors are an illustration of owner value O-3 (the sample floor). No single floor is applied.
- Idle thresholds ({{thresholds}} seconds) are an illustration of owner value O-1 (the idle threshold). Active hours are working time, from session transcripts, and exist only for records whose transcript coverage is complete. Elapsed hours are wall-clock time, an upper bound of effort and never effort. They do not depend on an idle threshold, so their rows name none.
- The error of one record is log2 of the estimate divided by the measured hours. It is zero for a perfect estimate, one when the estimate is double the measured hours, and minus one when it is half. The median absolute error and the bias are nearest-rank medians (the lower middle value when n is even). The share within a factor of two, or of four, counts the records whose estimate and measured hours differ by at most that factor, the factor itself included. A bias above zero means estimates run high, below zero that they run low.
- The overhead components are the human wait, the interruptions and the downtime between sessions, as the dataset defines them. Other idle time is not overhead and is not added. Overhead exists only for records with complete coverage. UNVERIFIED: a long wait for a tool can be counted as a human wait, because the content of messages may not be read.
- A record whose measured hours are zero has no logarithm and is left out of the measures:
{{dropped}}

Checks that the inputs are the ones the manifest names:

{{integrity}}

## Arm zero against elapsed hours

Elapsed hours run from the resolved start of the claim to the merge of the last linked pull request, or to the close of the issue. They are an upper bound of effort, so an estimate below them is not an error of the estimate. A record with no merge end (a close-only issue, or an ambiguous link) has no row at the merge end.

{{elapsed_tables}}

## Arm zero against active hours, and against active hours plus overhead

For each class and idle threshold the two bases are printed on adjacent rows: active hours, and active hours plus the three overhead components. Both rest on the same records, those with complete transcript coverage, so n is the same on both rows.

{{active_tables}}

## Launch agreement for features

The launch level follows today's rule: a complex feature gets `worktree`; a simple or medium feature gets `full` at or under the {{line_hours}}-hour line and `worktree` above it. The level from the estimate uses the claim estimate. The level computed from actual time uses the same recorded complexity word with the measured hours in place of the estimate. The two levels can therefore differ only for a simple or medium feature whose estimate and measured hours lie on different sides of the line. The line is a fact of today's rule, not a value proposed here; the cutoff is an owner decision (O-10). Only records whose issue type is Feature are counted.

{{launch}}

## Recorded complexity against complexity at merge

Arm zero also predicts a complexity: the recorded word complex predicts complex, and simple or medium predicts not-complex. The actual is the structural word that the path classifier gives from the paths of the merged pull requests. This table is a replay row and a sensitivity row only. The design computes the confusion table and its cap on prospective records, which hold the paths predicted at claim time, and none exist yet. A record with no linked merged pull request and no flag label has no structural word and is left out.

{{confusion}}

## Coverage of the p25 to p75 range

{{coverage}}

## Where only a few records exist

{{few_text}}

{{few_rows}}

## What cannot be compared yet

There are no prospective shadow records: no claim has yet written the shadow lines that the design makes the primary evaluation. So these comparisons cannot be made:

- The primary evaluation of any arm. It needs prospective shadow records, and none exist.
- The whole shipping rule and the class median alone against arm zero. They need class tables built only from issues that ended before each tested claim, and a shipped rule that does not exist yet. This script computes arm zero only; a rolling-origin replay of the other arms is the secondary evaluation and is not computed here.
- The breakdown total, which needs the estimate agent that has not been built.
- The confusion cap. The table above is a replay row; the cap is applied to prospective records.
- Coverage of the p25 to p75 range for any arm. Arm zero states no range, and the other arms do not exist yet.
- Any acceptance decision. The margin M, the confusion cap, the minimum evaluable coverage and the primary T are owner values that Clay has not set.

## State of the pre-registration

{{prereg_state}}
"""


def stated(value, population, source, floors):
    return ff.fig(value, population, source, floors)


def family_label(family, policy):
    return " plus ".join(k.replace("_", " ") for k in policy["class_keys"][family["name"]])


def row_cells(m):
    """The four figure cells of a measure row; ``n only`` in place of every figure for a small n."""
    if m["n"] <= tb.N_ONLY:
        return ["n only"] * 4
    return [tb.fmt(m["median_abs_log2"]), ff.pct(m["within_2"], m["n"]), ff.pct(m["within_4"], m["n"]), tb.fmt(m["median_signed_log2"])]


def build_rows(groups, figs, bases, idles):
    """Measure rows: class by class, and for every idle threshold the bases on adjacent rows (``idles`` None: no threshold)."""
    rows, zero_pairs = [], 0
    for label, group in groups:
        for idle in idles:
            for basis, _ in bases:
                pairs, zero = pairs_of(group, figs, basis, idle)
                zero_pairs += zero
                rows.append({"class": label, "basis": basis, "idle": idle, "records": group, "zero": zero,
                             "total": len(pairs) + zero, **measures([(e, a) for e, a, _ in pairs])})
    return rows, zero_pairs


def measure_table(rows, with_idle, floors, ftext, ds, title):
    """A markdown block: heading, Source line, table of the rows with n >= 1, and a stated line for the classes left out."""
    headers = ["Class", *(["Idle seconds"] if with_idle else []), "Basis", "n", f"Thin status of n (floors {ftext})",
               "Median abs log2 error", "Within 2x (percent)", "Within 4x (percent)", "Median signed log2 (bias)"]
    body = [[r["class"], *([r["idle"]] if with_idle else []), BASIS_LABEL[r["basis"]], r["n"], ff.status(r["n"], floors), *row_cells(r)]
            for r in rows if r["n"] >= 1]
    left = {}
    for r in rows:
        if r["n"] == 0:
            left.setdefault(f"{r['class']} on {BASIS_LABEL[r['basis']]}", r["records"])
    lines = [f"### {title}", "", f"Source: `{ds}`, the field `claim_estimate_hours` against the measured hours of the same records.", "",
             *ff.table_lines(headers, body), ""]
    if left:
        records = list({r["record_key"]: r for group in left.values() for r in group}.values())
        lines += [stated("Rows with no record that has a measured value, so no row is printed: " + "; ".join(left),
                         records, ds, floors), ""]
    return lines


def compute(root, snapshot=None):
    """All figures of the report: ``{"meta": ..., "text": {placeholder: text}}`` (text holds every number)."""
    root = Path(root).resolve()
    snapshot = snapshot or latest_snapshot(root)
    folder = root / "dataset" / snapshot
    policy, policy_sha, _ = build_dataset.check_policy(root)
    manifest = ff.load_json(folder / "manifest.json")
    if manifest["snapshot_id"] != snapshot or manifest["policy_sha256"] != policy_sha:
        raise BaselineError(f"{folder}: the manifest does not match policy.json or the folder name")
    recs = tb.load(folder / "dataset.jsonl")
    public = {r["repository"].lower() for r in manifest["repositories"] if r["visibility"] == "public"}
    if any(r["repo"].lower() not in public for r in recs):
        raise BaselineError("the dataset holds a record of a repository that is not public; only public records may be reported")
    floors = list(policy["sample_floor"]["illustration"])
    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
    bound = policy["interruption_bound_seconds"]["illustration"]
    ftext = ff.floors_text(floors)
    ds, mf = f"dataset/{snapshot}/dataset.jsonl", f"dataset/{snapshot}/manifest.json"
    tj, pr = f"dataset/{snapshot}/table.json", PREREG_FILE
    figs = {r["record_key"]: tb.figures(r, thresholds) for r in recs}
    non_public = ff.counted(sum(r["included"] for r in manifest["repositories"] if r["visibility"] != "public"), "non-public record")
    text = {"snapshot": snapshot, "floors": ftext, "thresholds": ", ".join(str(t) for t in thresholds), "n_only": str(tb.N_ONLY),
            "line_hours": str(ff.LINE_HOURS)}
    text["population"] = "\n".join([
        "  - " + stated(f"Records of public repositories in this snapshot: {len(recs)}", recs, ds, floors),
        "  - " + stated(f"Records of non-public repositories, held back so that no figure of them is stored here: {len(non_public)}",
                        non_public, mf, floors)])
    table_path = folder / "table.json"
    lines = []
    if table_path.is_file():
        same = build_dataset.dumps(tb.build_table(recs, policy, manifest)) + "\n" == table_path.read_text(encoding="utf-8")
        if not same:
            raise BaselineError("table.json does not equal the table rebuilt from dataset.jsonl")
        lines.append("- Rebuilding `table.json` from `dataset.jsonl` gives the stored file byte for byte: yes.")
    lines.append("- The manifest holds the hash of the `policy.json` in force: yes.")
    text["integrity"] = "\n".join(lines)

    # classes, per family
    families = [f for f in tb.FAMILIES if "applies" not in f or f["applies"](recs)]
    elapsed_lines, active_lines, all_rows, zero_total, pair_total = [], [], [], 0, 0
    for k, family in enumerate(families):
        groups = ([(POOLED, recs)] if k == 0 else []) + class_groups(family, recs, thresholds)
        title = f"By {family_label(family, policy)}"
        er, _ = build_rows(groups, figs, ELAPSED_BASES, [None])
        ar, _ = build_rows(groups, figs, ACTIVE_BASES, thresholds)
        for rows in (er, ar):
            all_rows += [dict(r, family=family_label(family, policy)) for r in rows]
        if k == 0:  # the pooled rows hold every record once per basis, so they give the totals
            zero_total += sum(r["zero"] for r in er + ar if r["class"] == POOLED)
            pair_total += sum(r["total"] for r in er + ar if r["class"] == POOLED)
        elapsed_lines += measure_table(er, False, floors, ftext, ds, title)
        active_lines += measure_table(ar, True, floors, ftext, ds, title)
    text["elapsed_tables"] = "\n".join(elapsed_lines).rstrip("\n")
    text["active_tables"] = "\n".join(active_lines).rstrip("\n")
    text["dropped"] = "  - " + stated(
        f"Pairs of a record and a basis left out for measured hours of zero: {zero_total} of {pair_total}",
        [None] * pair_total, ds, floors)

    # launch agreement for features
    feats = [r for r in recs if r["issue_type"] == "Feature" and r["claim_complexity"] in WORDS]
    launch_groups = [("Feature / all words", feats), *[(f"Feature / {w}", [r for r in feats if r["claim_complexity"] == w]) for w in WORDS]]
    launch_rows = []
    for label, group in launch_groups:
        for basis, idle in [(b, None) for b, _ in ELAPSED_BASES] + [(b, t) for t in thresholds for b, _ in ACTIVE_BASES]:
            pairs, _ = pairs_of(group, figs, basis, idle)
            if not pairs:
                continue
            levels = [(launch_level(r["issue_type"], r["claim_complexity"], e), launch_level(r["issue_type"], r["claim_complexity"], a))
                      for e, a, r in pairs]
            agree = sum(p == q for p, q in levels)
            launch_rows.append([label, BASIS_LABEL[basis], idle if idle else "none", len(pairs), ff.status(len(pairs), floors),
                                "n only" if len(pairs) <= tb.N_ONLY else ff.pct(agree, len(pairs)),
                                sum(p == FULL and q == WORKTREE for p, q in levels), sum(p == WORKTREE and q == FULL for p, q in levels)])
    text["launch"] = "\n".join([
        f"Source: `{ds}`, the fields `issue_type`, `claim_complexity` and `claim_estimate_hours` against the measured hours of the same records.", "",
        *ff.table_lines(["Class", "Basis", "Idle seconds", "n", f"Thin status of n (floors {ftext})", "Agreement (percent)",
                         "Estimate full, actual worktree", "Estimate worktree, actual full"], launch_rows)])

    # complex or not-complex
    structural = [r for r in recs if r.get("subsystems") and r["subsystems"].get("structural") and predicted_word(r["claim_complexity"])]
    if len(structural) == 0 or not all(r.get("subsystems") for r in recs):
        text["confusion"] = ("This table cannot be made for this snapshot: its records do not all carry the structural word that "
                             "the path classifier writes.")
    else:
        kinds = [r["issue_type"] for r in structural]
        types = sorted({t for t in kinds if t}) + (["no type"] if None in kinds else [])
        rows = []
        for label in ["All issue types", *types]:
            group = [r for r in structural if label == "All issue types" or (r["issue_type"] or "no type") == label]
            cell = {(p, a): 0 for p in ("complex", "not-complex") for a in ("complex", "not-complex")}
            for r in group:
                cell[(predicted_word(r["claim_complexity"]), r["subsystems"]["structural"])] += 1
            n = len(group)
            wrong = cell[("complex", "not-complex")] + cell[("not-complex", "complex")]
            rows.append([label, n, ff.status(n, floors), cell[("complex", "complex")], cell[("complex", "not-complex")],
                         cell[("not-complex", "complex")], cell[("not-complex", "not-complex")],
                         "n only" if n <= tb.N_ONLY else ff.pct(wrong, n)])
        kept = {r["record_key"] for r in structural}
        left_out = [r for r in recs if r["record_key"] not in kept]
        text["confusion"] = "\n".join([
            f"Source: `{ds}`, the fields `claim_complexity` and `subsystems` of the same records.", "",
            *ff.table_lines(["Issue type", "n", f"Thin status of n (floors {ftext})", "Predicted complex, actual complex",
                             "Predicted complex, actual not-complex", "Predicted not-complex, actual complex",
                             "Predicted not-complex, actual not-complex", "Disagreement (percent)"], rows), "",
            stated(f"Records left out because they have no structural word: {len(left_out)} of {len(recs)}", recs, ds, floors)])

    text["coverage"] = "\n".join([
        "Coverage is the share of records whose measured hours lie inside the stated range. The recorded claim estimate is one number "
        "and states no range, so coverage cannot be computed for arm zero; the measure is written and tested, and waits for an arm "
        "that states a range.", "",
        stated("Records whose recorded claim estimate is one number, so that no p25 to p75 range is stated: "
               f"{sum(estimate_of(r) is not None for r in recs)} of {len(recs)}", recs, ds, floors)])

    # where only a few records exist
    complete = [r for r in recs if r["active_coverage"] == "complete"]
    few, seen = [], set()
    for r in all_rows:
        key = (r["family"], r["class"], r["basis"])
        if key in seen:
            continue
        seen.add(key)
        same = [x for x in all_rows if (x["family"], x["class"], x["basis"]) == key]
        n = min(x["n"] for x in same)
        if 1 <= n <= tb.N_ONLY:
            few.append([r["family"], r["class"], BASIS_LABEL[r["basis"]], n, ff.status(n, floors)])
    text["few_text"] = "\n".join([
        "- " + stated(f"Public records with complete coverage, the whole sample behind every active hours row: {len(complete)}",
                      complete, ds, floors),
        "- " + stated(f"Public records of features with complete coverage, the sample behind the launch rows on active hours: "
                      f"{sum(1 for r in feats if r['active_coverage'] == 'complete')}",
                      [r for r in feats if r["active_coverage"] == "complete"], ds, floors),
        "", "Every class row against active hours rests on a part of that sample, so most are thin at every floor. The rows below have "
        "n of two or less, so no figure is printed for them in the tables above. For the active bases n is the smallest n over "
        "the idle thresholds."])
    text["few_rows"] = "\n".join(
        [f"Source: `{ds}`, the rows of the tables above with n of {tb.N_ONLY} or less.", "",
         *ff.table_lines(["Family", "Class", "Basis", "n", f"Thin status of n (floors {ftext})"], few)]
        if few else ["No row of the tables above has so few records."])

    # the draft state
    prereg = load_prereg(root / PREREG_FILE)
    missing = unset_fields(prereg)
    names = {"margin_m": "margin M", "confusion_cap": "confusion cap",
             "minimum_evaluable_coverage": "minimum evaluable coverage", "primary_t": "primary T"}
    if is_draft(prereg):
        text["prereg_state"] = " ".join([
            f"The pre-registration `{pr}` is a draft: its acceptance fields without a value are "
            + (", ".join(names[f] for f in missing) or "none") + ". Its sample rule, arms, measures, threshold rule and evaluation "
            "order are named, and its owner values carry no chosen value.",
            f"While it is a draft, `backtest_baseline.py report` and `backtest_baseline.py verdict` print `{DRAFT_VERDICT}` and give "
            "neither a pass nor a fail. Arm zero is the reference arm; no arm is judged against it in this file."])
    else:
        text["prereg_state"] = (f"The pre-registration `{pr}` is marked final and every acceptance field has a value. Arm zero is the "
                                "reference arm; no arm is judged against it in this file.")
    meta = {"snapshot_id": snapshot, "extractor": EXTRACTOR, "floors": floors, "thresholds": thresholds,
            "interruption_bound_seconds": bound, "line_hours": ff.LINE_HOURS, "n_only": tb.N_ONLY, "records_public": len(recs),
            "source_files": [ds, mf, tj, pr]}
    return {"meta": meta, "text": text}


def render(figures):
    return ff.render(figures, TEMPLATE)


def check_report(report_text, figures):
    """Problems of the report file: the lint of the findings file plus byte equality with a fresh render."""
    problems = ff.check(report_text, figures, TEMPLATE)
    if report_text != render(figures):
        problems.append("the file differs from the rendering of the computed figures")
    return problems


# ---- command line ----

def main(argv=None, root=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    root = Path(root) if root else Path(__file__).resolve().parents[1]
    command = argv[0] if argv else "report"
    prereg_path = Path(argv[argv.index("--prereg") + 1]) if "--prereg" in argv else root / PREREG_FILE
    out = root / "evidence" / REPORT_FILE
    try:
        if command == "draft":
            draft = build_prereg(root)
            prereg_path.write_text(json_text(draft), encoding="utf-8")
            print(f"pre-registration draft of snapshot {draft['snapshot']['id']} written to {prereg_path.name}")
            return 0
        if command == "verdict":
            print(verdict_line(load_prereg(prereg_path)))
            return 0
        if command == "report":
            figures = compute(root)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(render(figures), encoding="utf-8")
            print(f"arm zero of snapshot {figures['meta']['snapshot_id']}: report written to evidence/{REPORT_FILE}")
            print(verdict_line(load_prereg(prereg_path)))
            return 0
        if command == "check":
            figures = compute(root)
            problems = check_report(out.read_text(encoding="utf-8"), figures)
            draft = build_prereg(root)
            fresh = json_text(draft)
            stored = prereg_path.read_text(encoding="utf-8")
            if fresh != stored:
                a, b = json.loads(stored), draft
                if not isinstance(draft["exclusions"]["non_public_repositories"]["counts_by_reason"], str):
                    problems.append(f"{prereg_path.name} differs from a fresh draft")
                else:  # the local rejects file is absent on this host: compare everything else
                    a["exclusions"].pop("non_public_repositories", None)
                    b["exclusions"].pop("non_public_repositories", None)
                    if a != b:
                        problems.append(f"{prereg_path.name} differs from a fresh draft")
            if not stored.endswith("\n") or stored.endswith("\n\n") or any(ln != ln.rstrip() for ln in stored.splitlines()):
                problems.append(f"{prereg_path.name} does not end with exactly one newline or has trailing spaces")
            print(f"machine check: {len(problems)} problems")
            for p in problems:
                print(f"  {p}")
            return 1 if problems else 0
    except BaselineError as exc:
        print(f"refused: {exc}")
        return 2
    print("usage: backtest_baseline.py draft|report|check|verdict [--prereg <file>]")
    return 2


if __name__ == "__main__":
    sys.exit(main())

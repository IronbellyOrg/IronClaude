"""Write ``table.json`` and ``table-report.md`` into a snapshot folder from its ``dataset.jsonl``.

Run from the repository root: ``uv run python -I .dev/estimation/tools/table.py .dev/estimation/dataset/<id>``.

The tables hold public records only (the folder under ``dataset/``): a quantile of a class that holds one
non-public record would expose that record, so non-public figures are never built into a committed file.
Per class (a class key is a pair, issue type plus a complexity word) it holds n, p25, p50, p75, minimum and maximum
(nearest rank: element ``floor((n-1)p)`` of the sorted list) of:

- elapsed hours at the merge end (start to the merge of the last linked pull request) and at the close end (start
  to the close of the issue);
- per idle threshold T, for records with ``active_coverage`` ``complete`` only: active hours (the union of
  sessions), each overhead component (human wait, interruption, downtime), the overhead (their sum) and the shares
  of each of them in active hours (hours divided by active hours, computed in whole seconds).

``FAMILIES`` lists the class-key families: ``evidence_only`` (issue type plus the recorded complexity word) and
``draft_registry`` (issue type plus the structural word ``complex`` or ``not-complex`` that ``classify_paths.py`` wrote
into each record's ``subsystems``; a claim with no linked merged pull request and no flag label, or with a cut file list that does not already
show ``complex``, is class ``no-paths``).
A family with an ``applies`` test is skipped for a snapshot whose records lack ``subsystems``. Every table and report
section loops over the families.

The output holds no issue number, no record key and no run timestamp, and is byte-stable: rows and keys are in a
fixed order and Decimals print as plain numbers (``build_dataset.dumps``).
"""

from __future__ import annotations

import json
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from superclaude.cli.estimate import (
    active_time,
    build_dataset,
    classify_paths,
    records,
)

Q = Decimal("0.000001")
SHOW = Decimal("0.001")  # the report rounds to three decimals; table.json holds six
QUANTILES = (("p25", 25), ("p50", 50), ("p75", 75))
N_ONLY = 2  # a class with n of 2 or less is named "n only" and gets no quantiles in the report
MIN_ILLUSTRATION = 5  # policy.json standard_allowance.illustration_rule: no illustration when fewer than 5 records qualify
NO_ILLUSTRATION = "no illustration: fewer than 5 records"
COMPONENTS = ("human_wait", "interruption", "downtime")
OVERHEAD_FIGURES = (
    "human_wait_hours",
    "interruption_hours",
    "downtime_hours",
    "overhead_hours",
    "overhead_share",
)
FIGURES = (
    "active_hours",
    *OVERHEAD_FIGURES,
    "human_wait_share",
    "interruption_share",
    "downtime_share",
)
LABELS = {
    "elapsed_merge_hours": "elapsed hours at merge",
    "elapsed_close_hours": "elapsed hours at close",
    "active_hours": "active hours",
    "human_wait_hours": "human wait hours",
    "interruption_hours": "interruption hours",
    "downtime_hours": "downtime hours",
    "overhead_hours": "overhead hours",
    "overhead_share": "overhead share (overhead / active hours)",
}
NO_PATHS = "no-paths"  # no structural word: no linked merged pull request and no flag label, or a cut file list
# The ``issue_type`` key of the class of the records with no issue type. It is JSON false: not
# None (the key of the pooled row) and not a string, so no issue type named in GitHub, whatever
# its spelling, can equal it, and the lookup (which compares strings) never reads it.
NO_TYPE = False


def structural_class(r):
    """Issue type plus the structural word of the stored ``subsystems`` value, recomputed by classify_paths.

    A mismatch with the stored word means the record was not written by the classifier and stops the table.
    """
    sub = r["subsystems"]
    word = classify_paths.structural_of(sub)
    # a record stored before cut file lists lost their word still reads ``not-complex``
    stored_cut = (
        word is None
        and sub["basis"] == "files-truncated"
        and sub["structural"] == classify_paths.NOT_COMPLEX
    )
    if word != sub["structural"] and not stored_cut:
        raise TableError(
            f"{r['record_key']}: stored structural word {sub['structural']!r} differs from the rule ({word!r})"
        )
    return (r["issue_type"], word or NO_PATHS)


FAMILIES = (
    {
        "name": "evidence_only",
        "words": ("simple", "medium", "complex"),
        "class_of": lambda r: (r["issue_type"], r["claim_complexity"]),
    },
    # Task 11: issue type plus complex or not complex; it applies only to a snapshot whose records all carry ``subsystems``.
    {
        "name": "draft_registry",
        "words": (classify_paths.NOT_COMPLEX, classify_paths.COMPLEX),
        "class_of": structural_class,
        "applies": lambda recs: bool(recs) and all(r.get("subsystems") for r in recs),
    },
)


class TableError(Exception):
    """A snapshot the table tool refuses to summarise."""


# ---- numbers ----


def stats(values):
    """n, minimum, maximum and the policy quantiles of a list of numbers (nearest rank: element floor((n-1)p))."""
    v = sorted(values)
    n = len(v)
    out = {"n": n, "min": v[0] if n else None, "max": v[-1] if n else None}
    for name, pct in QUANTILES:
        out[name] = v[(n - 1) * pct // 100] if n else None
    return out


def share(part, active):
    """Hours divided by active hours, computed in whole seconds; None when active time is zero."""
    denominator = active_time.to_seconds(active)
    return (
        (Decimal(active_time.to_seconds(part)) / Decimal(denominator)).quantize(Q)
        if denominator
        else None
    )


def round_percent(fraction):
    """A fraction as a whole percent rounded to the nearest 5 percentage points (halves go up)."""
    return (
        int((Decimal(fraction) * 100 / 5).quantize(Decimal(1), rounding=ROUND_HALF_UP))
        * 5
    )


def entry(entries, idle):
    return next(e for e in entries if e["idle_seconds"] == idle)


def figures(rec, thresholds):
    """The numbers one record contributes: two elapsed hours and, when coverage is complete, one dict per threshold."""
    merge = (
        Decimal(rec["elapsed_hours"]).quantize(Q)
        if rec["end_kind"] == "last-linked-pr-merge"
        and rec["elapsed_hours"] is not None
        else None
    )
    close = (
        records.hours_between(rec["start_at"], rec["closed_at"])
        if rec["closed_at"]
        else None
    )
    by_threshold = {}
    if rec["active_coverage"] == "complete":
        for idle in thresholds:
            active = entry(rec["active_hours_by_threshold"], idle)["union_hours"]
            parts = {
                c: Decimal(entry(rec[f"{c}_hours_by_threshold"], idle)["hours"])
                for c in COMPONENTS
            }
            overhead = sum(parts.values(), Decimal(0))
            cell = {
                "active_hours": Decimal(active),
                **{f"{c}_hours": h for c, h in parts.items()},
                "overhead_hours": overhead,
            }
            if active_time.to_seconds(active):
                cell.update({f"{c}_share": share(h, active) for c, h in parts.items()})
                cell["overhead_share"] = share(overhead, active)
            by_threshold[idle] = cell
    return {"merge": merge, "close": close, "by_threshold": by_threshold}


# ---- the table ----


def class_entry(issue_type, word, recs, thresholds):
    fig = [figures(r, thresholds) for r in recs]
    return {
        "issue_type": issue_type,
        "complexity": word,
        "n_records": len(recs),
        "elapsed_merge_hours": stats(
            [f["merge"] for f in fig if f["merge"] is not None]
        ),
        "elapsed_close_hours": stats(
            [f["close"] for f in fig if f["close"] is not None]
        ),
        "by_threshold": [
            {
                "idle_seconds": idle,
                **{
                    name: stats(
                        [
                            f["by_threshold"][idle][name]
                            for f in fig
                            if name in f["by_threshold"].get(idle, {})
                        ]
                    )
                    for name in FIGURES
                },
            }
            for idle in thresholds
        ],
    }


def figure_rows(c):
    """(figure name, idle seconds or None, stats) of a class entry, in report order."""
    return [
        ("elapsed_merge_hours", None, c["elapsed_merge_hours"]),
        ("elapsed_close_hours", None, c["elapsed_close_hours"]),
    ] + [
        ("active_hours", e["idle_seconds"], e["active_hours"])
        for e in c["by_threshold"]
    ]


def ratios(classes, words):
    """p50 of each class over the p50 of the next-lower complexity class of the same issue type, with both n."""
    by_key = {(c["issue_type"], c["complexity"]): c for c in classes}
    out = []
    for c in classes:
        if c["complexity"] not in words or words.index(c["complexity"]) == 0:
            continue
        lower = words[words.index(c["complexity"]) - 1]
        low = by_key.get((c["issue_type"], lower))
        if low is None:
            continue
        for (name, idle, a), (_, _, b) in zip(figure_rows(c), figure_rows(low)):
            ok = a["p50"] is not None and b["p50"] is not None and b["p50"] != 0
            out.append(
                {
                    "issue_type": c["issue_type"],
                    "complexity": c["complexity"],
                    "lower_complexity": lower,
                    "figure": name,
                    "idle_seconds": idle,
                    "n": a["n"],
                    "n_lower": b["n"],
                    "ratio": (Decimal(a["p50"]) / Decimal(b["p50"])).quantize(Q)
                    if ok
                    else None,
                }
            )
    return out


def group_records(family, recs):
    """The records of each class of a family, keyed ``(issue type key, word)``.

    The key is the issue type, ``NO_TYPE`` for a record with no issue type, or None for
    the pooled row of the word (every record of it). Everything that groups records
    like the table does (the baseline tool too) calls this one function.
    """
    groups = {}
    for r in recs:
        issue_type, word = family["class_of"](r)
        key = NO_TYPE if issue_type is None else issue_type
        groups.setdefault((key, word), []).append(r)
        if word in family["words"]:
            groups.setdefault((None, word), []).append(r)
    return groups


def family_table(family, recs, thresholds):
    """The classes of one family and the ratios between them.

    A class row has an issue type; the records with no issue type form the class
    ``NO_TYPE``. A row with ``issue_type`` None is the pooled row of a complexity word:
    every record of that word, whatever its type (the lookup's all-types fallback). A
    word outside the family's own words (``no-paths``) is not pooled.
    """
    groups = group_records(family, recs)
    words = family["words"]

    def order(key):
        issue_type, word = key
        return (
            issue_type is None,
            issue_type is NO_TYPE,
            issue_type or "",
            words.index(word) if word in words else len(words),
            word or "",
        )

    classes = [
        class_entry(t, w, groups[(t, w)], thresholds)
        for t, w in sorted(groups, key=order)
    ]
    return classes, ratios(classes, words)


def allowance(recs, thresholds, rule):
    """The computed illustration of the standard allowance (A-5) by the rule stored in policy.json."""
    idle = sorted(thresholds)[len(thresholds) // 2]
    cells = [
        c
        for c in (figures(r, thresholds)["by_threshold"].get(idle) for r in recs)
        if c and "overhead_share" in c
    ]
    out = {"idle_seconds": idle, "n": len(cells), "rule": rule}
    if len(cells) < MIN_ILLUSTRATION:
        return {**out, "text": NO_ILLUSTRATION}
    medians = {
        name: stats([c[f"{name}_share"] for c in cells])["p50"]
        for name in (*COMPONENTS, "overhead")
    }
    return {
        **out,
        "median_share": medians,
        "percent": {k: round_percent(v) for k, v in medians.items()},
    }


def build_table(recs, policy, manifest, families=FAMILIES):
    if [q for q, _ in QUANTILES] != policy["range_quantiles"]["illustration"]:
        raise TableError(
            "policy.json range quantiles differ from the quantiles of this tool"
        )
    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
    figs = [figures(r, thresholds) for r in recs]
    complete = sum(r["active_coverage"] == "complete" for r in recs)
    only = sum(
        r["active_coverage"] != "complete"
        and (f["merge"] is not None or f["close"] is not None)
        for r, f in zip(recs, figs)
    )
    out_families = []
    for family in families:
        if "applies" in family and not family["applies"](recs):
            continue
        classes, ratio_rows = family_table(family, recs, thresholds)
        out_families.append(
            {
                "name": family["name"],
                "class_key": policy["class_keys"][family["name"]],
                "words": list(family["words"]),
                "classes": classes,
                "ratios": ratio_rows,
            }
        )
    return {
        "schema_version": "1",
        "snapshot_id": manifest["snapshot_id"],
        "population": "public repositories only",
        "idle_thresholds_seconds": thresholds,
        "floors": list(policy["sample_floor"]["illustration"]),
        "quantiles": [q for q, _ in QUANTILES],
        "counts": {
            "records": len(recs),
            "active_authoritative": complete,
            "elapsed_only": only,
            "elapsed_merge": sum(f["merge"] is not None for f in figs),
            "elapsed_close": sum(f["close"] is not None for f in figs),
            "non_public_records_not_included": sum(
                r["included"]
                for r in manifest["repositories"]
                if r["visibility"] != "public"
            ),
        },
        "allowance_illustration": allowance(
            recs, thresholds, policy["standard_allowance"]["illustration_rule"]
        ),
        "families": out_families,
    }


# ---- the report ----


def fmt(value):
    return "-" if value is None else format(Decimal(value).quantize(SHOW), "f")


def cells(s):
    """n only (or no data) for a small n; else p25, p50, p75, minimum, maximum."""
    if s["n"] <= N_ONLY:
        return ["n only", "-", "-", "-", "-"]
    return [fmt(s["p25"]), fmt(s["p50"]), fmt(s["p75"]), fmt(s["min"]), fmt(s["max"])]


def flag(n, floors):
    if n <= N_ONLY:
        return "n only"
    below = [str(f) for f in floors if n < f]
    return "thin at " + ", ".join(below) if below else "not thin"


def type_label(issue_type):
    return {None: "all types", NO_TYPE: "no type"}.get(issue_type, issue_type)


def label(c):
    return f"{type_label(c['issue_type'])} / {c['complexity'] or 'none'}"


def figure_label(name, idle):
    return LABELS[name] + (f", idle {idle} s" if idle else "")


def md(headers, rows):
    return [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
        *("| " + " | ".join(str(x) for x in row) + " |" for row in rows),
    ]


def family_label(f):
    return " plus ".join(k.replace("_", " ") for k in f["class_key"])


def sample_section(table, floors):
    lines = ["## Sample sizes and thin classes", ""]
    for f in table["families"]:
        classes = f["classes"]
        measures = (
            (
                "active hours (complete coverage)",
                lambda c: c["by_threshold"][0]["active_hours"]["n"],
            ),
            ("elapsed hours at merge", lambda c: c["elapsed_merge_hours"]["n"]),
            ("elapsed hours at close", lambda c: c["elapsed_close_hours"]["n"]),
        )
        lines += [
            f"### {family_label(f)}",
            "",
            *md(
                [
                    "Class",
                    "Records",
                    "n active hours",
                    "n elapsed at merge",
                    "n elapsed at close",
                ],
                [
                    [label(c), c["n_records"], *(m(c) for _, m in measures)]
                    for c in classes
                ],
            ),
            "",
        ]
        for floor in floors:
            lines.append(
                f"- Thin at floor {floor} (illustration of owner value O-3; thin means n below the floor):"
            )
            lines += [
                f"  - by n of {name}: "
                + ("; ".join(label(c) for c in classes if m(c) < floor) or "none")
                for name, m in measures
            ]
        lines.append(
            f"- Classes named `n only` (n of {N_ONLY} or less; no quantiles are printed for them):"
        )
        lines += [
            f"  - by n of {name}: "
            + (
                "; ".join(f"{label(c)} (n {m(c)})" for c in classes if m(c) <= N_ONLY)
                or "none"
            )
            for name, m in measures
        ]
        lines.append("")
    return lines


def figures_section(table):
    lines = ["## Elapsed hours and active hours per class", ""]
    for f in table["families"]:
        rows = [
            [label(c), figure_label(n, idle), s["n"], *cells(s)]
            for c in f["classes"]
            for n, idle, s in figure_rows(c)
        ]
        lines += [
            f"### {family_label(f)}",
            "",
            *md(["Class", "Figure", "n", "p25", "p50", "p75", "min", "max"], rows),
            "",
        ]
    return lines


def complexity_section(table):
    floors = table["floors"]
    lines = [
        "## How time varies with complexity",
        "",
        "Each row gives the p50 and p75 of one figure of a complexity class beside n, and the ratio of its p50 to the p50 of "
        "the next-lower complexity class of the same issue type, with both n. A row is thin at a floor when the smaller of "
        "its two n is below it.",
        "",
    ]
    for f in table["families"]:
        lines += [f"### {family_label(f)}", ""]
        looked_up = {
            (r["issue_type"], r["complexity"], r["figure"], r["idle_seconds"]): r
            for r in f["ratios"]
        }
        for issue_type in dict.fromkeys(c["issue_type"] for c in f["classes"]):
            rows = []
            for c in (c for c in f["classes"] if c["issue_type"] == issue_type):
                for name, idle, s in figure_rows(c):
                    r = looked_up.get((issue_type, c["complexity"], name, idle))
                    small = s["n"] if r is None else min(r["n"], r["n_lower"])
                    show = "n only" if s["n"] <= N_ONLY else fmt(s["p50"])
                    ratio = (
                        "-"
                        if r is None
                        else "n only"
                        if small <= N_ONLY
                        else fmt(r["ratio"])
                    )
                    rows.append(
                        [
                            c["complexity"] or "none",
                            figure_label(name, idle),
                            s["n"],
                            show,
                            "n only" if s["n"] <= N_ONLY else fmt(s["p75"]),
                            "-" if r is None else r["lower_complexity"],
                            "-" if r is None else r["n_lower"],
                            ratio,
                            flag(small, floors),
                        ]
                    )
            lines += [
                f"#### {type_label(issue_type)}",
                "",
                *md(
                    [
                        "Complexity",
                        "Figure",
                        "n",
                        "p50",
                        "p75",
                        "Lower class",
                        "n of lower class",
                        "Ratio p50 / lower p50",
                        "Thin",
                    ],
                    rows,
                ),
                "",
            ]
    return lines


def overhead_section(table):
    a = table["allowance_illustration"]
    lines = [
        "## Overhead on top of working time",
        "",
        "Overhead is time outside active time: waiting for a human reply, interruptions and downtime between sessions. It is "
        "measured only for records with complete coverage, never folded into active hours, and n is given beside each figure. "
        "Other idle time is not overhead and is not in this table. UNVERIFIED: a long wait for a tool can be counted as a "
        "human wait, because message content may not be read. A share is the overhead hours divided by the active hours "
        "of the same record, so a record with zero active hours has no share (its n is lower).",
        "",
    ]
    for f in table["families"]:
        lines += [f"### {family_label(f)}", ""]
        rows, empty = [], []
        for c in f["classes"]:
            if c["by_threshold"][0]["active_hours"]["n"] == 0:
                empty.append(label(c))
                continue
            for e in c["by_threshold"]:
                rows += [
                    [
                        label(c),
                        e["idle_seconds"],
                        LABELS[name],
                        e[name]["n"],
                        *cells(e[name]),
                    ]
                    for name in OVERHEAD_FIGURES
                ]
        if rows:
            lines += [
                *md(
                    [
                        "Class",
                        "Idle seconds",
                        "Figure",
                        "n",
                        "p25",
                        "p50",
                        "p75",
                        "min",
                        "max",
                    ],
                    rows,
                ),
                "",
            ]
        if empty:
            lines += ["No record with complete coverage (n 0): " + "; ".join(empty), ""]
    lines += [
        "### Illustration of the standard allowance (owner value A-5)",
        "",
        f"Rule stored in policy.json: {a['rule']}.",
        "",
    ]
    if "text" in a:
        lines.append(
            f"{a['text']} (n {a['n']} qualifying records at idle {a['idle_seconds']} s)."
        )
    else:
        pct = a["percent"]
        lines.append(
            f"Computed, not chosen: at idle {a['idle_seconds']} s, over n {a['n']} records with complete coverage, the median share "
            f"of active hours is, rounded to the nearest 5 percentage points: human wait {pct['human_wait']} percent, "
            f"interruption {pct['interruption']} percent, downtime {pct['downtime']} percent, all overhead {pct['overhead']} "
            "percent. Each is its own median, so the parts need not add up to the total."
        )
    return [*lines, ""]


def render(table):
    n = k = table["counts"]
    floors = table["floors"]
    head = [
        f"# Class table of snapshot {table['snapshot_id']}",
        "",
        f"This table is built from the {n['records']} records of public repositories of the snapshot; {k['non_public_records_not_included']} "
        "records of non-public repositories are not in it, because a quantile of a class with one non-public record would expose that "
        f"record, and their figures stay in local files that are never committed. {n['active_authoritative']} records have "
        f"authoritative active hours (transcript coverage complete) and {n['elapsed_only']} have elapsed time only. Elapsed hours are "
        f"reported at both clock ends: at merge (start to the merge of the last linked pull request, n {n['elapsed_merge']}) and at "
        f"close (start to the close of the issue, n {n['elapsed_close']}).",
        "",
        "Every quantile is the nearest-rank element floor((n-1)p) of the sorted list, for p25, p50 and p75, beside the minimum and "
        f"maximum. Idle thresholds ({', '.join(str(t) for t in table['idle_thresholds_seconds'])} s) are illustrations of owner value "
        f"O-1, shown side by side and not chosen. The floors {', '.join(str(f) for f in floors)} are an illustration of owner value "
        "O-3; no floor is applied. A class with n of 2 or less is printed as `n only`. Report figures are rounded to three decimals; "
        "table.json holds six.",
        "",
    ]
    return (
        "\n".join(
            [
                *head,
                *sample_section(table, floors),
                *figures_section(table),
                *complexity_section(table),
                *overhead_section(table),
            ]
        ).rstrip("\n")
        + "\n"
    )


# ---- files ----


def load(path):
    return [
        json.loads(line, parse_float=Decimal)
        for line in Path(path).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def run(folder, families=FAMILIES):
    """Build both files in a finalized snapshot folder (``<estimation root>/dataset/<id>``)."""
    folder = Path(folder)
    root = folder.resolve().parents[1]
    policy, policy_sha, _ = build_dataset.check_policy(root)
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    if (
        manifest["policy_sha256"] != policy_sha
        or manifest["snapshot_id"] != folder.name
    ):
        raise TableError(
            f"{folder}: the manifest does not match policy.json or the folder name"
        )
    if manifest.get("registry_sha256") and manifest[
        "registry_sha256"
    ] != build_dataset.file_hash(root / "subsystems.json"):
        raise TableError(
            f"{folder}: subsystems.json differs from the registry the snapshot was built with"
        )
    table = build_table(load(folder / "dataset.jsonl"), policy, manifest, families)
    (folder / "table.json").write_text(
        build_dataset.dumps(table) + "\n", encoding="utf-8"
    )
    (folder / "table-report.md").write_text(render(table), encoding="utf-8")
    return table


if __name__ == "__main__":
    from superclaude.cli.dev_submodule import guard

    with guard():
        if len(sys.argv) != 2:
            sys.exit("usage: table.py <snapshot folder>")
        result = run(sys.argv[1])
        print(
            f"table of snapshot {result['snapshot_id']}: {result['counts']['records']} records, "
            f"{result['counts']['active_authoritative']} with authoritative active hours"
        )

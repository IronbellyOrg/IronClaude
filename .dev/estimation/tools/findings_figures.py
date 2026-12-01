"""Compute every figure of ``evidence/findings.md`` from a finalized snapshot and write the findings from them.

Run from the repository root (three steps; each prints one line):

    uv run python -I .dev/estimation/tools/findings_figures.py figures   # writes evidence/findings-figures.json
    uv run python -I .dev/estimation/tools/findings_figures.py render    # writes evidence/findings.md from that json
    uv run python -I .dev/estimation/tools/findings_figures.py check     # machine check of findings.md

``figures`` reads only: the public ``dataset.jsonl``, ``table.json``, ``table-report.md`` and ``manifest.json`` of the
snapshot; the raw pages the snapshot was built from (their tree hash is checked against the manifest); the local scout and
summary files of this checkout (``.dev/issues``); ``policy.json``; the two evidence files of the earlier steps; and the
quoted figures of ``merged-requirements.md`` section 3. It reads the local dataset of non-public repositories for counts
only and writes no per-record figure of it. Every number in the json is formatted here, so the markdown holds no number
that was typed by hand: ``findings_template.txt`` holds prose without digits and ``{{name}}`` placeholders that
``render`` fills from the json, and ``check`` fails on any number token of ``findings.md`` that is not in the json.

Every figure is built with ``fig(value, population, source, floors)``: ``population`` is the list, set or dict of the
records (or files) that the figure counts or takes a share of, never a number, and n is its length. ``check`` also runs a
coverage lint (``coverage_problems``) over the whole rendered file: each count, share or hours figure must carry
``n <k>; source <file>; thin status at the floors ...: <status>`` itself, or sit in a table row whose table has an n column,
a Thin status column and a source (a Source column or a ``Source:`` line directly before the table). Every n column of such
a table has its own Thin status column (``Thin status of X`` for the n column headed X), the status must follow from that n,
and a p50, p75 or ratio that holds a number must not sit beside the status ``n only`` of its own n.

The class tables of the section on complexity are built from ``table.json`` (``class_rows``) and cross-checked cell by cell
against the stored ``table-report.md`` (``check_class_rows``); generation fails on any difference.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

try:
    from tools import acquire, active_time, build_dataset, records
    from tools import table as tb
except ImportError:  # run as a script
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from tools import acquire, active_time, build_dataset, records
    from tools import table as tb

SNAPSHOT = "4ee616f7a807"
REPO = "IronbellyOrg/IronClaude"
RAW_FOLDER = "IronbellyOrg__IronClaude"
REQUIREMENTS = ".dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md"
LINE_HOURS = 16  # today's launch rule line; a fact of the rule, not a value chosen here (the cutoff is an owner decision)
WORDS = ("simple", "medium", "complex")
BUCKETS = active_time.BUCKETS
COMPONENTS = ("human_wait", "interruption", "downtime")
TEMPLATE = "findings_template.txt"
FIGURES_FILE = "findings-figures.json"
FINDINGS_FILE = "findings.md"
NUMBER = re.compile(r"(?<![\w.\-])\d+(?:\.\d+)?(?![\w\-])")  # a standalone number; not part of a name, date, id or range
QUOTE_NUMBER = re.compile(r"(?<![\w.])\d+(?:\.\d+)?")
PLACEHOLDER = re.compile(r"\{\{([a-z0-9_]+)\}\}")
OLD_SNAPSHOT_DATASET_FLAG = "estimate-exceeds-wallclock"
STATUS_PATTERN = r"(?:n only|not thin|thin at \d+(?:, \d+)*)"
ANNOTATION = re.compile(r"n (\d+); source ([^;]+); thin status at the floors (\d+(?:, \d+)*(?: and \d+)?): (" + STATUS_PATTERN + r")\.?")
LINT_NUMBER = re.compile(r"(?<![\w.\-#/])\d+(?:\.\d+)?(?![\w\-/])")  # a figure: not part of a name, date, id, path or issue number
TIMESTAMP = re.compile(r"\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})?)?|\b20\d{6}\b")
FILE_LIKE = re.compile(r"\.(?:md|jsonl|json|txt|py)\b")


# ---- small helpers ----

def hours_dec(seconds):
    return (Decimal(seconds) / Decimal(3600)).quantize(Decimal("0.000001"))


def seconds_of(hours):
    return active_time.to_seconds(Decimal(hours))


def pct(part, whole):
    """A percentage with one decimal (halves go up); the word 'percent' is added by the caller."""
    if not whole:
        return "-"
    return str((Decimal(part) * 100 / Decimal(whole)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def ofn(part, whole):
    return f"{part} of {whole}"


def one(value):
    """Hours with one decimal, the way the quoted figures are printed."""
    return format(Decimal(value).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP), "f")


def plain(value):
    """A number without trailing zeros (8, 0.5, 12)."""
    value = Decimal(value)
    return format(value.quantize(Decimal(1)) if value == value.to_integral_value() else value.normalize(), "f")


def status(n, floors):
    return tb.flag(n, floors)


def floors_text(floors):
    return ", ".join(str(f) for f in floors[:-1]) + f" and {floors[-1]}"


def table_lines(headers, rows):
    return tb.md(headers, rows)


def size_of(population):
    """n of a figure: the length of the list, set or dict of the records it counts. A bare number is refused."""
    if isinstance(population, (str, bytes, int, float, Decimal)) or not hasattr(population, "__len__"):
        raise TypeError(f"a figure takes the records it counts, not a number or a text: {population!r}")
    return len(population)


def annotation(population, source, floors):
    """``n <n>; source <file>; thin status at the floors <floors>: <status>.`` with n = len(population)."""
    n = size_of(population)
    if ";" in source or not FILE_LIKE.search(source):
        raise ValueError(f"a source must be a file or table path without a semicolon: {source!r}")
    return f"n {n}; source {source}; thin status at the floors {floors_text(floors)}: {status(n, floors)}."


def fig(value, population, source, floors):
    """The value, then its annotation: n is the length of ``population``, the records the figure counts or takes a share of."""
    return f"{str(value).rstrip('.')}. {annotation(population, source, floors)}"


def n_cells(population, floors):
    """The n and Thin status cells of a table row whose figure counts ``population``."""
    n = size_of(population)
    return [n, status(n, floors)]


def counted(k, what):
    """A stand-in list for a count that a stored file or the survey states without listing the items (n = that count)."""
    return [what] * int(k)


def word_of(rec):
    return rec["claim_complexity"] if rec["claim_complexity"] in WORDS else "other"


def type_label(rec):
    return rec["issue_type"] or "no type"


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), parse_float=Decimal)


# ---- counting rules (hand-checked in test_findings_figures.py) ----

def wall_seconds(rec, kind):
    """The wall-clock window of a record in whole seconds, or None when it has no end of that kind.

    ``close``: claim comment to the close of the issue; ``merge``: claim comment to the merge of the last linked pull
    request (only when that is the clock end); ``start``: the resolved start (claim, first commit or first transcript
    event) to the clock end.
    """
    if kind == "close":
        a, b = rec["claim_created_at"], rec["closed_at"]
    elif kind == "merge":
        a, b = rec["claim_created_at"], rec["end_at"] if rec["end_kind"] == "last-linked-pr-merge" else None
    elif kind == "start":
        a, b = rec["start_at"], rec["end_at"]
    else:
        raise ValueError(kind)
    if not a or not b:
        return None
    return int((records.ts(b) - records.ts(a)).total_seconds())


def estimate_seconds(rec):
    hours = rec["claim_estimate_hours"]
    return None if hours is None else seconds_of(hours)


def exceed_counts(recs, kind):
    """Per recorded word and in total: records with a positive window, estimate above it, estimate above twice it.

    A record with no numeric estimate (a range), no end of that kind, or a window of zero or less seconds is counted
    apart and is in none of the three counts.
    """
    out = {w: {"n": 0, "above": 0, "twice": 0} for w in (*WORDS, "other", "all")}
    apart = {"no_estimate": 0, "no_end": 0, "not_positive": 0}
    for r in recs:
        est = estimate_seconds(r)
        if est is None:
            apart["no_estimate"] += 1
            continue
        window = wall_seconds(r, kind)
        if window is None:
            apart["no_end"] += 1
            continue
        if window <= 0:
            apart["not_positive"] += 1
            continue
        for key in (word_of(r), "all"):
            out[key]["n"] += 1
            out[key]["above"] += est > window
            out[key]["twice"] += est > 2 * window
    return out, apart


def clusters(recs):
    """Distinct numeric estimates with their counts, in total and per recorded word; ranges are counted apart."""
    values = {}
    ranges = 0
    for r in recs:
        if r["claim_estimate_hours"] is None:
            ranges += 1
            continue
        key = Decimal(r["claim_estimate_hours"]).normalize()
        cell = values.setdefault(key, Counter())
        cell["all"] += 1
        cell[word_of(r)] += 1
    return dict(sorted(values.items())), ranges


def side(hours_value, line=LINE_HOURS):
    """'under' for at or under the line, else 'over' (compared in whole seconds)."""
    return "under" if seconds_of(hours_value) <= line * 3600 else "over"


def having_both(rows, estimate_of, measured_of):
    """The rows that have both numbers: the population of a two-sided table."""
    return [r for r in rows if estimate_of(r) is not None and measured_of(r) is not None]


def two_sided(rows, estimate_of, measured_of, line=LINE_HOURS):
    """2 by 2 counts of estimate side against measured side for the rows that have both numbers."""
    cells = Counter()
    for r in having_both(rows, estimate_of, measured_of):
        cells[(side(estimate_of(r), line), side(measured_of(r), line))] += 1
    return cells


def window_population(recs, kind):
    """The records that ``exceed_counts`` counts for a window: a numeric estimate and a window of more than zero seconds."""
    return [r for r in recs if estimate_seconds(r) is not None and (wall_seconds(r, kind) or 0) > 0]


def identity_check(recs, thresholds):
    """event_span_hours against active hours plus the four bucket fields, in whole seconds, at each threshold.

    A record with null event_span_hours is not checked. Returns counts and the thresholds that failed per record.
    """
    checked, failed, null_span = 0, [], 0
    per_threshold = {t: {"checked": 0, "failed": 0} for t in thresholds}
    for r in recs:
        if r["event_span_hours"] is None:
            null_span += 1
            continue
        checked += 1  # the checked records are the ones with a span: see ``span_split``
        span = active_time.to_seconds(r["event_span_hours"])
        bad = False
        for t in thresholds:
            total = active_time.to_seconds(tb.entry(r["active_hours_by_threshold"], t)["union_hours"])
            total += sum(active_time.to_seconds(tb.entry(r[f"{b}_hours_by_threshold"], t)["hours"]) for b in BUCKETS)
            per_threshold[t]["checked"] += 1
            if total != span:
                per_threshold[t]["failed"] += 1
                bad = True
        if bad:
            failed.append(r["record_key"])
    return {"records": len(recs), "checked": checked, "null_span": null_span, "failed_records": len(failed),
            "per_threshold": per_threshold}


def span_split(recs):
    """The records the identity check looks at (a span is stored) and the ones it leaves out (null span)."""
    return [r for r in recs if r["event_span_hours"] is not None], [r for r in recs if r["event_span_hours"] is None]


def pooled_overhead(complete, thresholds):
    """Sums in whole seconds over complete-coverage records, per threshold, with the per-record share spread."""
    out = []
    for t in thresholds:
        sums = Counter()
        shares, above, interruption_largest = [], 0, 0
        for r in complete:
            active = active_time.to_seconds(tb.entry(r["active_hours_by_threshold"], t)["union_hours"])
            part = {b: active_time.to_seconds(tb.entry(r[f"{b}_hours_by_threshold"], t)["hours"]) for b in BUCKETS}
            overhead = sum(part[c] for c in COMPONENTS)
            sums["active"] += active
            sums["overhead"] += overhead
            sums["span"] += active_time.to_seconds(r["event_span_hours"])
            for b in BUCKETS:
                sums[b] += part[b]
            if active:
                shares.append((Decimal(overhead) / Decimal(active)).quantize(tb.Q))
            above += overhead > active
            interruption_largest += part["interruption"] > max(part["human_wait"], part["downtime"])
        out.append({"idle_seconds": t, "n": len(complete), "sums": dict(sums), "shares": tb.stats(shares),
                    "n_shares": len(shares), "above_active": above, "interruption_largest": interruption_largest})
    return out


# ---- reading the inputs ----

def parse_scout(text):
    mode = re.search(r"^- Mode:\s*(\w+)", text, re.M)
    issue = re.search(r"^- Issue:\s*#(\d+)", text, re.M)
    start = text.find("### First guesses")
    guess = re.compile(r"^- Complexity:\s*(simple|medium|complex)\b", re.M | re.I).search(text, start) if start >= 0 else None
    return {"mode": mode.group(1) if mode else None, "issue": int(issue.group(1)) if issue else None,
            "guess": guess.group(1).lower() if guess else None, "marker": bool(re.search(r"ob-442|throwaway", text, re.I))}


def parse_summary(text):
    issue = re.search(r"^- Issue:\s*\S*/issues/(\d+)", text, re.M)
    word = re.search(r"^- Complexity:\s*(simple|medium|complex)\b", text, re.M | re.I)
    return {"issue": int(issue.group(1)) if issue else None, "word": word.group(1).lower() if word else None,
            "marker": bool(re.search(r"ob-442|throwaway", text, re.I))}


def read_local_sample(issues_dir):
    scouts = [parse_scout(p.read_text(encoding="utf-8")) for p in sorted(Path(issues_dir).glob("*/scout.md"))]
    summaries = [parse_summary(p.read_text(encoding="utf-8")) for p in sorted(Path(issues_dir).glob("*/issue-summary.md"))]
    return scouts, summaries


def pair_up(scouts, summaries):
    """One entry per issue whose claim scout has a first guess and whose summary has a complexity word."""
    by_summary = {s["issue"]: s for s in summaries if s["issue"] is not None and s["word"]}
    pairs = []
    for sc in scouts:
        if sc["mode"] == "claim" and sc["guess"] and sc["issue"] in by_summary:
            sm = by_summary[sc["issue"]]
            pairs.append({"issue": sc["issue"], "guess": sc["guess"], "word": sm["word"],
                          "throwaway": sc["marker"] or sm["marker"]})
    return pairs


def section_of(text, title):
    """The lines under ``## <title>`` of a report, up to the next ``## `` heading (heading line left out)."""
    lines = text.splitlines()
    start = next(i for i, ln in enumerate(lines) if ln == f"## {title}") + 1
    end = next((i for i in range(start, len(lines)) if lines[i].startswith("## ")), len(lines))
    return lines[start:end]


def trim(lines):
    while lines and not lines[0].strip():
        lines = lines[1:]
    while lines and not lines[-1].strip():
        lines = lines[:-1]
    return lines


def quoted_numbers(requirements_text, needle):
    """The numbers of a phrase quoted from section 3 of the merged requirements; the phrase must be in that text."""
    if needle not in requirements_text:
        raise ValueError(f"quoted phrase not found in the merged requirements: {needle!r}")
    return [Decimal(m.group(0)) for m in QUOTE_NUMBER.finditer(needle)]


def top_folder(path):
    return path.split("/", 1)[0] if "/" in path else "(root)"


# ---- copied tables and survey figures ----

POLICY_TABLE_HEADER = "Stored as in policy.json"
SAMPLE_HEADER = ["Class", "Records", "n active hours", "n elapsed at merge", "n elapsed at close"]
TITLE_COUNT = re.compile(r" \((\d+) (files?)\)")
TITLE_RECORDS = re.compile(r"\bthe (\d+) non-public snapshot records\b")
SURVEY_OF = re.compile(r"(\d+) of (?:the )?(\d+)( files)?( IronClaude| non-public)?")
SURVEY_COUNT = re.compile(r"(\d+) (state folders|files|issues)")
SURVEY_DEPTH = re.compile(r" within \d+ directory levels")
POINTER = "see the figures table"
CLASS_SECTION = "How time varies with complexity"
RATIO_N_HEADER = "n of ratio (smaller of the two n)"


def split_cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def class_rows(table, floors):
    """The rows of the class tables of the section on complexity, built from ``table.json`` the way ``table.py`` builds
    the report's section "How time varies with complexity" (``complexity_section``).

    Each row is ``(family label, issue type label, report cells, new cells)``. The report cells are the eight cells the
    report prints (complexity, figure, n, p50, p75, lower class, n of lower class, ratio); the new cells add one thin status
    per n: the status of the class n (it covers the p50 and p75), of the n of the lower class, and of the n of the ratio (the
    smaller of the two n; it covers the ratio). Where a class has no lower class, the lower-class and ratio cells, with their
    status cells, are ``-``.
    """
    out = []
    for f in table["families"]:
        looked_up = {(r["issue_type"], r["complexity"], r["figure"], r["idle_seconds"]): r for r in f["ratios"]}
        for issue_type in dict.fromkeys(c["issue_type"] for c in f["classes"]):
            for c in (c for c in f["classes"] if c["issue_type"] == issue_type):
                for name, idle, s in tb.figure_rows(c):
                    r = looked_up.get((issue_type, c["complexity"], name, idle))
                    small = None if r is None else min(r["n"], r["n_lower"])
                    p50 = "n only" if s["n"] <= tb.N_ONLY else tb.fmt(s["p50"])
                    p75 = "n only" if s["n"] <= tb.N_ONLY else tb.fmt(s["p75"])
                    lower = "-" if r is None else r["lower_complexity"]
                    n_lower = "-" if r is None else r["n_lower"]
                    ratio = "-" if r is None else "n only" if small <= tb.N_ONLY else tb.fmt(r["ratio"])
                    report = [c["complexity"] or "none", tb.figure_label(name, idle), s["n"], p50, p75, lower, n_lower, ratio]
                    new = [report[0], report[1], s["n"], tb.flag(s["n"], floors), p50, p75, lower, n_lower,
                           "-" if r is None else tb.flag(r["n_lower"], floors), "-" if r is None else small, ratio,
                           "-" if r is None else tb.flag(small, floors)]
                    out.append((tb.family_label(f), tb.type_label(issue_type), [str(x) for x in report], new))
    return out


def report_class_rows(report_text):
    """The class table rows of the stored report's section "How time varies with complexity", without the Thin column:
    ``(family label, issue type label, first eight cells)`` per row."""
    out, family, issue = [], None, None
    for ln in trim(section_of(report_text, CLASS_SECTION)):
        if ln.startswith("#### "):
            issue = ln[5:]
        elif ln.startswith("### "):
            family = ln[4:]
        elif ln.startswith("|"):
            cells = split_cells(ln)
            if cells[0] != "Complexity" and not set(cells[0]) <= {"-"}:
                out.append((family, issue, cells[:8]))
    return out


def check_class_rows(rows, report_text):
    """Fail on any difference between the rows built from table.json and the same rows of the stored report: the n, p50,
    p75, lower class, n of lower class and ratio of every (class, figure) row must be equal."""
    mine = [(fam, issue, report) for fam, issue, report, _ in rows]
    stored = report_class_rows(report_text)
    for k, (a, b) in enumerate(zip(mine, stored), 1):
        if a != b:
            raise ValueError(f"class table row {k} differs from table-report.md: built {a}, stored {b}")
    if len(mine) != len(stored):
        raise ValueError(f"the class tables hold {len(mine)} rows, table-report.md holds {len(stored)}")


def class_tables_text(rows, thin_header, source_line):
    """The class tables of the section on complexity: one table per class key and issue type, with the thin status of each of
    the three n columns (class, lower class, ratio) beside it."""
    header = ["Complexity", "Figure", "n", thin_header("n"), "p50", "p75", "Lower class", "n of lower class", thin_header("n of lower class"),
              RATIO_N_HEADER, "Ratio p50 / lower p50", thin_header("n of ratio")]
    groups = {}
    for family, issue, _, new in rows:
        groups.setdefault(family, {}).setdefault(issue, []).append(new)
    out = []
    for family, issues in groups.items():
        out += [f"### {family}", ""]
        for issue, members in issues.items():
            out += [f"#### {issue}", "", source_line, "", *table_lines(header, members), ""]
    return "\n".join(out).rstrip("\n")


def add_source_lines(lines, source_line):
    """Put a ``Source:`` line, with a blank line after it, directly before every table of a block of report lines."""
    out, prev_table = [], False
    for ln in lines:
        is_table = ln.startswith("|")
        if is_table and not prev_table:
            out += [source_line, ""]
        out.append(ln)
        prev_table = is_table
    return out


def augment_sample_tables(lines, floors, ftext):
    """Add one Thin status column per n column to each class count table of the report's thin class section."""
    out, i = [], 0
    while i < len(lines):
        if not lines[i].startswith("|"):
            out.append(lines[i])
            i += 1
            continue
        j = i
        while j < len(lines) and lines[j].startswith("|"):
            j += 1
        block = [split_cells(ln) for ln in lines[i:j]]
        if block[0] != SAMPLE_HEADER:
            raise ValueError(f"the class count table of the report has another header than expected: {block[0]}")
        names = ["n records", *SAMPLE_HEADER[2:]]
        out += tb.md(["Class", *names, *(f"Thin status of {h} (floors {ftext})" for h in names)],
                     [[c[0], *c[1:], *(tb.flag(int(x), floors) for x in c[1:])] for c in block[2:]])
        i = j
    return out


def thin_class_lines(sample_lines, floors, ftext, report_path):
    """The thin class section of the report with Thin status columns, a Source line per table and demoted headings.

    The lists of classes named n only (which carry a count in brackets) are not repeated: the table of classes with too
    few records in the section on complexity lists them with n and thin status.
    """
    out, skipping = [], False
    for ln in add_source_lines(augment_sample_tables(sample_lines, floors, ftext),
                               f"Source: `{report_path}`, section \"Sample sizes and thin classes\", the class counts of the class key named above."):
        if ln.startswith("- Classes named `n only`"):
            out.append("- Classes named `n only` are listed with their n in the table of classes with too few records, in the section on how projected time varies with complexity.")
            skipping = True
            continue
        if skipping and ln.startswith("  - "):
            continue
        skipping = False
        out.append("#" + ln if ln.startswith("#") else ln)
    return out


def unverified_bullet(title, non_public, local_src, survey_file, floors):
    """One UNVERIFIED source of the survey; each count in its title gets its own n, source and thin status."""

    def files(m):
        k = int(m.group(1))
        return f": {k} {m.group(2)}. {annotation(counted(k, 'file'), survey_file, floors)}"

    out = TITLE_COUNT.sub(files, title)
    m = TITLE_RECORDS.search(title)
    if m:
        k = int(m.group(1))
        if k != len(non_public):
            raise ValueError("the survey names another number of non-public snapshot records than this snapshot holds")
        out = TITLE_RECORDS.sub("the non-public snapshot records", out) + " " + fig(f"Non-public snapshot records counted: {k}", non_public, local_src, floors)
    return "- " + re.sub(r"\.{2,}", ".", out).replace(". and ", ". And ")


def survey_coverage_text(cov_table, recs, non_public, local_src, survey_file, floors):
    """The survey's coverage table with every count of its cells listed as one row of a figures table, with n and thin status."""
    header = split_cells(cov_table[0])
    body = [split_cells(ln) for ln in cov_table[2:]]
    figures, rows = [], []
    for row in body:
        name, new_row = row[0], [row[0]]
        for col, cell in zip(header[1:], row[1:]):
            cell = SURVEY_DEPTH.sub("", cell)

            def of(m, name=name, col=col):
                n = int(m.group(2))
                if m.group(3):
                    pop = counted(n, "file")
                elif n == len(recs) and "non-public" not in (m.group(4) or ""):
                    pop = recs
                elif n == len(non_public):
                    pop = non_public
                else:
                    raise ValueError(f"a count of the survey table matches no population of this snapshot: {m.group(0)!r}")
                figures.append([name, col, m.group(0).strip(), *n_cells(pop, floors), survey_file])
                return POINTER

            def plain_count(m, name=name, col=col):
                figures.append([name, col, m.group(0), *n_cells(counted(int(m.group(1)), m.group(2)), floors), survey_file])
                return POINTER

            cell = SURVEY_COUNT.sub(plain_count, SURVEY_OF.sub(of, cell))
            if LINT_NUMBER.findall(TIMESTAMP.sub(" ", re.sub(r"`[^`]*`", " ", cell))):
                raise ValueError(f"a number of the survey table is not listed as a figure: {cell!r}")
            new_row.append(cell)
        rows.append(new_row)
    ftext = floors_text(floors)
    return "\n".join([
        f"Source: `{survey_file}`, the coverage table of the survey. Each count in its cells is replaced by a pointer and listed with its n in the figures table below it.", "",
        *tb.md(["Time source", *header[1:]], rows), "",
        f"Source: `{survey_file}`, the counts of the coverage table, one per row.", "",
        *tb.md(["Time source", "Column of the survey table", "Figure", "n", f"Thin status of n (floors {ftext})", "Source of the figure"], figures),
    ])


# ---- the figures ----

def compute(root, snapshot=SNAPSHOT):
    root = Path(root).resolve()
    repo_root = root.parents[1]
    folder = root / "dataset" / snapshot
    manifest = load_json(folder / "manifest.json")
    policy, _, _ = build_dataset.check_policy(root)
    recs = tb.load(folder / "dataset.jsonl")
    table = load_json(folder / "table.json")
    report_text = (folder / "table-report.md").read_text(encoding="utf-8")
    floors = list(policy["sample_floor"]["illustration"])
    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
    bound = policy["interruption_bound_seconds"]["illustration"]
    ftext = floors_text(floors)
    text = {}
    ds = f"dataset/{snapshot}/dataset.jsonl"
    tj = f"dataset/{snapshot}/table.json"
    tr = f"dataset/{snapshot}/table-report.md"
    survey_file = ".dev/estimation/evidence/source-survey.md"
    input_snapshot = manifest["input_snapshot"]
    raw_folder = f"dataset/{input_snapshot}/raw/{RAW_FOLDER}"
    src_issues, src_comments, src_index = f"{raw_folder}/issues/*.json", f"{raw_folder}/comments/*.json", f"{raw_folder}/index/index.json"
    src_scout, src_summary = ".dev/issues/*/scout.md", ".dev/issues/*/issue-summary.md"
    src_scout_both = f"{src_scout} and {src_summary}"

    def stated(value, population, source):
        return fig(value, population, source, floors)

    def n_of(population):
        return n_cells(population, floors)

    def thin_header(what):
        return f"Thin status of {what} (floors {ftext})"

    # integrity of the inputs
    raw = root / "dataset" / input_snapshot / "raw" / RAW_FOLDER
    raw_ok = build_dataset.tree_hash(raw) == manifest["source_hashes"][f"raw/{REPO}"]
    rebuilt = build_dataset.dumps(tb.build_table(recs, policy, manifest)) + "\n"
    table_ok = rebuilt == (folder / "table.json").read_text(encoding="utf-8")
    report_ok = tb.render(table) == report_text
    first_ids = {r["issue_number"] for r in tb.load(root / "dataset" / input_snapshot / "dataset.jsonl")}
    same_issues = first_ids == {r["issue_number"] for r in recs}
    local_path = root / "local" / snapshot / "dataset.jsonl"
    local_recs = tb.load(local_path) if local_path.is_file() else []
    n_non_public = manifest_non_public(manifest)
    if local_recs and len(local_recs) != n_non_public:
        raise ValueError("the local dataset and the manifest disagree on the number of non-public records")
    non_public = local_recs or counted(n_non_public, "non-public record")  # the manifest holds the count when the local file is absent
    local_src = f"local/{snapshot}/dataset.jsonl (never committed)"
    text["integrity"] = "\n".join([
        f"- The raw pages the snapshot was built from (`dataset/{input_snapshot}/raw/`) match the hash in the manifest: {'yes' if raw_ok else 'NO'}.",
        f"- Rebuilding `table.json` from `dataset.jsonl` gives the stored file byte for byte: {'yes' if table_ok else 'NO'}.",
        f"- Rendering `table-report.md` from `table.json` gives the stored file byte for byte: {'yes' if report_ok else 'NO'}.",
        f"- The issue list of the snapshot the source survey counted (`{input_snapshot}`) equals the issue list of this snapshot: {'yes' if same_issues else 'NO'}.",
    ])
    if not (raw_ok and table_ok and report_ok):
        raise ValueError("an input of the findings does not match its stored hash or its table")

    # introduction
    complete = [r for r in recs if r["active_coverage"] == "complete"]
    scouts, summaries = read_local_sample(repo_root / ".dev" / "issues")
    text["snapshot"] = snapshot
    text["floors"] = ftext
    text["thresholds"] = ", ".join(str(t) for t in thresholds)
    text["line_hours"] = str(LINE_HOURS)
    text["bound_seconds"] = str(bound)
    text["raw_captured"] = manifest["raw_data_captured"]
    text["population"] = "\n".join([
        "  - " + stated(f"Records of public repositories in this snapshot: {len(recs)}", recs, ds),
        "  - " + stated(f"Records of non-public repositories, held back so that no per-record figure of them is stored here: {len(non_public)}", non_public, local_src),
    ])

    # coverage
    by_coverage = {k: [r for r in recs if r["active_coverage"] == k] for k in ("complete", "partial", "unavailable")}
    cov_rows = [[k, len(v), len(recs), pct(len(v), len(recs)), status(len(v), floors), status(len(recs), floors)] for k, v in by_coverage.items()]
    figs_of = {id(r): tb.figures(r, thresholds) for r in recs}
    elapsed_only = [r for r in recs if r["active_coverage"] != "complete" and (figs_of[id(r)]["merge"] is not None or figs_of[id(r)]["close"] is not None)]
    with_merge = [r for r in recs if figs_of[id(r)]["merge"] is not None]
    with_close = [r for r in recs if figs_of[id(r)]["close"] is not None]
    tc = tb_counts(table)
    if (len(elapsed_only), len(with_merge), len(with_close), len(complete)) != (tc["elapsed_only"], tc["elapsed_merge"], tc["elapsed_close"], tc["active_authoritative"]):
        raise ValueError("the record lists and the counts of table.json disagree")
    non_public_cov = {k: [r for r in local_recs if r["active_coverage"] == k] for k in ("complete", "partial", "unavailable")}
    text["coverage"] = "\n".join([
        f"Source: `{ds}`, field `active_coverage`, over the public records.", "",
        *table_lines(["Transcript coverage", "n records", "n public records", "Percent of public records", thin_header("n records"), thin_header("n public records")], cov_rows), "",
        "- " + stated(f"Public records with authoritative active hours, the sample behind every active hours figure: {len(complete)}", complete, ds),
        "- " + stated(f"Public records with elapsed time only (no authoritative active hours): {len(elapsed_only)}", elapsed_only, tj),
        "- " + stated(f"Public records with elapsed hours at the merge end: {len(with_merge)}", with_merge, tj),
        "- " + stated(f"Public records with elapsed hours at the close end: {len(with_close)}", with_close, tj),
        "- " + stated(f"Non-public repositories, counts only, records with complete coverage: {len(non_public_cov['complete'])} of {len(local_recs) or len(non_public)}; "
                 f"partial: {len(non_public_cov['partial'])} of {len(local_recs) or len(non_public)}; unavailable: {len(non_public_cov['unavailable'])} of {len(local_recs) or len(non_public)}",
                 non_public, local_src),
    ])

    # scout against recorded complexity
    pairs = pair_up(scouts, summaries)
    claim_scouts = [s for s in scouts if s["mode"] == "claim"]
    guessed = [s for s in claim_scouts if s["guess"]]
    groups = {"all pairs": pairs, "throwaway live checks": [p for p in pairs if p["throwaway"]],
              "other claims": [p for p in pairs if not p["throwaway"]]}
    by_issue = {r["issue_number"]: r for r in recs}
    joined = [dict(p, claim=by_issue[p["issue"]]["claim_complexity"]) for p in pairs if p["issue"] in by_issue]
    scout_rows = []
    for name, group in groups.items():
        eq = sum(p["guess"] == p["word"] for p in group)
        scout_rows.append([f"Summary complexity equals scout first guess, {name}", *n_of(group)[:1], eq, pct(eq, len(group)), n_of(group)[1]])
    eq_claim = sum(p["guess"] == p["claim"] for p in joined)
    eq_sum_claim = sum(p["word"] == p["claim"] for p in joined)
    scout_rows.append(["Claim comment word (dataset) equals scout first guess", *n_of(joined)[:1], eq_claim, pct(eq_claim, len(joined)), n_of(joined)[1]])
    scout_rows.append(["Claim comment word (dataset) equals summary word", *n_of(joined)[:1], eq_sum_claim, pct(eq_sum_claim, len(joined)), n_of(joined)[1]])
    text["scout"] = "\n".join([
        "The sample is local to this checkout.", "",
        "- " + stated(f"Scout files present: {len(scouts)}", scouts, src_scout),
        "- " + stated(f"Claim scouts: {len(claim_scouts)} of {len(scouts)} scout files", scouts, src_scout),
        "- " + stated(f"Claim scouts that carry a first guess of complexity: {len(guessed)} of {len(claim_scouts)} claim scouts", claim_scouts, src_scout),
        "- " + stated(f"Summary files present: {len(summaries)}", summaries, src_summary),
        "- " + stated(f"Issues with both a first guess and a summary word: {len(pairs)} of {len(guessed)} claim scouts that carry a first guess", guessed, src_scout_both), "",
        f"Source: `{src_scout}` and `{src_summary}` of this checkout, and `{ds}` for the claim comment word.", "",
        *table_lines(["Comparison", "n", "Equal", "Percent equal", thin_header("n")], scout_rows), "",
        "- " + stated(f"A claim is a throwaway live check when its scout or summary names the test folder of the live checks or the word throwaway: {len(groups['throwaway live checks'])} of {len(pairs)} issues with both files", pairs, src_scout_both),
    ])
    scout_data = {"pairs": len(pairs), "equal": sum(p["guess"] == p["word"] for p in pairs),
                  "differ_issues": sorted(p["issue"] for p in pairs if p["guess"] != p["word"]),
                  "throwaway": len(groups["throwaway live checks"]),
                  "throwaway_equal": sum(p["guess"] == p["word"] for p in groups["throwaway live checks"]),
                  "real": len(groups["other claims"]), "real_equal": sum(p["guess"] == p["word"] for p in groups["other claims"]),
                  "summary_files": len(summaries)}

    # estimates against the wall clock
    windows = (("close", "claim comment to the close of the issue"), ("merge", "claim comment to the merge of the last linked pull request"),
               ("start", "earliest known start to the clock end"))
    wall_rows, apart_lines, exceed = [], [], {}
    for kind, label in windows:
        res, apart = exceed_counts(recs, kind)
        exceed[kind] = res
        for w in (*WORDS, "all"):
            c = res[w]
            members = [r for r in window_population(recs, kind) if w == "all" or word_of(r) == w]
            if len(members) != c["n"]:
                raise ValueError("a window population and its count disagree")
            wall_rows.append([label, w, *n_of(members)[:1], c["above"], pct(c["above"], c["n"]), c["twice"], n_of(members)[1]])
        apart_lines.append("- " + stated(f"{label}: records left out of the counts: no numeric estimate (a range) {apart['no_estimate']} of {len(recs)}, "
                                    f"no end of that kind {apart['no_end']} of {len(recs)}, a window of zero or less seconds {apart['not_positive']} of {len(recs)}", recs, ds))
    close_window = window_population(recs, "close")
    flagged = sum(OLD_SNAPSHOT_DATASET_FLAG in r["quality_flags"] for r in recs)
    pre_claim = sum("pre-claim" in r["quality_flags"] for r in recs)
    edited = sum("claim-comment-edited" in r["quality_flags"] for r in recs)
    re_claimed = sum("re-claim" in r["quality_flags"] for r in recs)
    text["wallclock"] = "\n".join([
        f"Source: `{ds}`, fields `claim_estimate_hours`, `claim_created_at`, `start_at`, `closed_at`, `end_at`, `end_kind`; counted in whole "
        "seconds (an estimate is above the window when its seconds are more).", "",
        *table_lines(["Window", "Recorded complexity", "n with a window", "Estimate above the window", "Percent", "Estimate above twice the window",
                      thin_header("n with a window")], wall_rows), "",
        *apart_lines, "",
        "- " + stated(f"Cross-check: the dataset flag `{OLD_SNAPSHOT_DATASET_FLAG}` (claim comment to close) is set on {flagged} of {len(recs)} records", recs, ds),
        "- " + stated(f"Cross-check: this count of the same window is {exceed['close']['all']['above']} of {len(close_window)} records with a window", close_window, ds),
        "- " + stated(f"Records whose start is before their claim comment (flag `pre-claim`): {pre_claim} of {len(recs)}", recs, ds),
        "- " + stated(f"Claim comments that were edited: {edited} of {len(recs)}; claims that were claimed again: {re_claimed} of {len(recs)}. The first claim comment is the one read", recs, ds),
    ])

    # clusters
    values, ranges = clusters(recs)
    numeric_recs = [r for r in recs if r["claim_estimate_hours"] is not None]
    range_recs = [r for r in recs if r["claim_estimate_hours"] is None]
    by_value = {v: [r for r in numeric_recs if Decimal(r["claim_estimate_hours"]).normalize() == v] for v in values}
    if [len(by_value[v]) for v in values] != [c["all"] for c in values.values()] or len(range_recs) != ranges:
        raise ValueError("the cluster lists and the cluster counts disagree")
    rows = [[plain(v), *n_of(by_value[v])[:1], c["simple"], c["medium"], c["complex"], c["other"], n_of(by_value[v])[1]] for v, c in values.items()]
    top_value, top_cell = max(values.items(), key=lambda kv: (kv[1]["all"], -kv[0]))
    by_word_numeric = {w: [r for r in numeric_recs if word_of(r) == w] for w in WORDS}
    by_word_values = {w: sorted({Decimal(r["claim_estimate_hours"]).normalize() for r in by_word_numeric[w]}) for w in WORDS}
    text["clusters"] = "\n".join([
        "- " + stated(f"Records that hold a range instead of a number, not in the table: {ranges} of {len(recs)}", recs, ds),
        "- " + stated(f"Distinct estimate values among the numeric estimates: {len(values)}", numeric_recs, ds), "",
        f"Source: `{ds}`, field `claim_estimate_hours`.", "",
        *table_lines(["Estimate (hours)", "n records", "Recorded simple", "Recorded medium", "Recorded complex", "Other or none", thin_header("n records")], rows), "",
        "- " + stated(f"The most common value is {plain(top_value)} hours, {top_cell['all']} of {len(numeric_recs)} numeric estimates ({pct(top_cell['all'], len(numeric_recs))} percent)", numeric_recs, ds),
        *["- " + stated(f"Recorded {w}: {len(by_word_values[w])} distinct values, " + ", ".join(plain(v) for v in by_word_values[w]) + " hours", by_word_numeric[w], ds) for w in WORDS],
    ])

    # features at the 16-hour line
    feats = [r for r in recs if r["issue_type"] == "Feature"]
    untyped = [r for r in recs if r["issue_type"] is None]
    feats_numeric = [r for r in feats if r["claim_estimate_hours"] is not None]
    cross = Counter((word_of(r), side(r["claim_estimate_hours"])) for r in feats_numeric)
    under_total = sum(v for (w, s), v in cross.items() if s == "under")
    disagree = cross[("complex", "under")] + sum(cross[(w, "over")] for w in ("simple", "medium"))
    by_word_feats = {w: [r for r in feats_numeric if word_of(r) == w] for w in WORDS}
    cross_rows = [[w, cross[(w, "under")], cross[(w, "over")], *n_of(by_word_feats[w])] for w in WORDS]
    sm_feats = [r for r in feats_numeric if word_of(r) in ("simple", "medium")]
    sm_over = sum(cross[(w, "over")] for w in ("simple", "medium"))
    max_sm = max((Decimal(r["claim_estimate_hours"]) for r in sm_feats), default=None)
    feature_complete = [r for r in feats if r["active_coverage"] == "complete"]
    two_blocks = []
    for t in thresholds:
        est_of = lambda r: r["claim_estimate_hours"]  # noqa: E731
        meas_of = lambda r, t=t: tb.entry(r["active_hours_by_threshold"], t)["union_hours"]  # noqa: E731
        members = having_both(feature_complete, est_of, meas_of)
        cells = two_sided(feature_complete, est_of, meas_of)
        if not members:
            two_blocks += ["- " + stated(f"Idle {t} s: the table cannot be filled, because no feature has authoritative active hours", feature_complete, ds), ""]
            continue
        two_blocks += [f"Source: `{ds}`, features with authoritative active hours, idle {t} s.", "",
                       *table_lines(["Estimate side \\ measured active hours", f"at or under {LINE_HOURS} hours", f"over {LINE_HOURS} hours", "n (all features in this table)", thin_header("n")],
                                    [[f"estimate at or under {LINE_HOURS} hours", cells[("under", "under")], cells[("under", "over")], *n_of(members)],
                                     [f"estimate over {LINE_HOURS} hours", cells[("over", "under")], cells[("over", "over")], *n_of(members)]]), ""]
    elapsed_blocks = []
    for label, measured in (("elapsed hours at merge", lambda r: r["elapsed_hours"] if r["end_kind"] == "last-linked-pr-merge" else None),
                            ("elapsed hours at close", lambda r: records.hours_between(r["start_at"], r["closed_at"]) if r["closed_at"] else None)):
        est_of = lambda r: r["claim_estimate_hours"]  # noqa: E731
        members = having_both(feats, est_of, measured)
        cells = two_sided(feats, est_of, measured)
        elapsed_blocks += [f"Source: `{ds}`, features that have an estimate and {label} (an upper bound of effort, not effort).", "",
                           *table_lines(["Estimate side \\ " + label, f"at or under {LINE_HOURS} hours", f"over {LINE_HOURS} hours", "n (all features in this table)", thin_header("n")],
                                        [[f"estimate at or under {LINE_HOURS} hours", cells[("under", "under")], cells[("under", "over")], *n_of(members)],
                                         [f"estimate over {LINE_HOURS} hours", cells[("over", "under")], cells[("over", "over")], *n_of(members)]]), ""]
    feature_active = table_lines(
        ["Recorded word", "Estimate (hours)", "Elapsed hours, start to clock end", *(f"Active hours, idle {t} s" for t in thresholds), "n (features in this table)", thin_header("n")],
        [[word_of(r), plain(r["claim_estimate_hours"]), tb.fmt(r["elapsed_hours"]),
          *(tb.fmt(tb.entry(r["active_hours_by_threshold"], t)["union_hours"]) for t in thresholds), *n_of(feature_complete)] for r in feature_complete])
    text["features"] = "\n".join([
        "- " + stated(f"Records whose issue type is Feature: {len(feats)} of {len(recs)} public records", recs, ds),
        "- " + stated(f"Public records with no issue type, which cannot be told apart as features and are not in these tables: {len(untyped)} of {len(recs)}", recs, ds),
        "- " + stated(f"Features with a numeric estimate: {len(feats_numeric)} of {len(feats)} features", feats, ds),
        "- " + stated(f"Features with an estimate at or under {LINE_HOURS} hours: {under_total} of {len(feats_numeric)} ({pct(under_total, len(feats_numeric))} percent); over {LINE_HOURS} hours: {len(feats_numeric) - under_total} of {len(feats_numeric)}", feats_numeric, ds), "",
        f"Source: `{ds}`, features with a numeric estimate, split by the recorded complexity word.", "",
        *table_lines(["Recorded complexity word (features)", f"Estimate at or under {LINE_HOURS} hours", f"Estimate over {LINE_HOURS} hours", "n", thin_header("n")], cross_rows), "",
        "- " + stated(f"The word and the hours disagree when a feature is recorded complex with an estimate at or under {LINE_HOURS} hours, or recorded simple or medium with an estimate over {LINE_HOURS} hours: "
                 f"{disagree} of {len(feats_numeric)} features ({pct(disagree, len(feats_numeric))} percent)", feats_numeric, ds),
        "- " + stated(f"Simple or medium features with an estimate over {LINE_HOURS} hours: {sm_over} of {len(sm_feats)} simple and medium features; the largest estimate of a simple or medium feature is {plain(max_sm) if max_sm is not None else 'none'} hours", sm_feats, ds), "",
        f"Two-sided tables at the {LINE_HOURS}-hour line, estimate side against measured side (the union of active hours at each idle threshold).", "",
        "- " + stated(f"Features with authoritative active hours: {len(feature_complete)} of {len(feats)} features", feats, ds), "",
        *two_blocks,
        "- " + stated(f"The other {len(feats) - len(feature_complete)} of the {len(feats)} features have no authoritative active hours, so their measured side cannot be filled at any idle threshold "
                      "and they are not in the two-sided tables above", feats, ds), "",
        *(["- " + stated(f"The features with authoritative active hours, one row each: {len(feature_complete)}", feature_complete, ds), "",
           f"Source: `{ds}`, the features with authoritative active hours.", "", *feature_active, ""] if feature_complete else []),
        "Estimate side against elapsed hours, for the features that have both numbers (elapsed hours are an upper bound):", "", *elapsed_blocks,
    ])

    # comparison with the quoted figures
    requirements = (repo_root / REQUIREMENTS).read_text(encoding="utf-8")
    rows = []
    q = lambda needle: quoted_numbers(requirements, needle)  # noqa: E731

    def add(key, name, quoted, new, population, source, note="", verdict=None):
        """One comparison line; ``population`` is the list the figure counts or takes a share of (n is its length).

        The verdict is yes or no by exact text unless the caller names another.
        """
        if verdict is None:
            verdict = "not comparable" if str(quoted) == "-" else "yes" if str(quoted) == str(new) else "no"
        rows.append([key, name, quoted, new, verdict, *n_of(population), source, note])
        return verdict

    def not_recounted(key, what, reason):
        rows.append([key, what, "-", "-", "not recounted", "-", "-", "-", reason])

    raw_issues = acquire.load_pages(raw, "issues")
    closed = [i for i in raw_issues if "pull_request" not in i and i["state"] == "closed"]
    reasons = Counter(i["state_reason"] for i in closed)
    types = Counter((i.get("type") or {}).get("name") for i in closed)
    a = q("191 closed issues: 109 completed, 81 not planned, 1 duplicate")
    new = [len(closed), reasons["completed"], reasons["not_planned"], reasons["duplicate"]]
    for name, qv, nv in zip(("closed issues", "completed", "not planned", "duplicate"), a, new):
        add("E-1", name, plain(qv), nv, closed, src_issues)
    b = q("45 Feature, 13 Bug, 3 Task, 3 Test, 127 with no type; 64 carry a type")
    typed = len(closed) - types[None]
    for name, qv, nv in zip(("Feature", "Bug", "Task", "Test", "no type", "carry a type"), b,
                            (types["Feature"], types["Bug"], types["Task"], types["Test"], types[None], typed)):
        add("E-1", f"issue type {name}", plain(qv), nv, closed, src_issues)
    e2 = q("set on 73 closed issues, 46 of them completed")
    stored = [i for i in closed if any(v.get("issue_field_name") == "Complexity" for v in (i.get("issue_field_values") or []))]
    add("E-2", "closed issues with the Complexity field set (stored value, any time)", plain(e2[0]), len(stored), closed, src_issues,
        "the dataset keeps the create-time value only when the timeline proves it")
    add("E-2", "of them completed", plain(e2[1]), sum(i["state_reason"] == "completed" for i in stored), stored, src_issues)
    proven = sum(r["create_time_complexity"] is not None for r in recs)
    add("E-2", "completed claims whose create-time field is proven by the timeline", "-", proven, recs, ds, "no quoted figure of this kind")
    e3 = q("87 issues carry a claim comment")
    index = load_json(raw / "index" / "index.json")
    add("E-3", "closed issues carrying a claim comment", plain(e3[0]), len(index["claimed_issues"]), closed, src_index,
        "the quoted count is over issues of every state; open issues are not in the raw pages", verdict="not comparable")
    claim_times = sorted(c["created_at"] for c in acquire.load_pages(raw, "comments") if acquire.MARKER in (c.get("body") or ""))
    first_claim = claim_times[0][:10]
    needle3 = "the first is dated 2026-11-04"
    if needle3 not in requirements:
        raise ValueError("quoted first claim date not found")
    add("E-3", "date of the first claim comment", "2026-11-04", first_claim, claim_times, src_comments)
    word_counts = Counter(word_of(r) for r in recs)
    e4_first = q("24 complex, 19 medium, 8 simple")
    e4_total = q("51 claimed issues closed as completed")
    add("E-4", "completed claims (population)", plain(e4_total[0]), len(recs), recs, ds, "claims closed after the quoted count are included")
    for name, qv in zip(("complex", "medium", "simple"), e4_first):
        add("E-4", f"first claim comment says {name}", plain(qv), word_counts[name], recs, ds)
    if "One claim comment in 51 was edited" not in requirements:
        raise ValueError("quoted edited-claim phrase not found")
    add("E-4", "claim comments edited (the quote says one)", "1", edited, recs, ds)
    e5a = q("equals the scout's in 23 (only #512 differs)")
    e5b = q("14 of the 24 are throwaway live checks")
    e5c = q("on the 10 real claims it is 9 of 10")
    add("E-5", "claims where both files parse", plain(q("In the 24 local claims where both files parse")[0]), scout_data["pairs"], pairs, src_scout_both)
    add("E-5", "summary equals scout", plain(e5a[0]), scout_data["equal"], pairs, src_scout_both)
    add("E-5", "issues where they differ", plain(e5a[1]), ", ".join(str(i) for i in scout_data["differ_issues"]) or "none", pairs, src_scout_both)
    add("E-5", "throwaway live checks", plain(e5b[0]), scout_data["throwaway"], pairs, src_scout_both)
    add("E-5", "other claims", plain(e5c[0]), scout_data["real"], pairs, src_scout_both)
    add("E-5", "other claims where summary equals scout", plain(e5c[1]), scout_data["real_equal"], groups["other claims"], src_scout_both)
    e6 = q("Of the 24 completed claims labelled complex, 5 carry estimates of 16 hours or less: #390 10, #512 12, #571 3, #638 14, #826 12")
    complex_recs = [r for r in recs if word_of(r) == "complex"]
    low = [r for r in complex_recs if r["claim_estimate_hours"] is not None and seconds_of(r["claim_estimate_hours"]) <= LINE_HOURS * 3600]
    add("E-6", "completed claims recorded complex", plain(e6[0]), len(complex_recs), recs, ds)
    add("E-6", f"of them with an estimate at or under {LINE_HOURS} hours", plain(e6[1]), len(low), complex_recs, ds)
    quoted_pairs = {int(e6[i]): Decimal(e6[i + 1]) for i in range(3, len(e6), 2)}
    new_pairs = {r["issue_number"]: Decimal(r["claim_estimate_hours"]) for r in low}
    add("E-6", "issue and hours of those claims", ", ".join(f"{k} {plain(v)}" for k, v in sorted(quoted_pairs.items())),
        ", ".join(f"{k} {plain(v)}" for k, v in sorted(new_pairs.items())), low, ds)
    cts = [r for r in recs if r["create_time_complexity"] is not None]
    e7 = q("Of 30 completed claims that also carry the create-time field, 8 disagree with the claim, and 7 of those 8 are rated higher at claim. #504 and #764 had the field Simple and the claim complex at 18 hours; they closed 4.3 and 1.8 wall-clock hours after the claim")
    order = {w: i for i, w in enumerate(WORDS)}
    stored_by_issue = {i["number"]: next((v["single_select_option"]["name"].lower() for v in i.get("issue_field_values") or []
                                          if v.get("issue_field_name") == "Complexity"), None) for i in closed}
    with_stored = [r for r in recs if stored_by_issue.get(r["issue_number"])]
    dis_stored = [r for r in with_stored if stored_by_issue[r["issue_number"]] != word_of(r)]
    hi_stored = [r for r in dis_stored if order.get(word_of(r), -1) > order.get(stored_by_issue[r["issue_number"]], -1)]
    dis_proven = [r for r in cts if r["create_time_complexity"] != word_of(r)]
    hi_proven = [r for r in dis_proven if order.get(word_of(r), -1) > order.get(r["create_time_complexity"], -1)]
    add("E-7", "completed claims that carry the field (stored value, any time)", plain(e7[0]), len(with_stored), with_stored, src_issues)
    add("E-7", "field and claim disagree", plain(e7[1]), len(dis_stored), with_stored, src_issues)
    add("E-7", "of those, claim rated higher", plain(e7[2]), len(hi_stored), dis_stored, src_issues)
    add("E-7", "same, with the field proven at create by the timeline: carry the field", "-", len(cts), cts, ds, "stricter definition")
    add("E-7", "same, proven: disagree", "-", len(dis_proven), cts, ds, "stricter definition")
    add("E-7", "same, proven: of those, claim rated higher", "-", len(hi_proven), dis_proven, ds, "stricter definition")
    for number, new_hours in ((int(e7[4]), e7[7]), (int(e7[5]), e7[8])):
        r = by_issue.get(number)
        got = "not in the dataset" if r is None else (one(hours_dec(wall_seconds(r, "close"))) if wall_seconds(r, "close") is not None else "-")
        add("E-7", f"hours from claim to close of the claim for issue {number}", plain(new_hours), got, [r] if r else [], ds)
    e8 = {w: q(n) for w, n in (("simple", "simple 26 claims (0.1-4 h)"), ("medium", "medium 24 (6-16 h)"), ("complex", "complex 35 (3-56 h)"))}
    numeric_by_word = {w: [r for r in recs if word_of(r) == w and r["claim_estimate_hours"] is not None] for w in WORDS}
    for w in WORDS:
        st = tb.stats([Decimal(r["claim_estimate_hours"]) for r in numeric_by_word[w]])
        qv = e8[w]
        add("E-8", f"{w}: claims; smallest to largest estimate (hours)",
            f"{plain(qv[0])}; {plain(qv[1])} to {plain(qv[2])}", f"{st['n']}; {plain(st['min'])} to {plain(st['max'])}", numeric_by_word[w], ds,
            "the quote counts every claim, open issues included; this counts completed claims", verdict="not comparable")
    e8b = q("No simple or medium completed claim was estimated above 12 hours")
    sm = numeric_by_word["simple"] + numeric_by_word["medium"]
    add("E-8", "completed simple or medium claims with an estimate above 12 hours", "0", sum(Decimal(r["claim_estimate_hours"]) > e8b[0] for r in sm), sm, ds)
    e9 = q("The 18 medium estimates take only the values 6, 8 and 12, and 10 of them are exactly 8")
    med_recs = numeric_by_word["medium"]
    med = Counter(Decimal(r["claim_estimate_hours"]).normalize() for r in med_recs)
    add("E-9", "medium estimates (n)", plain(e9[0]), len(med_recs), med_recs, ds)
    add("E-9", "distinct medium values", ", ".join(plain(x) for x in e9[1:4]), ", ".join(plain(v) for v in sorted(med)), med_recs, ds)
    add("E-9", "medium estimates that are exactly 8", plain(e9[4]), med[Decimal(8)], med_recs, ds)
    e10 = q("28 of 51 completed claims estimated more hours than passed between claim comment and close (complex 14 of 24, medium 10 of 18, simple 4 of 9)")
    cl = exceed["close"]
    close_by_word = {w: [r for r in close_window if word_of(r) == w] for w in WORDS}
    add("E-10", "estimate above claim-to-close time, all", f"{plain(e10[0])} of {plain(e10[1])}", ofn(cl["all"]["above"], cl["all"]["n"]), close_window, ds)
    for i, w in enumerate(("complex", "medium", "simple")):
        add("E-10", f"same, recorded {w}", f"{plain(e10[2 + 2 * i])} of {plain(e10[3 + 2 * i])}", ofn(cl[w]["above"], cl[w]["n"]), close_by_word[w], ds)
    e10b = q("With the last linked merge as the end: 28 of 46")
    mg = exceed["merge"]
    add("E-10", "same, claim to last linked merge", f"{plain(e10b[0])} of {plain(e10b[1])}", ofn(mg["all"]["above"], mg["all"]["n"]), window_population(recs, "merge"), ds)
    e10c = q("15 of 51 exceed twice the window")
    add("E-10", "estimate above twice the claim-to-close time", f"{plain(e10c[0])} of {plain(e10c[1])}", ofn(cl["all"]["twice"], cl["all"]["n"]), close_window, ds)
    if "Without two scratch probes (#452, #365): 26 of 49" not in requirements:
        raise ValueError("quoted scratch-probe phrase not found")
    rows.append(["E-10", "the count without two scratch probes", "-", "-", "not recounted", "-", "-", "-",
                 "the probes are named by hand in the quote; no rule here selects them"])
    e11 = {w: q(n) for w, n in (("complex", "complex median 16.2 h (p25 8.7, p75 43.8, max 373.1, n 24)"),
                                ("medium", "medium 8.0 h (p25 3.9, p75 13.6, n 18)"), ("simple", "simple 2.0 h (p25 0.6, p75 10.5, n 9)"))}
    for w in ("complex", "medium", "simple"):
        members = close_by_word[w]
        st = tb.stats([hours_dec(wall_seconds(r, "close")) for r in members])
        qv = e11[w]
        quoted_text = f"p50 {one(qv[0])}, p25 {one(qv[1])}, p75 {one(qv[2])}" + (f", max {one(qv[3])}" if w == "complex" else "") + f", n {plain(qv[-1])}"
        new_text = f"p50 {one(st['p50'])}, p25 {one(st['p25'])}, p75 {one(st['p75'])}" + (f", max {one(st['max'])}" if w == "complex" else "") + f", n {st['n']}"
        add("E-11", f"claim-to-close hours, {w}", quoted_text, new_text, members, ds)
    e11b = q("#346 and #394 closed two seconds apart, ten days after their claims")
    lag = [r for r in recs if r["issue_number"] in (int(e11b[0]), int(e11b[1]))]
    gap = abs(int((records.ts(lag[0]["closed_at"]) - records.ts(lag[1]["closed_at"])).total_seconds())) if len(lag) == 2 else None
    days = sorted(Decimal(wall_seconds(r, "close")) / 86400 for r in lag if wall_seconds(r, "close") is not None)
    add("E-11", "the two issues closed together, long after their claims: seconds apart; days after their claims", "2; 10",
        "-" if gap is None else f"{gap}; {', '.join(one(x) for x in days)}", lag, ds)
    e12 = q("Of the 51 completed claims: 25 have a closing reference, 40 a branch named `issue-<N>`, 24 a closing keyword in the body; 46 have at least one of the three. 46 of the 51 link a merged pull request")
    chan = Counter()
    for r in recs:
        for c in {c for p in r["merged_prs"] for c in p["link_channel"]}:
            chan[c] += 1
    linked = [r for r in recs if r["merged_prs"]]
    for name, key, qv in (("closing reference", "closing_reference", e12[1]), ("branch named for the issue", "branch", e12[2]), ("closing keyword in the body", "closing_keyword", e12[3])):
        add("E-12", f"claims linked through a {name}", plain(qv), chan[key], recs, ds)
    add("E-12", "claims linked by at least one channel", plain(e12[4]), len(linked), recs, ds)
    add("E-12", "merged pull requests listed in the raw index", plain(q("567 merged pull requests since")[0]), index["merged_pull_requests_listed"], index["pull_requests"], src_index,
        "the quote counts since a date the raw index does not state")
    e13a = q("130 session transcripts on this host")
    coverage_path = root / "local" / input_snapshot / "transcript-coverage.json"
    interval_path = root / "local" / input_snapshot / "transcript-intervals.jsonl"
    coverage_src = f"local/{input_snapshot}/transcript-coverage.json (never committed)"
    # the coverage counts are used only when the interval file they belong to is the one the manifest hashed
    coverage = (json.loads(coverage_path.read_text(encoding="utf-8")) if coverage_path.is_file() and interval_path.is_file()
                and build_dataset.file_hash(interval_path) == manifest["transcript_interval_sha256"] else None)
    if coverage is not None:  # the coverage file stores counts only, so the lists below are stand-ins of that length
        files = counted(coverage["transcript_files"], "transcript file")
        add("E-13", "session transcript files on this host (the quote counts by modification time)", plain(e13a[0]), len(files), files, coverage_src,
            "different counting method; not reconciled")
        add("E-13", "issues with at least one attributed session (quote: attribution unverified)", "-", coverage["issues_with_attributed_sessions"],
            counted(coverage["issues_with_attributed_sessions"], "issue"), coverage_src, "")
    e13b = q("29 of the 51 completed claims were claimed on or after that date")
    after = sum(r["claim_created_at"] >= "2026-11-16" for r in recs)
    add("E-13", "claims made on or after the quoted oldest transcript date", plain(e13b[0]), after, recs, ds)
    e14 = q("25 `.dev/issues/*/issue-summary.md` files in this checkout by one count, 24 past summaries by another")
    add("E-14", "summary files in this checkout", f"{plain(e14[0])} or {plain(e14[1])}", len(summaries), summaries, src_summary,
        "the quoted counts differ from each other; the new count equals one of them" if len(summaries) in e14 else "the quoted counts differ from each other",
        verdict="same finding" if len(summaries) in e14 else "no")
    e16 = q("every one of the 46 linked completed claims counts 2 or more top folders; with `.dev/` and `.claude/` excluded, 41 of 46 still do")
    paths_of = lambda r: sorted({p for pr in r["merged_prs"] for p in pr["changed_paths"]})  # noqa: E731
    two_all = sum(len({top_folder(p) for p in paths_of(r)}) >= 2 for r in linked)
    two_ex = sum(len({top_folder(p) for p in paths_of(r)} - {".dev", ".claude"}) >= 2 for r in linked)
    add("E-16", "linked claims (population)", plain(e16[0]), len(linked), linked, ds)
    add("E-16", "claims with two or more top folders, all paths", f"{plain(e16[0])} of {plain(e16[0])}", ofn(two_all, len(linked)), linked, ds,
        "every linked claim in both counts", verdict="same finding" if two_all == len(linked) else "no")
    add("E-16", "same, `.dev/` and `.claude/` excluded", f"{plain(e16[2])} of {plain(e16[0])}", ofn(two_ex, len(linked)), linked, ds)
    e17 = q("`.dev/` paths appear in 41 of 46 linked claims and make up 6826 of 7603 merged paths")
    dev_claims = sum(any(p.startswith(".dev/") for p in paths_of(r)) for r in linked)
    all_paths = [p for r in linked for p in paths_of(r)]
    dev_paths = sum(p.startswith(".dev/") for p in all_paths)
    add("E-17", "linked claims with a `.dev/` path", f"{plain(e17[0])} of {plain(e17[1])}", ofn(dev_claims, len(linked)), linked, ds)
    add("E-17", "`.dev/` paths of all merged paths (paths counted once per claim)", f"{plain(e17[2])} of {plain(e17[3])}", ofn(dev_paths, len(all_paths)), all_paths, ds,
        "the quote does not say how paths of shared pull requests are counted")
    e18 = q("Completed complex claims that map to one entry under the lenient proxy: #315, #361, #390, #450, #606, #838")
    one_entry = sorted(r["issue_number"] for r in recs if word_of(r) == "complex" and r["subsystems"]["entry_count"] == 1)
    add("E-18", "completed complex claims that map to one entry (draft registry, not the quoted proxy)", ", ".join(plain(x) for x in e18),
        ", ".join(str(x) for x in one_entry), complex_recs, ds, "a different registry")
    e19 = q("17 of 58 linked pull requests return 100 or more files")
    e19b = q("the largest pull request has 2831 files")
    prs = {pr["number"]: len(pr["changed_paths"]) for r in recs for pr in r["merged_prs"]}
    big = sum(v >= 100 for v in prs.values())
    add("E-19", "linked pull requests with 100 or more acquired paths", f"{plain(e19[0])} of {plain(e19[1])}", ofn(big, len(prs)), prs, ds)
    add("E-19", "most paths of one pull request", plain(e19b[0]), max(prs.values()), prs, ds)
    truncated = len({p["number"] for r in recs for p in r["subsystems"]["prs"] if p["files_truncated"]})
    add("E-19", "linked pull requests flagged as truncated", "-", truncated, prs, ds, "no quoted figure of this kind")
    summands = [4.4, 5.7, 5.3, 0.6]
    add("E-23", "binary floating point sum of 4.4, 5.7, 5.3 and 0.6", "16.000000000000004", repr(sum(summands)), summands, ".dev/estimation/tools/findings_figures.py")
    not_recounted("E-12", "merged pull requests that carry a closing-issue reference", "needs GitHub's own link records; this step runs no GitHub call")
    not_recounted("E-15", "counts of tracked files under three folders", "repository file counts, not claim-time figures")
    not_recounted("E-20", "edit history of one issue", "read through GitHub; this step runs no GitHub call")
    not_recounted("E-21", "readers of the hours line in code", "a code search, not a dataset figure")
    not_recounted("E-22", "size labels of the repository", "the repository label list is not in the raw pages, which hold closed issues only")
    not_recounted("E-24", "subagent documentation", "a web page of another product; this step has no network")
    not_recounted("E-25", "a review comment on one open issue", "open issues are not in the raw pages")
    not_recounted("E-26", "files that restate the launch rule", "a text search of files, not a dataset figure")
    text["quoted_table"] = "\n".join([
        "Source: the Source column of the table; n is the number of records the new figure counts or takes a share of.", "",
        *table_lines(["Quoted figure", "What", "Quoted value", "New value", "Matches", "n of the new figure", thin_header("n of the new figure"), "Source", "Note"], rows)])
    matches = Counter(r[4] for r in rows)
    text["quoted_summary"] = stated(f"{len(rows)} lines were listed: {matches['yes']} match, {matches['same finding']} give the same finding on a larger population, "
                               f"{matches['no']} differ, {matches['not comparable']} have no like-for-like quoted counterpart and {matches['not recounted']} could not be recounted",
                               rows, f"{REQUIREMENTS} (the quoted figures) and the comparison table below") + (
        " The new value of each line comes from the file named in the Source column; the quoted values are read from the third section of "
        f"`{REQUIREMENTS}` (each phrase is searched in that file before it is used).")
    text["quoted_population"] = (stated(f"The recount covers {len(recs)} completed claims; the quoted figures count the claims known on the day they were written", recs, ds)
                                 + f" The raw pages were captured on {manifest['raw_data_captured']}.")
    closed_late = sum(i["closed_at"][:10] > "2026-11-28" for i in closed)
    text["quoted_late"] = stated(f"{closed_late} of the {len(closed)} closed issues were closed after the day of the quoted counts (2026-11-28)", closed, src_issues)

    # how projected time varies with complexity
    class_row_list = class_rows(table, floors)
    check_class_rows(class_row_list, report_text)  # the figures and ratios must equal the stored report, row by row
    class_source = (f"Source: `{tr}`, section \"{CLASS_SECTION}\" (the figures and ratios), and `{tj}` (the n behind each thin status), "
                    "class table under the heading above.")
    sample_lines = trim(section_of(report_text, "Sample sizes and thin classes"))
    measures = (("active hours (complete coverage)", lambda c: c["by_threshold"][0]["active_hours"]["n"]),
                ("elapsed hours at merge", lambda c: c["elapsed_merge_hours"]["n"]),
                ("elapsed hours at close", lambda c: c["elapsed_close_hours"]["n"]))
    few_rows = [[tb.family_label(fam), tb.label(c), name, m(c), status(m(c), floors)]
                for fam in table["families"] for name, m in measures for c in fam["classes"] if m(c) <= tb.N_ONLY]
    categories = ["n only", *("thin at " + ", ".join(str(f) for f in floors[i:]) for i in range(len(floors))), "not thin"]
    ratio_rows = []
    for fam in table["families"]:
        by_figure = {}
        for r in fam["ratios"]:
            by_figure.setdefault((r["figure"], r["idle_seconds"]), []).append(r)
        for (figure, idle), members in by_figure.items():
            tally = Counter(tb.flag(min(r["n"], r["n_lower"]), floors) for r in members)
            ratio_rows.append([tb.family_label(fam), tb.figure_label(figure, idle), *n_of(members)[:1], *(tally[c] for c in categories), n_of(members)[1]])
    text["ratio_summary"] = "\n".join([
        f"Source: `{tj}` (field `ratios` of each class key), summarised by thin status.", "",
        *table_lines(["Class key", "Figure", "n step ratios", *(f"Count {c}" for c in categories), thin_header("n step ratios")], ratio_rows)])
    text["n_only"] = str(tb.N_ONLY)
    text["complexity_table"] = class_tables_text(class_row_list, thin_header, class_source)
    text["complexity_few"] = "\n".join([
        f"Source: `{tj}`, the n of each class and measure.", "",
        *table_lines(["Class key", "Class", "Measure", "n", thin_header("n")], few_rows)]) if few_rows else "No class has so few records."
    text["complexity_source"] = (f"Source: `{tr}`, section \"{CLASS_SECTION}\", and `{tj}`, which is computed from `{ds}`. "
                                 "The class tables below are built from `table.json`, and the generator fails if the n, p50, p75, lower class, n of lower class or ratio "
                                 "of any row differs from the same row of `table-report.md`, so the figures and ratios equal the report. "
                                 f"Each row has three thin statuses at the floors {ftext}, each computed from the n beside it: the status of n (the class) covers the p50 and the p75, "
                                 "the status of n of lower class covers that n, and the status of n of ratio, the smaller of the two n, covers the ratio. "
                                 "A ratio is thin at a floor when the smaller of its two n is below it.")

    # overhead
    pool = pooled_overhead(complete, thresholds)
    pool_rows = []
    for p in pool:
        s = p["sums"]
        row = [p["idle_seconds"], *n_of(complete)[:1], hours_text(s["active"])]
        row += [f"{hours_text(s[c])} ({pct(s[c], s['active'])} percent)" for c in COMPONENTS]
        row += [f"{hours_text(s['overhead'])} ({pct(s['overhead'], s['active'])} percent)", f"{hours_text(s['other_idle'])} ({pct(s['other_idle'], s['active'])} percent)", n_of(complete)[1]]
        pool_rows.append(row)
    dominant = []
    for p in pool:
        s = p["sums"]
        name = max(COMPONENTS, key=lambda c: s[c])
        dominant.append(f"idle {p['idle_seconds']} s: {name.replace('_', ' ')} ({pct(s[name], s['active'])} percent of active hours)")
    text["overhead_dominant"] = stated("; ".join(dominant), complete, ds)
    text["overhead_population"] = stated(f"the public records whose coverage is complete, which are the sample of every overhead figure: {len(complete)}", complete, ds)
    spread_rows = []
    for p in pool:
        st = p["shares"]
        sharing = [r for r in complete if active_time.to_seconds(tb.entry(r["active_hours_by_threshold"], p["idle_seconds"])["union_hours"])]
        if len(sharing) != p["n_shares"]:
            raise ValueError("the list of records with active hours above zero and its count disagree")
        spread_rows.append([p["idle_seconds"], *n_of(sharing)[:1], *tb.cells(st), p["above_active"], p["interruption_largest"], n_of(sharing)[1]])
    overhead_class_rows = []
    for fam in table["families"]:
        for c in fam["classes"]:
            for e in c["by_threshold"]:
                if e["active_hours"]["n"] == 0:
                    continue
                n_class = e["active_hours"]["n"]

                def cell(comp, e=e, n_class=n_class):
                    hrs, shr = e[f"{comp}_hours"], e[f"{comp}_share"]
                    return "n only" if n_class <= tb.N_ONLY or shr["n"] <= tb.N_ONLY else f"{tb.fmt(hrs['p50'])} ({tb.fmt(shr['p50'])})"

                overhead_class_rows.append([tb.family_label(fam), tb.label(c), e["idle_seconds"], n_class, *(cell(comp) for comp in COMPONENTS), status(n_class, floors)])
    checked, null_span = span_split(recs)
    ident = identity_check(recs, thresholds)
    if (len(checked), len(null_span)) != (ident["checked"], ident["null_span"]):
        raise ValueError("the identity check lists and counts disagree")
    allow = table["allowance_illustration"]
    if allow["n"] != len(complete):
        raise ValueError("the allowance illustration and the complete-coverage records disagree")
    allow_value = (f"{allow['text']} (at idle {allow['idle_seconds']} s)" if "text" in allow else
                   f"At idle {allow['idle_seconds']} s, over the records with complete coverage, the medians of the share of active hours are, rounded by the rule stored in policy.json: "
                   + ", ".join(f"{k.replace('_', ' ')} {v} percent" for k, v in allow["percent"].items()) + ". This is computed, not chosen")
    text["overhead_pooled"] = "\n".join([
        f"Source: `{tj}` and `{ds}`, pooled over the public records with complete coverage.", "",
        *table_lines(["Idle seconds", "n records", "Active hours (sum)", "Human wait (share of active)", "Interruption (share of active)", "Downtime (share of active)",
                      "Overhead (share of active)", "Other idle time, not overhead (share of active)", thin_header("n records")], pool_rows)])
    text["overhead_spread"] = "\n".join([
        f"Source: `{ds}`, one share per public record with complete coverage and active hours above zero.", "",
        *table_lines(["Idle seconds", "n with active hours above zero", "p25", "p50", "p75", "min", "max", "Records with overhead above active hours",
                      "Records where interruption is the largest component", thin_header("n with active hours above zero")], spread_rows)])
    text["overhead_class"] = "\n".join([
        f"Source: `{tj}`, over the records with complete coverage.", "",
        *table_lines(["Class key", "Class", "Idle seconds", "n records", "Human wait: p50 hours (p50 share of active hours)",
                      "Interruption: p50 hours (p50 share)", "Downtime: p50 hours (p50 share)", thin_header("n records")], overhead_class_rows)])
    text["overhead_allowance"] = stated(allow_value, complete, tj)
    identity_lines = [
        f"Computed from `{ds}`: for each public record whose `event_span_hours` is not null, the span is compared with active hours plus the four bucket fields (human wait, interruption, downtime, other idle) at each idle threshold, in whole seconds (`to_seconds`).", "",
        "- " + stated(f"Records checked, which have a stored `event_span_hours`: {len(checked)}", checked, ds),
        "- " + stated(f"Records with a null `event_span_hours`, not checked: {len(null_span)}", null_span, ds),
        "- " + stated(f"Records with at least one failure, among the records checked: {ident['failed_records']} of {len(checked)}", checked, ds), "",
        f"Source: `{ds}`, the records checked above.", "",
        *table_lines(["Idle seconds", "n records checked", "Records where the sum differs from the span", thin_header("n records checked")],
                     [[t, v["checked"], v["failed"], status(v["checked"], floors)] for t, v in ident["per_threshold"].items()]),
    ]
    if local_recs:
        l_checked, l_null = span_split(local_recs)
        l_ident = identity_check(local_recs, thresholds)
        identity_lines += ["",
                           "- " + stated(f"Non-public repositories, counts only: records checked: {len(l_checked)}", l_checked, local_src),
                           "- " + stated(f"Non-public repositories, counts only: records with a null `event_span_hours`, not checked: {len(l_null)}", l_null, local_src),
                           "- " + stated(f"Non-public repositories, counts only: records with at least one failure, among the records checked: {l_ident['failed_records']} of {len(l_checked)}", l_checked, local_src)]
    text["identity"] = "\n".join(identity_lines)
    text["overhead_source"] = (f"Source: `{tj}` and `{tr}` (section \"Overhead on top of working time\"), computed from `{ds}`. "
                               f"The interruption bound used by the split is {bound} seconds, an illustration of owner value A-4.")

    # sources, thin classes, owner values
    survey_text = (root / "evidence" / "source-survey.md").read_text(encoding="utf-8")
    unver = [ln for ln in section_of(survey_text, "UNVERIFIED sources") if ln.startswith("- **")]
    unver_titles = [re.match(r"- \*\*(.+?)\*\*", ln).group(1) for ln in unver]
    survey_lines = survey_text.splitlines()
    cov_start = next(i for i, ln in enumerate(survey_lines) if ln.startswith("| Source |"))
    cov_table = []
    for ln in survey_lines[cov_start:]:
        if not ln.startswith("|"):
            break
        cov_table.append(ln)
    registry_text = (root / "evidence" / "registry-per-claim.md").read_text(encoding="utf-8")
    label_heading = "Source of the security and data-migration flag (UNVERIFIED)"
    if label_heading not in registry_text:
        raise ValueError("registry-per-claim.md lost the UNVERIFIED label heading")
    text["unverified_sources"] = "\n".join(unverified_bullet(t, non_public, local_src, survey_file, floors) for t in unver_titles)
    text["unverified_registry"] = f"`evidence/registry-per-claim.md`, section \"{label_heading}\"."
    text["source_coverage"] = survey_coverage_text(cov_table, recs, non_public, local_src, survey_file, floors)
    text["thin_classes"] = "\n".join(thin_class_lines(sample_lines, floors, ftext, tr))
    used_by = {
        "idle_thresholds_seconds": "active hours, the overhead split, the two-sided table at the line, the identity check",
        "clock_end": "elapsed hours at merge and at close, and the windows of the wall-clock bound",
        "range_quantiles": "the p25, p50 and p75 columns of every class table",
        "sample_floor": "every thin status",
        "simple_medium_band_hours": "no figure here",
        "acquisition_retry_bound": "no figure here",
        "interruption_bound_seconds": "the split of the time over the idle threshold into interruption and human wait",
        "standard_allowance": "the computed illustration of the allowance",
        "acceptance_margin": "no figure here (no illustration exists)",
        "confusion_cap": "no figure here (no illustration exists)",
        "minimum_evaluable_coverage": "no figure here (no illustration exists)",
    }
    owner = []
    for key, val in policy.items():
        if isinstance(val, dict) and val.get("owner_value"):
            ill = val.get("illustration")
            owner.append([val["id"], key, "none chosen" if ill is None else json.dumps(ill), used_by.get(key, "not classified")])
    if "O-10" not in requirements:
        raise ValueError("the cutoff decision O-10 is not named in the requirements")
    owner.append(["O-10", "the cutoff of the launch rule (not in policy.json)", f"{LINE_HOURS} hours is today's rule, shown as a fact, not proposed", "the two-sided table at the line"])
    text["owner_values"] = "\n".join(table_lines(["Owner value", POLICY_TABLE_HEADER, "Illustration shown", "Figures that depend on it"], owner))
    meta = {"snapshot_id": snapshot, "extractor": "findings_figures-2", "dataset": ds, "table": tj, "report": tr,
            "floors": floors, "thresholds": thresholds, "line_hours": LINE_HOURS, "interruption_bound_seconds": bound, "n_only": tb.N_ONLY,
            "records_public": len(recs), "records_non_public": len(non_public)}
    return {"meta": meta, "text": text}


def manifest_non_public(manifest):
    return sum(r["included"] for r in manifest["repositories"] if r["visibility"] != "public")


def tb_counts(table):
    return table["counts"]


def hours_text(seconds):
    return tb.fmt(hours_dec(seconds))


# ---- render and check ----

def render(figures, template_text):
    text = figures["text"]
    missing = sorted(set(PLACEHOLDER.findall(template_text)) - set(text))
    if missing:
        raise ValueError(f"placeholders without a figure: {missing}")
    body = PLACEHOLDER.sub(lambda m: text[m.group(1)], template_text)
    body = "\n".join(ln.rstrip() for ln in body.splitlines())
    return re.sub(r"\n{3,}", "\n\n", body).rstrip("\n") + "\n"


def number_tokens(text):
    return set(NUMBER.findall(text))


def strings_of(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from strings_of(k)
            yield from strings_of(v)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            yield from strings_of(v)
    elif isinstance(obj, (int, Decimal)) and not isinstance(obj, bool):
        yield str(obj)


def outside_fences(text):
    keep, fenced = [], False
    for ln in text.splitlines():
        if ln.startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            keep.append(ln)
    return "\n".join(keep)


def policy_patterns(meta):
    """Phrases whose numbers are policy parameters, not figures: the floors, the idle thresholds, the interruption bound,
    the 16-hour line and the n-only cutoff, each recognised only in its own phrase and only with the values stored in the meta."""
    def alt(values):
        return "(?:" + "|".join(sorted({str(v) for v in values}, key=lambda s: (-len(s), s))) + ")"

    def many(a):
        return rf"{a}(?:(?:, and |, | and ){a})*"

    floors = alt(meta["floors"])
    idle = alt([*meta.get("thresholds", []), meta.get("interruption_bound_seconds", 7200)])
    return [re.compile(rf"\bfloors?(?: are)? {many(floors)}\b", re.I), re.compile(rf"\bthin at(?: floor)? {many(floors)}\b", re.I),
            re.compile(rf"\bidle {idle} s\b", re.I), re.compile(rf"\b{many(idle)} seconds\b"),
            re.compile(rf"\b{meta.get('line_hours', LINE_HOURS)} hours?\b"), re.compile(rf"\b{meta.get('n_only', tb.N_ONLY)} or less\b")]


def figure_tokens(chunk, patterns):
    """The number tokens of a piece of text that are figures: code spans, dates, times and policy phrases are removed first."""
    s = TIMESTAMP.sub(" ", re.sub(r"`[^`]*`", " ", chunk))
    for p in patterns:
        s = p.sub(" ", s)
    return LINT_NUMBER.findall(s)


def prose_problems(line, number, meta, patterns):
    """A line outside tables: every figure in it must be followed, in the same line, by its own n, source and thin status."""
    problems, pos = [], 0
    for m in ANNOTATION.finditer(line):
        chunk, pos = line[pos:m.start()], m.end()
        n, source, floors_seen, seen = int(m.group(1)), m.group(2), m.group(3), m.group(4)
        if floors_seen != floors_text(meta["floors"]):
            problems.append(f"line {number}: the floors named in the thin status are not the floors of the policy")
        if seen != tb.flag(n, meta["floors"]):
            problems.append(f"line {number}: thin status '{seen}' does not follow from n {n}")
        if not FILE_LIKE.search(source):
            problems.append(f"line {number}: the source '{source}' is not a file")
        for x, y in re.findall(r"(\d+) of (?:the )?(\d+)", re.sub(r"`[^`]*`", " ", chunk)):
            if int(y) != n:
                problems.append(f"line {number}: '{x} of {y}' is followed by n {n}, not n {y}")
    left = figure_tokens(line[pos:], patterns)
    if left:
        problems.append(f"line {number}: figure {left[0]} has no n, source and thin status of its own")
    return problems


THIN_OF = re.compile(r"thin status of (.+?)(?: \(floors [^)]*\))?$")
VALUE_HEADERS = ("p25", "p50", "p75", "min", "max")


def pair_thin_columns(low, n_cols, thin_cols):
    """``{thin column: n column}``. ``Thin status of X`` pairs with the n column whose header is X, else with the only n column
    whose header starts with X; any other Thin column pairs with the only n column of the table. A column that finds no single
    partner is left out."""
    pairs = {}
    for t in thin_cols:
        m = THIN_OF.match(low[t])
        if m:
            exact = [c for c in n_cols if low[c] == m.group(1)]
            candidates = exact or [c for c in n_cols if low[c].startswith(m.group(1))]
        else:
            candidates = n_cols
        if len(candidates) == 1:
            pairs[t] = candidates[0]
    return pairs


def table_problems(lines, first, end, meta, patterns):
    """Rows of a table that hold a figure: the table needs an n column, a Thin status column and a source (a Source column or
    a ``Source:`` line directly before it). Each n column needs its own Thin status column (``Thin status of X`` pairs with the
    n column whose header starts with X; a plain Thin status column pairs with the only n column), and each such row needs a
    whole n, a valid thin status that follows from the n it is paired with ("-" only beside an n of "-") and a file as source.
    A p25, p50, p75, min, max or ratio cell that holds a number must not sit beside the status "n only" of its own n (a ratio
    belongs to the n column headed ``n of ratio`` when there is one, every other value to the first n column). A table headed
    ``Stored as in policy.json`` lists policy values, not figures, and is not checked."""
    header = split_cells(lines[first])
    low = [h.lower() for h in header]
    n_cols = [k for k, h in enumerate(low) if re.match(r"n(\s|$)", h)]
    thin_cols = [k for k, h in enumerate(low) if h.startswith("thin")]
    source_cols = [k for k, h in enumerate(low) if h.startswith("source")]
    before = next((lines[k] for k in range(first - 1, -1, -1) if lines[k].strip()), "")
    qualified = bool(n_cols and thin_cols and (source_cols or before.startswith("Source:")))
    problems = []
    if POLICY_TABLE_HEADER in header:
        return problems
    pairs = pair_thin_columns(low, n_cols, thin_cols) if qualified else {}
    thin_of = {c: t for t, c in pairs.items()}
    if qualified:
        problems += [f"line {first + 1}: the thin status column '{header[t]}' pairs with no single n column" for t in thin_cols if t not in pairs]
        problems += [f"line {first + 1}: the n column '{header[c]}' has no thin status column of its own" for c in n_cols if c not in thin_of]
    value_cols = [k for k, h in enumerate(low) if h in VALUE_HEADERS or h.startswith("ratio")]
    ratio_n = next((c for c in n_cols if low[c].startswith("n of ratio")), None)
    for k in range(first + 2, end):
        cells, number = split_cells(lines[k]), k + 1
        tokens = figure_tokens(" | ".join(cells), patterns)
        if not tokens:
            continue
        if not qualified:
            problems.append(f"line {number}: figure {tokens[0]} in a table row, but the table has no n column, no Thin status column or no source")
            continue
        if len(cells) != len(header):
            problems.append(f"line {number}: the row has {len(cells)} cells, the header {len(header)}")
            continue
        for j, c in enumerate(n_cols):
            if not (cells[c].isdigit() or (j > 0 and cells[c] == "-")):
                problems.append(f"line {number}: the n cell '{cells[c]}' is not a whole number")
        for t in thin_cols:
            beside_dash = t in pairs and cells[pairs[t]] == "-"
            if not (re.fullmatch(STATUS_PATTERN, cells[t]) or (beside_dash and cells[t] == "-")):
                problems.append(f"line {number}: the thin status cell '{cells[t]}' is not a status")
        for c in source_cols:
            if not FILE_LIKE.search(cells[c]):
                problems.append(f"line {number}: the source cell '{cells[c]}' is not a file")
        for t, c in pairs.items():
            if cells[c].isdigit() and cells[t] != tb.flag(int(cells[c]), meta["floors"]):
                problems.append(f"line {number}: thin status '{cells[t]}' does not follow from n {cells[c]}")
            elif cells[c] == "-" and cells[t] != "-":
                problems.append(f"line {number}: thin status '{cells[t]}' sits beside an n of '-'")
        for v in value_cols:
            own = ratio_n if low[v].startswith("ratio") and ratio_n is not None else n_cols[0]
            if re.search(r"\d", cells[v]) and own in thin_of and cells[thin_of[own]] == "n only":
                problems.append(f"line {number}: '{cells[v]}' under '{header[v]}' is printed beside the status 'n only' of its n")
    return problems


def coverage_problems(findings_text, meta):
    """The coverage lint of T12.AC1 over the whole file, outside code fences.

    Headings are skipped. Every other line, and every table row, that holds a number token other than a date, a time, a
    policy parameter (floors, idle thresholds, the interruption bound, the 16-hour line, the n-only cutoff in their own
    phrases) or text in backticks must either carry ``n <k>; source <file>; thin status at the floors ...: <status>`` after
    the figure in the same line (a figure after the last annotation of a line fails), or be a row of a table with an n column,
    a Thin status column and a source. The annotation must name the policy floors, a thin status that follows from its n,
    and a file; an ``x of y`` before it must have y equal to that n. Failing lines are reported by number.
    """
    lines, patterns, problems, fenced, i = findings_text.splitlines(), policy_patterns(meta), [], False, 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            fenced = not fenced
        elif fenced or line.startswith("#"):
            pass
        elif line.startswith("|"):
            end = i
            while end < len(lines) and lines[end].startswith("|"):
                end += 1
            problems += table_problems(lines, i, end, meta, patterns)
            i = end
            continue
        else:
            problems += prose_problems(line, i + 1, meta, patterns)
        i += 1
    return problems


def check(findings_text, figures, template_text=None):
    """Problems found: number tokens of the findings outside fenced blocks that are not in the saved figures, form faults,
    and the lines that fail the coverage lint (``coverage_problems``)."""
    problems = []
    known = set()
    for s in strings_of(figures):
        known |= number_tokens(s)
    for tok in sorted(number_tokens(outside_fences(findings_text)) - known, key=lambda t: (len(t), t)):
        problems.append(f"number not in the figures output: {tok}")
    if template_text is not None:
        stripped = PLACEHOLDER.sub("", template_text)
        for tok in sorted(number_tokens(outside_fences(stripped))):
            problems.append(f"number typed in the template: {tok}")
    if "—" in findings_text:
        problems.append("an em dash")
    if any(ln != ln.rstrip() for ln in findings_text.splitlines()):
        problems.append("trailing spaces")
    if not findings_text.endswith("\n") or findings_text.endswith("\n\n"):
        problems.append("the file does not end with exactly one newline")
    if PLACEHOLDER.search(findings_text):
        problems.append("an unfilled placeholder")
    if len(findings_text.encode("utf-8")) >= 1000 * 1024:
        problems.append("page of 1000 KB or more")
    problems += coverage_problems(findings_text, figures["meta"])
    return problems


def main(argv):
    root = Path(__file__).resolve().parents[1]
    evidence = root / "evidence"
    if len(argv) < 2 or argv[1] not in ("figures", "render", "check"):
        sys.exit("usage: findings_figures.py figures|render|check")
    if argv[1] == "figures":
        figures = compute(root)
        (evidence / FIGURES_FILE).write_text(json.dumps(figures, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"figures of snapshot {figures['meta']['snapshot_id']}: {len(figures['text'])} named values written to evidence/{FIGURES_FILE}")
        return 0
    figures = json.loads((evidence / FIGURES_FILE).read_text(encoding="utf-8"))
    template = (Path(__file__).resolve().parent / TEMPLATE).read_text(encoding="utf-8")
    if argv[1] == "render":
        (evidence / FINDINGS_FILE).write_text(render(figures, template), encoding="utf-8")
        print(f"findings written to evidence/{FINDINGS_FILE}")
        return 0
    problems = check((evidence / FINDINGS_FILE).read_text(encoding="utf-8"), figures, template)
    unused = sorted(set(figures["text"]) - set(PLACEHOLDER.findall(template)))
    print(f"machine check: {len(problems)} problems; {len(unused)} figure values unused by the template" + (f" ({', '.join(unused)})" if unused else ""))
    for p in problems:
        print(f"  {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

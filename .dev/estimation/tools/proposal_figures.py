"""Write ``evidence/proposal.md`` (the proposal for Clay) from the evidence files, and check it.

Run from the repository root (each step prints one line; ``check`` prints every problem it finds):

    uv run python -I .dev/estimation/tools/proposal_figures.py render    # writes evidence/proposal.md
    uv run python -I .dev/estimation/tools/proposal_figures.py check     # machine check of evidence/proposal.md
    uv run python -I .dev/estimation/tools/proposal_figures.py hashes    # prints the SHA-256 of the files the proposal lists

``render`` reads only committed files: ``evidence/findings.md``, ``dataset/<snapshot>/table-report.md`` and
``evidence/baseline-arm0.md`` (the three evidence files every figure of the proposal comes from), ``policy.json`` (the
illustration values and the floors) and, for the listed hashes, the bytes of ``dataset.jsonl``, ``table.json``,
``table-report.md`` and ``manifest.json`` of the snapshot. Every figure is extracted from those files by this script
(a bullet or a table of the evidence is quoted as it stands, and each thin status is recomputed from its n with
``table.flag`` and compared with the one the evidence prints); the prose lives in ``proposal_template.txt``, which holds no
digit outside a label (``O-1``, ``A-5``, ``P1``, ``#772``, ``version: 1``) and takes every figure from a ``{{name}}`` placeholder.

``check`` fails when: the file differs from a fresh render of the evidence; a number of the proposal is not in the three
evidence files or the policy; a figure lacks its n, its source and its thin status (the coverage lint of
``findings_figures.coverage_problems``, the same as for ``findings.md``); a listed SHA-256 differs from the file; the template
holds a digit outside a label; the version line, the snapshot line, an entry for every decision O-1 to O-21 and A-1 to A-6
with its answer lines, or the closing section is missing; or the file holds an em dash or a trailing space.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

try:
    from tools import findings_figures as ff
    from tools import table as tb
except ImportError:  # run as a script
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from tools import findings_figures as ff
    from tools import table as tb

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = "4ee616f7a807"
VERSION = "1"
FINDINGS = "evidence/findings.md"
BASELINE = "evidence/baseline-arm0.md"
TABLE_REPORT = f"dataset/{SNAPSHOT}/table-report.md"
EVIDENCE_FILES = (FINDINGS, TABLE_REPORT, BASELINE)
SNAPSHOT_FILES = ("dataset.jsonl", "table.json", "table-report.md", "manifest.json")
QUOTED_DOCS = (FINDINGS, BASELINE)
TEMPLATE = "proposal_template.txt"
PROPOSAL = "evidence/proposal.md"
STORY_FILE = ".dev/iterations/iteration-3/stories/721.md"
PLACEHOLDER = ff.PLACEHOLDER
OWNER_DECISIONS = [f"O-{k}" for k in range(1, 22)]
ADDED_DECISIONS = [f"A-{k}" for k in range(1, 7)]
ENTRY_LINES = ("- Question:", "- Why it matters:", "- What each answer does:", "- Recommendation:", "- Data from this phase:")
CLASS_FAMILIES = ("issue type plus recorded complexity word", "issue type plus complex or not complex")
WORD_ORDER = {"simple": 0, "medium": 1, "complex": 2}
VERSION_LABEL = re.compile(r"\b[Vv]ersion:? \d+\b")
SHA = re.compile(r"[0-9a-f]{64}")


class ProposalError(Exception):
    """The evidence does not have the shape this script reads; nothing is written."""


# ---- reading markdown ----

def heading_of(line):
    m = re.match(r"(#{1,6}) (.+?)\s*$", line)
    return (len(m.group(1)), m.group(2)) if m else None


class Doc:
    """A markdown file read by heading path, bullet prefix and table header."""

    def __init__(self, text, name):
        self.name, self.lines, self.heads, fenced = name, text.splitlines(), [], False
        for i, ln in enumerate(self.lines):
            if ln.startswith("```"):
                fenced = not fenced
            elif not fenced and heading_of(ln):
                self.heads.append((i, *heading_of(ln)))

    def span(self, *path):
        """``(start, end)`` of the body under the nested headings of ``path`` (each title matched by its first words)."""
        lo, hi, level = 0, len(self.lines), 0
        for title in path:
            hit = next(((k, lv) for k, (i, lv, t) in enumerate(self.heads)
                        if lo <= i < hi and lv > level and t.startswith(title)), None)
            if hit is None:
                raise ProposalError(f"{self.name}: heading '{title}' not found under {path}")
            k, level = hit
            start = self.heads[k][0] + 1
            end = next((i for i, lv, _ in self.heads[k + 1:] if lv <= level), len(self.lines))
            lo, hi = start, min(end, hi)
        return lo, hi

    def bullet(self, *path, prefix):
        """The text of the one bullet (at any depth) of the section that starts with ``prefix``, without its dash."""
        lo, hi = self.span(*path) if path else (0, len(self.lines))
        found = [ln.strip()[2:] for ln in self.lines[lo:hi] if ln.strip().startswith("- " + prefix)]
        if len(found) != 1:
            raise ProposalError(f"{self.name}: {len(found)} bullets start with '{prefix}' under {path}; expected one")
        return found[0]

    def paragraph(self, *path, prefix):
        lo, hi = self.span(*path) if path else (0, len(self.lines))
        found = [ln for ln in self.lines[lo:hi] if ln.startswith(prefix)]
        if len(found) != 1:
            raise ProposalError(f"{self.name}: {len(found)} paragraphs start with '{prefix}' under {path}; expected one")
        return found[0]

    def tables(self, *path):
        """Every table of the section: ``{'source': line before, 'header': cells, 'rows': [cells...], 'start': i}``."""
        lo, hi = self.span(*path) if path else (0, len(self.lines))
        out, i = [], lo
        while i < hi:
            if self.lines[i].startswith("|"):
                end = i
                while end < hi and self.lines[end].startswith("|"):
                    end += 1
                before = next((self.lines[k] for k in range(i - 1, lo - 1, -1) if self.lines[k].strip()), "")
                out.append({"source": before if before.startswith("Source:") else None, "header": ff.split_cells(self.lines[i]),
                            "rows": [ff.split_cells(ln) for ln in self.lines[i + 2:end]], "start": i})
                i = end
            else:
                i += 1
        return out

    def table(self, *path, header):
        """The one table of the section whose header starts with the cells of ``header``."""
        hit = [t for t in self.tables(*path) if t["header"][:len(header)] == list(header)]
        if len(hit) != 1:
            raise ProposalError(f"{self.name}: {len(hit)} tables start with {header} under {path}; expected one")
        return hit[0]


def table_text(tbl, rows=None, source=True):
    """A table quoted as it stands in the evidence, with the ``Source:`` line before it."""
    lines = ([tbl["source"], ""] if source and tbl["source"] else []) + tb.md(tbl["header"], tbl["rows"] if rows is None else rows)
    return "\n".join(lines)


def nested(text):
    """A bullet of the evidence as a nested bullet of the proposal."""
    return "  - " + text


# ---- number handling ----

def n_of(cell):
    return int(cell) if re.fullmatch(r"\d+", cell) else None


def status_column(tbl, n_header, thin_header, floors):
    """Check, for each row of a quoted table, that the thin status printed by the evidence follows from its n."""
    h = tbl["header"]
    if n_header not in h or thin_header not in h:
        raise ProposalError(f"table lacks {n_header!r} or {thin_header!r}: {h}")
    i, j = h.index(n_header), h.index(thin_header)
    for row in tbl["rows"]:
        if n_of(row[i]) is not None and row[j] != tb.flag(int(row[i]), floors):
            raise ProposalError(f"the evidence prints '{row[j]}' beside n {row[i]}; the floors give {tb.flag(int(row[i]), floors)}")


def annotation(n, source, floors):
    return f"n {n}; source {source}; thin status at the floors {ff.floors_text(floors)}: {tb.flag(n, floors)}."


def file_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read(root, rel):
    return (Path(root) / rel).read_text(encoding="utf-8")


# ---- the figures ----

def policy_values(root):
    policy = json.loads(read(root, "policy.json"))
    floors = list(policy["sample_floor"]["illustration"])
    return {"floors": floors, "thresholds": list(policy["idle_thresholds_seconds"]["illustration"]),
            "interruption_bound_seconds": policy["interruption_bound_seconds"]["illustration"], "line_hours": ff.LINE_HOURS,
            "n_only": tb.N_ONLY}


def hash_rows(root):
    """The rows (file, SHA-256) of the four snapshot files and of the two quoted evidence documents, computed from the bytes."""
    snap = Path(root) / "dataset" / SNAPSHOT
    rows = [(f"dataset/{SNAPSHOT}/{name}", file_hash(snap / name)) for name in SNAPSHOT_FILES]
    docs = [(name, file_hash(Path(root) / name)) for name in QUOTED_DOCS]
    return rows, docs


def hash_lines(rows):
    return "\n".join(f"| `{name}` | {digest} |" for name, digest in rows)


def class_rows(report, family, floors):
    """Rows of ``table-report.md``, section "How time varies with complexity", one dict per class and figure."""
    rows = []
    lo, hi = report.span("How time varies with complexity", family)
    for type_title in [t for i, lv, t in report.heads if lv == 4 and lo <= i < hi]:
        tbl = report.table("How time varies with complexity", family, type_title, header=["Complexity", "Figure", "n"])
        for cells in tbl["rows"]:
            word, figure, n, p50, p75, lower, n_lower, ratio, thin = cells
            n, n_lower = int(n), n_of(n_lower)
            small = n if n_lower is None else min(n, n_lower)
            if thin != tb.flag(small, floors):
                raise ProposalError(f"{report.name}: row {type_title} / {word} / {figure}: the table prints '{thin}', the floors give {tb.flag(small, floors)}")
            rows.append({"type": type_title, "word": word, "figure": figure, "n": n, "p50": p50, "p75": p75, "lower": lower,
                         "n_lower": n_lower, "ratio": ratio, "small": small, "thin": thin, "class": f"{type_title} / {word}"})
    return rows


def cap(sentence):
    return sentence[:1].upper() + sentence[1:]


def class_table(rows, floors, kinds):
    out = []
    for r in rows:
        if r["figure"] in kinds and r["n"] > 0:
            out.append([r["class"], r["figure"], r["n"], tb.flag(r["n"], floors), r["p50"], r["p75"]])
    head = ["Class", "Figure", "n", f"Thin status of n (floors {ff.floors_text(floors)})", "p50", "p75"]
    return "\n".join(tb.md(head, out))


def side_by_side(rows, floors):
    """Working time of the classes that have more than the n-only number of records, at every idle threshold."""
    out = [[r["class"], r["figure"], r["n"], tb.flag(r["n"], floors), r["p50"], r["p75"]] for r in rows
           if r["figure"].startswith("active hours") and r["n"] > tb.N_ONLY]
    head = ["Class", "Figure", "n", f"Thin status of n (floors {ff.floors_text(floors)})", "p50", "p75"]
    return "\n".join(tb.md(head, out)) if out else "No class has more than the n-only number of records with measured working time."


def ratio_table(rows, floors):
    ft = ff.floors_text(floors)
    out = [[r["class"], r["figure"], r["n"], tb.flag(r["n"], floors), r["lower"], r["n_lower"], tb.flag(r["n_lower"], floors), r["small"],
            r["ratio"], r["thin"]] for r in rows if re.fullmatch(r"\d+\.\d+", r["ratio"])]
    head = ["Class", "Figure", "n", f"Thin status of n (floors {ft})", "Lower class", "n of lower class",
            f"Thin status of n of lower class (floors {ft})", "n of ratio (smaller of the two n)", "Ratio p50 / lower p50",
            f"Thin status of n of ratio (floors {ft})"]
    return "\n".join(tb.md(head, out))


def max_active(report, floors):
    """The class with the most records that have measured working time, over both class keys: ``(n, class, key)``."""
    best = None
    for family in CLASS_FAMILIES:
        tbl = report.table("Sample sizes and thin classes", family, header=["Class", "Records", "n active hours"])
        for cells in tbl["rows"]:
            n = int(cells[2])
            if best is None or n > best[0]:
                best = (n, cells[0], family)
    return best


def floor_lists(report, family):
    """The 'Thin at floor' bullets of ``table-report.md`` for working time and for elapsed hours at close."""
    lo, hi = report.span("Sample sizes and thin classes", family)
    keep, current = [], None
    for ln in report.lines[lo:hi]:
        if ln.startswith("- Thin at floor"):
            current = [ln]
            keep.append(current)
        elif ln.startswith("- "):
            current = None
        elif current is not None and ln.startswith("  - by n of ") and ("active hours" in ln or "elapsed hours at close" in ln):
            current.append(ln)
    return "\n".join(ln for block in keep for ln in block)


def nest(lines_text):
    """Bullets of the evidence as nested bullets of a decision entry."""
    return "\n".join("  " + ln if ln.startswith("- ") else ln for ln in lines_text.splitlines())


def reach_lines(report, floors):
    """For each class key, the classes whose n of elapsed hours at close reaches the highest floor (one annotated bullet each)."""
    top, out = max(floors), []
    for family in CLASS_FAMILIES:
        tbl = report.table("Sample sizes and thin classes", family, header=["Class", "Records", "n active hours"])
        close = tbl["header"].index("n elapsed at close")
        hits = [(row[0], int(row[close])) for row in tbl["rows"] if int(row[close]) >= top]
        for name, n in hits:
            out.append(f"- {name} of the key {family} has records with elapsed hours at close at the floor {top} or above. "
                       f"{annotation(n, TABLE_REPORT, floors)}")
        if not hits:
            out.append(f"- Key {family}: no class reaches the floor {top} by n of elapsed hours at close.")
    return "\n".join(out)


def base_bullets(elapsed, active, floors, idle):
    """Arm zero against measured time, all records: the elapsed rows and the active rows at one idle threshold, as annotated bullets."""
    out = []
    for cells in elapsed["rows"]:
        if cells[0] == "All records":
            out.append((cells[1], cells[2], cells[4:]))
    for cells in active["rows"]:
        if cells[0] == "All records" and cells[1] == str(idle):
            out.append((f"{cells[2]}, idle {cells[1]} s", cells[3], cells[5:]))
    return "\n".join(
        f"- Arm zero, all records, against {basis}: median absolute log2 error {m[0]}, within a factor of two {m[1]} percent, "
        f"within a factor of four {m[2]} percent, median signed log2 {m[3]}. {annotation(int(n), BASELINE, floors)}" for basis, n, m in out)


def ratio_note(rows, floors):
    ratios = [float(r["ratio"]) for r in rows if re.fullmatch(r"\d+\.\d+", r["ratio"])]
    if not ratios:
        return "No step ratio can be printed on this data."
    out = ("Some step ratios are below one: in those classes the next higher complexity word has a shorter median time than the word "
           "below it, so a higher word does not reliably mean a longer time on this data." if min(ratios) < 1 else
           "Every step ratio that can be printed is above one.")
    thin = all(r["small"] < max(floors) for r in rows if re.fullmatch(r"\d+\.\d+", r["ratio"]))
    return out + (" Every ratio that can be printed is thin at the highest floor, so none of them is enough to say how much longer a more "
                  "complex class takes." if thin else " Some ratios reach the highest floor.")


def values_of(bullet):
    """The hour values of a bullet such as ``Recorded simple: 3 distinct values, 0.5, 2, 3 hours. n 10; ...``."""
    m = re.search(r"distinct values?, ([\d., ]+) hours", bullet)
    return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", m.group(1))] if m else []


def band_note(simple, medium):
    lo, hi = max(values_of(simple)), min(values_of(medium))
    if lo < hi:
        return ("The largest recorded simple estimate is smaller than the smallest recorded medium estimate, so the two sets of values do not "
                "overlap and any band between them reproduces today's words for these records.")
    return "The recorded simple and medium estimates overlap, so no band reproduces today's words for every record."


def copy_class_cells(tbl, keep):
    return [row for row in tbl["rows"] if keep(row)]


def compute(root=ROOT):
    root = Path(root)
    meta = policy_values(root)
    floors = meta["floors"]
    f = Doc(read(root, FINDINGS), FINDINGS)
    t = Doc(read(root, TABLE_REPORT), TABLE_REPORT)
    b = Doc(read(root, BASELINE), BASELINE)
    text = {}
    snapshot_hashes, doc_hashes = hash_rows(root)
    text.update(snapshot=SNAPSHOT, version=VERSION, floors=ff.floors_text(floors), thresholds=ff.floors_text(meta["thresholds"]),
                interruption_bound=str(meta["interruption_bound_seconds"]), line_hours=str(meta["line_hours"]),
                hash_table_rows=hash_lines(snapshot_hashes), doc_hash_table_rows=hash_lines(doc_hashes), story_file=STORY_FILE)
    text["raw_captured"] = re.search(r"captured on (\d{4}-\d{2}-\d{2})", f.paragraph("Scope", prefix="- The raw pages were captured")).group(1)

    scope = ("Scope and how to read",)
    text["scope_public"] = f.bullet(*scope, prefix="Records of public repositories")
    text["scope_nonpublic"] = f.bullet(*scope, prefix="Records of non-public repositories")
    cov = ("Records with authoritative active hours",)
    cov_table = f.table(*cov, header=["Transcript coverage"])
    status_column(cov_table, "n records", f"Thin status of n records (floors {ff.floors_text(floors)})", floors)
    text["cov_table"] = table_text(cov_table)
    text["cov_active"] = f.bullet(*cov, prefix="Public records with authoritative active hours")
    text["cov_elapsed_only"] = f.bullet(*cov, prefix="Public records with elapsed time only")
    text["cov_merge"] = f.bullet(*cov, prefix="Public records with elapsed hours at the merge end")
    text["cov_close"] = f.bullet(*cov, prefix="Public records with elapsed hours at the close end")
    text["cov_nonpublic"] = f.bullet(*cov, prefix="Non-public repositories, counts only")

    thin = ("UNVERIFIED sources, thin classes", "Classes that are thin")
    for key, family in (("word", CLASS_FAMILIES[0]), ("cx", CLASS_FAMILIES[1])):
        tbl = f.table(*thin, family, header=["Class", "n records"])
        text[f"thin_{key}_table"] = table_text(tbl)
        text[f"floor_lists_{key}"] = floor_lists(t, family)
    best_n, best_class, best_family = max_active(t, floors)
    text["max_active"] = (f"The class with the most records that have measured working time is {best_class} of the key {best_family}. "
                          f"{annotation(best_n, TABLE_REPORT, floors)}")
    text["max_active_n"] = str(best_n)

    survey = ("UNVERIFIED sources, thin classes", "UNVERIFIED sources")
    lo, hi = f.span(*survey)
    also = [ln for ln in f.lines[lo:hi] if ln.startswith("Also UNVERIFIED")]
    text["unverified_bullets"] = "\n".join(ln for ln in f.lines[lo:hi] if ln.startswith("- ")) + "".join("\n\n" + ln for ln in also)
    cov_survey = f.table(*survey, header=["Time source", "Column of the survey table"])
    status_column(cov_survey, "n", f"Thin status of n (floors {ff.floors_text(floors)})", floors)
    text["survey_table"] = table_text(cov_survey)

    text["scout_table"] = table_text(f.table("Recorded complexity against", header=["Comparison"]))
    est = ("Recorded estimates against the claim-to-close",)
    text["window_flag"] = f.bullet(*est, prefix="Cross-check: the dataset flag")
    text["window_merge"] = cap(f.bullet(*est, prefix="claim comment to the merge of the last linked pull request: records left out"))
    text["preclaim"] = f.bullet(*est, prefix="Records whose start is before their claim comment")
    clu = ("How recorded estimates cluster",)
    text["cluster_simple"] = f.bullet(*clu, prefix="Recorded simple")
    text["cluster_medium"] = f.bullet(*clu, prefix="Recorded medium")
    text["cluster_complex"] = f.bullet(*clu, prefix="Recorded complex")
    text["cluster_common"] = f.bullet(*clu, prefix="The most common value")
    text["band_note"] = band_note(text["cluster_simple"], text["cluster_medium"])
    feat = ("Features at the",)
    text["feat_total"] = f.bullet(*feat, prefix="Records whose issue type is Feature")
    text["feat_leq16"] = f.bullet(*feat, prefix="Features with an estimate at or under")
    text["feat_disagree"] = f.bullet(*feat, prefix="The word and the hours disagree")
    text["feat_simple_medium"] = f.bullet(*feat, prefix="Simple or medium features with an estimate over")
    text["feat_active"] = f.bullet(*feat, prefix="Features with authoritative active hours")
    text["feat_other"] = f.bullet(*feat, prefix="The other").replace("the two-sided tables above", "the two-sided tables of findings.md")
    quoted = f.paragraph("Comparison with the figures", prefix="The evidence section")
    m = re.search(r"\d+ lines were listed:.*?thin status at the floors 5, 10 and 15: not thin\.", quoted)
    if not m:
        raise ProposalError("the sentence that counts the compared figures was not found in findings.md")
    text["compare_sentence"] = m.group(0)

    arm = "Arm zero against elapsed hours"
    thin_n = f"Thin status of n (floors {ff.floors_text(floors)})"
    elapsed = b.table(arm, "By " + CLASS_FAMILIES[0], header=["Class", "Basis", "n"])
    status_column(elapsed, "n", thin_n, floors)
    text["base_elapsed_table"] = table_text(elapsed, [r for r in elapsed["rows"] if r[0] == "All records"])
    active = b.table("Arm zero against active hours", "By " + CLASS_FAMILIES[0], header=["Class", "Idle seconds", "Basis"])
    status_column(active, "n", thin_n, floors)
    text["base_active_table"] = table_text(active, [r for r in active["rows"] if r[0] == "All records"])
    text["base_error_note"] = b.bullet("Scope and how to read", prefix="The error of one record")
    lo, hi = b.span("What cannot be compared yet")
    text["base_cannot"] = "\n".join(ln for ln in b.lines[lo:hi] if ln.startswith("- "))
    text["base_prereg"] = b.paragraph("State of the pre-registration", prefix="The pre-registration")

    middle = meta["thresholds"][len(meta["thresholds"]) // 2]
    text["base_bullets_nested"] = nest(base_bullets(elapsed, active, floors, middle))
    text["base_cannot_nested"] = nest(text["base_cannot"])
    first = text["base_cannot"].splitlines()[0][2:]
    text["base_cannot_first_nested"] = "  - Not yet possible: " + first[:1].lower() + first[1:]
    text["reach_lines_nested"] = nest(reach_lines(t, floors))
    all_rows = []
    for key, family in (("word", CLASS_FAMILIES[0]), ("cx", CLASS_FAMILIES[1])):
        rows = class_rows(t, family, floors)
        all_rows += rows
        text[f"class_table_{key}"] = class_table(rows, floors, ("elapsed hours at merge", "elapsed hours at close", f"active hours, idle {middle} s"))
        text[f"ratio_table_{key}"] = ratio_table(rows, floors)
        text[f"side_by_side_{key}"] = side_by_side(rows, floors)
    text["ratio_note"] = ratio_note(all_rows, floors)
    text["n_only"] = str(tb.N_ONLY)
    text["middle_threshold"] = str(middle)
    below_lowest = best_n < min(floors)
    text["work_note"] = ("On this data no class reaches the lowest floor by n of working time, so the working-time figure cannot be filled for any class."
                         if below_lowest else
                         "On this data at least one class reaches the lowest floor by n of working time; the tables show which.")
    text["thin_summary"] = ("Working time exists for very few records: no class reaches even the lowest floor by n of working time, so every class is "
                            "thin for working time at every floor." if below_lowest else
                            "Working time exists for few records; the tables show which classes reach each floor.")
    text["thin_note"] = ("On the data of this phase no class reaches the lowest floor by n of working time, so a clause for thin classes would "
                         "apply to every claim until more records exist." if below_lowest else
                         "On the data of this phase at least one class reaches the lowest floor by n of working time, so a clause for thin "
                         "classes would not apply to that class.")
    text["a6_branch"] = ("On the data of this phase no class reaches the lowest floor by n of working time, so the recommended rule would show the class "
                         "figure beside the model's number for every class." if below_lowest else
                         "On the data of this phase at least one class reaches the lowest floor by n of working time, so the first branch of the "
                         "recommended rule would apply to it.")

    ov = ("Overhead on top of working time",)
    pooled = f.table(*ov, header=["Idle seconds", "n records"])
    thin_records = f"Thin status of n records (floors {ff.floors_text(floors)})"
    status_column(pooled, "n records", thin_records, floors)
    text["ov_pooled_table"] = table_text(pooled)
    para = f.paragraph(*ov, prefix="The overhead is measured only")
    largest = re.search(r"Largest pooled component:.*", para)
    if not largest:
        raise ProposalError("the pooled overhead sentence was not found in findings.md")
    text["ov_largest"] = largest.group(0)
    spread = f.table(*ov, header=["Idle seconds", "n with active hours above zero"])
    text["ov_spread_table"] = table_text(spread)
    per_class = f.table(*ov, header=["Class key", "Class", "Idle seconds"])
    h = per_class["header"]
    i_idle, i_n = h.index("Idle seconds"), h.index("n records")
    keep = [r for r in per_class["rows"] if r[i_idle] == str(meta["thresholds"][len(meta["thresholds"]) // 2]) or int(r[i_n]) > tb.N_ONLY]
    status_column(per_class, "n records", thin_records, floors)
    text["ov_class_table"] = table_text(per_class, keep)
    text["ov_illustration"] = f.paragraph(*ov, prefix="Illustration of the standard allowance")
    text["ov_identity"] = f.bullet(*ov, "Identity check", prefix="Records with at least one failure")
    lo, hi = f.span(*ov, "Caveats of the overhead figures")
    text["ov_caveats"] = "\n".join(ln for ln in f.lines[lo:hi] if ln.startswith("- "))
    head = pooled["header"]
    shares = [float(re.search(r"\(([\d.]+) percent\)", r[head.index("Overhead (share of active)")]).group(1)) for r in pooled["rows"]]
    largest = set(re.findall(r"idle \d+ s: (\w+) \(", text["ov_largest"]))
    text["ov_say"] = ("On these records the measured overhead is larger than the working time itself at every idle threshold"
                      + (f", and the largest component is {largest.pop()}" if len(largest) == 1 else "")
                      + ". Each figure carries its own thin status, and none of them says what a standard allowance should be."
                      if shares and min(shares) > 100 else
                      "The measured overhead is shown above next to the working time. Each figure carries its own thin status, and none of "
                      "them says what a standard allowance should be.")
    text["ov_caveat_bound"] = f.bullet(*ov, "Caveats of the overhead figures", prefix="The interruption bound")
    owner = f.table("UNVERIFIED sources, thin classes", "Owner values the figures depend on", header=["Owner value"])
    text["owner_values_table"] = table_text(owner)
    return {"text": text, "meta": meta}


# ---- render and check ----

def render(figures, template_text):
    text = figures["text"]
    missing = sorted(set(PLACEHOLDER.findall(template_text)) - set(text))
    if missing:
        raise ProposalError(f"placeholders without a figure: {missing}")
    body = PLACEHOLDER.sub(lambda m: text[m.group(1)], template_text)
    body = "\n".join(ln.rstrip() for ln in body.splitlines())
    return re.sub(r"\n{3,}", "\n\n", body).rstrip("\n") + "\n"


def evidence_numbers(root, meta):
    """Every number token of the three evidence files, and the policy values the proposal names."""
    tokens = set()
    for rel in EVIDENCE_FILES:
        tokens |= set(ff.NUMBER.findall(read(root, rel)))
    for key in ("floors", "thresholds"):
        tokens |= {str(v) for v in meta[key]}
    tokens |= {str(meta["interruption_bound_seconds"]), str(meta["line_hours"]), str(meta["n_only"])}
    return tokens


def proposal_numbers(text, meta):
    """The figure tokens of the proposal: outside code fences, code spans, dates, labels and policy phrases."""
    return ff.figure_tokens(neutral(ff.outside_fences(text)), ff.policy_patterns(meta))


def neutral(text):
    """The text with the version label (``version: 1``, ``version 1``) made neutral: it is a label, not a figure."""
    return VERSION_LABEL.sub("version V", text)


def template_problems(template_text, meta):
    stripped = neutral(ff.outside_fences(PLACEHOLDER.sub("", template_text)))
    return [f"digit typed in the template: {tok}" for tok in ff.figure_tokens(stripped, ff.policy_patterns(meta))]


def decision_problems(text):
    problems = []
    for ident in OWNER_DECISIONS + ADDED_DECISIONS:
        m = re.search(rf"^### {ident}: .+?(?=^### |^## |\Z)", text, re.M | re.S)
        if not m:
            problems.append(f"no entry for {ident}")
            continue
        block = m.group(0)
        for lead in ENTRY_LINES:
            if lead not in block:
                problems.append(f"{ident}: no line '{lead}'")
        answers = [ln for ln in block.split("- What each answer does:")[1].split("- Recommendation:")[0].splitlines() if ln.startswith("  - ")] \
            if "- What each answer does:" in block and "- Recommendation:" in block else []
        if len(answers) < 2:
            problems.append(f"{ident}: fewer than two answer lines")
        rec = re.search(r"- Recommendation: (.*)", block)
        if rec and not re.match(r"(Needs Clay|Recommendation \(not a decision\)|Recommended)", rec.group(1)):
            problems.append(f"{ident}: the recommendation line says neither 'Needs Clay' nor that it is a recommendation")
    return problems


def hash_problems(text, root):
    problems, snap = [], Path(root) / "dataset" / SNAPSHOT
    for rel in [f"dataset/{SNAPSHOT}/{n}" for n in SNAPSHOT_FILES] + list(QUOTED_DOCS):
        m = re.search(rf"\| `{re.escape(rel)}` \| ([0-9a-f]+) \|", text)
        if not m:
            problems.append(f"no SHA-256 listed for {rel}")
        elif not SHA.fullmatch(m.group(1)) or m.group(1) != file_hash(Path(root) / rel):
            problems.append(f"the SHA-256 listed for {rel} is not the hash of the file")
    return problems if snap.is_dir() else problems + [f"{snap} is missing"]


def check(text, figures, template_text, root=ROOT):
    """Every problem found in the proposal text (an empty list means it passes)."""
    meta, problems = figures["meta"], []
    known = evidence_numbers(root, meta)
    for tok in sorted(set(proposal_numbers(text, meta)) - known, key=lambda x: (len(x), x)):
        problems.append(f"number not in the three evidence files or the policy: {tok}")
    problems += template_problems(template_text, meta)
    if not re.search(rf"^version: {VERSION}$", text, re.M):
        problems.append(f"no line 'version: {VERSION}'")
    if not re.search(rf"^snapshot: {SNAPSHOT}$", text, re.M):
        problems.append(f"no line 'snapshot: {SNAPSHOT}'")
    if "—" in text:
        problems.append("an em dash")
    if any(ln != ln.rstrip() for ln in text.splitlines()):
        problems.append("trailing spaces")
    if not text.endswith("\n") or text.endswith("\n\n"):
        problems.append("the file does not end with exactly one newline")
    if PLACEHOLDER.search(text):
        problems.append("an unfilled placeholder")
    if len(text.encode("utf-8")) >= 1000 * 1024:
        problems.append("page of 1000 KB or more")
    problems += hash_problems(text, root)
    problems += decision_problems(text)
    last = [ln for ln in text.splitlines() if ln.startswith("## ")][-1:]
    closing = text.split(last[0])[-1] if last else ""
    for needle in (STORY_FILE, SNAPSHOT, f"version {VERSION}", "pull request"):
        if needle not in closing:
            problems.append(f"the last section does not name '{needle}'")
    for title in ("How projected time varies with complexity", "Standard allowance for human replies, interruptions and downtime"):
        if f"\n## {title}\n" not in text:
            problems.append(f"no section '{title}'")
    problems += ff.coverage_problems(neutral(text), meta)
    fresh = render(figures, template_text)
    if fresh != text:
        problems.append("the file differs from a fresh render of the evidence (run render, then check)")
    return problems


def main(argv):
    if len(argv) < 2 or argv[1] not in ("render", "check", "hashes"):
        sys.exit("usage: proposal_figures.py render|check|hashes")
    template = (Path(__file__).resolve().parent / TEMPLATE).read_text(encoding="utf-8")
    if argv[1] == "hashes":
        for rows in hash_rows(ROOT):
            for name, digest in rows:
                print(f"{digest}  {name}")
        return 0
    figures = compute(ROOT)
    path = ROOT / PROPOSAL
    if argv[1] == "render":
        path.write_text(render(figures, template), encoding="utf-8")
        print(f"proposal written to {PROPOSAL} for snapshot {SNAPSHOT}, version {VERSION}")
        return 0
    problems = check(path.read_text(encoding="utf-8"), figures, template, ROOT)
    print(f"machine check: {len(problems)} problems")
    for p in problems:
        print(f"  {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

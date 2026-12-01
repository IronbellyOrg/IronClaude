686dfa5306cea925256825021973d605dab521b4
Review one task for spec compliance.

Task brief: ## Task 10: Build the class table with sample sizes and thin-class illustrations

Depends on: Task 8

Create `.dev/estimation/tools/table.py` and `.dev/estimation/tools/test_table.py`. From a snapshot's records it writes `table.json` and `table-report.md` in the snapshot folder: per class key (issue type plus recorded complexity word) and per idle threshold, the sample size n, p25, p50, p75, minimum and maximum by the nearest-rank rule `element floor((n-1)p)` of the sorted list, for elapsed hours at both clock ends (merge, and close) and for active hours separately. The table also holds, for each class key and each threshold, n, p25, p50, p75, minimum and maximum of each overhead component of Task 8 and of the overhead share (overhead hours divided by active hours), over records with complete coverage, and the report states that n beside each (R2-2). The rows keyed by issue type plus `complex` or `not-complex` are added by Task 11, which extends this tool; they get the same complexity and overhead figures (R2-1, R2-2). The table holds no issue number and no stored `thin` field. The report lists, for each of the floors 5, 10 and 15 (illustration of owner value O-3), which classes would be thin, and names every class with n of 2 or less as `n only`. `table-report.md` has a section "How time varies with complexity": for each issue type, the p50 and p75 of active hours (and of elapsed hours at both clock ends) of each recorded complexity word side by side with n, and the ratio of each class's p50 to the next-lower complexity class's p50, with both n, at each threshold, each flagged thin at the floors 5, 10 and 15 (R2-1). It also has a section "Overhead on top of working time" with the computed illustration of the standard allowance by the `illustration_rule` stored in `policy.json` (A-5), or the words "no illustration: fewer than 5 records" (R2-2).

Acceptance criteria:
- T10.AC1: Tests with a fixed list of numbers check each quantile against a hand-computed value, n of 0, 1 and 2, and a class with all values equal.
- T10.AC2: `table.json` contains no issue number (a test greps it for `#` followed by a digit and for any `record_key`).
- T10.AC3: The report states n for every class, states in its first paragraph how many records have authoritative active hours and how many have elapsed time only, and reports elapsed hours at both clock ends.
- T10.AC4: Two builds of `table.json` and `table-report.md` from the same snapshot are byte-identical (fixed row and key order, Decimal printing, no run timestamp), checked by comparing the two outputs.
- T10.AC5: Tests with hand-computed values check a class-to-class p50 ratio and an overhead share (overhead hours divided by active hours) (R2-1, R2-2).
- T10.AC6: The sections "How time varies with complexity" and "Overhead on top of working time" exist in `table-report.md`, state n for every figure, and `table.json` still holds no issue number (the same grep as above) (R2-1, R2-2).
Global constraints: ## Constraints

- This plan covers phase P0 only (section 1 and build steps 1 to 3 of ./source.md). Phases P1, P2 and P3 (build steps 4 to 9: the lookup script, filter, estimate agent, guard hook, Wave 4 and Wave 5 edits, the switch commit, adoption, and the promotion of the P0 tools into `src/superclaude/cli/estimate/`) are deferred on purpose, not dropped. The source (section 1, requirement FR-66) forbids any change under `src/` before Clay approves the snapshot and the proposal, and `/sc:implement` cannot wait for an approval. After Clay approves, a second `/sc:workflow` run on ./source.md, with the approval recorded and with the owner revision of 29 Nov 2026 (the last Constraint below) as additional input, plans P1 to P3 (Q-1).
- Every file this plan creates lands under `.dev/estimation/` (tools, tests, policy, registry draft, pre-registration draft, dataset, evidence) or under this package's `./artifacts/`. The only other paths that may change are written by the review tooling, not by a task: `.dev/reflect/` and `docs/memory/reflect/`. No file under `src/`, `tests/`, `plugins/`, `docs/` (except `docs/memory/reflect/`) or `.claude/` changes.
- Tools are stdlib-only Python 3.10 run with `uv run python <script>`. Tests live beside the tools under `.dev/estimation/tools/` and run with `uv run pytest .dev/estimation/tools -q` (the project's `testpaths` is `tests`, so `make test` does not collect them). Step 1 of section 8 of ./source.md names `tests/estimate/`; this plan departs from it for the reason just given, and Task 14 lists the departure as a decision for Clay.
- GitHub access is read-only. Every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path), with two exceptions: `gh repo list IronbellyOrg`, which names the owner, and `gh api graphql`, whose query text names the owner and the repository. Every `gh api repos/...` call carries `--method GET`. No GraphQL text contains `mutation`. No write, no comment, no label, no issue-field change. Only `IronbellyOrg` repositories are queried; no repository of `SuperClaude-Org` is touched.
- Private data stays local. `gh` lists `IronbellyOrg/IronClaude` as PUBLIC while the project instructions call it a private fork; the plan trusts `gh` and treats any repository that is not PUBLIC as private. Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under `.dev/estimation/local/`, which an added `.dev/estimation/.gitignore` excludes; committed outputs for such repositories hold counts and distributions only.
- No transcript body, prompt text, tool output or credential is read into any stored file; only timestamps, session identifiers, `cwd`, `gitBranch` and `type` values are used (requirement FR-71) (Q-4).
- Effort is active working time, never wall-clock time; wall-clock figures are reported only as labelled upper bounds. A projection is working time plus an allowance for overhead (human reply wait, interruptions, downtime); the overhead is measured separately and never folded into the active-time figures, and the allowance is Clay's owner value (R2-2).
- No value that Clay owns (idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound (A-4), standard allowance (A-5)) is chosen. Each is stored in `policy.json` as an object that holds its illustration value next to `"owner_value": true`, and is reported at the illustration value or at several values, labelled as illustration; the acceptance margin, the confusion cap, the minimum evaluable coverage (owner decision O-9) and the standard allowance (A-5) have no illustration chosen here: each is stored with `"owner_value": true`, `illustration: null` and a `reason` ("no source proposes a value") (C-005); the standard allowance also holds an `illustration_rule` (its one `reason` is the one just named) (Q-5), and its illustration is computed by Task 10 from the measured data and shown in the proposal, not chosen here (R2-2). No acceptance line of any task fixes such a value.
- Every stored file ends with exactly one newline and has no trailing spaces, and every stored page is under 1000 KB, so the repository's pre-commit hooks leave it unchanged after its hash is written.
- No live Jev call and no external model service is used in any step.
- The pull request goes to the fork only through `/sc:pr-submit --monitor 3`; nothing is merged; nothing under `.claude/` or `.dev/issues/` is staged.
- Owner revision of 29 Nov 2026 (Clay): R2-1, the evidence and the proposal show how projected time varies by complexity (per-class figures, and the decision on how the claim estimate scales with complexity, added decision A-6, a proposal decision); R2-2, the evidence phase measures from session timestamps only separate overhead components (time waiting for a human reply, interruptions, downtime between sessions), reported per class with sample sizes, and the proposal states a standard allowance for them, Clay's owner value with an illustration (added decision A-5; the interruption bound is added decision A-4), so that a projection is working time plus that allowance. The spec snapshot ./source.md does not contain this revision; this bullet and Tasks 7, 8, 10, 12, 13 and 14 are its record (Q-1).
Start sha: 686dfa5306cea925256825021973d605dab521b4
Diff against the start snapshot: diff --git a/.dev/estimation/tools/table.py b/.dev/estimation/tools/table.py
new file mode 100644
index 000000000..fa73fa264
--- /dev/null
+++ b/.dev/estimation/tools/table.py
@@ -0,0 +1,369 @@
+"""Write ``table.json`` and ``table-report.md`` into a snapshot folder from its ``dataset.jsonl``.
+
+Run from the repository root: ``uv run python -I .dev/estimation/tools/table.py .dev/estimation/dataset/<id>``.
+
+The tables hold public records only (the folder under ``dataset/``): a quantile of a class that holds one
+non-public record would expose that record, so non-public figures are never built into a committed file.
+Per class (a class key is a pair, issue type plus a complexity word) it holds n, p25, p50, p75, minimum and maximum
+(nearest rank: element ``floor((n-1)p)`` of the sorted list) of:
+
+- elapsed hours at the merge end (start to the merge of the last linked pull request) and at the close end (start
+  to the close of the issue);
+- per idle threshold T, for records with ``active_coverage`` ``complete`` only: active hours (the union of
+  sessions), each overhead component (human wait, interruption, downtime), the overhead (their sum) and the shares
+  of each of them in active hours (hours divided by active hours, computed in whole seconds).
+
+``FAMILIES`` lists the class-key families. Task 11 adds the family ``draft_registry`` (issue type plus ``complex`` or
+``not-complex``) by appending one entry; every table and report section loops over the families.
+
+The output holds no issue number, no record key and no run timestamp, and is byte-stable: rows and keys are in a
+fixed order and Decimals print as plain numbers (``build_dataset.dumps``).
+"""
+from __future__ import annotations
+
+import json
+import sys
+from decimal import ROUND_HALF_UP, Decimal
+from pathlib import Path
+
+try:
+    from tools import active_time, build_dataset, records
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import active_time, build_dataset, records
+
+Q = Decimal("0.000001")
+SHOW = Decimal("0.001")  # the report rounds to three decimals; table.json holds six
+QUANTILES = (("p25", 25), ("p50", 50), ("p75", 75))
+N_ONLY = 2  # a class with n of 2 or less is named "n only" and gets no quantiles in the report
+MIN_ILLUSTRATION = 5  # policy.json standard_allowance.illustration_rule: no illustration when fewer than 5 records qualify
+NO_ILLUSTRATION = "no illustration: fewer than 5 records"
+COMPONENTS = ("human_wait", "interruption", "downtime")
+OVERHEAD_FIGURES = ("human_wait_hours", "interruption_hours", "downtime_hours", "overhead_hours", "overhead_share")
+FIGURES = ("active_hours", *OVERHEAD_FIGURES, "human_wait_share", "interruption_share", "downtime_share")
+LABELS = {
+    "elapsed_merge_hours": "elapsed hours at merge", "elapsed_close_hours": "elapsed hours at close",
+    "active_hours": "active hours", "human_wait_hours": "human wait hours", "interruption_hours": "interruption hours",
+    "downtime_hours": "downtime hours", "overhead_hours": "overhead hours",
+    "overhead_share": "overhead share (overhead / active hours)",
+}
+FAMILIES = (
+    {"name": "evidence_only", "words": ("simple", "medium", "complex"),
+     "class_of": lambda r: (r["issue_type"], r["claim_complexity"])},
+)
+
+
+class TableError(Exception):
+    """A snapshot the table tool refuses to summarise."""
+
+
+# ---- numbers ----
+
+def stats(values):
+    """n, minimum, maximum and the policy quantiles of a list of numbers (nearest rank: element floor((n-1)p))."""
+    v = sorted(values)
+    n = len(v)
+    out = {"n": n, "min": v[0] if n else None, "max": v[-1] if n else None}
+    for name, pct in QUANTILES:
+        out[name] = v[(n - 1) * pct // 100] if n else None
+    return out
+
+
+def share(part, active):
+    """Hours divided by active hours, computed in whole seconds; None when active time is zero."""
+    denominator = active_time.to_seconds(active)
+    return (Decimal(active_time.to_seconds(part)) / Decimal(denominator)).quantize(Q) if denominator else None
+
+
+def round_percent(fraction):
+    """A fraction as a whole percent rounded to the nearest 5 percentage points (halves go up)."""
+    return int((Decimal(fraction) * 100 / 5).quantize(Decimal(1), rounding=ROUND_HALF_UP)) * 5
+
+
+def entry(entries, idle):
+    return next(e for e in entries if e["idle_seconds"] == idle)
+
+
+def figures(rec, thresholds):
+    """The numbers one record contributes: two elapsed hours and, when coverage is complete, one dict per threshold."""
+    merge = (Decimal(rec["elapsed_hours"]).quantize(Q)
+             if rec["end_kind"] == "last-linked-pr-merge" and rec["elapsed_hours"] is not None else None)
+    close = records.hours_between(rec["start_at"], rec["closed_at"]) if rec["closed_at"] else None
+    by_threshold = {}
+    if rec["active_coverage"] == "complete":
+        for idle in thresholds:
+            active = entry(rec["active_hours_by_threshold"], idle)["union_hours"]
+            parts = {c: Decimal(entry(rec[f"{c}_hours_by_threshold"], idle)["hours"]) for c in COMPONENTS}
+            overhead = sum(parts.values(), Decimal(0))
+            cell = {"active_hours": Decimal(active), **{f"{c}_hours": h for c, h in parts.items()},
+                    "overhead_hours": overhead}
+            if active_time.to_seconds(active):
+                cell.update({f"{c}_share": share(h, active) for c, h in parts.items()})
+                cell["overhead_share"] = share(overhead, active)
+            by_threshold[idle] = cell
+    return {"merge": merge, "close": close, "by_threshold": by_threshold}
+
+
+# ---- the table ----
+
+def class_entry(issue_type, word, recs, thresholds):
+    fig = [figures(r, thresholds) for r in recs]
+    return {
+        "issue_type": issue_type, "complexity": word, "n_records": len(recs),
+        "elapsed_merge_hours": stats([f["merge"] for f in fig if f["merge"] is not None]),
+        "elapsed_close_hours": stats([f["close"] for f in fig if f["close"] is not None]),
+        "by_threshold": [{"idle_seconds": idle, **{
+            name: stats([f["by_threshold"][idle][name] for f in fig
+                         if name in f["by_threshold"].get(idle, {})]) for name in FIGURES}} for idle in thresholds],
+    }
+
+
+def figure_rows(c):
+    """(figure name, idle seconds or None, stats) of a class entry, in report order."""
+    return ([("elapsed_merge_hours", None, c["elapsed_merge_hours"]), ("elapsed_close_hours", None, c["elapsed_close_hours"])]
+            + [("active_hours", e["idle_seconds"], e["active_hours"]) for e in c["by_threshold"]])
+
+
+def ratios(classes, words):
+    """p50 of each class over the p50 of the next-lower complexity class of the same issue type, with both n."""
+    by_key = {(c["issue_type"], c["complexity"]): c for c in classes}
+    out = []
+    for c in classes:
+        if c["complexity"] not in words or words.index(c["complexity"]) == 0:
+            continue
+        lower = words[words.index(c["complexity"]) - 1]
+        low = by_key.get((c["issue_type"], lower))
+        if low is None:
+            continue
+        for (name, idle, a), (_, _, b) in zip(figure_rows(c), figure_rows(low)):
+            ok = a["p50"] is not None and b["p50"] is not None and b["p50"] != 0
+            out.append({"issue_type": c["issue_type"], "complexity": c["complexity"], "lower_complexity": lower,
+                        "figure": name, "idle_seconds": idle, "n": a["n"], "n_lower": b["n"],
+                        "ratio": (Decimal(a["p50"]) / Decimal(b["p50"])).quantize(Q) if ok else None})
+    return out
+
+
+def family_table(family, recs, thresholds):
+    groups = {}
+    for r in recs:
+        groups.setdefault(family["class_of"](r), []).append(r)
+    words = family["words"]
+
+    def order(key):
+        issue_type, word = key
+        return (issue_type is None, issue_type or "", words.index(word) if word in words else len(words), word or "")
+
+    classes = [class_entry(t, w, groups[(t, w)], thresholds) for t, w in sorted(groups, key=order)]
+    return classes, ratios(classes, words)
+
+
+def allowance(recs, thresholds, rule):
+    """The computed illustration of the standard allowance (A-5) by the rule stored in policy.json."""
+    idle = sorted(thresholds)[len(thresholds) // 2]
+    cells = [c for c in (figures(r, thresholds)["by_threshold"].get(idle) for r in recs) if c and "overhead_share" in c]
+    out = {"idle_seconds": idle, "n": len(cells), "rule": rule}
+    if len(cells) < MIN_ILLUSTRATION:
+        return {**out, "text": NO_ILLUSTRATION}
+    medians = {name: stats([c[f"{name}_share"] for c in cells])["p50"] for name in (*COMPONENTS, "overhead")}
+    return {**out, "median_share": medians, "percent": {k: round_percent(v) for k, v in medians.items()}}
+
+
+def build_table(recs, policy, manifest, families=FAMILIES):
+    if [q for q, _ in QUANTILES] != policy["range_quantiles"]["illustration"]:
+        raise TableError("policy.json range quantiles differ from the quantiles of this tool")
+    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
+    figs = [figures(r, thresholds) for r in recs]
+    complete = sum(r["active_coverage"] == "complete" for r in recs)
+    only = sum(r["active_coverage"] != "complete" and (f["merge"] is not None or f["close"] is not None)
+               for r, f in zip(recs, figs))
+    out_families = []
+    for family in families:
+        classes, ratio_rows = family_table(family, recs, thresholds)
+        out_families.append({"name": family["name"], "class_key": policy["class_keys"][family["name"]],
+                             "words": list(family["words"]), "classes": classes, "ratios": ratio_rows})
+    return {
+        "schema_version": "1", "snapshot_id": manifest["snapshot_id"], "population": "public repositories only",
+        "idle_thresholds_seconds": thresholds, "floors": list(policy["sample_floor"]["illustration"]),
+        "quantiles": [q for q, _ in QUANTILES],
+        "counts": {"records": len(recs), "active_authoritative": complete, "elapsed_only": only,
+                   "elapsed_merge": sum(f["merge"] is not None for f in figs),
+                   "elapsed_close": sum(f["close"] is not None for f in figs),
+                   "non_public_records_not_included": sum(
+                       r["included"] for r in manifest["repositories"] if r["visibility"] != "public")},
+        "allowance_illustration": allowance(recs, thresholds, policy["standard_allowance"]["illustration_rule"]),
+        "families": out_families,
+    }
+
+
+# ---- the report ----
+
+def fmt(value):
+    return "-" if value is None else format(Decimal(value).quantize(SHOW), "f")
+
+
+def cells(s):
+    """n only (or no data) for a small n; else p25, p50, p75, minimum, maximum."""
+    if s["n"] <= N_ONLY:
+        return ["n only", "-", "-", "-", "-"]
+    return [fmt(s["p25"]), fmt(s["p50"]), fmt(s["p75"]), fmt(s["min"]), fmt(s["max"])]
+
+
+def flag(n, floors):
+    if n <= N_ONLY:
+        return "n only"
+    below = [str(f) for f in floors if n < f]
+    return "thin at " + ", ".join(below) if below else "not thin"
+
+
+def label(c):
+    return f"{c['issue_type'] or 'no type'} / {c['complexity'] or 'none'}"
+
+
+def figure_label(name, idle):
+    return LABELS[name] + (f", idle {idle} s" if idle else "")
+
+
+def md(headers, rows):
+    return ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |",
+            *("| " + " | ".join(str(x) for x in row) + " |" for row in rows)]
+
+
+def family_label(f):
+    return " plus ".join(k.replace("_", " ") for k in f["class_key"])
+
+
+def sample_section(table, floors):
+    lines = ["## Sample sizes and thin classes", ""]
+    for f in table["families"]:
+        classes = f["classes"]
+        measures = (("active hours (complete coverage)", lambda c: c["by_threshold"][0]["active_hours"]["n"]),
+                    ("elapsed hours at merge", lambda c: c["elapsed_merge_hours"]["n"]),
+                    ("elapsed hours at close", lambda c: c["elapsed_close_hours"]["n"]))
+        lines += [f"### {family_label(f)}", "", *md(
+            ["Class", "Records", "n active hours", "n elapsed at merge", "n elapsed at close"],
+            [[label(c), c["n_records"], *(m(c) for _, m in measures)] for c in classes]), ""]
+        for floor in floors:
+            lines.append(f"- Thin at floor {floor} (illustration of owner value O-3; thin means n below the floor):")
+            lines += [f"  - by n of {name}: " + ("; ".join(label(c) for c in classes if m(c) < floor) or "none") for name, m in measures]
+        lines.append(f"- Classes named `n only` (n of {N_ONLY} or less; no quantiles are printed for them):")
+        lines += [f"  - by n of {name}: " + ("; ".join(f"{label(c)} (n {m(c)})" for c in classes if m(c) <= N_ONLY) or "none")
+                  for name, m in measures]
+        lines.append("")
+    return lines
+
+
+def figures_section(table):
+    lines = ["## Elapsed hours and active hours per class", ""]
+    for f in table["families"]:
+        rows = [[label(c), figure_label(n, idle), s["n"], *cells(s)] for c in f["classes"] for n, idle, s in figure_rows(c)]
+        lines += [f"### {family_label(f)}", "", *md(["Class", "Figure", "n", "p25", "p50", "p75", "min", "max"], rows), ""]
+    return lines
+
+
+def complexity_section(table):
+    floors = table["floors"]
+    lines = ["## How time varies with complexity", "",
+             "Each row gives the p50 and p75 of one figure of a complexity class beside n, and the ratio of its p50 to the p50 of "
+             "the next-lower complexity class of the same issue type, with both n. A row is thin at a floor when the smaller of "
+             "its two n is below it.", ""]
+    for f in table["families"]:
+        lines += [f"### {family_label(f)}", ""]
+        looked_up = {(r["issue_type"], r["complexity"], r["figure"], r["idle_seconds"]): r for r in f["ratios"]}
+        for issue_type in dict.fromkeys(c["issue_type"] for c in f["classes"]):
+            rows = []
+            for c in (c for c in f["classes"] if c["issue_type"] == issue_type):
+                for name, idle, s in figure_rows(c):
+                    r = looked_up.get((issue_type, c["complexity"], name, idle))
+                    small = s["n"] if r is None else min(r["n"], r["n_lower"])
+                    show = "n only" if s["n"] <= N_ONLY else fmt(s["p50"])
+                    ratio = "-" if r is None else "n only" if small <= N_ONLY else fmt(r["ratio"])
+                    rows.append([c["complexity"] or "none", figure_label(name, idle), s["n"], show,
+                                 "n only" if s["n"] <= N_ONLY else fmt(s["p75"]),
+                                 "-" if r is None else r["lower_complexity"], "-" if r is None else r["n_lower"], ratio,
+                                 flag(small, floors)])
+            lines += [f"#### {issue_type or 'no type'}", "", *md(
+                ["Complexity", "Figure", "n", "p50", "p75", "Lower class", "n of lower class", "Ratio p50 / lower p50", "Thin"],
+                rows), ""]
+    return lines
+
+
+def overhead_section(table):
+    a = table["allowance_illustration"]
+    lines = ["## Overhead on top of working time", "",
+             "Overhead is time outside active time: waiting for a human reply, interruptions and downtime between sessions. It is "
+             "measured only for records with complete coverage, never folded into active hours, and n is given beside each figure. "
+             "Other idle time is not overhead and is not in this table. UNVERIFIED: a long wait for a tool can be counted as a "
+             "human wait, because message content may not be read. A share is the overhead hours divided by the active hours "
+             "of the same record, so a record with zero active hours has no share (its n is lower).", ""]
+    for f in table["families"]:
+        lines += [f"### {family_label(f)}", ""]
+        rows, empty = [], []
+        for c in f["classes"]:
+            if c["by_threshold"][0]["active_hours"]["n"] == 0:
+                empty.append(label(c))
+                continue
+            for e in c["by_threshold"]:
+                rows += [[label(c), e["idle_seconds"], LABELS[name], e[name]["n"], *cells(e[name])] for name in OVERHEAD_FIGURES]
+        if rows:
+            lines += [*md(["Class", "Idle seconds", "Figure", "n", "p25", "p50", "p75", "min", "max"], rows), ""]
+        if empty:
+            lines += ["No record with complete coverage (n 0): " + "; ".join(empty), ""]
+    lines += ["### Illustration of the standard allowance (owner value A-5)", "",
+              f"Rule stored in policy.json: {a['rule']}.", ""]
+    if "text" in a:
+        lines.append(f"{a['text']} (n {a['n']} qualifying records at idle {a['idle_seconds']} s).")
+    else:
+        pct = a["percent"]
+        lines.append(
+            f"Computed, not chosen: at idle {a['idle_seconds']} s, over n {a['n']} records with complete coverage, the median share "
+            f"of active hours is, rounded to the nearest 5 percentage points: human wait {pct['human_wait']} percent, "
+            f"interruption {pct['interruption']} percent, downtime {pct['downtime']} percent, all overhead {pct['overhead']} "
+            "percent. Each is its own median, so the parts need not add up to the total.")
+    return [*lines, ""]
+
+
+def render(table):
+    n = k = table["counts"]
+    floors = table["floors"]
+    head = [
+        f"# Class table of snapshot {table['snapshot_id']}", "",
+        f"This table is built from the {n['records']} records of public repositories of the snapshot; {k['non_public_records_not_included']} "
+        "records of non-public repositories are not in it, because a quantile of a class with one non-public record would expose that "
+        f"record, and their figures stay in local files that are never committed. {n['active_authoritative']} records have "
+        f"authoritative active hours (transcript coverage complete) and {n['elapsed_only']} have elapsed time only. Elapsed hours are "
+        f"reported at both clock ends: at merge (start to the merge of the last linked pull request, n {n['elapsed_merge']}) and at "
+        f"close (start to the close of the issue, n {n['elapsed_close']}).", "",
+        "Every quantile is the nearest-rank element floor((n-1)p) of the sorted list, for p25, p50 and p75, beside the minimum and "
+        f"maximum. Idle thresholds ({', '.join(str(t) for t in table['idle_thresholds_seconds'])} s) are illustrations of owner value "
+        f"O-1, shown side by side and not chosen. The floors {', '.join(str(f) for f in floors)} are an illustration of owner value "
+        "O-3; no floor is applied. A class with n of 2 or less is printed as `n only`. Report figures are rounded to three decimals; "
+        "table.json holds six.", ""]
+    return "\n".join([*head, *sample_section(table, floors), *figures_section(table), *complexity_section(table),
+                      *overhead_section(table)]).rstrip("\n") + "\n"
+
+
+# ---- files ----
+
+def load(path):
+    return [json.loads(line, parse_float=Decimal) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
+
+
+def run(folder, families=FAMILIES):
+    """Build both files in a finalized snapshot folder (``<estimation root>/dataset/<id>``)."""
+    folder = Path(folder)
+    policy, policy_sha, _ = build_dataset.check_policy(folder.resolve().parents[1])
+    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
+    if manifest["policy_sha256"] != policy_sha or manifest["snapshot_id"] != folder.name:
+        raise TableError(f"{folder}: the manifest does not match policy.json or the folder name")
+    table = build_table(load(folder / "dataset.jsonl"), policy, manifest, families)
+    (folder / "table.json").write_text(build_dataset.dumps(table) + "\n", encoding="utf-8")
+    (folder / "table-report.md").write_text(render(table), encoding="utf-8")
+    return table
+
+
+if __name__ == "__main__":
+    if len(sys.argv) != 2:
+        sys.exit("usage: table.py <snapshot folder>")
+    result = run(sys.argv[1])
+    print(f"table of snapshot {result['snapshot_id']}: {result['counts']['records']} records, "
+          f"{result['counts']['active_authoritative']} with authoritative active hours")
diff --git a/.dev/estimation/tools/test_table.py b/.dev/estimation/tools/test_table.py
new file mode 100644
index 000000000..e098802ed
--- /dev/null
+++ b/.dev/estimation/tools/test_table.py
@@ -0,0 +1,346 @@
+import json
+import re
+import shutil
+from datetime import datetime, timedelta
+from decimal import Decimal
+from pathlib import Path
+
+import pytest
+
+from tools import build_dataset as bd
+from tools import table as tb
+
+ESTIMATION = Path(__file__).resolve().parents[1]
+POLICY = json.loads((ESTIMATION / "policy.json").read_text())
+THRESHOLDS = POLICY["idle_thresholds_seconds"]["illustration"]
+SID = "abc123def456"
+
+
+def dec(x):
+    return Decimal(x).quantize(tb.Q)
+
+
+def stamp(hours):
+    return (datetime(2026, 1, 1) + timedelta(hours=float(hours))).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+def rec(n, itype="Feature", word="simple", merge=None, close=1, active=None, wait=0, intr=0, down=0):
+    """A record that starts at hour 0; ``merge`` None makes it a close-only record; ``active`` None is partial coverage."""
+    complete = active is not None
+
+    def per(field, value):
+        return [{"idle_seconds": T, field: dec(value) if complete else None} for T in THRESHOLDS]
+
+    return {
+        "record_key": f"ironbellyorg/ironclaude#{n}", "issue_url": f"https://github.com/IronbellyOrg/IronClaude/issues/{n}",
+        "issue_number": n, "issue_type": itype, "claim_complexity": word, "start_at": stamp(0), "closed_at": stamp(close),
+        "end_at": stamp(close if merge is None else merge), "end_kind": "close" if merge is None else "last-linked-pr-merge",
+        "elapsed_hours": dec(close if merge is None else merge), "active_coverage": "complete" if complete else "partial",
+        "active_hours_by_threshold": [{"idle_seconds": T, "union_hours": dec(active) if complete else None,
+                                       "summed_hours": dec(active) if complete else None} for T in THRESHOLDS],
+        "human_wait_hours_by_threshold": per("hours", wait), "interruption_hours_by_threshold": per("hours", intr),
+        "downtime_hours_by_threshold": per("hours", down),
+    }
+
+
+def population():
+    """Five simple and five medium Feature records with complete coverage (hand-computed below), three others."""
+    recs = []
+    for i in range(1, 6):  # simple: merge i, close i + 0.5, active i, wait 25 %, interruption 10 %, downtime 5 %
+        recs.append(rec(i, word="simple", merge=i, close=i + 0.5, active=i, wait=0.25 * i, intr=0.1 * i, down=0.05 * i))
+    for i in range(1, 6):  # medium: merge 2i, close 2i + 1, active 3i, wait 50 %, interruption 10 %, downtime 0
+        recs.append(rec(5 + i, word="medium", merge=2 * i, close=2 * i + 1, active=3 * i, wait=1.5 * i, intr=0.3 * i))
+    recs.append(rec(11, "Bug", "simple", merge=7, close=8))
+    recs.append(rec(12, None, "complex", merge=None, close=9))
+    recs.append(rec(13, "Feature", "complex", merge=3, close=4))
+    return recs
+
+
+def snapshot(tmp_path, recs, non_public=4):
+    root = tmp_path / "estimation"
+    folder = root / "dataset" / SID
+    folder.mkdir(parents=True)
+    shutil.copy(ESTIMATION / "policy.json", root / "policy.json")
+    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
+    (root / "policy-hash.txt").write_text(f"{digest} initial freeze\n")
+    manifest = {"snapshot_id": SID, "policy_sha256": digest, "repositories": [
+        {"repository": "o/pub", "visibility": "public", "included": len(recs)},
+        {"repository": "o/priv", "visibility": "non_public", "included": non_public}]}
+    (folder / "manifest.json").write_text(json.dumps(manifest))
+    (folder / "dataset.jsonl").write_text(bd.jsonl(recs))
+    return folder
+
+
+def built(tmp_path, recs=None, **kw):
+    folder = snapshot(tmp_path, recs if recs is not None else population())
+    return folder, tb.run(folder, **kw)
+
+
+def classes(table, family=0):
+    return {(c["issue_type"], c["complexity"]): c for c in table["families"][family]["classes"]}
+
+
+def at_idle(c, idle):
+    return next(e for e in c["by_threshold"] if e["idle_seconds"] == idle)
+
+
+def section(text, heading):
+    body = text.split(f"\n{heading}\n", 1)[1]
+    return re.split(r"\n## ", body, 1)[0]
+
+
+def rows(text):
+    return [[c.strip() for c in ln.strip("|").split("|")] for ln in text.splitlines()
+            if ln.startswith("| ") and not ln.startswith("| ---") and not ln.startswith("| Class") and not ln.startswith("| Complexity")]
+
+
+# ---- quantiles ----
+
+def test_quantiles_are_the_nearest_rank_elements_of_a_fixed_list():
+    s = tb.stats([17, 3, 9, 1, 13, 5, 11, 7, 15])  # sorted 1, 3, ..., 17; indices floor(8 * 0.25), floor(8 * 0.5), floor(8 * 0.75)
+    assert s == {"n": 9, "min": 1, "p25": 5, "p50": 9, "p75": 13, "max": 17}
+    s = tb.stats([60, 10, 50, 20, 40, 30])  # n 6: indices floor(5 * 0.25) = 1, floor(2.5) = 2, floor(3.75) = 3
+    assert (s["p25"], s["p50"], s["p75"]) == (20, 30, 40)
+
+
+def test_n_of_zero_one_and_two():
+    assert tb.stats([]) == {"n": 0, "min": None, "max": None, "p25": None, "p50": None, "p75": None}
+    assert tb.stats([8]) == {"n": 1, "min": 8, "max": 8, "p25": 8, "p50": 8, "p75": 8}
+    # n 2: floor(0.25) = floor(0.5) = floor(0.75) = 0, so every quantile is the smaller value
+    assert tb.stats([8, 4]) == {"n": 2, "min": 4, "max": 8, "p25": 4, "p50": 4, "p75": 4}
+
+
+def test_a_class_with_all_values_equal():
+    s = tb.stats([Decimal("2.500000")] * 7)
+    assert s["n"] == 7 and {s["min"], s["p25"], s["p50"], s["p75"], s["max"]} == {Decimal("2.500000")}
+
+
+def test_the_quantile_names_come_from_the_policy():
+    assert [q for q, _ in tb.QUANTILES] == POLICY["range_quantiles"]["illustration"]
+    changed = json.loads(json.dumps(POLICY))
+    changed["range_quantiles"]["illustration"] = ["p10", "p50"]
+    with pytest.raises(tb.TableError):
+        tb.build_table([], changed, {"snapshot_id": SID, "repositories": []})
+
+
+# ---- figures per class ----
+
+def test_class_figures_equal_hand_computed_values(tmp_path):
+    _, table = built(tmp_path)
+    simple, medium = classes(table)[("Feature", "simple")], classes(table)[("Feature", "medium")]
+    assert simple["n_records"] == 5
+    assert simple["elapsed_merge_hours"] == {"n": 5, "min": dec(1), "p25": dec(2), "p50": dec(3), "p75": dec(4), "max": dec(5)}
+    assert simple["elapsed_close_hours"]["p50"] == dec("3.5") and medium["elapsed_close_hours"]["p50"] == dec(7)
+    assert at_idle(simple, 900)["active_hours"] == {"n": 5, "min": dec(1), "p25": dec(2), "p50": dec(3), "p75": dec(4), "max": dec(5)}
+    assert at_idle(medium, 900)["active_hours"]["p50"] == dec(9)
+
+
+def test_the_class_to_class_p50_ratio_with_both_n(tmp_path):
+    _, table = built(tmp_path)
+    found = {(r["complexity"], r["figure"], r["idle_seconds"]): r for r in table["families"][0]["ratios"]
+             if r["issue_type"] == "Feature"}
+    merge = found[("medium", "elapsed_merge_hours", None)]  # 6 / 3
+    assert merge["ratio"] == dec(2) and (merge["n"], merge["n_lower"], merge["lower_complexity"]) == (5, 5, "simple")
+    assert found[("medium", "elapsed_close_hours", None)]["ratio"] == dec(2)  # 7 / 3.5
+    for idle in THRESHOLDS:
+        assert found[("medium", "active_hours", idle)]["ratio"] == dec(3)  # 9 / 3
+    top = found[("complex", "elapsed_merge_hours", None)]  # Feature / complex holds one record: 3 / 6, with n 1 beside n 5
+    assert top["ratio"] == dec("0.5") and (top["n"], top["n_lower"], top["lower_complexity"]) == (1, 5, "medium")
+    assert not any(r["complexity"] == "simple" for r in table["families"][0]["ratios"])  # the lowest word has no lower class
+
+
+def test_a_ratio_to_an_empty_or_zero_lower_p50_is_null(tmp_path):
+    recs = [rec(1, word="simple", merge=0, close=1), rec(2, word="medium", merge=4, close=5)]
+    _, table = built(tmp_path, recs)
+    merge = next(r for r in table["families"][0]["ratios"] if r["figure"] == "elapsed_merge_hours")
+    assert merge["ratio"] is None and (merge["n"], merge["n_lower"]) == (1, 1)
+    active = next(r for r in table["families"][0]["ratios"] if r["figure"] == "active_hours")
+    assert active["ratio"] is None and (active["n"], active["n_lower"]) == (0, 0)
+
+
+def test_overhead_share_is_overhead_hours_over_active_hours(tmp_path):
+    _, table = built(tmp_path)
+    simple, medium = classes(table)[("Feature", "simple")], classes(table)[("Feature", "medium")]
+    e = at_idle(simple, 1800)
+    assert e["overhead_hours"]["p50"] == dec("1.2")  # (0.75 + 0.3 + 0.15) for the record with 3 active hours
+    assert e["overhead_share"] == {"n": 5, "min": dec("0.4"), "p25": dec("0.4"), "p50": dec("0.4"), "p75": dec("0.4"), "max": dec("0.4")}
+    assert (e["human_wait_share"]["p50"], e["interruption_share"]["p50"], e["downtime_share"]["p50"]) == (dec("0.25"), dec("0.1"), dec("0.05"))
+    assert at_idle(medium, 300)["overhead_share"]["p50"] == dec("0.6") and at_idle(medium, 300)["downtime_hours"]["p50"] == 0
+
+
+def test_share_is_computed_in_whole_seconds_and_a_zero_active_record_has_none():
+    assert tb.share(dec("0.333333"), dec(1)) == dec("0.333333")
+    assert tb.share(dec(1), dec(0)) is None
+    zero = tb.figures(rec(1, merge=1, close=1, active=0, wait=0), THRESHOLDS)["by_threshold"][900]
+    assert "overhead_share" not in zero and zero["overhead_hours"] == 0 and zero["active_hours"] == 0
+
+
+def test_only_complete_records_enter_the_active_and_overhead_figures(tmp_path):
+    _, table = built(tmp_path)
+    bug = classes(table)[("Bug", "simple")]
+    assert bug["n_records"] == 1 and bug["elapsed_merge_hours"]["n"] == 1 and at_idle(bug, 900)["active_hours"]["n"] == 0
+    assert at_idle(bug, 900)["overhead_share"]["p50"] is None
+
+
+def test_close_only_records_have_the_close_end_but_not_the_merge_end(tmp_path):
+    _, table = built(tmp_path)
+    c = classes(table)[(None, "complex")]
+    assert c["elapsed_merge_hours"]["n"] == 0 and c["elapsed_close_hours"]["p50"] == dec(9)
+    assert table["counts"] == {"records": 13, "active_authoritative": 10, "elapsed_only": 3, "elapsed_merge": 12,
+                               "elapsed_close": 13, "non_public_records_not_included": 4}
+
+
+def test_class_order_is_fixed_with_no_type_last_and_complexity_words_in_order(tmp_path):
+    recs = [rec(1, None, "simple"), rec(2, "Feature", "complex"), rec(3, "Bug", "medium"), rec(4, "Feature", "simple"),
+            rec(5, "Bug", "simple"), rec(6, "Feature", None)]
+    _, table = built(tmp_path, recs)
+    assert [(c["issue_type"], c["complexity"]) for c in table["families"][0]["classes"]] == [
+        ("Bug", "simple"), ("Bug", "medium"), ("Feature", "simple"), ("Feature", "complex"), ("Feature", None), (None, "simple")]
+
+
+# ---- the allowance illustration ----
+
+def test_the_allowance_illustration_follows_the_stored_rule(tmp_path):
+    _, table = built(tmp_path)
+    a = table["allowance_illustration"]
+    # 10 complete records at the middle threshold; sorted shares, element floor(9 * 0.5) = 4
+    assert (a["idle_seconds"], a["n"]) == (900, 10) and a["rule"] == POLICY["standard_allowance"]["illustration_rule"]
+    assert a["percent"] == {"human_wait": 25, "interruption": 10, "downtime": 0, "overhead": 40}
+    assert a["median_share"]["overhead"] == dec("0.4")
+
+
+def test_fewer_than_five_qualifying_records_give_no_illustration(tmp_path):
+    folder, table = built(tmp_path, population()[:4] + population()[10:])
+    assert table["allowance_illustration"]["text"] == "no illustration: fewer than 5 records"
+    assert "percent" not in table["allowance_illustration"]
+    assert "no illustration: fewer than 5 records" in section((folder / "table-report.md").read_text(), "## Overhead on top of working time")
+
+
+def test_the_constants_match_the_stored_rule():
+    assert f"fewer than {tb.MIN_ILLUSTRATION} records" in POLICY["standard_allowance"]["illustration_rule"]
+    assert tb.NO_ILLUSTRATION == f"no illustration: fewer than {tb.MIN_ILLUSTRATION} records"
+
+
+def test_percent_rounds_to_the_nearest_five_points_halves_up():
+    assert [tb.round_percent(Decimal(x)) for x in ("0.12", "0.125", "0.13", "0", "1.2", "0.024", "0.026")] == [10, 15, 15, 0, 120, 0, 5]
+
+
+# ---- files ----
+
+def test_table_json_holds_no_issue_number_and_no_record_key(tmp_path):
+    folder, _ = built(tmp_path)
+    text = (folder / "table.json").read_text()
+    assert not re.search(r"#\d", text) and "record_key" not in text and "issues/" not in text
+    assert '"thin"' not in text
+    assert text.endswith("}\n") and text.count("\n") == 1
+
+
+def test_two_builds_are_byte_identical(tmp_path):
+    folder, _ = built(tmp_path)
+    first = {n: (folder / n).read_bytes() for n in ("table.json", "table-report.md")}
+    for n in first:
+        (folder / n).unlink()
+    tb.run(folder)
+    assert {n: (folder / n).read_bytes() for n in first} == first
+    assert first["table-report.md"].endswith(b"\n") and not first["table-report.md"].endswith(b"\n\n")
+    assert not any(line != line.rstrip() for line in first["table-report.md"].decode().splitlines())
+    assert not re.search(r"20\d\d-\d\d-\d\dT", first["table.json"].decode())  # no run timestamp
+
+
+def test_the_first_paragraph_states_the_counts_and_the_public_only_rule(tmp_path):
+    folder, _ = built(tmp_path)
+    first = (folder / "table-report.md").read_text().split("\n\n")[1]
+    assert "13 records of public repositories" in first and "4 records of non-public repositories are not in it" in first
+    assert "10 records have authoritative active hours" in first and "3 have elapsed time only" in first
+    assert "at merge" in first and "at close" in first and "n 12" in first and "n 13" in first
+
+
+def test_the_report_states_n_for_every_class_and_both_clock_ends(tmp_path):
+    folder, table = built(tmp_path)
+    text = (folder / "table-report.md").read_text()
+    sizes = rows(section(text, "## Sample sizes and thin classes"))
+    assert len(sizes) == len(table["families"][0]["classes"]) and all(r[1].isdigit() for r in sizes)
+    figs = rows(section(text, "## Elapsed hours and active hours per class"))
+    assert all(r[2].isdigit() for r in figs)
+    names = {r[1] for r in figs}
+    assert {"elapsed hours at merge", "elapsed hours at close", "active hours, idle 900 s"} <= names
+
+
+def test_thin_lists_for_each_floor_and_n_only(tmp_path):
+    folder, _ = built(tmp_path)
+    text = section((folder / "table-report.md").read_text(), "## Sample sizes and thin classes")
+    lines = text.splitlines()
+
+    def active_line(header):
+        return next(lines[i + 1] for i, ln in enumerate(lines) if ln.startswith(header))
+
+    t5, t10, t15 = (active_line(f"- Thin at floor {f}") for f in (5, 10, 15))
+    assert "Feature / simple" not in t5 and "Bug / simple" in t5 and "Feature / complex" in t5  # n 5 is not below 5
+    assert "Feature / simple" in t10 and "Feature / medium" in t15
+    only = active_line("- Classes named `n only`")
+    assert "Bug / simple (n 0)" in only and "Feature / simple" not in only
+    merge_only = next(ln for ln in lines if ln.startswith("  - by n of elapsed hours at merge") and "n 1" in ln)
+    assert "Bug / simple (n 1)" in merge_only and "Feature / complex (n 1)" in merge_only
+
+
+def test_how_time_varies_with_complexity_states_n_ratio_and_thin_flags(tmp_path):
+    folder, _ = built(tmp_path)
+    text = section((folder / "table-report.md").read_text(), "## How time varies with complexity")
+    table_rows = rows(text)
+    assert table_rows and all(r[2].isdigit() for r in table_rows)
+    feature = text.split("#### Feature\n", 1)[1].split("\n#### ", 1)[0]
+    medium = next(r for r in rows(feature) if r[0] == "medium" and r[1] == "active hours, idle 900 s")
+    assert medium[2:] == ["5", "9.000", "12.000", "simple", "5", "3.000", "thin at 10, 15"]
+    merge = next(r for r in rows(feature) if r[0] == "medium" and r[1] == "elapsed hours at merge")
+    assert merge[3:8] == ["6.000", "8.000", "simple", "5", "2.000"]
+    complex_row = next(r for r in rows(feature) if r[0] == "complex" and r[1] == "elapsed hours at merge")
+    assert complex_row[3] == "n only" and complex_row[5:8] == ["medium", "5", "n only"]  # n 1 beside a lower class with n 5
+    assert "#### no type" in text and "#### Bug" in text
+
+
+def test_the_overhead_section_states_n_beside_each_figure_and_the_illustration(tmp_path):
+    folder, _ = built(tmp_path)
+    text = section((folder / "table-report.md").read_text(), "## Overhead on top of working time")
+    body = rows(text.split("### Illustration")[0])
+    assert body and all(r[3].isdigit() for r in body)
+    assert {r[2] for r in body} >= {"human wait hours", "interruption hours", "downtime hours", "overhead hours",
+                                    "overhead share (overhead / active hours)"}
+    share_row = next(r for r in body if r[0] == "Feature / simple" and r[1] == "900" and r[2].startswith("overhead share"))
+    assert share_row[3:7] == ["5", "0.400", "0.400", "0.400"]
+    assert "No record with complete coverage (n 0): Bug / simple; " in text
+    assert "human wait 25 percent, interruption 10 percent, downtime 0 percent, all overhead 40 percent" in text
+    assert POLICY["standard_allowance"]["illustration_rule"] in text
+
+
+def test_a_second_class_key_family_gets_the_same_figures_and_sections(tmp_path):
+    def word(r):
+        return "complex" if r["claim_complexity"] == "complex" or r["issue_number"] % 2 == 0 else "not-complex"
+
+    registry = {"name": "draft_registry", "words": ("not-complex", "complex"), "class_of": lambda r: (r["issue_type"], word(r))}
+    folder, table = built(tmp_path, families=(*tb.FAMILIES, registry))
+    assert [f["name"] for f in table["families"]] == ["evidence_only", "draft_registry"]
+    second = classes(table, 1)
+    assert second[("Feature", "complex")]["n_records"] + second[("Feature", "not-complex")]["n_records"] == 11
+    assert at_idle(second[("Feature", "complex")], 900)["overhead_share"]["n"] > 0
+    ratio = next(r for r in table["families"][1]["ratios"] if r["figure"] == "elapsed_merge_hours")
+    assert (ratio["complexity"], ratio["lower_complexity"]) == ("complex", "not-complex")
+    text = (folder / "table-report.md").read_text()
+    assert text.count("### issue type plus complex or not complex") == 4  # one per section
+    assert not re.search(r"#\d", (folder / "table.json").read_text())
+
+
+def test_a_manifest_that_does_not_match_the_folder_or_the_policy_is_refused(tmp_path):
+    folder = snapshot(tmp_path, population())
+    manifest = json.loads((folder / "manifest.json").read_text())
+    (folder / "manifest.json").write_text(json.dumps({**manifest, "snapshot_id": "other"}))
+    with pytest.raises(tb.TableError):
+        tb.run(folder)
+    (folder / "manifest.json").write_text(json.dumps({**manifest, "policy_sha256": "0" * 64}))
+    with pytest.raises(tb.TableError):
+        tb.run(folder)
+
+
+def test_floors_and_thresholds_come_from_the_policy(tmp_path):
+    _, table = built(tmp_path)
+    assert table["floors"] == POLICY["sample_floor"]["illustration"] == [5, 10, 15]
+    assert table["idle_thresholds_seconds"] == THRESHOLDS
diff --git a/.dev/estimation/dataset/4af79006e845/table.json b/.dev/estimation/dataset/4af79006e845/table.json
new file mode 100644
index 000000000..049bd3b8b
--- /dev/null
+++ b/.dev/estimation/dataset/4af79006e845/table.json
@@ -0,0 +1 @@
+{"allowance_illustration":{"idle_seconds":900,"median_share":{"downtime":0.000000,"human_wait":0.118413,"interruption":0.883524,"overhead":1.196205},"n":7,"percent":{"downtime":0,"human_wait":10,"interruption":90,"overhead":120},"rule":"median, over records with complete coverage, of overhead hours divided by active hours, per component, rounded to the nearest 5 percentage points, at the middle idle threshold; no illustration when fewer than 5 records qualify"},"counts":{"active_authoritative":7,"elapsed_close":55,"elapsed_merge":48,"elapsed_only":48,"non_public_records_not_included":7,"records":55},"families":[{"class_key":["issue_type","recorded_complexity_word"],"classes":[{"by_threshold":[{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":300,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}},{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":900,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}},{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":1800,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}}],"complexity":"simple","elapsed_close_hours":{"max":54.357500,"min":54.357500,"n":1,"p25":54.357500,"p50":54.357500,"p75":54.357500},"elapsed_merge_hours":{"max":46.666944,"min":46.666944,"n":1,"p25":46.666944,"p50":46.666944,"p75":46.666944},"issue_type":"Bug","n_records":1},{"by_threshold":[{"active_hours":{"max":4.283611,"min":4.283611,"n":1,"p25":4.283611,"p50":4.283611,"p75":4.283611},"downtime_hours":{"max":25.315833,"min":25.315833,"n":1,"p25":25.315833,"p50":25.315833,"p75":25.315833},"downtime_share":{"max":5.909928,"min":5.909928,"n":1,"p25":5.909928,"p50":5.909928,"p75":5.909928},"human_wait_hours":{"max":1.232778,"min":1.232778,"n":1,"p25":1.232778,"p50":1.232778,"p75":1.232778},"human_wait_share":{"max":0.287789,"min":0.287789,"n":1,"p25":0.287789,"p50":0.287789,"p75":0.287789},"idle_seconds":300,"interruption_hours":{"max":6.011111,"min":6.011111,"n":1,"p25":6.011111,"p50":6.011111,"p75":6.011111},"interruption_share":{"max":1.403281,"min":1.403281,"n":1,"p25":1.403281,"p50":1.403281,"p75":1.403281},"overhead_hours":{"max":32.559722,"min":32.559722,"n":1,"p25":32.559722,"p50":32.559722,"p75":32.559722},"overhead_share":{"max":7.600999,"min":7.600999,"n":1,"p25":7.600999,"p50":7.600999,"p75":7.600999}},{"active_hours":{"max":5.154444,"min":5.154444,"n":1,"p25":5.154444,"p50":5.154444,"p75":5.154444},"downtime_hours":{"max":25.149167,"min":25.149167,"n":1,"p25":25.149167,"p50":25.149167,"p75":25.149167},"downtime_share":{"max":4.879123,"min":4.879123,"n":1,"p25":4.879123,"p50":4.879123,"p75":4.879123},"human_wait_hours":{"max":0.751944,"min":0.751944,"n":1,"p25":0.751944,"p50":0.751944,"p75":0.751944},"human_wait_share":{"max":0.145883,"min":0.145883,"n":1,"p25":0.145883,"p50":0.145883,"p75":0.145883},"idle_seconds":900,"interruption_hours":{"max":5.844444,"min":5.844444,"n":1,"p25":5.844444,"p50":5.844444,"p75":5.844444},"interruption_share":{"max":1.133865,"min":1.133865,"n":1,"p25":1.133865,"p50":1.133865,"p75":1.133865},"overhead_hours":{"max":31.745555,"min":31.745555,"n":1,"p25":31.745555,"p50":31.745555,"p75":31.745555},"overhead_share":{"max":6.158870,"min":6.158870,"n":1,"p25":6.158870,"p50":6.158870,"p75":6.158870}},{"active_hours":{"max":6.043333,"min":6.043333,"n":1,"p25":6.043333,"p50":6.043333,"p75":6.043333},"downtime_hours":{"max":24.899167,"min":24.899167,"n":1,"p25":24.899167,"p50":24.899167,"p75":24.899167},"downtime_share":{"max":4.120105,"min":4.120105,"n":1,"p25":4.120105,"p50":4.120105,"p75":4.120105},"human_wait_hours":{"max":0.363056,"min":0.363056,"n":1,"p25":0.363056,"p50":0.363056,"p75":0.363056},"human_wait_share":{"max":0.060075,"min":0.060075,"n":1,"p25":0.060075,"p50":0.060075,"p75":0.060075},"idle_seconds":1800,"interruption_hours":{"max":5.594444,"min":5.594444,"n":1,"p25":5.594444,"p50":5.594444,"p75":5.594444},"interruption_share":{"max":0.925722,"min":0.925722,"n":1,"p25":0.925722,"p50":0.925722,"p75":0.925722},"overhead_hours":{"max":30.856667,"min":30.856667,"n":1,"p25":30.856667,"p50":30.856667,"p75":30.856667},"overhead_share":{"max":5.105902,"min":5.105902,"n":1,"p25":5.105902,"p50":5.105902,"p75":5.105902}}],"complexity":"medium","elapsed_close_hours":{"max":38.402778,"min":0.800278,"n":4,"p25":0.800278,"p50":15.928889,"p75":36.930833},"elapsed_merge_hours":{"max":36.930278,"min":0.799722,"n":4,"p25":0.799722,"p50":15.928333,"p75":35.773333},"issue_type":"Bug","n_records":4},{"by_threshold":[{"active_hours":{"max":1.441667,"min":1.441667,"n":1,"p25":1.441667,"p50":1.441667,"p75":1.441667},"downtime_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"downtime_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_hours":{"max":0.402500,"min":0.402500,"n":1,"p25":0.402500,"p50":0.402500,"p75":0.402500},"human_wait_share":{"max":0.279191,"min":0.279191,"n":1,"p25":0.279191,"p50":0.279191,"p75":0.279191},"idle_seconds":300,"interruption_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"interruption_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"overhead_hours":{"max":0.402500,"min":0.402500,"n":1,"p25":0.402500,"p50":0.402500,"p75":0.402500},"overhead_share":{"max":0.279191,"min":0.279191,"n":1,"p25":0.279191,"p50":0.279191,"p75":0.279191}},{"active_hours":{"max":1.646111,"min":1.646111,"n":1,"p25":1.646111,"p50":1.646111,"p75":1.646111},"downtime_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"downtime_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_hours":{"max":0.208333,"min":0.208333,"n":1,"p25":0.208333,"p50":0.208333,"p75":0.208333},"human_wait_share":{"max":0.126561,"min":0.126561,"n":1,"p25":0.126561,"p50":0.126561,"p75":0.126561},"idle_seconds":900,"interruption_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"interruption_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"overhead_hours":{"max":0.208333,"min":0.208333,"n":1,"p25":0.208333,"p50":0.208333,"p75":0.208333},"overhead_share":{"max":0.126561,"min":0.126561,"n":1,"p25":0.126561,"p50":0.126561,"p75":0.126561}},{"active_hours":{"max":1.854444,"min":1.854444,"n":1,"p25":1.854444,"p50":1.854444,"p75":1.854444},"downtime_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"downtime_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"idle_seconds":1800,"interruption_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"interruption_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"overhead_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"overhead_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000}}],"complexity":"complex","elapsed_close_hours":{"max":24.772222,"min":1.855000,"n":3,"p25":1.855000,"p50":14.754722,"p75":14.754722},"elapsed_merge_hours":{"max":24.771667,"min":1.854444,"n":3,"p25":1.854444,"p50":10.650556,"p75":10.650556},"issue_type":"Bug","n_records":3},{"by_threshold":[{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":300,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}},{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":900,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}},{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":1800,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}}],"complexity":"simple","elapsed_close_hours":{"max":14.634722,"min":6.663611,"n":2,"p25":6.663611,"p50":6.663611,"p75":6.663611},"elapsed_merge_hours":{"max":14.634167,"min":6.663056,"n":2,"p25":6.663056,"p50":6.663056,"p75":6.663056},"issue_type":"Feature","n_records":2},{"by_threshold":[{"active_hours":{"max":3.479167,"min":3.479167,"n":1,"p25":3.479167,"p50":3.479167,"p75":3.479167},"downtime_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"downtime_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_hours":{"max":1.024444,"min":1.024444,"n":1,"p25":1.024444,"p50":1.024444,"p75":1.024444},"human_wait_share":{"max":0.294451,"min":0.294451,"n":1,"p25":0.294451,"p50":0.294451,"p75":0.294451},"idle_seconds":300,"interruption_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"interruption_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"overhead_hours":{"max":1.024444,"min":1.024444,"n":1,"p25":1.024444,"p50":1.024444,"p75":1.024444},"overhead_share":{"max":0.294451,"min":0.294451,"n":1,"p25":0.294451,"p50":0.294451,"p75":0.294451}},{"active_hours":{"max":4.053611,"min":4.053611,"n":1,"p25":4.053611,"p50":4.053611,"p75":4.053611},"downtime_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"downtime_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_hours":{"max":0.480000,"min":0.480000,"n":1,"p25":0.480000,"p50":0.480000,"p75":0.480000},"human_wait_share":{"max":0.118413,"min":0.118413,"n":1,"p25":0.118413,"p50":0.118413,"p75":0.118413},"idle_seconds":900,"interruption_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"interruption_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"overhead_hours":{"max":0.480000,"min":0.480000,"n":1,"p25":0.480000,"p50":0.480000,"p75":0.480000},"overhead_share":{"max":0.118413,"min":0.118413,"n":1,"p25":0.118413,"p50":0.118413,"p75":0.118413}},{"active_hours":{"max":4.533611,"min":4.533611,"n":1,"p25":4.533611,"p50":4.533611,"p75":4.533611},"downtime_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"downtime_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"idle_seconds":1800,"interruption_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"interruption_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"overhead_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"overhead_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000}}],"complexity":"medium","elapsed_close_hours":{"max":23.190833,"min":3.946667,"n":6,"p25":6.730556,"p50":8.681389,"p75":10.464444},"elapsed_merge_hours":{"max":27.661944,"min":3.946111,"n":6,"p25":4.566944,"p50":5.674444,"p75":8.681111},"issue_type":"Feature","n_records":6},{"by_threshold":[{"active_hours":{"max":14.371667,"min":4.860556,"n":2,"p25":4.860556,"p50":4.860556,"p75":4.860556},"downtime_hours":{"max":0.501944,"min":0.258611,"n":2,"p25":0.258611,"p50":0.258611,"p75":0.258611},"downtime_share":{"max":0.053206,"min":0.034926,"n":2,"p25":0.034926,"p50":0.034926,"p75":0.034926},"human_wait_hours":{"max":1.330000,"min":0.617778,"n":2,"p25":0.617778,"p50":0.617778,"p75":0.617778},"human_wait_share":{"max":0.273631,"min":0.042986,"n":2,"p25":0.042986,"p50":0.042986,"p75":0.042986},"idle_seconds":300,"interruption_hours":{"max":14.941389,"min":12.203889,"n":2,"p25":12.203889,"p50":12.203889,"p75":12.203889},"interruption_share":{"max":3.074008,"min":0.849163,"n":2,"p25":0.849163,"p50":0.849163,"p75":0.849163},"overhead_hours":{"max":16.530000,"min":13.323611,"n":2,"p25":13.323611,"p50":13.323611,"p75":13.323611},"overhead_share":{"max":3.400846,"min":0.927075,"n":2,"p25":0.927075,"p50":0.927075,"p75":0.927075}},{"active_hours":{"max":15.565833,"min":6.736667,"n":2,"p25":6.736667,"p50":6.736667,"p75":6.736667},"downtime_hours":{"max":0.335278,"min":0.091944,"n":2,"p25":0.091944,"p50":0.091944,"p75":0.091944},"downtime_share":{"max":0.021539,"min":0.013648,"n":2,"p25":0.013648,"p50":0.013648,"p75":0.013648},"human_wait_hours":{"max":0.103056,"min":0.010556,"n":2,"p25":0.010556,"p50":0.010556,"p75":0.010556},"human_wait_share":{"max":0.006621,"min":0.001567,"n":2,"p25":0.001567,"p50":0.001567,"p75":0.001567},"idle_seconds":900,"interruption_hours":{"max":14.608056,"min":11.870556,"n":2,"p25":11.870556,"p50":11.870556,"p75":11.870556},"interruption_share":{"max":2.168440,"min":0.762603,"n":2,"p25":0.762603,"p50":0.762603,"p75":0.762603},"overhead_hours":{"max":14.710556,"min":12.308890,"n":2,"p25":12.308890,"p50":12.308890,"p75":12.308890},"overhead_share":{"max":2.183655,"min":0.790763,"n":2,"p25":0.790763,"p50":0.790763,"p75":0.790763}},{"active_hours":{"max":16.418889,"min":7.339167,"n":2,"p25":7.339167,"p50":7.339167,"p75":7.339167},"downtime_hours":{"max":0.085278,"min":0.000000,"n":2,"p25":0.000000,"p50":0.000000,"p75":0.000000},"downtime_share":{"max":0.005194,"min":0.000000,"n":2,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_hours":{"max":0.000000,"min":0.000000,"n":2,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_share":{"max":0.000000,"min":0.000000,"n":2,"p25":0.000000,"p50":0.000000,"p75":0.000000},"idle_seconds":1800,"interruption_hours":{"max":14.108056,"min":11.370556,"n":2,"p25":11.370556,"p50":11.370556,"p75":11.370556},"interruption_share":{"max":1.922297,"min":0.692529,"n":2,"p25":0.692529,"p50":0.692529,"p75":0.692529},"overhead_hours":{"max":14.108056,"min":11.455834,"n":2,"p25":11.455834,"p50":11.455834,"p75":11.455834},"overhead_share":{"max":1.922297,"min":0.697723,"n":2,"p25":0.697723,"p50":0.697723,"p75":0.697723}}],"complexity":"complex","elapsed_close_hours":{"max":74.165000,"min":4.310278,"n":11,"p25":8.651111,"p50":16.378056,"p75":24.261111},"elapsed_merge_hours":{"max":40.550833,"min":4.309722,"n":10,"p25":10.455000,"p50":19.550556,"p75":24.730833},"issue_type":"Feature","n_records":11},{"by_threshold":[{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":300,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}},{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":900,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}},{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":1800,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}}],"complexity":"simple","elapsed_close_hours":{"max":10.577500,"min":9.745278,"n":2,"p25":9.745278,"p50":9.745278,"p75":9.745278},"elapsed_merge_hours":{"max":10.576944,"min":9.744722,"n":2,"p25":9.744722,"p50":9.744722,"p75":9.744722},"issue_type":"Task","n_records":2},{"by_threshold":[{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":300,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}},{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":900,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}},{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":1800,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}}],"complexity":"medium","elapsed_close_hours":{"max":2.893056,"min":2.893056,"n":1,"p25":2.893056,"p50":2.893056,"p75":2.893056},"elapsed_merge_hours":{"max":2.706389,"min":2.706389,"n":1,"p25":2.706389,"p50":2.706389,"p75":2.706389},"issue_type":"Task","n_records":1},{"by_threshold":[{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":300,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}},{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":900,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}},{"active_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"downtime_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"human_wait_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"idle_seconds":1800,"interruption_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"interruption_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"overhead_share":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null}}],"complexity":"simple","elapsed_close_hours":{"max":15.160833,"min":0.039722,"n":5,"p25":0.495000,"p50":0.879722,"p75":0.879722},"elapsed_merge_hours":{"max":null,"min":null,"n":0,"p25":null,"p50":null,"p75":null},"issue_type":null,"n_records":5},{"by_threshold":[{"active_hours":{"max":4.337222,"min":4.337222,"n":1,"p25":4.337222,"p50":4.337222,"p75":4.337222},"downtime_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"downtime_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_hours":{"max":2.055000,"min":2.055000,"n":1,"p25":2.055000,"p50":2.055000,"p75":2.055000},"human_wait_share":{"max":0.473806,"min":0.473806,"n":1,"p25":0.473806,"p50":0.473806,"p75":0.473806},"idle_seconds":300,"interruption_hours":{"max":4.654722,"min":4.654722,"n":1,"p25":4.654722,"p50":4.654722,"p75":4.654722},"interruption_share":{"max":1.073204,"min":1.073204,"n":1,"p25":1.073204,"p50":1.073204,"p75":1.073204},"overhead_hours":{"max":6.709722,"min":6.709722,"n":1,"p25":6.709722,"p50":6.709722,"p75":6.709722},"overhead_share":{"max":1.547009,"min":1.547009,"n":1,"p25":1.547009,"p50":1.547009,"p75":1.547009}},{"active_hours":{"max":5.079722,"min":5.079722,"n":1,"p25":5.079722,"p50":5.079722,"p75":5.079722},"downtime_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"downtime_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_hours":{"max":1.588333,"min":1.588333,"n":1,"p25":1.588333,"p50":1.588333,"p75":1.588333},"human_wait_share":{"max":0.312681,"min":0.312681,"n":1,"p25":0.312681,"p50":0.312681,"p75":0.312681},"idle_seconds":900,"interruption_hours":{"max":4.488056,"min":4.488056,"n":1,"p25":4.488056,"p50":4.488056,"p75":4.488056},"interruption_share":{"max":0.883524,"min":0.883524,"n":1,"p25":0.883524,"p50":0.883524,"p75":0.883524},"overhead_hours":{"max":6.076389,"min":6.076389,"n":1,"p25":6.076389,"p50":6.076389,"p75":6.076389},"overhead_share":{"max":1.196205,"min":1.196205,"n":1,"p25":1.196205,"p50":1.196205,"p75":1.196205}},{"active_hours":{"max":5.579722,"min":5.579722,"n":1,"p25":5.579722,"p50":5.579722,"p75":5.579722},"downtime_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"downtime_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_hours":{"max":1.338333,"min":1.338333,"n":1,"p25":1.338333,"p50":1.338333,"p75":1.338333},"human_wait_share":{"max":0.239857,"min":0.239857,"n":1,"p25":0.239857,"p50":0.239857,"p75":0.239857},"idle_seconds":1800,"interruption_hours":{"max":4.238056,"min":4.238056,"n":1,"p25":4.238056,"p50":4.238056,"p75":4.238056},"interruption_share":{"max":0.759546,"min":0.759546,"n":1,"p25":0.759546,"p50":0.759546,"p75":0.759546},"overhead_hours":{"max":5.576389,"min":5.576389,"n":1,"p25":5.576389,"p50":5.576389,"p75":5.576389},"overhead_share":{"max":0.999403,"min":0.999403,"n":1,"p25":0.999403,"p50":0.999403,"p75":0.999403}}],"complexity":"medium","elapsed_close_hours":{"max":27.566389,"min":1.660278,"n":8,"p25":4.035000,"p50":8.128056,"p75":13.760556},"elapsed_merge_hours":{"max":18.066667,"min":1.659722,"n":8,"p25":4.034722,"p50":8.127778,"p75":11.187778},"issue_type":null,"n_records":8},{"by_threshold":[{"active_hours":{"max":0.233889,"min":0.233889,"n":1,"p25":0.233889,"p50":0.233889,"p75":0.233889},"downtime_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"downtime_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"idle_seconds":300,"interruption_hours":{"max":8.462222,"min":8.462222,"n":1,"p25":8.462222,"p50":8.462222,"p75":8.462222},"interruption_share":{"max":36.180523,"min":36.180523,"n":1,"p25":36.180523,"p50":36.180523,"p75":36.180523},"overhead_hours":{"max":8.462222,"min":8.462222,"n":1,"p25":8.462222,"p50":8.462222,"p75":8.462222},"overhead_share":{"max":36.180523,"min":36.180523,"n":1,"p25":36.180523,"p50":36.180523,"p75":36.180523}},{"active_hours":{"max":0.400556,"min":0.400556,"n":1,"p25":0.400556,"p50":0.400556,"p75":0.400556},"downtime_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"downtime_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"idle_seconds":900,"interruption_hours":{"max":8.295556,"min":8.295556,"n":1,"p25":8.295556,"p50":8.295556,"p75":8.295556},"interruption_share":{"max":20.710125,"min":20.710125,"n":1,"p25":20.710125,"p50":20.710125,"p75":20.710125},"overhead_hours":{"max":8.295556,"min":8.295556,"n":1,"p25":8.295556,"p50":8.295556,"p75":8.295556},"overhead_share":{"max":20.710125,"min":20.710125,"n":1,"p25":20.710125,"p50":20.710125,"p75":20.710125}},{"active_hours":{"max":0.650556,"min":0.650556,"n":1,"p25":0.650556,"p50":0.650556,"p75":0.650556},"downtime_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"downtime_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_hours":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"human_wait_share":{"max":0.000000,"min":0.000000,"n":1,"p25":0.000000,"p50":0.000000,"p75":0.000000},"idle_seconds":1800,"interruption_hours":{"max":8.045556,"min":8.045556,"n":1,"p25":8.045556,"p50":8.045556,"p75":8.045556},"interruption_share":{"max":12.367208,"min":12.367208,"n":1,"p25":12.367208,"p50":12.367208,"p75":12.367208},"overhead_hours":{"max":8.045556,"min":8.045556,"n":1,"p25":8.045556,"p50":8.045556,"p75":8.045556},"overhead_share":{"max":12.367208,"min":12.367208,"n":1,"p25":12.367208,"p50":12.367208,"p75":12.367208}}],"complexity":"complex","elapsed_close_hours":{"max":373.068889,"min":3.202222,"n":12,"p25":8.696667,"p50":16.369722,"p75":49.972500},"elapsed_merge_hours":{"max":49.971944,"min":3.201944,"n":11,"p25":7.076111,"p50":12.732222,"p75":21.576944},"issue_type":null,"n_records":12}],"name":"evidence_only","ratios":[{"complexity":"medium","figure":"elapsed_merge_hours","idle_seconds":null,"issue_type":"Bug","lower_complexity":"simple","n":4,"n_lower":1,"ratio":0.341319},{"complexity":"medium","figure":"elapsed_close_hours","idle_seconds":null,"issue_type":"Bug","lower_complexity":"simple","n":4,"n_lower":1,"ratio":0.293039},{"complexity":"medium","figure":"active_hours","idle_seconds":300,"issue_type":"Bug","lower_complexity":"simple","n":1,"n_lower":0,"ratio":null},{"complexity":"medium","figure":"active_hours","idle_seconds":900,"issue_type":"Bug","lower_complexity":"simple","n":1,"n_lower":0,"ratio":null},{"complexity":"medium","figure":"active_hours","idle_seconds":1800,"issue_type":"Bug","lower_complexity":"simple","n":1,"n_lower":0,"ratio":null},{"complexity":"complex","figure":"elapsed_merge_hours","idle_seconds":null,"issue_type":"Bug","lower_complexity":"medium","n":3,"n_lower":4,"ratio":0.668655},{"complexity":"complex","figure":"elapsed_close_hours","idle_seconds":null,"issue_type":"Bug","lower_complexity":"medium","n":3,"n_lower":4,"ratio":0.926287},{"complexity":"complex","figure":"active_hours","idle_seconds":300,"issue_type":"Bug","lower_complexity":"medium","n":1,"n_lower":1,"ratio":0.336554},{"complexity":"complex","figure":"active_hours","idle_seconds":900,"issue_type":"Bug","lower_complexity":"medium","n":1,"n_lower":1,"ratio":0.319358},{"complexity":"complex","figure":"active_hours","idle_seconds":1800,"issue_type":"Bug","lower_complexity":"medium","n":1,"n_lower":1,"ratio":0.306858},{"complexity":"medium","figure":"elapsed_merge_hours","idle_seconds":null,"issue_type":"Feature","lower_complexity":"simple","n":6,"n_lower":2,"ratio":0.851628},{"complexity":"medium","figure":"elapsed_close_hours","idle_seconds":null,"issue_type":"Feature","lower_complexity":"simple","n":6,"n_lower":2,"ratio":1.302805},{"complexity":"medium","figure":"active_hours","idle_seconds":300,"issue_type":"Feature","lower_complexity":"simple","n":1,"n_lower":0,"ratio":null},{"complexity":"medium","figure":"active_hours","idle_seconds":900,"issue_type":"Feature","lower_complexity":"simple","n":1,"n_lower":0,"ratio":null},{"complexity":"medium","figure":"active_hours","idle_seconds":1800,"issue_type":"Feature","lower_complexity":"simple","n":1,"n_lower":0,"ratio":null},{"complexity":"complex","figure":"elapsed_merge_hours","idle_seconds":null,"issue_type":"Feature","lower_complexity":"medium","n":10,"n_lower":6,"ratio":3.445369},{"complexity":"complex","figure":"elapsed_close_hours","idle_seconds":null,"issue_type":"Feature","lower_complexity":"medium","n":11,"n_lower":6,"ratio":1.886571},{"complexity":"complex","figure":"active_hours","idle_seconds":300,"issue_type":"Feature","lower_complexity":"medium","n":2,"n_lower":1,"ratio":1.397046},{"complexity":"complex","figure":"active_hours","idle_seconds":900,"issue_type":"Feature","lower_complexity":"medium","n":2,"n_lower":1,"ratio":1.661893},{"complexity":"complex","figure":"active_hours","idle_seconds":1800,"issue_type":"Feature","lower_complexity":"medium","n":2,"n_lower":1,"ratio":1.618835},{"complexity":"medium","figure":"elapsed_merge_hours","idle_seconds":null,"issue_type":"Task","lower_complexity":"simple","n":1,"n_lower":2,"ratio":0.277729},{"complexity":"medium","figure":"elapsed_close_hours","idle_seconds":null,"issue_type":"Task","lower_complexity":"simple","n":1,"n_lower":2,"ratio":0.296867},{"complexity":"medium","figure":"active_hours","idle_seconds":300,"issue_type":"Task","lower_complexity":"simple","n":0,"n_lower":0,"ratio":null},{"complexity":"medium","figure":"active_hours","idle_seconds":900,"issue_type":"Task","lower_complexity":"simple","n":0,"n_lower":0,"ratio":null},{"complexity":"medium","figure":"active_hours","idle_seconds":1800,"issue_type":"Task","lower_complexity":"simple","n":0,"n_lower":0,"ratio":null},{"complexity":"medium","figure":"elapsed_merge_hours","idle_seconds":null,"issue_type":null,"lower_complexity":"simple","n":8,"n_lower":0,"ratio":null},{"complexity":"medium","figure":"elapsed_close_hours","idle_seconds":null,"issue_type":null,"lower_complexity":"simple","n":8,"n_lower":5,"ratio":9.239346},{"complexity":"medium","figure":"active_hours","idle_seconds":300,"issue_type":null,"lower_complexity":"simple","n":1,"n_lower":0,"ratio":null},{"complexity":"medium","figure":"active_hours","idle_seconds":900,"issue_type":null,"lower_complexity":"simple","n":1,"n_lower":0,"ratio":null},{"complexity":"medium","figure":"active_hours","idle_seconds":1800,"issue_type":null,"lower_complexity":"simple","n":1,"n_lower":0,"ratio":null},{"complexity":"complex","figure":"elapsed_merge_hours","idle_seconds":null,"issue_type":null,"lower_complexity":"medium","n":11,"n_lower":8,"ratio":1.566507},{"complexity":"complex","figure":"elapsed_close_hours","idle_seconds":null,"issue_type":null,"lower_complexity":"medium","n":12,"n_lower":8,"ratio":2.013978},{"complexity":"complex","figure":"active_hours","idle_seconds":300,"issue_type":null,"lower_complexity":"medium","n":1,"n_lower":1,"ratio":0.053926},{"complexity":"complex","figure":"active_hours","idle_seconds":900,"issue_type":null,"lower_complexity":"medium","n":1,"n_lower":1,"ratio":0.078854},{"complexity":"complex","figure":"active_hours","idle_seconds":1800,"issue_type":null,"lower_complexity":"medium","n":1,"n_lower":1,"ratio":0.116593}],"words":["simple","medium","complex"]}],"floors":[5,10,15],"idle_thresholds_seconds":[300,900,1800],"population":"public repositories only","quantiles":["p25","p50","p75"],"schema_version":"1","snapshot_id":"4af79006e845"}
diff --git a/.dev/estimation/dataset/4af79006e845/table-report.md b/.dev/estimation/dataset/4af79006e845/table-report.md
new file mode 100644
index 000000000..5d6eb5f10
--- /dev/null
+++ b/.dev/estimation/dataset/4af79006e845/table-report.md
@@ -0,0 +1,290 @@
+# Class table of snapshot 4af79006e845
+
+This table is built from the 55 records of public repositories of the snapshot; 7 records of non-public repositories are not in it, because a quantile of a class with one non-public record would expose that record, and their figures stay in local files that are never committed. 7 records have authoritative active hours (transcript coverage complete) and 48 have elapsed time only. Elapsed hours are reported at both clock ends: at merge (start to the merge of the last linked pull request, n 48) and at close (start to the close of the issue, n 55).
+
+Every quantile is the nearest-rank element floor((n-1)p) of the sorted list, for p25, p50 and p75, beside the minimum and maximum. Idle thresholds (300, 900, 1800 s) are illustrations of owner value O-1, shown side by side and not chosen. The floors 5, 10, 15 are an illustration of owner value O-3; no floor is applied. A class with n of 2 or less is printed as `n only`. Report figures are rounded to three decimals; table.json holds six.
+
+## Sample sizes and thin classes
+
+### issue type plus recorded complexity word
+
+| Class | Records | n active hours | n elapsed at merge | n elapsed at close |
+| --- | --- | --- | --- | --- |
+| Bug / simple | 1 | 0 | 1 | 1 |
+| Bug / medium | 4 | 1 | 4 | 4 |
+| Bug / complex | 3 | 1 | 3 | 3 |
+| Feature / simple | 2 | 0 | 2 | 2 |
+| Feature / medium | 6 | 1 | 6 | 6 |
+| Feature / complex | 11 | 2 | 10 | 11 |
+| Task / simple | 2 | 0 | 2 | 2 |
+| Task / medium | 1 | 0 | 1 | 1 |
+| no type / simple | 5 | 0 | 0 | 5 |
+| no type / medium | 8 | 1 | 8 | 8 |
+| no type / complex | 12 | 1 | 11 | 12 |
+
+- Thin at floor 5 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Task / simple; Task / medium; no type / simple
+  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Task / simple; Task / medium
+- Thin at floor 10 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Task / simple; Task / medium; no type / simple; no type / medium
+  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Task / simple; Task / medium; no type / simple; no type / medium
+- Thin at floor 15 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+- Classes named `n only` (n of 2 or less; no quantiles are printed for them):
+  - by n of active hours (complete coverage): Bug / simple (n 0); Bug / medium (n 1); Bug / complex (n 1); Feature / simple (n 0); Feature / medium (n 1); Feature / complex (n 2); Task / simple (n 0); Task / medium (n 0); no type / simple (n 0); no type / medium (n 1); no type / complex (n 1)
+  - by n of elapsed hours at merge: Bug / simple (n 1); Feature / simple (n 2); Task / simple (n 2); Task / medium (n 1); no type / simple (n 0)
+  - by n of elapsed hours at close: Bug / simple (n 1); Feature / simple (n 2); Task / simple (n 2); Task / medium (n 1)
+
+## Elapsed hours and active hours per class
+
+### issue type plus recorded complexity word
+
+| Class | Figure | n | p25 | p50 | p75 | min | max |
+| --- | --- | --- | --- | --- | --- | --- | --- |
+| Bug / simple | elapsed hours at merge | 1 | n only | - | - | - | - |
+| Bug / simple | elapsed hours at close | 1 | n only | - | - | - | - |
+| Bug / simple | active hours, idle 300 s | 0 | n only | - | - | - | - |
+| Bug / simple | active hours, idle 900 s | 0 | n only | - | - | - | - |
+| Bug / simple | active hours, idle 1800 s | 0 | n only | - | - | - | - |
+| Bug / medium | elapsed hours at merge | 4 | 0.800 | 15.928 | 35.773 | 0.800 | 36.930 |
+| Bug / medium | elapsed hours at close | 4 | 0.800 | 15.929 | 36.931 | 0.800 | 38.403 |
+| Bug / medium | active hours, idle 300 s | 1 | n only | - | - | - | - |
+| Bug / medium | active hours, idle 900 s | 1 | n only | - | - | - | - |
+| Bug / medium | active hours, idle 1800 s | 1 | n only | - | - | - | - |
+| Bug / complex | elapsed hours at merge | 3 | 1.854 | 10.651 | 10.651 | 1.854 | 24.772 |
+| Bug / complex | elapsed hours at close | 3 | 1.855 | 14.755 | 14.755 | 1.855 | 24.772 |
+| Bug / complex | active hours, idle 300 s | 1 | n only | - | - | - | - |
+| Bug / complex | active hours, idle 900 s | 1 | n only | - | - | - | - |
+| Bug / complex | active hours, idle 1800 s | 1 | n only | - | - | - | - |
+| Feature / simple | elapsed hours at merge | 2 | n only | - | - | - | - |
+| Feature / simple | elapsed hours at close | 2 | n only | - | - | - | - |
+| Feature / simple | active hours, idle 300 s | 0 | n only | - | - | - | - |
+| Feature / simple | active hours, idle 900 s | 0 | n only | - | - | - | - |
+| Feature / simple | active hours, idle 1800 s | 0 | n only | - | - | - | - |
+| Feature / medium | elapsed hours at merge | 6 | 4.567 | 5.674 | 8.681 | 3.946 | 27.662 |
+| Feature / medium | elapsed hours at close | 6 | 6.731 | 8.681 | 10.464 | 3.947 | 23.191 |
+| Feature / medium | active hours, idle 300 s | 1 | n only | - | - | - | - |
+| Feature / medium | active hours, idle 900 s | 1 | n only | - | - | - | - |
+| Feature / medium | active hours, idle 1800 s | 1 | n only | - | - | - | - |
+| Feature / complex | elapsed hours at merge | 10 | 10.455 | 19.551 | 24.731 | 4.310 | 40.551 |
+| Feature / complex | elapsed hours at close | 11 | 8.651 | 16.378 | 24.261 | 4.310 | 74.165 |
+| Feature / complex | active hours, idle 300 s | 2 | n only | - | - | - | - |
+| Feature / complex | active hours, idle 900 s | 2 | n only | - | - | - | - |
+| Feature / complex | active hours, idle 1800 s | 2 | n only | - | - | - | - |
+| Task / simple | elapsed hours at merge | 2 | n only | - | - | - | - |
+| Task / simple | elapsed hours at close | 2 | n only | - | - | - | - |
+| Task / simple | active hours, idle 300 s | 0 | n only | - | - | - | - |
+| Task / simple | active hours, idle 900 s | 0 | n only | - | - | - | - |
+| Task / simple | active hours, idle 1800 s | 0 | n only | - | - | - | - |
+| Task / medium | elapsed hours at merge | 1 | n only | - | - | - | - |
+| Task / medium | elapsed hours at close | 1 | n only | - | - | - | - |
+| Task / medium | active hours, idle 300 s | 0 | n only | - | - | - | - |
+| Task / medium | active hours, idle 900 s | 0 | n only | - | - | - | - |
+| Task / medium | active hours, idle 1800 s | 0 | n only | - | - | - | - |
+| no type / simple | elapsed hours at merge | 0 | n only | - | - | - | - |
+| no type / simple | elapsed hours at close | 5 | 0.495 | 0.880 | 0.880 | 0.040 | 15.161 |
+| no type / simple | active hours, idle 300 s | 0 | n only | - | - | - | - |
+| no type / simple | active hours, idle 900 s | 0 | n only | - | - | - | - |
+| no type / simple | active hours, idle 1800 s | 0 | n only | - | - | - | - |
+| no type / medium | elapsed hours at merge | 8 | 4.035 | 8.128 | 11.188 | 1.660 | 18.067 |
+| no type / medium | elapsed hours at close | 8 | 4.035 | 8.128 | 13.761 | 1.660 | 27.566 |
+| no type / medium | active hours, idle 300 s | 1 | n only | - | - | - | - |
+| no type / medium | active hours, idle 900 s | 1 | n only | - | - | - | - |
+| no type / medium | active hours, idle 1800 s | 1 | n only | - | - | - | - |
+| no type / complex | elapsed hours at merge | 11 | 7.076 | 12.732 | 21.577 | 3.202 | 49.972 |
+| no type / complex | elapsed hours at close | 12 | 8.697 | 16.370 | 49.972 | 3.202 | 373.069 |
+| no type / complex | active hours, idle 300 s | 1 | n only | - | - | - | - |
+| no type / complex | active hours, idle 900 s | 1 | n only | - | - | - | - |
+| no type / complex | active hours, idle 1800 s | 1 | n only | - | - | - | - |
+
+## How time varies with complexity
+
+Each row gives the p50 and p75 of one figure of a complexity class beside n, and the ratio of its p50 to the p50 of the next-lower complexity class of the same issue type, with both n. A row is thin at a floor when the smaller of its two n is below it.
+
+### issue type plus recorded complexity word
+
+#### Bug
+
+| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| simple | elapsed hours at merge | 1 | n only | n only | - | - | - | n only |
+| simple | elapsed hours at close | 1 | n only | n only | - | - | - | n only |
+| simple | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
+| simple | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
+| simple | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
+| medium | elapsed hours at merge | 4 | 15.928 | 35.773 | simple | 1 | n only | n only |
+| medium | elapsed hours at close | 4 | 15.929 | 36.931 | simple | 1 | n only | n only |
+| medium | active hours, idle 300 s | 1 | n only | n only | simple | 0 | n only | n only |
+| medium | active hours, idle 900 s | 1 | n only | n only | simple | 0 | n only | n only |
+| medium | active hours, idle 1800 s | 1 | n only | n only | simple | 0 | n only | n only |
+| complex | elapsed hours at merge | 3 | 10.651 | 10.651 | medium | 4 | 0.669 | thin at 5, 10, 15 |
+| complex | elapsed hours at close | 3 | 14.755 | 14.755 | medium | 4 | 0.926 | thin at 5, 10, 15 |
+| complex | active hours, idle 300 s | 1 | n only | n only | medium | 1 | n only | n only |
+| complex | active hours, idle 900 s | 1 | n only | n only | medium | 1 | n only | n only |
+| complex | active hours, idle 1800 s | 1 | n only | n only | medium | 1 | n only | n only |
+
+#### Feature
+
+| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| simple | elapsed hours at merge | 2 | n only | n only | - | - | - | n only |
+| simple | elapsed hours at close | 2 | n only | n only | - | - | - | n only |
+| simple | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
+| simple | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
+| simple | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
+| medium | elapsed hours at merge | 6 | 5.674 | 8.681 | simple | 2 | n only | n only |
+| medium | elapsed hours at close | 6 | 8.681 | 10.464 | simple | 2 | n only | n only |
+| medium | active hours, idle 300 s | 1 | n only | n only | simple | 0 | n only | n only |
+| medium | active hours, idle 900 s | 1 | n only | n only | simple | 0 | n only | n only |
+| medium | active hours, idle 1800 s | 1 | n only | n only | simple | 0 | n only | n only |
+| complex | elapsed hours at merge | 10 | 19.551 | 24.731 | medium | 6 | 3.445 | thin at 10, 15 |
+| complex | elapsed hours at close | 11 | 16.378 | 24.261 | medium | 6 | 1.887 | thin at 10, 15 |
+| complex | active hours, idle 300 s | 2 | n only | n only | medium | 1 | n only | n only |
+| complex | active hours, idle 900 s | 2 | n only | n only | medium | 1 | n only | n only |
+| complex | active hours, idle 1800 s | 2 | n only | n only | medium | 1 | n only | n only |
+
+#### Task
+
+| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| simple | elapsed hours at merge | 2 | n only | n only | - | - | - | n only |
+| simple | elapsed hours at close | 2 | n only | n only | - | - | - | n only |
+| simple | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
+| simple | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
+| simple | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
+| medium | elapsed hours at merge | 1 | n only | n only | simple | 2 | n only | n only |
+| medium | elapsed hours at close | 1 | n only | n only | simple | 2 | n only | n only |
+| medium | active hours, idle 300 s | 0 | n only | n only | simple | 0 | n only | n only |
+| medium | active hours, idle 900 s | 0 | n only | n only | simple | 0 | n only | n only |
+| medium | active hours, idle 1800 s | 0 | n only | n only | simple | 0 | n only | n only |
+
+#### no type
+
+| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| simple | elapsed hours at merge | 0 | n only | n only | - | - | - | n only |
+| simple | elapsed hours at close | 5 | 0.880 | 0.880 | - | - | - | thin at 10, 15 |
+| simple | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
+| simple | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
+| simple | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
+| medium | elapsed hours at merge | 8 | 8.128 | 11.188 | simple | 0 | n only | n only |
+| medium | elapsed hours at close | 8 | 8.128 | 13.761 | simple | 5 | 9.239 | thin at 10, 15 |
+| medium | active hours, idle 300 s | 1 | n only | n only | simple | 0 | n only | n only |
+| medium | active hours, idle 900 s | 1 | n only | n only | simple | 0 | n only | n only |
+| medium | active hours, idle 1800 s | 1 | n only | n only | simple | 0 | n only | n only |
+| complex | elapsed hours at merge | 11 | 12.732 | 21.577 | medium | 8 | 1.567 | thin at 10, 15 |
+| complex | elapsed hours at close | 12 | 16.370 | 49.972 | medium | 8 | 2.014 | thin at 10, 15 |
+| complex | active hours, idle 300 s | 1 | n only | n only | medium | 1 | n only | n only |
+| complex | active hours, idle 900 s | 1 | n only | n only | medium | 1 | n only | n only |
+| complex | active hours, idle 1800 s | 1 | n only | n only | medium | 1 | n only | n only |
+
+## Overhead on top of working time
+
+Overhead is time outside active time: waiting for a human reply, interruptions and downtime between sessions. It is measured only for records with complete coverage, never folded into active hours, and n is given beside each figure. Other idle time is not overhead and is not in this table. UNVERIFIED: a long wait for a tool can be counted as a human wait, because message content may not be read. A share is the overhead hours divided by the active hours of the same record, so a record with zero active hours has no share (its n is lower).
+
+### issue type plus recorded complexity word
+
+| Class | Idle seconds | Figure | n | p25 | p50 | p75 | min | max |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| Bug / medium | 300 | human wait hours | 1 | n only | - | - | - | - |
+| Bug / medium | 300 | interruption hours | 1 | n only | - | - | - | - |
+| Bug / medium | 300 | downtime hours | 1 | n only | - | - | - | - |
+| Bug / medium | 300 | overhead hours | 1 | n only | - | - | - | - |
+| Bug / medium | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| Bug / medium | 900 | human wait hours | 1 | n only | - | - | - | - |
+| Bug / medium | 900 | interruption hours | 1 | n only | - | - | - | - |
+| Bug / medium | 900 | downtime hours | 1 | n only | - | - | - | - |
+| Bug / medium | 900 | overhead hours | 1 | n only | - | - | - | - |
+| Bug / medium | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| Bug / medium | 1800 | human wait hours | 1 | n only | - | - | - | - |
+| Bug / medium | 1800 | interruption hours | 1 | n only | - | - | - | - |
+| Bug / medium | 1800 | downtime hours | 1 | n only | - | - | - | - |
+| Bug / medium | 1800 | overhead hours | 1 | n only | - | - | - | - |
+| Bug / medium | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| Bug / complex | 300 | human wait hours | 1 | n only | - | - | - | - |
+| Bug / complex | 300 | interruption hours | 1 | n only | - | - | - | - |
+| Bug / complex | 300 | downtime hours | 1 | n only | - | - | - | - |
+| Bug / complex | 300 | overhead hours | 1 | n only | - | - | - | - |
+| Bug / complex | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| Bug / complex | 900 | human wait hours | 1 | n only | - | - | - | - |
+| Bug / complex | 900 | interruption hours | 1 | n only | - | - | - | - |
+| Bug / complex | 900 | downtime hours | 1 | n only | - | - | - | - |
+| Bug / complex | 900 | overhead hours | 1 | n only | - | - | - | - |
+| Bug / complex | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| Bug / complex | 1800 | human wait hours | 1 | n only | - | - | - | - |
+| Bug / complex | 1800 | interruption hours | 1 | n only | - | - | - | - |
+| Bug / complex | 1800 | downtime hours | 1 | n only | - | - | - | - |
+| Bug / complex | 1800 | overhead hours | 1 | n only | - | - | - | - |
+| Bug / complex | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| Feature / medium | 300 | human wait hours | 1 | n only | - | - | - | - |
+| Feature / medium | 300 | interruption hours | 1 | n only | - | - | - | - |
+| Feature / medium | 300 | downtime hours | 1 | n only | - | - | - | - |
+| Feature / medium | 300 | overhead hours | 1 | n only | - | - | - | - |
+| Feature / medium | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| Feature / medium | 900 | human wait hours | 1 | n only | - | - | - | - |
+| Feature / medium | 900 | interruption hours | 1 | n only | - | - | - | - |
+| Feature / medium | 900 | downtime hours | 1 | n only | - | - | - | - |
+| Feature / medium | 900 | overhead hours | 1 | n only | - | - | - | - |
+| Feature / medium | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| Feature / medium | 1800 | human wait hours | 1 | n only | - | - | - | - |
+| Feature / medium | 1800 | interruption hours | 1 | n only | - | - | - | - |
+| Feature / medium | 1800 | downtime hours | 1 | n only | - | - | - | - |
+| Feature / medium | 1800 | overhead hours | 1 | n only | - | - | - | - |
+| Feature / medium | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| Feature / complex | 300 | human wait hours | 2 | n only | - | - | - | - |
+| Feature / complex | 300 | interruption hours | 2 | n only | - | - | - | - |
+| Feature / complex | 300 | downtime hours | 2 | n only | - | - | - | - |
+| Feature / complex | 300 | overhead hours | 2 | n only | - | - | - | - |
+| Feature / complex | 300 | overhead share (overhead / active hours) | 2 | n only | - | - | - | - |
+| Feature / complex | 900 | human wait hours | 2 | n only | - | - | - | - |
+| Feature / complex | 900 | interruption hours | 2 | n only | - | - | - | - |
+| Feature / complex | 900 | downtime hours | 2 | n only | - | - | - | - |
+| Feature / complex | 900 | overhead hours | 2 | n only | - | - | - | - |
+| Feature / complex | 900 | overhead share (overhead / active hours) | 2 | n only | - | - | - | - |
+| Feature / complex | 1800 | human wait hours | 2 | n only | - | - | - | - |
+| Feature / complex | 1800 | interruption hours | 2 | n only | - | - | - | - |
+| Feature / complex | 1800 | downtime hours | 2 | n only | - | - | - | - |
+| Feature / complex | 1800 | overhead hours | 2 | n only | - | - | - | - |
+| Feature / complex | 1800 | overhead share (overhead / active hours) | 2 | n only | - | - | - | - |
+| no type / medium | 300 | human wait hours | 1 | n only | - | - | - | - |
+| no type / medium | 300 | interruption hours | 1 | n only | - | - | - | - |
+| no type / medium | 300 | downtime hours | 1 | n only | - | - | - | - |
+| no type / medium | 300 | overhead hours | 1 | n only | - | - | - | - |
+| no type / medium | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| no type / medium | 900 | human wait hours | 1 | n only | - | - | - | - |
+| no type / medium | 900 | interruption hours | 1 | n only | - | - | - | - |
+| no type / medium | 900 | downtime hours | 1 | n only | - | - | - | - |
+| no type / medium | 900 | overhead hours | 1 | n only | - | - | - | - |
+| no type / medium | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| no type / medium | 1800 | human wait hours | 1 | n only | - | - | - | - |
+| no type / medium | 1800 | interruption hours | 1 | n only | - | - | - | - |
+| no type / medium | 1800 | downtime hours | 1 | n only | - | - | - | - |
+| no type / medium | 1800 | overhead hours | 1 | n only | - | - | - | - |
+| no type / medium | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| no type / complex | 300 | human wait hours | 1 | n only | - | - | - | - |
+| no type / complex | 300 | interruption hours | 1 | n only | - | - | - | - |
+| no type / complex | 300 | downtime hours | 1 | n only | - | - | - | - |
+| no type / complex | 300 | overhead hours | 1 | n only | - | - | - | - |
+| no type / complex | 300 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| no type / complex | 900 | human wait hours | 1 | n only | - | - | - | - |
+| no type / complex | 900 | interruption hours | 1 | n only | - | - | - | - |
+| no type / complex | 900 | downtime hours | 1 | n only | - | - | - | - |
+| no type / complex | 900 | overhead hours | 1 | n only | - | - | - | - |
+| no type / complex | 900 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+| no type / complex | 1800 | human wait hours | 1 | n only | - | - | - | - |
+| no type / complex | 1800 | interruption hours | 1 | n only | - | - | - | - |
+| no type / complex | 1800 | downtime hours | 1 | n only | - | - | - | - |
+| no type / complex | 1800 | overhead hours | 1 | n only | - | - | - | - |
+| no type / complex | 1800 | overhead share (overhead / active hours) | 1 | n only | - | - | - | - |
+
+No record with complete coverage (n 0): Bug / simple; Feature / simple; Task / simple; Task / medium; no type / simple
+
+### Illustration of the standard allowance (owner value A-5)
+
+Rule stored in policy.json: median, over records with complete coverage, of overhead hours divided by active hours, per component, rounded to the nearest 5 percentage points, at the middle idle threshold; no illustration when fewer than 5 records qualify.
+
+Computed, not chosen: at idle 900 s, over n 7 records with complete coverage, the median share of active hours is, rounded to the nearest 5 percentage points: human wait 10 percent, interruption 90 percent, downtime 0 percent, all overhead 120 percent. Each is its own median, so the parts need not add up to the total.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.

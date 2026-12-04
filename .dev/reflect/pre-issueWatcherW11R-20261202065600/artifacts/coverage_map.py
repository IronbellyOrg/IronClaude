"""Deterministic UC-1 coverage map (sc-reflect Wave 1B, refs/coverage-mapping.md).

Pass 1: ID_REGEX over the source outside fenced blocks. Pass 2: quote-pinned inference rows (written
by the reviewer below, each verified here to appear verbatim at its cited line). Matching is pure
string arithmetic: exact word-boundary match for parsed IDs, 0.6 content-word containment for
inferred rows. Run: uv run python -I coverage_map.py <source.md> <tasklist.md>
"""

import json
import re
import sys
from pathlib import Path

ID_REGEX = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")
STOP = set(
    "a an the and or but nor of in on at to for from by with as is are was were be been being it its this that these "
    "those not no into than then so such which who whom whose has have had do does did can could should would will "
    "may might must shall one per".split()
)

# Pass 2 rows: (line in source.md, verbatim quote). Table rows count as list items for the span rule.
INFERRED = [
    (17, "One new method `_recover_unknown`, called in `_steps` after `_discover` and before `_candidates`"),
    (18, "How many entries the pass revalidates per cycle | At most one"),
    (19, "Closes the entry's allowance with reason `retry_not_attempted`; the entry stays `unknown`"),
    (20, "Option a: a nullable `launch_prompt` in the entry, written in the `mark_pending` save"),
    (21, "After `_revalidate` returns the live Project item, rebuild the prompt with `build_claim_prompt` and require it to equal the bound prompt"),
    (22, "The schema 3 step stamps each `unknown` entry's `retry_at` with that entry's own `updated_at`, not the migration time"),
    (24, "re-arming a `claimed` entry needs a Project Status move newer than the launch it would repeat"),
    (25, "Extract two helpers from `_launch` and call them from both `_launch` and `_replay`: `_find_orca_or_skip` and `_origin_gate`"),
    (26, "Unchanged: the `retry` list holds only `unknown` entries with an id and a `launch_cwd`"),
    (27, "Not stored. `status` shows `pending` and, when the audit tail holds a decision line for the issue, its last skip reason as `retry_reason`"),
    (134, "`launch.AUTO_RETRY_ALLOWED = False`, a module constant with the same docstring pattern as `GOVERNED_LEVELS_ALLOWED`"),
    (154, "Change it to `DiscoveredIssue | None`."),
    (358, "Add the same for `AUTO_RETRY_ALLOWED`: a test that fails when the constant is True while `docs/designs/issue-watcher-live-test.md` (not yet written) lacks a recorded result for U1, U2 and U9."),
    (370, "`AUTO_RETRY_ALLOWED`; `RetryOutcome`, `RETRY_DETAILS`, `RETRY_REPLY_PATHS`, `retry_outcome_of`; `Launcher.retry`, `OrcaLauncher.retry`"),
    (372, "`_Cand.issue` optional; `_find_orca_or_skip` and `_origin_gate` extracted from `_launch`; `_launch` passes the prompt into `PendingContext`; `_recover_unknown`, `_replay`; call in `_steps`; `status_report` fields"),
    (373, "the rows of section 5, including `implement_move_not_newer`"),
    (375, "text form of `status` prints the new retry lines"),
    (376, "NG-5 (line 76), AC-9 (line 903), design FR-015, C20 (line 107), FU-8 (line 881), Q2 (line 887), the 7.3 note (line 478), the 7.4 table (from line 481) gains T-14 and T-15"),
    (377, "section 10 reasons (line 345), section 10.4 `status` fields (line 466), section 11.4 (lines 552-562), the FU-8 row (line 769)"),
    (140, "Return at once if `launch.AUTO_RETRY_ALLOWED` is False."),
    (449, "carry the report in a separate attribute"),
    (450, "The plan must name the real output the test asserts"),
    (451, "they do not start until the approval is recorded in chat"),
    (452, "must leave unchanged any `entries` that is not a dict"),
    (453, "the refusal does not perform the re-arm"),
    (454, "and a task for `tests/issue_watch/test_security_invariants.py`"),
]


def content_words(text):
    words = re.findall(r"[a-z0-9_]+", text.casefold())
    return {w for w in words if w not in STOP and len(w) > 1}


def main():
    source = Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
    tasklist = Path(sys.argv[2]).read_text(encoding="utf-8")
    # Pass 1
    fenced = False
    parsed = {}
    parsed_lines = {}
    for i, line in enumerate(source, 1):
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        for m in ID_REGEX.finditer(line):
            parsed.setdefault(m.group(1), i)
            parsed_lines.setdefault(m.group(1), set()).add(i)

    def span_lines(line_no):
        """Span of a parsed ID: its table row or list item (one line here), or its paragraph for prose;
        a heading owns the section to the next same-or-higher heading."""
        text = source[line_no - 1]
        if text.startswith("#"):
            level = len(text) - len(text.lstrip("#"))
            end = len(source)
            for j in range(line_no, len(source)):
                nxt = source[j]
                if nxt.startswith("#") and len(nxt) - len(nxt.lstrip("#")) <= level:
                    end = j
                    break
            return set(range(line_no, end + 1))
        if text.lstrip().startswith(("|", "-", "*")):
            return {line_no}
        lo = hi = line_no
        while lo > 1 and source[lo - 2].strip():
            lo -= 1
        while hi < len(source) and source[hi].strip():
            hi += 1
        return set(range(lo, hi + 1))

    covered = set()
    for ids, lines in parsed_lines.items():
        for ln in lines:
            covered |= span_lines(ln)

    # Tasks
    tasks = {}
    for m in re.finditer(r"^## Task (\d+):.*?(?=^## (?:Task|Phase) |\Z)", tasklist, re.S | re.M):
        tasks[int(m.group(1))] = m.group(0)

    matrix = []
    for rid, ln in parsed.items():
        hits = sorted(n for n, t in tasks.items() if re.search(rf"\b{re.escape(rid)}\b", t))
        matrix.append({"id": rid, "source": "parsed", "line": ln, "tasks": hits, "method": "exact" if hits else "none"})
    inf_ok, inf_dropped = [], []
    for k, (ln, quote) in enumerate(INFERRED, 1):
        rid = f"INF-{k:03d}"
        if quote not in source[ln - 1]:
            inf_dropped.append({"id": rid, "line": ln, "reason": "quote not at cited line"})
            continue
        if ln in covered:
            inf_dropped.append({"id": rid, "line": ln, "reason": "overlaps a parsed requirement span"})
            continue
        words = content_words(quote)
        best = max(((len(words & content_words(t)) / len(words), -n) for n, t in tasks.items()), default=(0, 0))
        ratio, n = best[0], -best[1]
        method = "containment" if ratio >= 0.6 else "none"
        row = {"id": rid, "source": "inferred", "line": ln, "ratio": round(ratio, 3), "tasks": [n] if method != "none" else [], "method": method, "quote": quote}
        inf_ok.append(row)
        matrix.append(row)
    parsed_rows = [r for r in matrix if r["source"] == "parsed"]
    inf_rows = [r for r in matrix if r["source"] == "inferred"]
    mp = sum(1 for r in parsed_rows if r["tasks"])
    mu = mp + sum(1 for r in inf_rows if r["tasks"])
    out = {
        "parsed_total": len(parsed_rows),
        "parsed_matched": mp,
        "coverage_pct": round(mp / len(parsed_rows), 4) if parsed_rows else None,
        "inferred_total": len(inf_rows),
        "inferred_dropped_at_emission": inf_dropped,
        "union_total": len(matrix),
        "union_matched": mu,
        "coverage_pct_union": round(mu / len(matrix), 4) if matrix else None,
        "S_dev_density_union": round(1 - mu / len(matrix), 4) if matrix else None,
        "coverage_degraded": "parsed-sparse" if len(inf_rows) > len(parsed_rows) else None,
        "tasks": sorted(tasks),
        "matrix": matrix,
    }
    print(json.dumps(out, indent=1))


main()

"""Task 2 read-time cover check (read-only): the evidence file, its read log and the register rows.

Usage: uv run python -I readtime-cover.py <evidence-moved.md> <read-log.tsv> <draft> <register-d1-rows.txt>

Part 1 (read log against the evidence and against the register):
  P1.1  every 2026-12-01 time at or after 08:20:39Z that the evidence file states (a range `A to HH:MM:SSZ` is one
        pair; a time written without a date counts when an earlier time of the line has the date) has a row in the
        read log, and every row of the log is a pair of the evidence (no stale row);
  P1.2  every `read` row of the log whose source has a register row is covered by the 8th cell (read time) of that
        row: an equal time, a minute entry for the same minute, or a range that contains it (both ends of a range pair
        must lie in one range entry); a miss is printed as MISS;
  P1.3  every `summary` row (an index line that restates the span of other reads) has its span end points attained by
        a read row of its members.
Part 2 (rows added or extended):
  P2.1  every row that differs from the D1 rows keeps its old read-time entries and its old note text as a prefix, and
        has a Task 2 note; every added row is numbered from S-255 without a gap;
  P2.2  every time of 2026-12-01 at or after 08:20:39Z that an edited or added row names in its note is covered by its
        8th cell; every entry of the cell labelled Task 2 is backed by a read-log row of that source or is printed as EXTRA
        (informational: a time the evidence does not state);
  P2.3  every source that section 2 of the evidence marks `changed` has an extended row that names its new updated_at;
        every `#n` named by a `changed` row of the gap table or by the changed-rows list has a register row;
  P2.4  no number or path has two rows when one of the two is an added or edited row;
  P2.5  defect check (f): every edited or added row has the header's cell count (pipes inside cells escaped as \\|);
        every comment id that section 2a or the closeout list names is in the row of its issue.
Ends with `failures=<n>`: MISS, stale or missing pairs, summary and Part 2 failures; EXTRA and NOROW are informational.
"""
import re
import sys

EV, LOG, DRAFT, BASE = sys.argv[1:5]
CUT = 8 * 3600 + 20 * 60 + 39
HEADER_CELLS = 9
fails = 0


def fail(msg):
    global fails
    fails += 1
    print("FAIL", msg)


def sec(t):
    p = t.split(":")
    return int(p[0]) * 3600 + int(p[1]) * 60 + (int(p[2]) if len(p) > 2 else 0)


TIME_RE = re.compile(r"(\d{4}-\d\d-\d\d)T(\d\d:\d\d(?::\d\d)?)Z(?: to (?:(\d{4}-\d\d-\d\d)T)?(\d\d:\d\d(?::\d\d)?)Z)?")
DATE_TOK = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d(?::\d\d)?Z(?: to (?:\d{4}-\d\d-\d\dT)?\d\d:\d\d(?::\d\d)?Z)?")
BARE_RE = re.compile(r"(?<![\dT:])(\d\d:\d\d:\d\d)Z(?: to (\d\d:\d\d:\d\d)Z)?")


def tokens(l):
    """(position, normalised token, start seconds, end seconds) for every 2026-12-01 time of a line."""
    out = []
    for m in TIME_RE.finditer(l):
        if m.group(1) != "2026-12-01":
            continue
        a = sec(m.group(2))
        b = sec(m.group(4)) if m.group(4) else a
        out.append((m.start(), m.group(0), a, b))
    masked = DATE_TOK.sub(lambda m: " " * len(m.group(0)), l)
    for m in BARE_RE.finditer(masked):
        if not any(p < m.start() for p, _, _, _ in out):
            continue
        t = "2026-12-01T" + m.group(1) + "Z" + (" to " + m.group(2) + "Z" if m.group(2) else "")
        out.append((m.start(), t, sec(m.group(1)), sec(m.group(2)) if m.group(2) else sec(m.group(1))))
    return sorted(out)


def entries(cell):
    """Intervals [x, y] in seconds of day, per date, of every time entry of a cell (minute entries cover the minute)."""
    out = []
    for m in TIME_RE.finditer(cell):
        d = m.group(1)
        s1, s2 = m.group(2), m.group(4)
        x = sec(s1)
        y = x + (59 if len(s1) == 5 else 0)
        if s2:
            y = sec(s2) + (59 if len(s2) == 5 else 0)
        out.append((d, x, y, m.group(0), m.start(), m.end()))
    return out


def covered(cell_entries, a, b):
    return any(d == "2026-12-01" and x <= a and b <= y for d, x, y, _, _, _ in cell_entries)


ev_lines = open(EV, encoding="utf-8").read().split("\n")
draft_lines = open(DRAFT, encoding="utf-8").read().split("\n")


def split_row(l):
    parts = re.split(r"(?<!\\)\|", l)
    return [p.strip() for p in parts[1:-1]], len(parts) - 2


def register_rows(lines):
    rows = {}
    order = []
    on = False
    for l in lines:
        if "<!-- section:register -->" in l:
            on = True
        elif "<!-- /section:register -->" in l:
            on = False
        if on and l.startswith("| S-"):
            cells, n = split_row(l)
            rows[cells[0]] = {"raw": l, "cells": cells, "n": n}
            order.append(cells[0])
    return rows, order


cur, cur_order = register_rows(draft_lines)
base_rows = {}
for l in open(BASE, encoding="utf-8").read().split("\n"):
    if l.startswith("| S-"):
        cells, n = split_row(l)
        base_rows[cells[0]] = {"raw": l, "cells": cells, "n": n}

# number -> rows (IronClaude, number column exactly "#n")
by_num = {}
for sid, r in cur.items():
    c = r["cells"]
    m = re.fullmatch(r"#(\d+)", c[3])
    if m and c[2] == "IronClaude":
        by_num.setdefault("#" + m.group(1), []).append(sid)
sid2num = {v[0]: k for k, v in by_num.items() if len(v) == 1}

# ------------------------------------------------------------------ P1.1 pairs
pairs = {}
for i, l in enumerate(ev_lines, 1):
    for pos, tok, a, b in tokens(l):
        if max(a, b) >= CUT:
            pairs[(i, tok)] = (a, b)
log = []
for l in open(LOG, encoding="utf-8").read().split("\n"):
    if not l.strip():
        continue
    f = l.split("\t")
    f += [""] * (5 - len(f))
    log.append((int(f[0]), f[1], f[2], f[3], f[4]))
log_pairs = {(r[0], r[1]) for r in log}
missing = sorted(set(pairs) - log_pairs)
stale = sorted(log_pairs - set(pairs))
print(f"P1.1 pairs in the evidence={len(pairs)} read-log rows={len(log)} pairs in the log={len(log_pairs)} "
      f"pairs without a row={len(missing)} rows of no pair={len(stale)}")
for p in missing:
    fail(f"P1.1 pair without a read-log row: line {p[0]} {p[1]}")
for p in stale:
    fail(f"P1.1 read-log row of no pair of the evidence: line {p[0]} {p[1]}")
for r in log:
    if r[3] not in ("read", "event", "summary"):
        fail(f"P1.1 read-log row {r[:3]} has kind {r[3]!r}")

# ------------------------------------------------------------------ P1.2 coverage
miss = 0
norow = {}
checked = 0
events = 0
for line, tok, key, kind, note in log:
    a, b = pairs.get((line, tok), (None, None))
    if a is None:
        continue
    if kind == "event":
        events += 1
        continue
    if kind != "read":
        continue
    if key == "draft":
        continue
    if key.startswith("S-"):
        rows = [key] if key in cur else []
    else:
        rows = by_num.get(key, [])
    if not rows:
        norow.setdefault(key, []).append(line)
        continue
    checked += 1
    ok = False
    for sid in rows:
        ce = entries(cur[sid]["cells"][7])
        if covered(ce, a, b):
            ok = True
    if not ok:
        miss += 1
        print(f"MISS line {line} {tok} source {key} row {','.join(rows)}: the read-time cell does not cover it")
print(f"P1.2 read rows checked against a register row={checked} event rows (not checked)={events} MISS={miss}")
for k in sorted(norow):
    print(f"NOROW {k}: {len(norow[k])} read pair(s) (lines {','.join(map(str, norow[k][:6]))}); no register row of that number")
if miss:
    fails += miss

# ------------------------------------------------------------------ P1.3 summary rows
reads = [(r[0], r[2], pairs[(r[0], r[1])]) for r in log if r[3] == "read" and (r[0], r[1]) in pairs]
for line, tok, key, kind, note in log:
    if kind != "summary":
        continue
    a, b = pairs[(line, tok)]
    members = note.replace("members=", "").split(",")
    if members == ["*part2"]:
        cand = [(l, k, ab) for l, k, ab in reads if 1983 <= l <= 2163]
    else:
        cand = [(l, k, ab) for l, k, ab in reads if k in members]
    inside = [(l, k, ab) for l, k, ab in cand if a <= ab[0] and ab[1] <= b]
    start_ok = any(ab[0] == a for _, _, ab in inside)
    end_ok = any(ab[1] == b for _, _, ab in inside)
    lacking = [m for m in members if m != "*part2" and not any(k == m for _, k, _ in inside)]
    if not (start_ok and end_ok):
        fail(f"P1.3 {key} (line {line}, {tok}): the span end points are not attained by a read row of its members "
             f"(start {start_ok}, end {end_ok})")
    print(f"P1.3 {key}: members={len(members)} read rows inside the span={len(inside)} start attained={start_ok} "
          f"end attained={end_ok}" + (f"; members with no per-source time in the evidence: {','.join(lacking)}" if lacking else ""))

# ------------------------------------------------------------------ Part 2
edited = [s for s in cur_order if s in base_rows and cur[s]["raw"] != base_rows[s]["raw"]]
added = [s for s in cur_order if s not in base_rows]
removed = [s for s in base_rows if s not in cur]
print(f"P2.1 rows edited={len(edited)} added={len(added)} removed={len(removed)}: edited {','.join(edited)}; added {','.join(added)}")
if removed:
    fail(f"P2.1 rows missing from the register: {','.join(removed)}")
nums = [int(s[2:]) for s in added]
if nums and nums != list(range(255, 255 + len(nums))):
    fail(f"P2.1 added rows are not numbered from S-255 without a gap: {added}")
TASK2_NEW = re.compile(r"\(Task 2[,)]")
extra_total = 0
for sid in edited + added:
    r = cur[sid]
    c = r["cells"]
    if r["n"] != HEADER_CELLS:
        fail(f"P2.5 {sid}: {r['n']} cells, the header has {HEADER_CELLS}")
    if sid in base_rows:
        bc = base_rows[sid]["cells"]
        for ent in entries(bc[7]):
            if ent[3] not in c[7]:
                fail(f"P2.1 {sid}: old read-time entry {ent[3]!r} was lost")
        if not c[8].startswith(bc[8]):
            fail(f"P2.1 {sid}: the old note text is not kept as the start of the note")
        if "Task 2" not in c[8][len(bc[8]) :]:
            fail(f"P2.1 {sid}: the added note text does not name the Task 2 read")
        if c[0:7] != bc[0:7]:
            print(f"INFO {sid}: a cell before the read-time column differs from D1")
        new_note = c[8][len(bc[8]) :]
    else:
        new_note = c[8]
    ce = entries(c[7])
    # P2.2 times of the new note text are covered by the cell
    for pos, tok, a, b in tokens(new_note):
        if max(a, b) >= CUT and not covered(ce, a, b):
            fail(f"P2.2 {sid}: the note names {tok} but the read-time cell does not cover it")
    # EXTRA: a Task 2 cell entry that no log row of this source backs
    key_num = sid2num.get(sid)
    srows = [(a, b) for line, tok, key, kind, note in log
             if kind == "read" and (key == sid or key == key_num or (sid == "S-265" and key == "S-265"))
             for a, b in [pairs.get((line, tok), (None, None))] if a is not None]
    for d, x, y, txt, s0, e0 in ce:
        if d != "2026-12-01" or y < CUT:
            continue
        after = c[7][e0 : e0 + 60]
        if re.match(r"[^;]*Task 1\)", after):
            continue
        if not any(x <= a and b <= y for a, b in srows):
            extra_total += 1
            print(f"EXTRA {sid}: the read-time cell holds {txt!r}, no read-log row of that source lies in it")

print(f"P2.2 EXTRA entries={extra_total}")

# P2.3 changed sources of section 2 have an extended row that names the new updated_at
changed_sources = []
for i, l in enumerate(ev_lines, 1):
    if 2057 <= i <= 2084 and re.match(r"^\| #\d+ \|", l):
        c = [x.strip() for x in l.strip().strip("|").split(" | ")]
        if c[-1] == "changed":
            changed_sources.append((c[0], c[1], c[3]))
for num, sid, upd in changed_sources:
    if sid not in cur or sid not in edited:
        fail(f"P2.3 {num} is changed in section 2 but its row {sid} is not extended")
        continue
    if upd not in cur[sid]["cells"][8]:
        fail(f"P2.3 {sid}: the note does not name the new updated_at {upd}")
print(f"P2.3 changed sources of section 2={len(changed_sources)}: {','.join(n for n, _, _ in changed_sources)}")

# sources named by changed rows of the gap table and by the changed-rows list need a row
cited = set()
for i, l in enumerate(ev_lines, 1):
    if i < 2165:
        continue
    if re.match(r"^\| L?\d+(?:, ?L?\d+)* \|", l):
        c = [x.strip() for x in re.split(r"(?<!\\) \| ", l.strip().strip("|"))]
        if len(c) >= 6 and c[-2].startswith("changed"):
            for m in re.finditer(r"(?:#|\bPR |\bpull request |\bissue )(\d{3})\b", c[3]):
                cited.add("#" + m.group(1))
    if 3175 <= i <= 3198 or 3216 <= i <= 3218:
        for m in re.finditer(r"(?:#|\bPR |\bpull request |\bissue )(\d{3})\b", l):
            cited.add("#" + m.group(1))
no_row_cited = sorted(n for n in cited if n not in by_num)
print(f"P2.3 sources named by changed rows or the changed-rows list={len(cited)}; without a register row={no_row_cited}")
for n in no_row_cited:
    fail(f"P2.3 {n} is named by a changed row but has no register row")

# P2.4 no number or path has two rows (one of them added or edited)
keys = {}
for sid in cur_order:
    c = cur[sid]["cells"]
    k = (c[2], c[3].strip("`"))
    keys.setdefault(k, []).append(sid)
for k, v in keys.items():
    if len(v) > 1:
        touched = [s for s in v if s in edited or s in added]
        if any(s in added for s in v):
            fail(f"P2.4 {k} has {len(v)} rows: {','.join(v)}")
        elif touched:
            print(f"INFO P2.4 {k} has {len(v)} rows ({','.join(v)}), already in D1")
print(f"P2.4 keys={len(keys)} with two rows={sum(1 for v in keys.values() if len(v) > 1)}")

# P2.5 comment ids of section 2a and of the closeout list are in the row of the issue
for i, l in enumerate(ev_lines, 1):
    m = re.match(r"^\| (#\d+) \((S-\d+)\) \|", l) if 2096 <= i <= 2104 else None
    if m:
        # only the third cell ("new since the row's last read") names the new comments
        new_since = [x.strip() for x in l.strip().strip("|").split(" | ")][2]
        for cid in set(re.findall(r"\b7\d{9}\b", new_since)):
            if cid not in cur[m.group(2)]["raw"]:
                fail(f"P2.5 comment {cid} of line {i} is not in row {m.group(2)}")
    m = re.match(r"^- (#\d+)(?: and (#\d+))? comments? ", l) if 2110 <= i <= 2114 else None
    if m:
        for n in [x for x in m.groups() if x]:
            sid = by_num[n][0] if n in by_num else None
            for cid in set(re.findall(r"\b7\d{9}\b", l)):
                if sid and cid not in cur[sid]["raw"]:
                    fail(f"P2.5 comment {cid} of line {i} is not in row {sid} ({n})")

print(f"failures={fails + 0}")
sys.exit(1 if fails else 0)

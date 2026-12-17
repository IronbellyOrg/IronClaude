"""Task 2: generate the D2 records of ./artifacts/change-feed.md (read-only; writes only the output file given).

change records: one per register row that differs between the start copy of the draft (D1 state) and the final draft,
quoting the final draft text (for an extended row the text it gained, for an added row its cells).
queue / no change records: from the gap-by-sub-claim table of evidence-moved.md (one `queue` record per section with at
least one `changed` row, with `unowned: <section>` when no task from 3 to 8 lists the section in its Writes; one
`no change` record per section whose rows are all `unchanged`) and from the sources that have no register row.

Usage: uv run python -I make-feed.py <start copy> <draft> <evidence-moved.md> <out file>
"""
import difflib
import re
import sys
from collections import OrderedDict

START, DRAFT, EV, OUT, NOW = sys.argv[1:6]  # NOW: `date -u` at the time of the run, e.g. 2026-12-01T10:30:00Z

# Writes lists of Tasks 3 to 8 (plan lines 67, 81, 96, 110, 139): section -> owner task
OWNER = {
    "gap-12": 3, "gap-11": 3,
    "gap-2": 4, "gap-3": 4, "gap-9": 4, "gap-10": 4,
    "gap-1": 5, "gap-4": 5, "gap-5": 5, "gap-6": 5, "gap-7": 5, "gap-16": 5,
    "gap-8": 6, "gap-13": 6, "gap-15": 6, "gap-18": 6,
    "conflicts": 8, "story-lines": 8, "search-scope": 8,
}
# read time of the part of the gap table that holds the section (S-265 holds these times)
PART_TIME = {}
for s in ("gap-1", "gap-2", "gap-3", "gap-4", "gap-5", "gap-6"):
    PART_TIME[s] = "2026-12-01T08:47:33Z to 08:53:24Z"
for s in ("gap-7", "gap-8", "gap-9", "gap-10", "gap-11", "gap-12", "gap-13"):
    PART_TIME[s] = "2026-12-01T09:10:41Z"
for s in ("header", "gap-14", "gap-15", "gap-16", "gap-17", "gap-18", "simplification", "conflicts", "story-lines",
          "search-scope", "end", "summary"):
    PART_TIME[s] = "2026-12-01T08:52:48Z to 09:03:59Z"

TIME = re.compile(r"2026-12-01T\d\d:\d\d:\d\d")


def split_row(l):
    parts = re.split(r"(?<!\\)\|", l)
    return [p.strip() for p in parts[1:-1]]


def register_rows(path):
    rows = OrderedDict()
    on = False
    for l in open(path, encoding="utf-8").read().split("\n"):
        if "<!-- section:register -->" in l:
            on = True
        elif "<!-- /section:register -->" in l:
            on = False
        if on and l.startswith("| S-"):
            c = split_row(l)
            rows[c[0]] = c
    return rows


old, new = register_rows(START), register_rows(DRAFT)


def inserted(a, b):
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    return [b[j1:j2] for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag in ("insert", "replace") and j2 > j1]


def times_of(text):
    ts = sorted(set(TIME.findall(text)))
    ts = [t + "Z" for t in ts]
    return ts


def window(text):
    ts = times_of(text)
    if not ts:
        return "none"
    return ts[0] if len(ts) == 1 else f"{ts[0]} to {ts[-1]}"


def source_of(text):
    cmds = []
    for m in re.finditer(r"`((?:gh|git) [^`]+)`", text):
        c = m.group(1)
        if c not in cmds:
            cmds.append(c)
    refs = sorted({int(x) for x in re.findall(r"evidence-moved\.md:(\d+)", text)})
    s = "; ".join(cmds[:6]) if cmds else "none named"
    if len(cmds) > 6:
        s += "; and " + str(len(cmds) - 6) + " more commands named in the text"
    s += "; ./artifacts/evidence-moved.md" + (":" + ", :".join(str(r) for r in refs[:8]) if refs else "")
    return s


records = []
changed_ids = [s for s in new if s not in old or new[s] != old[s]]
for sid in changed_ids:
    c = new[sid]
    num = c[3]
    if sid in old:
        o = old[sid]
        ins8 = inserted(o[7], c[7])
        note_add = c[8][len(o[8]):] if c[8].startswith(o[8]) else "; ".join(inserted(o[8], c[8]))
        what = (f"extended row {sid} ({num}): the read-time cell gained \"{'; '.join(x.strip(' ;,') for x in ins8)}\"; "
                f"the note, old text kept, gained \"{note_add.strip()}\"")
        added_text = " ".join(ins8) + " " + note_add
        # the lost-nothing check lives in readtime-cover.py
    else:
        what = (f"added row {sid}: kind \"{c[1]}\"; repo \"{c[2]}\"; number \"{num}\"; URL \"{c[4]}\"; "
                f"state \"{c[5]}\"; revision \"{c[6]}\"; read-time cell \"{c[7]}\"; note \"{c[8]}\"")
        added_text = c[7] + " " + c[8]
    ts = [t for t in times_of(added_text) if t >= "2026-12-01T08:20:39Z"]
    win = "none" if not ts else (ts[0] if len(ts) == 1 else f"{ts[0]} to {ts[-1]}")
    rec = ["change", "D2", source_of(added_text), what, f"register (row {sid})", win]
    records.append(rec)
n_change = len(records)

# ---- gap table rows
ev = open(EV, encoding="utf-8").read().split("\n")
sec = None
by = OrderedDict()
for i, l in enumerate(ev, 1):
    if i < 2165:
        continue
    m = re.match(r"^#### (.+)$", l)
    if m:
        sec = m.group(1).strip()
        continue
    if l.startswith("| "):
        c = [x.strip() for x in re.split(r"(?<!\\) \| ", l.strip()[1:].rstrip("|").rstrip())]
        c[0] = c[0].lstrip("| ").strip()
        if re.fullmatch(r"L?\d+(?:, ?L?\d+)*", c[0]) and len(c) == 6:
            by.setdefault(sec, []).append((i, c))

for s, rows in by.items():
    ch = [(i, c) for i, c in rows if c[4].startswith("changed")]
    if ch:
        parts = []
        for i, c in ch:
            ref = re.search(r"evidence-moved\.md:(\d+)", c[5])
            parts.append(f"{c[0]} ({c[1]}; row at evidence-moved.md:{i}" + (f", evidence at :{ref.group(1)}" if ref else "") + ")")
        owner = OWNER.get(s)
        if owner:
            head = f"for Task {owner}"
        else:
            head = f"unowned: {s}, for Task 10 (MC-01), no task from 3 to 8 lists {s} in its Writes"
        what = (f"{head}: {s} has {len(ch)} changed row{'' if len(ch) == 1 else 's'} of {len(rows)} in the gap-by-sub-claim table; changed row{'' if len(ch) == 1 else 's'} "
                f"(draft line of the D1 draft, claim or field; table row, evidence): " + "; ".join(parts)
                + ". The current draft has every line after the register section 11 lines later than the D1 numbers")
        records.append(["queue", "D2", f"./artifacts/evidence-moved.md, section \"Gap by sub-claim table (feeds the change feed)\", rows of {s}",
                        what, "none", PART_TIME.get(s, "2026-12-01T08:52:48Z to 09:03:59Z")])
    else:
        records.append(["no change", "D2", f"./artifacts/evidence-moved.md, section \"Gap by sub-claim table (feeds the change feed)\", rows of {s}",
                        f"no change: {s}, all {len(rows)} rows of the gap-by-sub-claim table are unchanged at pin 2 (no moved path, changed source or #774 answer changes a statement of this section)",
                        "none", PART_TIME.get(s, "2026-12-01T08:52:48Z to 09:03:59Z")])
for s in ("header", "story-lines"):
    if s not in by:
        records.append(["no change", "D2", f"./artifacts/evidence-moved.md, section \"Gap by sub-claim table (feeds the change feed)\", section {s}",
                        f"no change: {s}, no line of the section matches a moved path, a changed source or #774, so the table has no row for it",
                        "none", PART_TIME.get(s, "2026-12-01T08:52:48Z to 09:03:59Z")])

# sources read in Part 2 that have no register row
no_row = [
    ("#822", "issue", "2026-12-01T08:34:30Z", "cited once in the search-scope list without a row; its updated_at moved to 2026-12-01T07:55:17Z by project events (evidence-moved.md:2071, :2106)"),
    ("#824", "pull request", "2026-12-01T08:35:36Z", "not cited anywhere in the draft; merged 2026-11-24T23:25:39Z (evidence-moved.md:2070, :2088)"),
]
for n, ev_line, t in (("#915", 2012, "2026-12-01T08:33:53Z"), ("#916", 2013, "2026-12-01T08:33:53Z"), ("#898", 2014, "2026-12-01T08:33:54Z"),
                      ("#963", 2015, "2026-12-01T08:33:54Z"), ("#932", 2016, "2026-12-01T08:33:55Z"), ("#942", 2017, "2026-12-01T08:33:55Z"),
                      ("#899", 2019, "2026-12-01T08:33:56Z"), ("#923", 2020, "2026-12-01T08:33:56Z"), ("#960", 2034, "2026-12-01T08:34:06Z"),
                      ("#964", 2035, "2026-12-01T08:34:06Z"), ("#972", 2036, "2026-12-01T08:34:06Z"), ("#979", 2037, "2026-12-01T08:34:11Z"),
                      ("#969", 2038, "2026-12-01T08:34:12Z"), ("#983", 2040, "2026-12-01T08:34:12Z"), ("#986", 2043, "2026-12-01T08:34:14Z")):
    no_row.append((n, "issue or pull request", t, f"no gap row of the gap-by-sub-claim table names it as a changed fact, so no register row is added (evidence-moved.md:{ev_line})"))
for n, kind, t, why in no_row:
    records.append(["no change", "D2", f"gh api repos/IronbellyOrg/IronClaude/{'pulls' if kind == 'pull request' or n in ('#960', '#964', '#972', '#979', '#969', '#983', '#986') else 'issues'}/{n[1:]} (GET); ./artifacts/evidence-moved.md",
                    f"no change: {n} ({kind}), no register row and none added: {why}", "none", t])

# other queue records for the later tasks
records.append(["queue", "D2", "./artifacts/evidence-moved.md, section \"Not decided or UNVERIFIED in this pass\" and gap-by-sub-claim table rows of conflicts",
                "for Task 8: the K-5 rows of conflicts (D1 draft lines 2140 and 2141) may be restated only after the design file named by pull request #987 (S-262) is read; which file it is stays UNVERIFIED (its file list was not read); K-4 side A (D1 line 2127) gains the accuracy check of #818, item 4, comment 7305161621 (S-62)",
                "none", "2026-12-01T08:52:28Z to 08:52:29Z"])
records.append(["queue", "D2", "./artifacts/evidence-moved.md, section 1 of Part 2 and the table of moved cited paths",
                "for the gap tasks 3 to 8 and 10: pull requests #960, #964, #972, #979, #969, #983, #986 and issues #915, #916, #898, #963, #932, #942, #899, #923 have no register row; a task that cites one of them adds a row numbered from S-266 first (never a second row for a source); #968, #965, #966, #967, #977, #978, #981, #987, #988 and #990 have rows S-255 to S-264 and pin 2 reads are S-265",
                "none", "2026-12-01T08:34:03Z to 08:34:15Z"])
records.append(["queue", "D2", "./artifacts/readtime-cover.sh, ./artifacts/read-log.tsv",
                "for every task that edits the register or cites a Part 2 read (Tasks 3 to 11): a read time written for a source is a time that source's register row holds; run `bash ./artifacts/readtime-cover.sh` from the worktree root after a register edit (its last run at the end of Task 2 ended with failures=0, output in ./artifacts/readtime-cover.txt); the log lists every 2026-12-01 time of the evidence file at or after 2026-12-01T08:20:39Z, a range `A to HH:MM:SSZ` as one pair",
                "none", NOW])
records.append(["queue", "D2", "./artifacts/blame-credit.tsv (git blame --porcelain at pin 2 over the 25 moved paths), ./artifacts/credit-lint.sh",
                "for every task that writes or copies a clause that ties a line, a line range or a block of a file to a pull request or commit (Tasks 3 to 8, 10 and 11): take the pull request of each line from `./artifacts/blame-credit.tsv` (columns path, line, commit, pull request; `pin1` means older than pin 1, which no pull request is credited with), write one pull request per clause in the form `PR #N (<full path>:<a>[-<b>], ...)` with no bare line number, and run `bash ./artifacts/credit-lint.sh` from the worktree root (it ended with failures=0 at the end of Task 2, output in ./artifacts/credit-lint.txt); the Later task and Correct cells of `./artifacts/evidence-moved.md` already carry credits in that form",
                "none", NOW])

# guard: no field may hold " | "
bad = 0
for r in records:
    for f in r:
        if " | " in f:
            bad += 1
            print("BAD field with ' | ' in record", r[0], r[3][:60])
text = "\n".join(" | ".join(r) for r in records) + "\n"
open(OUT, "w", encoding="utf-8").write(text)
print(f"records={len(records)} change={n_change} queue={sum(1 for r in records if r[0]=='queue')} "
      f"no change={sum(1 for r in records if r[0]=='no change')} bad={bad}")

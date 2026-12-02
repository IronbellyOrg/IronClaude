"""Task 2, brief step 4: build ./artifacts/read-log.tsv from ./artifacts/evidence-moved.md.

Lists every (evidence line, time) pair on 2026-12-01 at or after 08:20:39Z (the fetch of pin 2) that the
evidence file states, with a range written `A to HH:MM:SSZ` kept as one range pair, and writes one TSV row per
(pair, source). Columns: line, time or range (as written, with the date), source key, kind, note.

source key: `S-nn` (a register row), `#n` (an issue or pull request of the register's IronClaude rows, mapped to
its row by the cover script), `S-265` (git reads at pin 2), `draft` (a read of the draft file itself: no
register row), `no-row:#n` (a source that has no register row) or `summary:<id>` (an index line whose range
is made of the per-source reads of other lines; the cover script checks its members).
kind: `read` (a read of the source, a register row must hold the time), `event` (a time the source itself
carries: updated_at, a comment, a merge), or `summary`.

Unclassified pairs are listed on stderr and the script exits 1: nothing is guessed.
Usage: uv run python -I readlog.py <evidence-moved.md> <draft> <out.tsv>
"""
import re
import sys

EV, DRAFT, OUT = sys.argv[1:4]
CUT = "08:20:39"

TIME_RE = re.compile(
    r"2026-12-01T(\d\d:\d\d(?::\d\d)?)Z(?: to (\d\d:\d\d(?::\d\d)?)Z)?"
)


def sec(t):
    p = t.split(":")
    return int(p[0]) * 3600 + int(p[1]) * 60 + (int(p[2]) if len(p) > 2 else 0)


CUT_S = sec(CUT)

lines = open(EV, encoding="utf-8").read().split("\n")

# register: number column "#n" of IronClaude rows -> S-nn
reg = {}
in_reg = False
for l in open(DRAFT, encoding="utf-8").read().split("\n"):
    if "<!-- section:register -->" in l:
        in_reg = True
    elif "<!-- /section:register -->" in l:
        in_reg = False
    if in_reg and l.startswith("| S-"):
        c = re.split(r"(?<!\\)\|", l)
        sid, repo, num = c[1].strip(), c[3].strip(), c[4].strip()
        m = re.fullmatch(r"#(\d+)", num)
        if m and repo == "IronClaude":
            reg.setdefault("#" + m.group(1), []).append(sid)
sid2num = {v[0]: k for k, v in reg.items()}


def mentioned(text):
    out = set()
    for m in re.finditer(r"#(\d{3})\b", text):
        out.add("#" + m.group(1))
    for m in re.finditer(r"\b(?:issue|issues|PR|PRs|pull request|pull requests) #?(\d{3})\b", text):
        out.add("#" + m.group(1))
    for m in re.finditer(r"\bS-(\d+)\b", text):
        k = "S-" + m.group(1)
        if k in sid2num:
            out.add(sid2num[k])
    return out


# ---- per-source read times from the Part 2 tables --------------------------------------------------
timemap = {}  # time token (as written) -> set of "#n"


def add(tok, n):
    timemap.setdefault(tok, set()).add(n)


def cells(l):
    return [c.strip() for c in l.strip().strip("|").split(" | ")]


for i, l in enumerate(lines, 1):
    if 2006 <= i <= 2020 and re.match(r"^\| #\d+ \|", l):  # 1a issues
        c = cells(l)
        add(c[5], c[0])
    if 2026 <= i <= 2045 and re.match(r"^\| #\d+ \|", l):  # 1b pull requests
        c = cells(l)
        add(c[5], c[0])
    if 2057 <= i <= 2084 and re.match(r"^\| #\d+ \|", l):  # section 2, read time now
        c = cells(l)
        add(c[5], c[0])
    if 2096 <= i <= 2104 and re.match(r"^\| #\d+ \(S-\d+\) \|", l):  # 2a
        n = re.match(r"^\| (#\d+) ", l).group(1)
        last = cells(l)[-1]
        for m in re.finditer(r"(comments|events|board) (2026-12-01T[0-9:Z]+(?: to [0-9:]+Z)?)", last):
            add(m.group(2), n)

# closeout comments, two comment bodies, board count, #774 reads, PR bodies, file lists (single lines)
for tok, ns in {
    "2026-12-01T08:34:54Z to 08:34:58Z": ["#949", "#950", "#755", "#771"],
    "2026-12-01T08:48:21Z to 08:48:24Z": ["#771", "#818", "#816"],
    "2026-12-01T09:01:25Z": ["#816"],
    "2026-12-01T08:35:04Z to 08:35:12Z": ["#949", "#950", "#755", "#771", "#816", "#772", "#818", "#774"],
    "2026-12-01T08:35:12Z": ["#949", "#950", "#755", "#771", "#816", "#772", "#818", "#774"],
    "2026-12-01T08:35:23Z to 08:35:24Z": ["#774"],
    "2026-12-01T08:35:23Z": ["#774"],
    "2026-12-01T08:35:24Z": ["#774"],
    "2026-12-01T08:35:58Z": ["#977", "#988"],
    "2026-12-01T08:35:36Z": ["#824"],
    "2026-12-01T08:52:28Z to 08:52:29Z": ["#987", "#978"],
    "2026-12-01T08:52:28Z": ["#987", "#978"],
    "2026-12-01T08:33:52Z to 08:35:12Z": ["#755"],
    "2026-12-01T08:48:21Z": ["#771", "#818", "#816"],
}.items():
    for n in ns:
        add(tok, n)

# ---- explicit per-line rules -----------------------------------------------------------------------
GIT = [("S-265", "read")]
DRAFT_READ = [("draft", "read")]
ALL_PR_ROWS = ["#965", "#966", "#967", "#968", "#977", "#981", "#988", "#990"]
BLOCKS = {  # line -> members of the block row (Part 2 read-time table)
    1987: ["#949", "#950", "#755", "#771", "#915", "#916", "#898", "#963", "#932", "#942", "#901", "#899", "#923"],
    1988: ["#968", "#965", "#981", "#977", "#988", "#978", "#960", "#964", "#972"],
    1989: ["#979", "#969", "#967", "#983", "#966", "#959", "#986", "#987", "#990"],
    1990: ["#773", "#775", "#776", "#777", "#770", "#781", "#727", "#808", "#794", "#816", "#824"],
    1991: ["#822", "#772", "#823", "#753", "#818", "#722", "#698", "#891", "#957", "#954"],
    1992: ["#949", "#950", "#755", "#771", "#816", "#772", "#818", "#822"],
    1993: ["#772", "#822", "#949", "#950", "#755", "#771"],
    1994: ["#949", "#950", "#755", "#771", "#816", "#772", "#818", "#774"],
    # lines that restate the span of the block rows above or of all of Part 2
    2346: ["#968", "#965", "#981", "#977", "#988", "#978", "#960", "#964", "#972",
           "#979", "#969", "#967", "#983", "#966", "#959", "#986", "#987", "#990"],
    2386: ["*part2"],
}
BLOCK_KEYS = {2346: "B2B3", 2386: "Part2"}
# tokens that the evidence gives for git reads at pin 2 (R-A to R-E, the R1 to R3 runs, the written time of a part file)
GITTOKS = {
    "2026-12-01T08:53:23Z to 08:53:24Z",
    "2026-12-01T08:47:33Z to 08:47:34Z",
    "2026-12-01T08:50:37Z",
    "2026-12-01T08:49Z to 08:53Z",
    "2026-12-01T09:10:41Z",
    "2026-12-01T08:55:13Z to 08:55:15Z",
    "2026-12-01T08:55:13Z",
    "2026-12-01T08:55:27Z",
    "2026-12-01T08:52:48Z",
    "2026-12-01T09:03:59Z",
}
SPECIAL = {
    # (line, token as written) -> [(key, kind), ...]
    (2386, "2026-12-01T08:35:23Z to 08:35:24Z"): [("#774", "read")],
    (1995, "2026-12-01T08:35:23Z to 08:35:24Z"): [("#774", "read")],
    (1995, "2026-12-01T08:35:24Z"): [("#774", "read")],
    (1996, "2026-12-01T08:35:36Z"): [("#824", "read")],
    (1996, "2026-12-01T08:35:58Z"): [("#977", "read"), ("#988", "read")],
    (2834, "2026-12-01T09:05:18Z"): DRAFT_READ,
    (3, "2026-12-01T08:34:22Z"): GIT,
    (22, "2026-12-01T08:34:22Z"): [(n, "read") for n in ALL_PR_ROWS],
    (2022, "2026-12-01T08:35:04Z to 08:35:12Z"): [(n, "read") for n in ["#949", "#950", "#755", "#771"]],
    (2022, "2026-12-01T08:36:56Z"): DRAFT_READ,
    (2088, "2026-12-01T08:36:56Z"): DRAFT_READ,
    (2088, "2026-12-01T08:35:37Z"): DRAFT_READ,
    (2088, "2026-12-01T08:35:36Z"): [("#824", "read")],
    (2108, "2026-12-01T08:34:54Z to 08:34:58Z"): [(n, "read") for n in ["#949", "#950", "#755", "#771"]],
    (2017, "2026-12-01T08:27:43Z"): [("#942", "event")],
    (2116, "2026-12-01T08:35:23Z to 08:35:24Z"): [("#774", "read")],
    (2116, "2026-12-01T08:33:55Z"): [("#901", "read")],
    (2122, "2026-12-01T08:35:04Z to 08:35:12Z"): [(n, "read") for n in ["#949", "#950", "#755", "#771", "#816", "#772", "#818", "#774"]],
    (2131, "2026-12-01T08:35:23Z to 08:35:24Z"): [("#774", "read")],
    (2131, "2026-12-01T08:35:24Z"): [("#774", "read")],
    (2143, "2026-12-01T08:35:24Z"): [("#774", "read")],
    (2159, "2026-12-01T08:35:04Z to 08:35:12Z"): [("#774", "read")],
}

rows = []  # (line, tok, key, kind, note)
unknown = []

DATE_TOK = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d(?::\d\d)?Z(?: to \d\d:\d\d(?::\d\d)?Z)?")
BARE_RE = re.compile(r"(?<![\dT:])(\d\d:\d\d:\d\d)Z(?: to (\d\d:\d\d:\d\d)Z)?")


def tokens(l):
    """(start, token with date, start seconds, end seconds) of every 2026-12-01 time of the line.

    A time written without a date counts as 2026-12-01 when an earlier token of the line is on that date."""
    out = []
    for m in TIME_RE.finditer(l):
        out.append((m.start(), m.group(0), sec(m.group(1)), sec(m.group(2)) if m.group(2) else sec(m.group(1))))
    masked = DATE_TOK.sub(lambda m: " " * len(m.group(0)), l)
    for m in BARE_RE.finditer(masked):
        if not any(p < m.start() for p, _, _, _ in out):
            continue
        t = "2026-12-01T" + m.group(1) + "Z" + (" to " + m.group(2) + "Z" if m.group(2) else "")
        out.append((m.start(), t, sec(m.group(1)), sec(m.group(2)) if m.group(2) else sec(m.group(1))))
    return sorted(out)


for i, l in enumerate(lines, 1):
    for pos, tok, a, b in tokens(l):
        if max(a, b) < CUT_S:
            continue
        if a < CUT_S:
            unknown.append((i, tok, "range starts before the cut"))
            continue
        if (i, tok) in SPECIAL:
            for k, kind in SPECIAL[(i, tok)]:
                rows.append((i, tok, k, kind, ""))
            continue
        if i in BLOCKS:
            key = "summary:" + BLOCK_KEYS.get(i, "B%d" % (i - 1986))
            rows.append((i, tok, key, "summary", "members=" + ",".join(BLOCKS[i])))
            continue
        if tok in GITTOKS:
            rows.append((i, tok, "S-265", "read", ""))
            continue
        # time written for git reads: the lines of the part files that say so
        cand = timemap.get(tok)
        if cand:
            ms = mentioned(l)
            hit = sorted(cand & ms)
            if hit:
                for n in hit:
                    rows.append((i, tok, n, "read", ""))
                continue
        unknown.append((i, tok, l[max(0, pos - 70) : pos]))

with open(OUT, "w", encoding="utf-8") as f:
    for r in rows:
        f.write("\t".join(str(x) for x in r) + "\n")
print(f"rows={len(rows)} unknown={len(unknown)}")
for u in unknown:
    print("UNKNOWN", u[0], u[1], "...", u[2].replace("\t", " "), file=sys.stderr)
sys.exit(1 if unknown else 0)

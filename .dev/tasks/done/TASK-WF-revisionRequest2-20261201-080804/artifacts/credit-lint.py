"""Task 2 (attempt 4) credit linter (read-only). Core of ./artifacts/credit-lint.sh.

Usage: uv run python -I credit-lint.py <evidence-moved.md> <draft> <register-d1-rows.txt> <blame-credit.tsv> [--list]

What it checks (the Constraints: every clause that credits a change to a pull request or commit comes from a
`git blame` map at pin 2, one pull request per clause, a line older than pin 1 is credited to no pull request):

 L1  pull-request mentions. A mention (`PR #N`, `PRs #N`, `pull request #N`, `pull requests #N`, or a bare `#N` whose N is
     a pull request merged between the pins) in a linted text must be in one of these forms, nothing else:
       credit      PR #N (<full path>:<a>[-<b>], <full path>:<c>, ...)     every listed line has the TSV pull request #N
       pin 1 text  pin 1 text (<full path>:<a>[-<b>], ...)                 every listed line is pre-pin1 in the TSV (no pull request)
       name        PR #N (S-nn)  or  PR #N (merge <9 hex>)                 a name only: the row or merge SHA of that pull request;
                                                                           a clause that has a credit verb and a name only is flagged
     A mention inside double quotes or backticks (quoted source text) or inside a source-record line is not linted.
 L2  `PRs #`, `#a/#b`, `#a and #b`, `#a, #b` (two numbers of pull requests joined), and `all of it`.
 L3  one pull request per clause: a clause (text between `;`, a sentence end or a cell border) that holds two pull-request
     mentions, or a mention and a commit SHA, is flagged. A clause with a credit verb (added, changed, rewrote, moved, edited,
     put, inserted, replaced, modified, touched, wrote ...) and a pull-request or commit mention that is not in the credit form is flagged.
 L4  every `<full path>:<a>[-<b>]` item inside a `PR #N (...)` or `pin 1 text (...)` form is checked line by line against the TSV
     (a range is expanded: one wrong line inside a range is a failure).
 L5  Part 1 blame rows (`hN | a-b | commits | #N | merge SHA | ...`) and the `pull requests of the commits` lines are checked against the TSV
     and against git (the commit belongs to the pull request).
Registers rows: the rows of the draft that differ from the D1 rows or are new (S-255 and later) are linted as one cell text.
Prints `FLAG <where> <rule> <clause>` per finding and `failures=<n>`; `--list` prints every finding in full for the generator work.
"""
import re
import subprocess
import sys

EV, DRAFT, BASE, TSV = sys.argv[1:5]
LIST = "--list" in sys.argv
PIN1 = "02076ed80ce47ac078d15bfacec47827b6722953"
PIN2 = "6cc2e8291258e25d6fce531a72137ee8a7b0002e"

# ---------------------------------------------------------------- data
tsv = {}  # (path, line) -> (commit, pr)
paths = set()
for l in open(TSV, encoding="utf-8"):
    p, ln, c, pr = l.rstrip("\n").split("\t")
    tsv[(p, int(ln))] = (c, pr)
    paths.add(p)

ev = open(EV, encoding="utf-8").read().split("\n")
draft = open(DRAFT, encoding="utf-8").read().split("\n")

# pull requests of the pins: table of section 1b + Part 1 table
PRS = {}  # "#N" -> merge sha
for l in ev:
    m = re.match(r"^\| (#\d+) \| .*? \| `([0-9a-f]{40})` \|", l)
    if m:
        PRS[m.group(1)] = m.group(2)
    m = re.match(r"^(#\d+) \| .* \| ([0-9a-f]{40}) \| \d{4}", l)
    if m:
        PRS[m.group(1)] = m.group(2)
PRS.setdefault("#962", "29fee6151")  # merged between the pins, not in the tables (merge 29fee6151)
PRSET = set(PRS)

# register: S-nn of each pull request row
reg_pr = {}
in_reg = False
reg_rows = {}
for l in draft:
    if "<!-- section:register -->" in l:
        in_reg = True
    elif "<!-- /section:register -->" in l:
        in_reg = False
    if in_reg and l.startswith("| S-"):
        c = [x.strip() for x in re.split(r"(?<!\\)\|", l)[1:-1]]
        reg_rows[c[0]] = l
        if c[1].startswith("pull request") and re.fullmatch(r"#\d+", c[3]):
            reg_pr.setdefault(c[3], c[0])
# the rows S-255 to S-264 are added by this task; until the draft holds them the plan's numbering stands in
for k, v in {"#965": "S-255", "#966": "S-256", "#967": "S-257", "#968": "S-258", "#977": "S-259", "#978": "S-260",
             "#981": "S-261", "#987": "S-262", "#988": "S-263", "#990": "S-264"}.items():
    reg_pr.setdefault(k, v)
base_rows = {}
for l in open(BASE, encoding="utf-8").read().split("\n"):
    if l.startswith("| S-"):
        base_rows[re.split(r"(?<!\\)\|", l)[1].strip()] = l


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, errors="replace").stdout


# commit -> pr from the first-parent merges
commit_pr = {}
for row in git("log", "--first-parent", "--format=%H%x09%s", f"{PIN1}..{PIN2}").strip().split("\n"):
    h, s = row.split("\t", 1)
    m = re.match(r"^Merge pull request #(\d+) ", s)
    if m:
        for c in git("rev-list", f"{h}^1..{h}").split():
            commit_pr.setdefault(c, "#" + m.group(1))
SHORT_COMMITS = sorted({c[:9] for c in commit_pr} | {m[:9] for m in PRS.values()})

# ---------------------------------------------------------------- regexes
PATH = r"[A-Za-z0-9_.\-]+(?:/[A-Za-z0-9_.\-]+)+"
ITEM = rf"{PATH}:\d+(?:-\d+)?"
ITEMS = rf"{ITEM}(?:, {ITEM})*"
F_CREDIT = re.compile(rf"(?<![\w#])(?:PR|pull request) #(\d+) \(({ITEMS})\)")
F_PIN1 = re.compile(rf"pin 1 text \(({ITEMS})\)")
F_NAME = re.compile(r"(?<![\w#])(?:(?:PR|pull request) )?#(\d+) \((?:(S-\d+)|merge ([0-9a-f]{9}))\)")
# a name form counts only for a number that is a pull request of the pins (an issue row `#771 (S-60)` is not a mention)
MENTION = re.compile(r"(?<![\w/])(?:(PRs?|pull requests?) )?#(\d+)\b")
VERBS = re.compile(
    r"\b(added|adds|adding|changed|changes|changing|rewrote|rewrites|rewritten|moved|moves|moving|edited|edits|"
    r"put|puts|inserted|inserts|replaced|replaces|reworded|rewording|modified|modifies|touched|wrote|writes|written|"
    r"created|deleted|removed|renamed|introduced|rewrote)\b",
    re.I,
)
SHA = re.compile(r"(?<![0-9a-f/:])(" + "|".join(SHORT_COMMITS) + r")[0-9a-f]*\b")


def expand(item):
    p, rng = item.rsplit(":", 1)
    a, _, b = rng.partition("-")
    a = int(a)
    b = int(b) if b else a
    return p, a, b


def check_items(items, want, where, out):
    """want: '#N' or 'pin1'."""
    for it in items.split(", "):
        p, a, b = expand(it)
        if p not in paths:
            out.append((where, "L4", f"path not one of the 25 paths: {p}"))
            continue
        if b < a:
            out.append((where, "L4", f"reversed range {it}"))
            continue
        for ln in range(a, b + 1):
            got = tsv.get((p, ln))
            if got is None:
                out.append((where, "L4", f"{p}:{ln} has no blame row (file ends earlier)"))
                break
            if got[1] != want:
                out.append((where, "L4", f"{p}:{ln} is {got[1]} in the TSV (commit {got[0][:9]}), the clause says {want}"))
                break


def lint_text(text, where, out, in_quote_ok=True):
    """Lint one piece of text (a cell, a prose line, a register row)."""
    n0 = len(out)
    masked = text
    # L1/L4 forms first, on the raw text
    spans = []
    for m in F_CREDIT.finditer(text):
        n = "#" + m.group(1)
        check_items(m.group(2), n, where, out)
        spans.append((m.start(), m.end(), "CREDIT", m.group(1)))
    for m in F_PIN1.finditer(text):
        check_items(m.group(1), "pin1", where, out)
        spans.append((m.start(), m.end(), "PIN1", None))
    for m in F_NAME.finditer(text):
        n = "#" + m.group(1)
        if n not in PRSET:
            continue
        if m.group(2) and reg_pr.get(n) != m.group(2):
            out.append((where, "L1", f"{m.group(0)}: the register row of {n} is {reg_pr.get(n)}"))
        if m.group(3) and not PRS.get(n, "").startswith(m.group(3)):
            out.append((where, "L1", f"{m.group(0)}: merge SHA of {n} is {PRS.get(n)}"))
        spans.append((m.start(), m.end(), "NAME", m.group(1)))
    # blank the valid forms (keep length) and remember their kind per position
    chars = list(text)
    kinds = {}
    for a, b, k, num in spans:
        kinds[a] = (k, num)
        for i in range(a, b):
            chars[i] = "\x00"
    masked = "".join(chars)
    # blank quoted source text (double quotes, backticks)
    def blank(m):
        return "\x01" * len(m.group(0))
    # E1 and E2: a pull request named only as the subject of a closeout comment record (`<comment id> (pull request #N)`,
    # `closeout for PR #N`, `closeout comment <id> for PR #N`) is a source record, not a credit
    masked = re.sub(r"\b\d{9,10} \((?:pull request|PR) #\d+\)", blank, masked)
    masked = re.sub(r"\b\d{9,10} for (?:pull request |PR )#\d+", blank, masked)
    masked = re.sub(
        r"\bcloseouts?(?: comments?)?(?: \d{9,10})?(?: [^;,.()\x00]{0,40}?)? (?:for|of) (?:pull request |PR )?#\d+", blank, masked
    )
    masked = re.sub(r'"[^"\n]{0,700}"', blank, masked)
    masked = re.sub(r"`[^`\n]{0,700}`", blank, masked)
    # clauses: split at ';', a sentence end and a cell border (the text is already one cell)
    cl_bounds = [0] + [m.end() for m in re.finditer(r";\s|\.\s(?=[A-Z`(\"])|\x00\s*;", masked)] + [len(masked)]
    clauses = [(cl_bounds[i], cl_bounds[i + 1]) for i in range(len(cl_bounds) - 1)]
    for a, b in clauses:
        seg = masked[a:b]
        seg_raw = text[a:b]
        ments = [m for m in MENTION.finditer(seg) if (m.group(1) is not None) or ("#" + m.group(2)) in PRSET]
        shas = [m for m in SHA.finditer(seg)]
        forms = [kv for pos, kv in kinds.items() if a <= pos < b]
        nums = {num for k, num in forms if k in ("CREDIT", "NAME")} | {m.group(2) for m in ments}
        n_credit = sum(1 for k, _ in forms if k == "CREDIT")
        for m in ments:
            out.append((where, "L1", f"mention not in a fixed form: {seg[max(0, m.start() - 25): m.end() + 25]!r}".replace("\x00", "~").replace("\x01", "_")))
        if re.search(r"\bcredit(?:s|ed)?\b", seg) and not n_credit:
            out.append((where, "L6", f"the word credit without a credit form (PR #N (<full path>:<lines>)) in the clause: {seg_raw[:140]!r}"))
        total_pr = len(nums)  # distinct pull requests named in the clause
        if total_pr + len({s.group(1) for s in shas}) >= 2:
            out.append((where, "L3", f"two pull requests or a pull request and a commit in one clause: {seg_raw[:140]!r}"))
        if (total_pr + len(shas)) >= 1 and VERBS.search(seg):
            # a verb with a form that is not the credit form (name only) or a commit SHA
            only_credit = n_credit == len([1 for k, _ in forms if k in ("CREDIT", "NAME")]) and not shas and not ments
            if not only_credit:
                out.append((where, "L3", f"credit verb {VERBS.search(seg).group(0)!r} with a name or commit mention, not the credit form: {seg_raw[:140]!r}"))
    for m in re.finditer(r"PRs #|#\d+/#\d+|\ball of it\b", masked):
        out.append((where, "L2", f"forbidden form {m.group(0)!r}: {masked[max(0, m.start() - 25): m.end() + 25]!r}".replace("\x00", "~")))
    for m in re.finditer(r"#(\d+)(?:, | and | or )#(\d+)", masked):
        if ("#" + m.group(1)) in PRSET or ("#" + m.group(2)) in PRSET:
            out.append((where, "L2", f"two pull request numbers joined: {m.group(0)!r}"))
    return len(out) - n0


# ---------------------------------------------------------------- scan of the evidence file
out = []
ends = next(i for i, l in enumerate(ev) if l.startswith("# Part 2"))  # 0-based index of Part 2's first line
cur_path = None
for i, l in enumerate(ev, 1):
    if i <= ends:
        # Part 1: shapes of the generated blocks (checked by L5, quoted text not linted)
        if l.startswith("### "):
            cur_path = l[4:].strip()
        m = re.match(r"^h(\d+) \| (\d+)-(\d+) \| ([0-9a-f, ]+) \| (#\d+) \| ([0-9a-f]{40}) \|", l)
        if m:
            a, z, pr = int(m.group(2)), int(m.group(3)), m.group(5)
            wh = f"evidence-moved.md:{i}"
            if cur_path not in paths:
                out.append((wh, "L5", f"blame row outside a known path block {cur_path}"))
            else:
                for ln in range(a, z + 1):
                    got = tsv.get((cur_path, ln))
                    if got is None or got[1] != pr:
                        out.append((wh, "L5", f"{cur_path}:{ln} is {got and got[1]} in the TSV, the row says {pr}"))
                        break
            if PRS.get(pr) != m.group(6):
                out.append((wh, "L5", f"merge SHA of {pr} is {PRS.get(pr)}"))
        m = re.match(r"^pull requests of the commits that changed this path .*?: (.*)$", l)
        if m:
            for pr, commits in re.findall(r"(#\d+) \(merge [0-9a-f]+\): ([0-9a-f, ]+?)(?:;|$)", m.group(1)):
                for c in re.split(r"[ ,]+", commits.strip()):
                    if not c:
                        continue
                    full = [x for x in commit_pr if x.startswith(c)]
                    if not full or commit_pr[full[0]] != pr:
                        out.append((f"evidence-moved.md:{i}", "L5", f"commit {c} is not in {pr} (first-parent merge map)"))
        continue
    # Part 2 and the gap table: source-record rows of 1a and 1b are exempt (quoted titles and role sentences)
    if re.match(r"^\| #\d+ \| ", l) and 2006 <= i <= 2045:
        continue
    if l.startswith("New sources"):  # source-record list: numbers of sources that have no register row
        continue
    cells = None
    if l.startswith("| ") and re.search(r"(?<!\\) \| ", l):
        cells = [x for x in re.split(r"(?<!\\) \| ", l.strip()[1:].rstrip("|").rstrip())]
        if cells[0].strip() == "pull request" and len(cells) >= 5:
            # row of a table of new sources: kind, repo, number, state and merge SHA are source-record cells
            for ci in range(4, len(cells)):
                lint_text(cells[ci], f"evidence-moved.md:{i} cell {ci + 1}", out)
            continue
        # gap-table rows: cell 0 draft line, 1 claim, 2 assertion quote (exempt), 3 fact, 4 verdict, 5 evidence line
        if len(cells) == 6 and re.fullmatch(r"\s*L?\d+(?:, ?L?\d+)*\s*", cells[0]):
            for ci in (3, 4, 5):
                cell = cells[ci]
                if ci == 4:  # the verdict word `changed` or `unchanged` is a label, not a credit verb
                    cell = re.sub(r"^\s*(?:un)?changed\b(?: \([^)]*\))?", lambda m: " " * len(m.group(0)), cell)
                lint_text(cell, f"evidence-moved.md:{i} cell {ci + 1}", out)
            continue
        for ci, c in enumerate(cells):
            lint_text(c, f"evidence-moved.md:{i} cell {ci + 1}", out)
        continue
    lint_text(l, f"evidence-moved.md:{i}", out)

# ---------------------------------------------------------------- register rows that differ from D1 or are new
ROWS_FILE = None
if "--rows" in sys.argv:  # lint the rows of a file (S-nn rows) instead of the register of the draft
    ROWS_FILE = sys.argv[sys.argv.index("--rows") + 1]
    reg_rows = {}
    for l in open(ROWS_FILE, encoding="utf-8").read().split("\n"):
        if l.startswith("| S-"):
            reg_rows[re.split(r"(?<!\\)\|", l)[1].strip()] = l
BARE_TOKEN = re.compile(r"`:\d+(?:-\d+)?`|(?<![\w/.-])(?!evidence-moved\.md|moved-cited-paths\.md)[\w.-]+\.(?:md|py|txt|json|sh):\d+")
LINES_PHRASE = re.compile(r"\blines? \d+(?:(?:, | to | and )\d+)*\b")
for sid, row in reg_rows.items():
    if sid in base_rows and base_rows[sid] == row:
        continue
    cells_n = [x for x in re.split(r"(?<!\\)\|", row)[1:-1]]
    if len(cells_n) == 9 and cells_n[1].strip().startswith("pull request") and sid not in base_rows:
        # L7: a pull request row names its lines only in the credit form, with the full path
        note = cells_n[8]
        note_masked = F_CREDIT.sub("\x00", F_PIN1.sub("\x00", note))
        # references to lines of the evidence file (`evidence-moved.md:584` and `:586`) and quoted text are not lines of a source file
        note_masked = re.sub(r"`(?:evidence-moved|moved-cited-paths)\.md:\d+`(?:(?:, | and | to )`:\d+`)*", "\x00", note_masked)
        note_masked = re.sub(r'"[^"\n]{0,700}"', "\x00", note_masked)
        for m in BARE_TOKEN.finditer(note_masked):
            out.append((f"draft register row {sid}", "L7", f"bare line reference in a pull request row: {note_masked[max(0, m.start() - 30): m.end() + 20]!r}"))
        for m in LINES_PHRASE.finditer(note_masked):
            out.append((f"draft register row {sid}", "L7", f"line numbers in words in a pull request row: {note_masked[max(0, m.start() - 30): m.end() + 20]!r}"))
    new_part = row
    if len(cells_n) == 9 and cells_n[1].strip().startswith("pull request"):
        # the number cell (`#965`) and the URL cell are the identity of the row, not a clause
        new_part = " ".join(cells_n[:3] + cells_n[5:])
    if sid in base_rows:
        # only the text the row gained is linted; the old text is kept byte for byte from D1
        old = base_rows[sid]
        cells_o = [x for x in re.split(r"(?<!\\)\|", old)[1:-1]]
        cells_n = [x for x in re.split(r"(?<!\\)\|", row)[1:-1]]
        gained = []
        for co, cn in zip(cells_o, cells_n):
            if cn.startswith(co):
                if cn[len(co):].strip():
                    gained.append(cn[len(co):])
            elif co != cn:
                gained.append(cn)
        new_part = " ".join(gained)
    lint_text(new_part, f"draft register row {sid}", out)

# ---------------------------------------------------------------- report
seen = set()
res = []
for w, r, msg in out:
    key = (w, r, msg)
    if key in seen:
        continue
    seen.add(key)
    res.append(key)
for w, r, msg in res:
    print(f"FLAG {w} {r} {msg if LIST else msg[:200]}")
print(f"PRSET={len(PRSET)} tsv_rows={len(tsv)} paths={len(paths)} flagged_clauses={len(res)}")
print(f"failures={len(res)}")
sys.exit(1 if res else 0)

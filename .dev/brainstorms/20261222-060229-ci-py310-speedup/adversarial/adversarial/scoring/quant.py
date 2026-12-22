"""Quantitative layer (scoring-protocol.md A.1) for variants A, B, C. Stdlib only.

Run: uv run --no-project python -I quant.py   (prints JSON, also writes quant.json)

RULES (where A.1 leaves a choice, the simplest literal reading is taken)

RC  Source requirements = 8 items from seed-brief.md:
      4 requirement ids REQ-1420001..REQ-1420004 (REQ-1420001 is in the issue and
      the variants' section 10 but not in the seed brief text; the task fixes the
      id set at 1..4) + 4 Success Criteria bullets of the seed brief.
    An id is matched if the exact string occurs in the variant.
    A bullet is matched if at least one 3-word window of the bullet (lowercase
    tokens, punctuation stripped, hyphen/dot kept inside tokens) occurs as 3
    consecutive tokens in the variant, skipping windows with fewer than 2
    non-stopword tokens (A.1: "3+ consecutive words").
    RC = matched / 8.  (Informational: share of each bullet's 3-grams found.)

IC  IC = 1 - contradictions / claims.
      claims = statements that contain a concrete indicator and no vague
               indicator (scorable, falsifiable; vague statements excluded per A.1).
      contradictions = INTERNAL contradictions only (same-variant), taken from
               diff-analysis.md rows X-006 and X-008 (A: both, B: X-006, C: none).
               X-001 and X-005 are false-versus-repo claims, not internal
               contradictions; they are reported as a sensitivity value only.
    An extra scan of each variant for internal contradictions (arithmetic,
    opposing rules, timeline) found none beyond those rows.

SR  A.1 formula block: SR = concrete / (concrete + vague), counted over
    statements. Statements: non-heading, non-frontmatter, non-separator,
    non-table-header lines; table rows are one statement each; other lines are
    split into sentences; a statement needs >= 5 words.
    concrete statement: has a digit (after removing ids like FR-001, S-01, D1,
      B8, G1, R3, REQ-1420001), a backtick span, a URL, a named entity from
      ENTITIES, or a threshold word/symbol (at most, at least, zero, <=, >=).
    vague statement: has a word from the A.1 vague list (appropriate, as needed,
      properly, adequate, should consider, might, various, etc., best practices,
      industry standard). A statement can be both. Neutral statements are in
      neither count. (Informational: the table-row reading concrete/substantive.)

DC  References: ids FR-n, NFR-n, S-n, D<n>, G<n>, R<n>, B<n> and "section(s) N".
    REQ ids are external (issue text), URLs and other documents are excluded.
    A definition is a line that starts with a bold id, a heading id, a table
    first-cell id, or "- G1." style bullets. Every other id occurrence is a
    reference; it resolves if the same id is defined anywhere in the variant.
    "section N" resolves if a "## N." heading exists. Term and "see [name]"
    references are not scanned (no reliable grep rule).

SC  SC = count of H2 headings ("## ") / max count over the three variants.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
BLIND = HERE.parent / "blind"
VARIANTS = {k: BLIND / f"variant-{k}.md" for k in "ABC"}

# IC inputs (derived from diff-analysis.md, section Contradictions)
INTERNAL_CONTRADICTIONS = {"A": 2, "B": 1, "C": 0}  # A: X-006, X-008; B: X-006
EXTERNAL_SENSITIVITY = {"A": 1, "B": 2, "C": 0}  # X-005 (A,B), X-001 (B)

REQ_IDS = ["REQ-1420001", "REQ-1420002", "REQ-1420003", "REQ-1420004"]
BULLETS = [
    "Job elapsed time of the Python 3.10 job, measured on GitHub runners, is at most "
    "one fifth of the comparable baseline (about 244 s against 20m19s), under the "
    "reading the owner confirms (see Open Questions).",
    "A table lists every dropped, merged or moved test with time saved and the reason; "
    "collected-test counts and outcomes match before and after except for those listed.",
    "Ten strategies have recorded results and risks.",
    "Regression gate (Makefile and CLAUDE.md commands: `make test`, `make lint`, "
    "`make verify-sync`) passes.",
]
STOP = set("a an the of to in on at by for and or is are be as with that this it its "
           "from than then those these has have had was were will can".split())

ENTITIES = ["GitHub", "pytest", "xdist", "pytest-xdist", "pytest-split", "testmon",
            "pytest-testmon", "uv", "Python", "Linux", "ubuntu-latest", "JUnit",
            "Makefile", "CLAUDE.md", "pyproject.toml", "uv.lock", "Context7",
            "Codegraph", "Tavily", "workflow_dispatch", "Actions"]
ENT_RE = re.compile(r"(?<![\w-])(?:" + "|".join(re.escape(e) for e in ENTITIES) + r")(?![\w-])")
ID_RE = re.compile(r"\b(?:REQ-\d+|N?FR-\d+|S-\d+|[DGRB]\d+)\b")
REF_ID_RE = re.compile(r"\b(?:N?FR-\d+|S-\d+|[DGRB]\d+)\b")
THRESH_RE = re.compile(r"≤|≥|<=|>=|\bat most\b|\bat least\b|\bzero\b", re.I)
VAGUE_RE = re.compile(
    r"\b(?:appropriate(?:ly)?|as needed|properly|adequate(?:ly)?|should consider|might|"
    r"various|best practices?|industry standard)\b|\betc\.", re.I)
SECT_RE = re.compile(r"\bsections?\s+(\d+(?:\.\d+)?(?:(?:\s*,\s*and\s+|\s*,\s*|\s+and\s+)\d+(?:\.\d+)?)*)", re.I)
TOKEN_RE = re.compile(r"[a-z0-9]+(?:[-_.][a-z0-9]+)*")


def lines_of(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if lines and lines[0].strip() == "---":  # drop frontmatter
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return lines[i + 1:]
    return lines


def rc(text):
    toks = TOKEN_RE.findall(text.lower())
    grams = {tuple(toks[i:i + 3]) for i in range(len(toks) - 2)}
    matched, detail = 0, {}
    for rid in REQ_IDS:
        hit = rid in text
        matched += hit
        detail[rid] = hit
    for n, b in enumerate(BULLETS, 1):
        bt = TOKEN_RE.findall(b.lower())
        wins = [tuple(bt[i:i + 3]) for i in range(len(bt) - 2)]
        wins = [w for w in wins if sum(t not in STOP for t in w) >= 2]
        hits = [w for w in wins if w in grams]
        matched += bool(hits)
        detail[f"success_bullet_{n}"] = {"matched": bool(hits), "ngram_hits": f"{len(hits)}/{len(wins)}"}
    return matched, len(REQ_IDS) + len(BULLETS), detail


def statements(lines):
    out = []
    in_fence = False
    for i, ln in enumerate(lines):
        s = ln.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not s or s.startswith("#") or re.fullmatch(r"-{3,}", s):
            continue
        if re.fullmatch(r"\|?[\s:|-]+\|?", s) and "-" in s:  # table separator
            continue
        nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
        is_table = s.startswith("|")
        if is_table and re.fullmatch(r"\|?[\s:|-]+\|?", nxt) and "-" in nxt:
            continue  # table header row
        s = re.sub(r"^(?:[-*]\s+|\d+\.\s+|>\s*)", "", s).replace("**", "")
        if is_table:
            parts = [s.replace("|", " ; ")]
        else:
            parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\[(`*\"])", s)
        out += [p.strip() for p in parts if len(p.split()) >= 5]
    return out


def sr(lines):
    st = statements(lines)
    conc = vag = both = 0
    for s in st:
        c = bool(re.search(r"\d", ID_RE.sub(" ", s)) or "`" in s or "http" in s
                 or ENT_RE.search(s) or THRESH_RE.search(s))
        v = bool(VAGUE_RE.search(s))
        conc += c
        vag += v
        both += c and v
    return {"statements": len(st), "concrete": conc, "vague": vag, "both": both,
            "claims": conc - both, "sr_alt_concrete_over_substantive": round(conc / len(st), 4)}


def dc(lines):
    defs, refs = set(), []
    heads = set()
    sect_refs = []
    in_fence = False
    for ln in lines:
        if ln.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^##\s+(\d+)\.", ln)
        if m:
            heads.add(int(m.group(1)))
        dpos = None
        for pat in (r"^\s*(?:[-*]\s+)?\*\*(" + REF_ID_RE.pattern + r")",
                    r"^#{2,4}\s+(" + REF_ID_RE.pattern + r")",
                    r"^\|\s*\*{0,2}(" + REF_ID_RE.pattern + r")",
                    r"^\s*[-*]\s+(" + REF_ID_RE.pattern + r")[.:]"):
            m = re.match(pat, ln)
            if m:
                dpos = m.start(1)
                defs.add(m.group(1))
                break
        for m in REF_ID_RE.finditer(ln):
            if m.start() != dpos:
                refs.append(m.group(0))
        for m in SECT_RE.finditer(ln):
            for n in re.findall(r"\d+(?:\.\d+)?", m.group(1)):
                sect_refs.append(int(float(n)))
    res_id = sum(r in defs for r in refs)
    res_sec = sum(n in heads for n in sect_refs)
    unresolved = sorted({r for r in refs if r not in defs}) + [f"section {n}" for n in sorted({n for n in sect_refs if n not in heads})]
    return {"id_refs": len(refs), "id_resolved": res_id, "section_refs": len(sect_refs),
            "section_resolved": res_sec, "resolved": res_id + res_sec,
            "total": len(refs) + len(sect_refs), "unresolved": unresolved}


def main():
    data, h2 = {}, {}
    for k, p in VARIANTS.items():
        lines = lines_of(p)
        h2[k] = sum(1 for ln in lines if ln.startswith("## "))
        text = p.read_text(encoding="utf-8")
        m, t, rdetail = rc(text)
        s = sr(lines)
        d = dc(lines)
        ic = 1 - INTERNAL_CONTRADICTIONS[k] / s["claims"]
        data[k] = {"RC": m / t, "IC": ic, "SR": s["concrete"] / (s["concrete"] + s["vague"]),
                   "DC": d["resolved"] / d["total"] if d["total"] else 1.0,
                   "counts": {"RC": {"matched": m, "total": t, "detail": rdetail},
                              "IC": {"contradictions": INTERNAL_CONTRADICTIONS[k], "claims": s["claims"],
                                     "ic_if_external_errors_counted": round(1 - (INTERNAL_CONTRADICTIONS[k] + EXTERNAL_SENSITIVITY[k]) / s["claims"], 4)},
                              "SR": s, "DC": d}}
    mx = max(h2.values())
    for k in data:
        v = data[k]
        v["SC"] = h2[k] / mx
        v["counts"]["SC"] = {"h2_sections": h2[k], "max_h2_sections": mx}
        v["quant_score"] = v["RC"] * 0.30 + v["IC"] * 0.25 + v["SR"] * 0.15 + v["DC"] * 0.15 + v["SC"] * 0.15
        for f in ("RC", "IC", "SR", "DC", "SC", "quant_score"):
            v[f] = round(v[f], 4)
    out = json.dumps(data, indent=2, sort_keys=True)
    (HERE / "quant.json").write_text(out + "\n", encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()

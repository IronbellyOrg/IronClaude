"""Deterministic quantitative layer (scoring-protocol.md A.1) for the three reviewer cards.

Usage: uv run python -I quant.py <coverage.md> <diff-analysis.md> <variant-1> <variant-2> <variant-3>

Rules (fixed here so a rerun gives identical numbers):
- RC: requirement list = the quote-pinned inferred rows INF-001..INF-022 in coverage.md (source.md has
  no formal FR/NFR ids, so the protocol's section/topic fallback uses that extracted list). A row is
  referenced when the card (a) names its INF id or an INF range containing it, or (b) cites its
  source.md line ("source24", "source.md:24", "source16,20"), or (c) shares 3+ consecutive
  non-stopword-only words with its quote (protocol fuzzy threshold).
- IC: 1 - intra-variant contradictions / scorable claims. Contradictions = diff-analysis X rows whose
  cells mark the other variants "n/a (intra-variant)" (Step 1 reuse). Scorable claims = sentences in
  the card body (table cells, Adherence summary, Notes, Required correction) that contain at least
  one concrete indicator (see SR); vague-only sentences are excluded as the protocol requires.
- SR: sentence-level. Concrete = contains a digit, a path/citation token, a code identifier, or a
  capitalised model/entity name. Vague = contains a protocol vague indicator. SR = c / (c + v).
- DC: internal references = F<n> / B<nnn> tokens outside the finding-ID column; resolved when the card
  defines that ID (F rows) . B-ids are defined in coverage.md, an external document, so excluded.
  DC = 1.0 when a card has no internal references (nothing unresolved).
- SC: H2 heading count / max H2 count across variants.
"""
import re
import sys

STOP = set("a an and the of to in on for by is are be as it its that this with or from at not no".split())
VAGUE = ["appropriate", "as needed", "properly", "adequate", "should consider", "might", "various",
         "etc.", "best practice", "industry standard"]
CONCRETE = re.compile(r"\d|/|\.py\b|\.md\b|\.json\b|`|_[a-z]|\b(?:Terra|Ember|Sol|Wonder|GLM|Qwen|opus|sonnet|haiku|fable|Makefile|INF|PR)\b")


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9#\-\[\] ]", " ", s.lower().replace("`", ""))).strip()


def body(text):
    lines = []
    for ln in text.splitlines():
        if ln.startswith("#") or ln.startswith("**") or set(ln.strip()) <= set("|-: "):
            continue
        lines.append(ln)
    return "\n".join(lines)


def sentences(text):
    out = []
    for ln in body(text).splitlines():
        parts = [c for c in ln.strip().strip("|").split("|")] if ln.startswith("|") else [ln]
        for p in parts:
            for s in re.split(r"(?<=[.;])\s+", p.strip()):
                if len(s.split()) >= 3:
                    out.append(s)
    return out


def inf_rows(cov):
    rows = []
    for ln in cov.splitlines():
        m = re.match(r"\|\s*(INF-(\d{3}))\s*\|\s*(.+?)\s*\|\s*source\.md:(\d+)\s*\|", ln)
        if m:
            rows.append((m.group(1), int(m.group(2)), m.group(3), int(m.group(4))))
    return rows


def rc(card, rows):
    n = norm(card)
    cited = set()
    for m in re.finditer(r"source(?:\.md)?:?\s*((?:\d+(?:-\d+)?)(?:\s*,\s*\d+(?:-\d+)?)*)", card, re.I):
        for part in m.group(1).split(","):
            a, _, b = part.strip().partition("-")
            cited.update(range(int(a), int(b or a) + 1))
    cited |= {int(x) for x in re.findall(r"source line\s*(\d+)", card, re.I)}
    ids = set()
    for m in re.finditer(r"INF-?(\d{3})(?:\s*-\s*(\d{3}))?", card):
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        ids.update(range(a, b + 1))
    hit = []
    for rid, num, quote, line in rows:
        words = norm(quote).split()
        tri = any(" ".join(words[i:i + 3]) in n for i in range(len(words) - 2)
                  if not all(w in STOP for w in words[i:i + 3]))
        if num in ids or line in cited or tri:
            hit.append(rid)
    return len(hit) / len(rows), hit


def ic(card, n_contra):
    claims = [s for s in sentences(card) if CONCRETE.search(s)]
    return 1 - n_contra / len(claims), len(claims)


def sr(card):
    c = v = 0
    for s in sentences(card):
        if CONCRETE.search(s):
            c += 1
        elif any(w in s.lower() for w in VAGUE):
            v += 1
    return (c / (c + v) if c + v else 0.0), c, v


def dc(card):
    defined = set(re.findall(r"^\|\s*(F\d+)\s*\|", card, re.M))
    refs = []
    for ln in card.splitlines():
        text = re.sub(r"^\|\s*F\d+\s*\|", "|", ln)
        refs += re.findall(r"\bF\d+\b", text)
    if not refs:
        return 1.0, 0, 0
    ok = sum(1 for r in refs if r in defined)
    return ok / len(refs), ok, len(refs)


def intra_contradictions(diff):
    counts = {1: 0, 2: 0, 3: 0}
    sec = False
    for ln in diff.splitlines():
        if ln.startswith("## "):
            sec = ln.strip() == "## Contradictions"
            continue
        if sec and re.match(r"\|\s*X-\d{3}", ln):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            vcells = cells[2:5]
            na = [i for i, c in enumerate(vcells) if c.startswith("n/a (intra-variant)")]
            if len(na) == 2:
                counts[({0, 1, 2} - set(na)).pop() + 1] += 1
    return counts


def main(argv):
    cov, diff = open(argv[1]).read(), open(argv[2]).read()
    cards = [open(p).read() for p in argv[3:6]]
    rows = inf_rows(cov)
    contra = intra_contradictions(diff)
    h2 = [len(re.findall(r"^## ", c, re.M)) for c in cards]
    print("# Quantitative Layer (deterministic)\n")
    print(f"Requirement rows: {len(rows)} ({rows[0][0]}..{rows[-1][0]}); intra-variant contradictions from diff-analysis: {contra}\n")
    print("| Metric | Weight | Variant 1 | Variant 2 | Variant 3 |")
    print("|---|---|---|---|---|")
    res = {}
    for i, c in enumerate(cards, 1):
        r, hit = rc(c, rows)
        icv, nclaims = ic(c, contra[i])
        s, cc, vv = sr(c)
        d, ok, tot = dc(c)
        scv = h2[i - 1] / max(h2)
        q = r * 0.30 + icv * 0.25 + s * 0.15 + d * 0.15 + scv * 0.15
        res[i] = dict(rc=(r, hit), ic=(icv, contra[i], nclaims), sr=(s, cc, vv), dc=(d, ok, tot), sc=(scv, h2[i - 1]), q=q)
    f = lambda i, k: res[i][k]
    print("| requirement_coverage | 0.30 | " + " | ".join(f"{f(i,'rc')[0]:.4f} ({len(f(i,'rc')[1])}/{len(rows)})" for i in (1, 2, 3)) + " |")
    print("| internal_consistency | 0.25 | " + " | ".join(f"{f(i,'ic')[0]:.4f} (1 - {f(i,'ic')[1]}/{f(i,'ic')[2]})" for i in (1, 2, 3)) + " |")
    print("| specificity_ratio | 0.15 | " + " | ".join(f"{f(i,'sr')[0]:.4f} ({f(i,'sr')[1]}c/{f(i,'sr')[2]}v)" for i in (1, 2, 3)) + " |")
    print("| dependency_completeness | 0.15 | " + " | ".join(f"{f(i,'dc')[0]:.4f} ({f(i,'dc')[1]}/{f(i,'dc')[2]})" for i in (1, 2, 3)) + " |")
    print("| section_coverage | 0.15 | " + " | ".join(f"{f(i,'sc')[0]:.4f} ({f(i,'sc')[1]}/{max(h2)} H2)" for i in (1, 2, 3)) + " |")
    print("| **quant_score** | | " + " | ".join(f"**{res[i]['q']:.4f}**" for i in (1, 2, 3)) + " |")
    print()
    for i in (1, 2, 3):
        print(f"- Variant {i} RC matched rows: {', '.join(res[i]['rc'][1]) or 'none'}")


if __name__ == "__main__":
    main(sys.argv)

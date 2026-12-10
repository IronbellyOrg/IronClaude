"""Assemble adversarial/debate-transcript.md from the round files, plus the scoring matrix and convergence assessment.
Usage (from adversarial/debate/): uv run python -I build_transcript.py
Run tally2.py first (it writes votes-final.tsv and assumptions-final.tsv)."""
import re, collections, datetime

TOK = re.compile(r"(V1|V2|V3|MERGE|CUT)")
# Seven points where the three advocates named materially different MERGE parts after round 2 (read from votes-final-raw.md).
DIVERGENT = {"C-013", "C-018", "C-019", "C-027", "C-040", "C-042", "S-010"}
SPEC = {1: "opus:architect", 2: "sonnet:analyzer", 3: "haiku:backend"}


def table_cells(ln):
    return [c.strip() for c in ln.strip().strip("|").split("|")]


vote, why = {}, {}
for n in (1, 2, 3):
    for ln in open(f"round1-v{n}.md"):
        c = table_cells(ln) if ln.startswith("|") else []
        if len(c) >= 3 and re.fullmatch(r"[SCX]-\d{3}", c[0]):
            vote[(c[0], n)] = c[1].strip("`")
            why[(c[0], n)] = c[2]
for n in (1, 2, 3):
    for ln in open(f"round2-v{n}.md"):
        c = table_cells(ln) if ln.startswith("|") else []
        if len(c) >= 4 and re.fullmatch(r"[SCX]-\d{3}", c[0]) and TOK.match(c[2].strip("`")):
            vote[(c[0], n)] = c[2].strip("`")
            why[(c[0], n)] = c[3]

ids = sorted({k[0] for k in vote}, key=lambda i: (i[0], int(i[2:])))
rows, resolved = [], 0
for i in ids:
    toks = [TOK.match(vote[(i, n)]).group(1) for n in (1, 2, 3)]
    top, cnt = collections.Counter(toks).most_common(1)[0]
    if cnt == 3 and top != "MERGE":
        conf = 95
    elif cnt == 3 and i not in DIVERGENT:
        conf = 85
    elif cnt == 3:
        conf = 60
    else:
        conf = 72
    if i in DIVERGENT:
        conf = min(conf, 60)
    # representative winner text: the first advocate (V2, V3, V1 order) whose vote carries the winning token
    rep = next(n for n in (2, 3, 1) if toks[n - 1] == top)
    winner = vote[(i, rep)] if top == "MERGE" else top
    ev = why[(i, rep)].replace("|", "/")
    if len(winner) > 230:
        winner = winner[:227] + "..."
    rows.append((i, winner.replace("|", "/"), conf, ev, i in DIVERGENT))
    if i not in DIVERGENT:
        resolved += 1

a_rows = [ln.rstrip("\n").split("\t") for ln in open("assumptions-final.tsv")][1:]
for r in a_rows:
    cnt = 3 if r[4] == "UNANIMOUS" else 2
    rows.append((r[0], r[5], 92 if cnt == 3 else 72, f"advocates V1/V2/V3: {r[1]}/{r[2]}/{r[3]}", False))
    resolved += 1
total = len(rows)
strict = resolved / total

now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
out = [f"""# Adversarial Debate Transcript

## Metadata
- Depth: standard (Round 1, Round 2, Round 2.5 invariant probe; Round 3 runs only at deep depth, so it was not run)
- Rounds completed: 2 (plus the Round 2.5 invariant probe and the votes after it)
- Convergence achieved: {strict * 100:.1f}% (strict: {resolved} of {total} points, a MERGE point counts only when the advocates named the same parts). On the vote token alone (a majority named the same winner or MERGE) it is 100.0%.
- Convergence threshold: 75% (the brainstorm default)
- Convergence status: BLOCKED_BY_INVARIANTS, see Round 2.5. The score is above the threshold, but the fault-finder found 4 HIGH-severity UNADDRESSED invariants (INV-001, INV-002, INV-007, INV-016). They are resolved in `refactor-plan.md` and re-checked after the merge (see `merge-log.md`).
- Focus areas: All
- Advocate count: 3 (run without a model override, so the model names in the spec are labels of the lens: V1 opus:architect, V2 sonnet:analyzer, V3 haiku:backend)
- Generated: {now} (rounds 1 and 2 ran in the first part of the work; this file was assembled on resume from `debate/round*.md`)
- Per-round files: `debate/round1-v{{1,2,3}}.md`, `debate/round2-v{{1,2,3}}.md`, `debate/invariant-probe.md`; tallies `debate/votes-final.tsv`, `debate/votes-final-raw.md`, `debate/assumptions-final.tsv`.
""", "## Round 1: Advocate Statements\n"]


def demote(path, title):
    lines = open(path).read().splitlines()
    body = [l for l in lines[1:]]
    fixed = []
    for l in body:
        m = re.match(r"^(#{1,6}) (.*)", l)
        fixed.append(("#" * (len(m.group(1)) + 3)) + " " + m.group(2) if m else l)
    return [f"### {title}", ""] + fixed + [""]


for n in (1, 2, 3):
    out += demote(f"round1-v{n}.md", f"Variant {n} Advocate ({SPEC[n]})")
out.append("## Round 2: Rebuttals (sequential: V1, then V2, then V3)\n")
for n in (1, 2, 3):
    out += demote(f"round2-v{n}.md", f"Variant {n} Rebuttal ({SPEC[n]})")

probe = open("invariant-probe.md").read().splitlines()
out += ["## Round 2.5: Invariant Probe (independent fault-finder)", "",
        "The fault-finder is not an advocate. It probed the consensus in six categories and found 20 points: 2 ADDRESSED, 18 UNADDRESSED (4 HIGH, 14 MEDIUM, 0 LOW). The full table is in `invariant-probe.md` (copied beside this file). The HIGH items:", ""]
for l in probe:
    if l.startswith("| INV-") and "| HIGH |" in l and "UNADDRESSED" in l:
        c = table_cells(l)
        out.append(f"- **{c[0]}** ({c[1]}): {c[2]}")
out += ["", "Gate result: CONVERGENCE BLOCKED by 4 HIGH-severity UNADDRESSED invariants: INV-001, INV-002, INV-007, INV-016. 14 MEDIUM items are warnings and do not block.", "",
        "## Scoring Matrix", "",
        "Confidence rule used: 95 = all three advocates named the same single variant; 85 = all three named MERGE with the same parts; 72 = a majority; 60 = all named MERGE but the parts differ materially (the seven DIVERGENT points); 92 or 72 for shared assumptions (unanimous or majority). Never 100. For a MERGE point the text is the merge given by the first advocate in the order V2, V3, V1 whose vote carried the winning token; the others' words are in `debate/votes-final-raw.md`.", "",
        "| Diff Point | Winner | Confidence | Evidence Summary |", "|---|---|---|---|"]
for i, w, conf, ev, div in rows:
    out.append(f"| {i} | {w} | {conf}% | {ev}{' (parts differ between advocates; settled in the refactor plan)' if div else ''} |")
div_list = sorted(DIVERGENT)
out += ["", "## Convergence Assessment",
        f"- Points resolved: {resolved} of {total} (strict). Token-only: {total} of {total}.",
        f"- Alignment: {strict * 100:.1f}%",
        "- Threshold: 75%",
        "- Status: BLOCKED_BY_INVARIANTS (score above threshold; 4 HIGH UNADDRESSED invariants open at the end of Round 2.5)",
        f"- Unresolved points (advocates named different merge parts): {', '.join(div_list)}",
        "- Open HIGH invariants: INV-001, INV-002, INV-007, INV-016", ""]
open("../debate-transcript.md", "w").write("\n".join(out))
print("rows", total, "resolved", resolved, f"strict={strict:.3f}")

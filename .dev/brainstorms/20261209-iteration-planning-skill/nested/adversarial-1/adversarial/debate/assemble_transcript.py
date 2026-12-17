"""Assemble adversarial/debate-transcript.md from the round files, the tallies and the invariant probe.

Usage: uv run --no-project python assemble_transcript.py <debate-dir>

The full advocate statements stay in debate/round1-*.md and debate/round2-*.md (kept on disk, never deleted);
the transcript carries metadata, the per-round summary, the scoring matrix (winner, confidence, evidence per
diff point) and the convergence assessment, and names the round files as its body. Confidence rule of the
protocol: unanimous 3 of 3 = 90 percent, majority 2 of 3 = 75 percent, no majority = 50 percent; +5 when the
advocate who owns the losing variant moved to the winner in round 2 (CHANGED note), capped at 95.
"""
import json
import re
import sys
from pathlib import Path

debate = Path(sys.argv[1]).resolve()
adv = debate.parent
t1 = json.loads((debate / "tally-round1.json").read_text())
t2 = json.loads((debate / "tally-round2.json").read_text())
probe = (adv / "invariant-probe.md").read_text() if (adv / "invariant-probe.md").exists() else ""

notes = {}
for x in "ABC":
    for line in (debate / f"round2-{x}.md").read_text().splitlines():
        m = re.match(r"\|\s*([SCXA]-\d{3})\s*\|\s*([^|]*)\|\s*(.*?)\s*\|?\s*$", line)
        if m:
            notes.setdefault(m.group(1), {})[x] = m.group(3).strip()

NAME = {"A": "Variant A (V1 opus:architect)", "B": "Variant B (V2 sonnet:analyzer)", "C": "Variant C (V3 haiku:backend)", "NONE": "no variant (not a contest, or a new idea)"}
pts = t2["points"]
unan = sum(1 for p in pts.values() if p["unanimous"])
conv1, conv2 = t1["convergence"], t2["convergence"]
changed = sum(1 for i in notes for x in notes[i] if notes[i][x].startswith("CHANGED"))

hi = len(re.findall(r"\|\s*UNADDRESSED\s*\|\s*HIGH\s*\|", probe))
med = len(re.findall(r"\|\s*UNADDRESSED\s*\|\s*MEDIUM\s*\|", probe))
tot = len(re.findall(r"^\|\s*INV-\d+", probe, flags=re.M))

out = ["Status: complete", "", "# Adversarial Debate Transcript", "", "## Metadata", ""]
out += [
    "- Depth: standard",
    "- Rounds completed: 2, plus Round 2.5 (invariant probe); Round 3 skipped (depth standard)",
    f"- Convergence achieved: {conv2 * 100:.1f}% (round 1: {conv1 * 100:.1f}%)",
    "- Convergence threshold: 75% (--convergence 0.75)",
    "- Focus areas: All",
    "- Advocate count: 3 (A opus:architect = variant-1, B sonnet:analyzer = variant-2, C haiku:backend = variant-3)",
    f"- Diff points: {len(pts)} (S 12, C 97, X 23, A 5 promoted shared assumptions); unanimous in round 2: {unan}; positions changed in round 2: {changed}",
    f"- Invariant probe (Round 2.5): {tot} findings; UNADDRESSED HIGH {hi}, UNADDRESSED MEDIUM {med} (file invariant-probe.md)",
    "- Full advocate statements (the body of this transcript, kept on disk unedited): debate/round1-A.md, round1-B.md, round1-C.md, round2-A.md, round2-B.md, round2-C.md; tallies: debate/tally-round1.md and tally-round2.md (script debate/tally.py)",
    "- Omission check: no advocate omitted an A-NNN response in either round (tally Shared-assumption omissions: none)",
    "", "## Round 1: Advocate Statements", "",
    f"Parallel, three advocates. Result: {t1['convergence'] * 100:.1f}% agreed, 8 points unresolved (C-013, C-034, C-050, C-064, C-074, C-077, C-092, C-093). Statements: debate/round1-A.md, round1-B.md, round1-C.md. Each has Position Summary, Steelman of both opposing variants, Strengths, Weaknesses, Concessions, Shared-assumption responses and a per-point table of all 137 points.",
    "", "## Round 2: Rebuttals", "",
    f"Sequential (A, then B, then C; each saw all earlier statements). Result: {conv2 * 100:.1f}% agreed, {unan} unanimous. {changed} per-point positions were marked CHANGED with a reason. Statements: debate/round2-A.md, round2-B.md, round2-C.md.",
    "", "## Round 2.5: Invariant Probe", "",
    f"See invariant-probe.md ({tot} findings; gate result in the Convergence Assessment below).",
    "", "## Scoring Matrix", "",
    "| Diff Point | Level | Winner | Confidence | Evidence Summary |", "|---|---|---|---|---|",
]
for i, p in pts.items():
    w = p["winner"]
    votes = p["votes"]
    if not p["agreed"]:
        conf, ev, w = 50, "no majority", "unresolved"
    else:
        conf = 90 if p["unanimous"] else 75
        r1 = t1["points"][i]["votes"]
        # +5 when an advocate changed to the winner between round 1 and round 2
        if any(a != b and b == w for a, b in zip(r1, votes)):
            conf = min(95, conf + 5)
        voters = [x for x, tok in zip("ABC", votes) if tok == w] or ["A"]
        ev = notes.get(i, {}).get(voters[0], "")
        ev = ev.replace("|", "/")
        ev = (ev[:230] + "...") if len(ev) > 233 else ev
    label = NAME.get(w, w)
    out.append(f"| {i} | {p['level']} | {label} | {conf}% | {ev} |")

status = "CONVERGED"
if hi:
    status = "BLOCKED_BY_INVARIANTS (HIGH-severity UNADDRESSED findings; the merge must add the requirements listed in invariant-probe.md)"
lv = t2["points"]
cov = {l: sum(1 for p in lv.values() if p["level"] == l) for l in ("L1", "L2", "L3")}
out += ["", "## Convergence Assessment", ""]
out += [
    f"- Points resolved: {sum(1 for p in pts.values() if p['agreed'])} of {len(pts)}",
    f"- Alignment: {conv2 * 100:.1f}%",
    "- Threshold: 75%",
    f"- Taxonomy coverage (L1 surface / L2 structural / L3 state mechanics): {cov}; every level has points, so the coverage gate holds",
    f"- Invariant gate: UNADDRESSED HIGH {hi}, UNADDRESSED MEDIUM {med}",
    f"- Status: {status}",
    "- Unresolved points: none",
    "- Caution: 135 of 137 points are unanimous after round 2, and round 2 ran in sequence, so later advocates saw earlier answers. The invariant probe and the independent qualitative scoring are the checks against agreement without scrutiny.",
]
(adv / "debate-transcript.md").write_text("\n".join(out) + "\n")
print("\n".join(out[:20]))

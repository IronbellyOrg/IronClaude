"""Assemble design-spec.md from design-parts/part-A..D.md.

Usage: uv run --no-project python assemble.py <folder>
Takes each part's body (up to its closing lists), collects the "Departures" bullets of the four parts into the
placeholder line of section 2, writes the names the parts added to design-checks/names-added-by-parts.md, and
writes <folder>/design-spec.md with a header. Re-runnable: the parts stay on disk.
"""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
bodies, departures, added = {}, [], []
for p in "ABCD":
    t = (root / "design-parts" / f"part-{p}.md").read_text()
    m = re.search(r"^### Names added by this part", t, flags=re.M)
    body, tail = (t[: m.start()], t[m.start():]) if m else (t, "")
    bodies[p] = body.rstrip() + "\n"
    d = re.search(r"^### Departures from the requirements found in this part\s*\n(.*)\Z", tail, flags=re.M | re.S)
    if d:
        departures += [b.strip() for b in re.split(r"\n(?=- \*\*DV-)", d.group(1).strip()) if b.strip().startswith("- **DV-")]
    n = re.search(r"^### Names added by this part\s*\n(.*?)(?=^### Departures)", tail, flags=re.M | re.S)
    added.append(f"## Part {p}\n\n{n.group(1).strip() if n else '(none)'}\n")
a = bodies["A"]
ph = "(collected from the parts at assembly)"
assert ph in a, "placeholder line not found in part A"
intro = (f"Each departure below is a place where this design differs from the brainstorm's requirements "
         f"(`brainstorm/merged-requirements.md`, called REQ): REQ is a brainstorm artifact and this design is the authority. "
         f"{len(departures)} departures, numbered by the part that found them (A: sections 1 to 5, B: 6 to 9, C: 10 to 13, D: 14 to 19).\n\n")
a = a.replace(ph, intro + "\n".join(departures))
header = [
    "Status: complete",
    "",
    "# Design specification of the iteration ClickUp skill (`/sc:iteration-clickup`)",
    "",
    "Type: architecture spec, from `/sc:design` on `brainstorm/merged-requirements.md`. Written 11 December 2026 for `.dev/brainstorms/20261210-iteration-clickup-skill/`. Design only: no skill file, no ClickUp call, no GitHub write, no push, no commit.",
    "",
    "Review state: assembled from four parts; awaiting its first independent review (see `result.md` when it exists).",
    "",
]
(root / "design-spec.md").write_text("\n".join(header) + "\n" + a + "\n" + bodies["B"] + "\n" + bodies["C"] + "\n" + bodies["D"])
(root / "design-checks" / "names-added-by-parts.md").write_text("# Names added by the design parts (not compared by the script unless listed in added-by-design.json)\n\n" + "\n".join(added))
print("departures", len(departures), "lines", sum(1 for _ in (root / "design-spec.md").open()))

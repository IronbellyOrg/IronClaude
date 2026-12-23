"""Audit helper: write the delete, merge, move and look-at lists from the batch reports."""

import collections
import hashlib
import re
import subprocess
from pathlib import Path

from tally import load

found = load()
out = Path(".claude-audit/pass1")
(out / "look-at").mkdir(exist_ok=True)


def rows(paths):
    return "".join(f"- `{p}` (batch {found[p][1]:02d}): {found[p][2]}\n" for p in paths)


def write(name, title, intro, body):
    (out / name).write_text(f"# {title}\n\n{intro}\n\n{body}")


by_kind = collections.defaultdict(list)
for p, v in sorted(found.items()):
    by_kind[v[0]].append(p)

write(
    "delete.md",
    f"Delete candidates ({len(by_kind['DELETE'])} files)",
    "Recommendations only. Nothing was deleted. Each line is the scanning agent's own evidence.",
    rows(by_kind["DELETE"]),
)

groups = collections.defaultdict(list)
for p in sorted(found):
    data = Path(p).read_bytes()
    if len(data) > 100:
        groups[hashlib.sha256(data).hexdigest()].append(p)
twins = [g for g in groups.values() if len(g) > 1]
mirror = [g for g in twins if len(g) == 2 and g[0].startswith("plugins/superclaude/") and g[1].startswith("src/")]
other = [g for g in twins if g not in mirror]
write(
    "merge.md",
    "Merge candidates",
    "Byte-identical files found by a hash check. The full comparison pass (pass 3) was not run, so files that\n"
    "are only similar are not listed. Some copies are deliberate: check before merging.",
    f"## Identical groups outside the plugin copy ({len(other)})\n\n"
    + "".join("- " + " = ".join(f"`{p}`" for p in g) + "\n" for g in other)
    + f"\n## Plugin folder copies identical to their source file ({len(mirror)} pairs)\n\n"
    "`plugins/superclaude/` is a copy of `src/superclaude/`.\n\n"
    + "".join(f"- `{a}` = `{b}`\n" for a, b in mirror),
)

write(
    "move.md",
    "Move candidates (0)",
    "Pass 1 only asks whether a file is junk. It does not judge whether a file is in the right place,\n"
    "so it produced no move recommendations. That does not mean none exist.",
    "",
)

AREAS = [
    ("source-code", r"src/.*\.(py|js|sh|ts)$"),
    ("source-templates", r"src/superclaude/templates/"),
    ("source-other", r"src/"),
    ("plugin-copy", r"plugins/"),
    ("old-root-copies", r"(agents|commands|skills)/"),
    ("docs", r"docs/"),
    ("tests", r"tests/"),
    ("root-and-scripts", r""),
]
wiring = [p for p in by_kind["REVIEW"] if "[wiring]" in found[p][2]]
areas = collections.defaultdict(list)
for p in by_kind["REVIEW"]:
    if p not in wiring:
        areas[next(name for name, rx in AREAS if re.match(rx, p))].append(p)
for name, _ in AREAS:
    write(f"look-at/{name}.md", f"Look at: {name} ({len(areas[name])} files)", "A person decides. Not a removal list.", rows(areas[name]))
write(
    "look-at/wiring-signal.md",
    f"Wiring signal only ({len(wiring)} files)",
    "Flagged because the code has an optional hook or a lookup table. This is a note for pass 2, not a\n"
    "cleanup recommendation; almost all of these files are in use.",
    rows(wiring),
)

ignored = subprocess.run(["git", "ls-files", "-ci", "--exclude-standard"], capture_output=True, text=True, check=True).stdout
write(
    "look-at/tracked-but-ignored.md",
    "Files in git that .gitignore also ignores",
    "A new copy of one of these would be silently left out of a commit. Add an exception rule, or remove the file.",
    "".join(f"- `{p}`\n" for p in ignored.split("\n") if p and p in found),
)

print({name: len(areas[name]) for name, _ in AREAS}, "wiring", len(wiring), "identical other", len(other), "mirror pairs", len(mirror))

"""Audit helper: merge the batch reports into one classification per file."""

import collections
import json
import re
from pathlib import Path

SECTIONS = {"Safe to Delete": "DELETE", "Need Decision": "REVIEW", "Keep (verified legitimate)": "KEEP"}


def load():
    found = {}
    for num in range(1, 68):
        stem = f".claude-audit/pass1/batch-{num:02d}"
        wanted = set(re.findall(r"^(\S.*)\n  live_referrers=", Path(f".claude-audit/pass1/input/batch-{num:02d}.txt").read_text(), re.M))
        section = None
        for line in Path(stem + ".md").read_text().split("\n"):
            if line.startswith("## "):
                section = line[3:].strip()
                continue
            m = re.match(r"- (?:\[ \] )?`([^`]+)`(.*)", line)
            if m and section in SECTIONS and m.group(1) in wanted:
                assert m.group(1) not in found, m.group(1)
                found[m.group(1)] = (SECTIONS[section], num, m.group(2).lstrip(" -—:"))
        assert wanted <= set(found), (num, wanted - set(found))
    # Corrections from the spot check (validation/result-*.md); batch reports stay as the agents wrote them.
    path = "src/superclaude/commands/__init__.py"
    found[path] = ("KEEP", found[path][1], "tests/unit/test_cli_install.py:97 (corrected by spot check)")
    for path, note in {
        "src/superclaude/cli/review/data/review-panel.reflect-enterprise.json": "docs/testing/v6.4.0/user/D14-review-cli.md:142 also names it, and any packaged panel can be picked by name",
        "src/superclaude/cli/review/data/review-panel.decide-eval-small2.json": "files under .dev/tasks/ name it too, and it can be picked by name",
    }.items():
        kind, num, text = found[path]
        found[path] = (kind, num, f"{text} [Spot-check correction: {note}.]")
    return found


if __name__ == "__main__":
    found = load()
    assert len(found) == 3310, len(found)
    count = collections.Counter(v[0] for v in found.values())
    wiring = [p for p, v in found.items() if v[0] == "REVIEW" and "[wiring]" in v[2]]
    print(len(found), dict(count), "wiring-only", len(wiring))
    Path(".claude-audit/pass1/classification-counts.json").write_text(
        json.dumps({"files": len(found), **count, "review_wiring_only": len(wiring)}, indent=2) + "\n"
    )
    for p, v in sorted(found.items()):
        if v[0] == "DELETE":
            print("D", p, "|", v[2][:150], "| batch", v[1])
    areas = collections.Counter("/".join(p.split("/")[:3]) if p.startswith("src/") else p.split("/")[0] + "/" + (p.split("/")[1] if "/" in p else "") for p, v in found.items() if v[0] == "REVIEW" and p not in wiring)
    for a, n in areas.most_common():
        print(n, a)

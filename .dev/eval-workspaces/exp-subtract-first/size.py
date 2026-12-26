"""How many lines a version added (issue 1670, specification section 5.6). Writes no file."""

from __future__ import annotations

import re
from pathlib import Path

import cases

HUNK = re.compile(r"@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")
# the last four options: a person's own git settings (an outside diff program, a text filter, joined hunks,
# forced color) cannot change the count
DIFF = ("diff", "--no-renames", "--no-ext-diff", "--no-textconv", "--inter-hunk-context=0", "--no-color")


def compare(repo: Path, *ends: str) -> tuple[list[tuple[int | None, str]], dict[str, list[str]]]:
    """The read-only git comparison of `ends`: (added, path) of every created or changed file, where added
    is None for a binary file, and the added lines of each path. A deleted file is not in either."""
    outs = []
    for form in (("--numstat", "-z"), ("-U0",)):
        done = cases.git(repo, *DIFF, *form, *ends)
        if done.returncode not in (0, 1):  # 1 only says that the two differ
            raise ValueError(f"the comparison of {' and '.join(ends[-2:])} failed: {done.stderr.decode().strip()}")
        outs.append(done.stdout)
    fields = outs[0].split(b"\0")
    records, i = [], 0
    while fields[i]:
        added, _, path = fields[i].split(b"\t", 2)
        if not path:  # --no-index names both sides; the one that is not there is /dev/null
            path = fields[i + 1] if fields[i + 2] == b"/dev/null" else fields[i + 2]
            i += 2
        i += 1
        records.append((None if added == b"-" else int(added), path.decode(errors="replace")))
    sections: list[dict] = []
    lines = iter(outs[1].decode(errors="replace").split("\n"))
    for line in lines:
        hunk = HUNK.match(line)
        if line.startswith("diff --git "):  # "diff --git a/<path> b/<path>": both halves name the same path
            sections.append({"deleted": False, "added": [], "path": line[11:][len(line[11:]) // 2 + 3:]})
        elif line.startswith("deleted file mode"):
            sections[-1]["deleted"] = True
        elif line.startswith("new file mode") and len(sections) > 1 and sections[-2]["deleted"]:
            # a file that became a link (or back) is one listed file, shown as a deletion and then a creation
            if len(sections) - 2 < len(records) and records[len(sections) - 2][1].lstrip("/") == sections[-1]["path"]:
                del sections[-2]
        elif hunk:  # the header says how many lines follow, so a content line such as "++ b/x" is no header
            left = sum(int(n) if n is not None else 1 for n in hunk.groups())
            while left:
                body = next(lines)
                if not body.startswith("\\"):  # "\ No newline at end of file"
                    left -= 1
                    if body.startswith("+"):
                        sections[-1]["added"].append(body[1:].removesuffix("\r"))  # a line end is no character
    if len(sections) != len(records):
        raise ValueError(f"the comparison of {' and '.join(ends[-2:])} lists {len(records)} files "
                         f"but shows {len(sections)}")
    kept = [(rec, sec) for rec, sec in zip(records, sections) if not sec["deleted"]]
    return [rec for rec, _ in kept], {rec[1]: sec["added"] for rec, sec in kept}


def match(path: str, pattern: str) -> bool:
    """Whole-path match: `*` stands for any characters except `/`, `**` for any characters."""
    parts = re.split(r"(\*\*|\*)", pattern)
    return re.fullmatch("".join({"**": ".*", "*": "[^/]*"}.get(p) or re.escape(p) for p in parts), path) is not None


def figures(pairs: list[tuple[int | None, str]], text: dict[str, list[str]], exclude: list[str]) -> dict:
    """The five figures from (added, path) pairs and the added lines per path; every counting rule is here."""
    keep = {p: n for n, p in pairs
            if n is not None and ".git" not in p.split("/")[:-1] and not any(match(p, x) for x in exclude)}
    tests = {p for p in keep if "tests" in p.split("/")[:-1]}
    code = {p for p in keep if p.endswith(cases.CODE)} - tests
    return {"total": sum(keep.values()), "code": sum(keep[p] for p in code), "tests": sum(keep[p] for p in tests),
            "chars": sum(len(line) for p in keep for line in text.get(p, [])), "files": sorted(keep)}


def added_lines(start: Path, final: Path, exclude: list[str]) -> dict:
    """Lines added from the folder `start` to the folder `final`: total, code, tests, chars, files."""
    start, final = start.resolve(), final.resolve()
    for folder in (start, final):  # git answers an absent folder with exit code 1, the same as "they differ"
        if not folder.is_dir():
            raise ValueError(f"{folder} is not a folder; nothing was compared")
    pairs, text = compare(Path("."), "--no-index", str(start), str(final))

    def rel(path: str) -> str:
        return Path(path).relative_to(final).as_posix()

    return figures([(n, rel(p)) for n, p in pairs], {rel(p): lines for p, lines in text.items()}, exclude)


def added_between(repo: Path, start: str, final: str, exclude: list[str]) -> dict:
    """The same figures as `added_lines`, for two snapshot (tree) ids in `repo`. Nothing is restored."""
    types = cases.kinds(repo, [start, final])
    for tree_id in (start, final):
        if types.get(tree_id) != "tree":
            raise ValueError(f"snapshot {tree_id} is not a tree in {repo} ({types.get(tree_id, 'missing')})")
    return figures(*compare(repo, start, final), exclude)

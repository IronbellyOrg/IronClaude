"""The blocks of a change that the disprove step gets to see: those at the places its findings cite.

A pure function over data and text, built on the numbered display and the line walk of the change.
"""

from . import difflines, grade, numbered_diff


def _sections(diff_text):
    """One entry per file of the change: (new path, old path, header lines, [(block lines, new-side line numbers)])."""
    files, current = [], None
    shown = numbered_diff.render(diff_text)[0].split("\n")
    for (line, path, number, mark), numbered in zip(difflines.walk(diff_text), shown):
        if mark is None and (line.startswith("diff --git ") or (line.startswith("--- ") and (not current or current[3]))):
            current = [None, None, [], []]
            files.append(current)
        if current is None:
            continue
        if mark == "@":
            current[3].append(([numbered], set()))
        elif mark is None:
            if not current[3]:
                current[2].append(numbered)
                if line.startswith("--- "):
                    current[1] = line[4:].rstrip("\t").removeprefix("a/")
                elif line.startswith("+++ "):
                    current[0] = path
        else:
            current[3][-1][0].append(numbered)
            if number is not None:
                current[3][-1][1].add(number)
    return files


def _cited(files, finding):
    """The (file index, block index) pairs that one finding's place selects."""
    file, line = finding["file"], finding["line"]
    if file is None:
        return []
    by_new = {entry[0]: at for at, entry in enumerate(files) if entry[0]}
    key = grade.file_key(by_new, file)
    if key not in by_new:  # a deleted file is named by its old path: all its blocks
        deleted = {entry[1]: at for at, entry in enumerate(files) if not entry[0] and entry[1]}
        key = grade.file_key(deleted, file)
        return [(deleted[key], block) for block in range(len(files[deleted[key]][3]))] if key in deleted else []
    at = by_new[key]
    every = range(len(files[at][3]))
    first, last = (0, -1) if line is None else (line, line) if isinstance(line, int) else line
    hit = [block for block in every if any(first <= number <= last for number in files[at][3][block][1])]
    return [(at, block) for block in hit or every]


def select(findings, diff_text):
    """The cited blocks of the change, numbered, each once, in the order of the change, under their file headers."""
    files = _sections(diff_text)
    cited = sorted({pair for finding in findings for pair in _cited(files, finding)})
    lines, last = [], None
    for at, block in cited:
        if at != last:
            lines += files[at][2]
            last = at
        lines += files[at][3][block][0]
    return "\n".join(lines)

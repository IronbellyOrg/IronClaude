"""Notes reader of the finding follow-ups experiment (issue 1674, part 1 of 8).

Reads the review notes files of finished task packages and turns their lines
into finding rows (schema.make_row).
"""

import functools
import hashlib
import json
import pathlib
import re
import subprocess

import schema

POOL_COMMIT = "74166bceb2780e625b227a91e27f94e844af838e"
SEED = "1674"
AGE_FLOOR_DAYS = 7
CAP = 20
STAGE_SIZE = 15
PILOT_SIZE = 3

GRADES = ("medium", "minor", "note", "low")
_GRADE = re.compile(rf"({'|'.join(GRADES)})\d*:?", re.IGNORECASE)
_TAG_A = re.compile(r"A\d+")
_TAG_R = re.compile(r"r\d+-\d+")
_CITE = re.compile(r"(?P<path>[^\s:]+):(?P<first>\d+(?:-\d+)?)(?:,\d+(?:-\d+)?)*")
_NOTES = re.compile(r"\.dev/tasks/done/([^/]+)/artifacts/retries/([^/]+)/notes\.md")


def _grade(word):
    """Return the lower-case grade if the word is a grade (a glued counter, as note1, and a trailing colon are allowed)."""
    match = _GRADE.fullmatch(word)
    return match[1].lower() if match else ""


def _cite(text):
    """Return (path, first line or range) of the first word of the form path:number."""
    for word in text.split():
        match = _CITE.fullmatch(word.lstrip("(`").rstrip(",.;:)`"))
        if match and ("/" in match["path"] or "." in match["path"]):
            return match["path"], match["first"]
    return "", ""


def parse_notes(text, package, task, notes_path):
    """Split the text of one notes file into findings, skipped lines and unparsed lines.

    Line 1 (the start commit) is never counted. Skipped lines are
    (notes path, line number, reason); unparsed lines are (notes path, line number).
    """
    findings, skipped, unparsed = [], [], []
    for number, line in enumerate(text.split("\n"), 1):
        words = line.split()
        if number == 1 or not words:
            continue
        if line.startswith("superseded "):
            skipped.append((notes_path, number, "superseded"))
            continue
        if len(words) > 1 and _TAG_A.fullmatch(words[0]) and words[1] == "dispute":
            skipped.append((notes_path, number, "dispute"))
            continue
        at = 0
        if _TAG_A.fullmatch(words[0]):
            at = 2 if len(words) > 1 and _TAG_R.fullmatch(words[1]) else 1
            # After a tag, one plain word (letters and hyphens only, as gate or impl-note) may come first.
            if at < len(words) and not _grade(words[at]) and words[at].replace("-", "").isalpha():
                at += 1
        # A finding id is one word with a digit; a word without one is never an id.
        if at < len(words) and not _grade(words[at]) and any(c.isdigit() for c in words[at]):
            at += 1
        grade = _grade(words[at]) if at < len(words) else ""
        if not grade:
            unparsed.append((notes_path, number))
            continue
        rest = line.split(None, at + 1)
        body = rest[at + 1].strip() if len(rest) > at + 1 else ""
        path_raw, lines = _cite(body)
        findings.append(schema.make_row(
            "finding", id=f"{package}/{task}:{number}", package=package, task=task,
            line=number, grade=grade, text=body, path_raw=path_raw, lines=lines,
        ))
    return findings, skipped, unparsed


def _git(repo, *args):
    """Run git with an argument list (never through a shell) and return what it printed."""
    done = subprocess.run(
        ["git", "-C", str(repo), "-c", "core.quotePath=false", *args],
        check=True, capture_output=True,
    )
    return done.stdout.decode("utf-8")


@functools.lru_cache(maxsize=None)
def _tree(repo, commit):
    """Every file path in the tree of the commit (the working folder is never read)."""
    return tuple(_git(repo, "ls-tree", "-r", "--name-only", commit).splitlines())


def package_and_task(notes_path):
    """Return the package and the task that a notes path names."""
    match = _NOTES.fullmatch(notes_path)
    return match[1], match[2]


def list_notes(repo, commit):
    """The notes files of finished task packages at the commit, sorted."""
    return sorted(path for path in _tree(repo, commit) if _NOTES.fullmatch(path))


def read_notes(repo, commit, path):
    """The text of one file at the commit."""
    return _git(repo, "show", f"{commit}:{path}")


def landing_commit(repo, commit, path):
    """The first-parent commit that added the file (a merge commit for a merged branch), or ""."""
    added = _git(
        repo, "log", "--first-parent", "--diff-filter=A", "--format=%H", commit, "--", path
    ).split()
    return added[-1] if added else ""


def commit_time(repo, commit):
    """The committer time of the commit in whole seconds."""
    return int(_git(repo, "show", "-s", "--format=%ct", commit))


@functools.lru_cache(maxsize=None)
def landing_files(repo, landing):
    """The files the landing commit changed against its first parent (all its files if it has none)."""
    if len(_git(repo, "rev-list", "--parents", "-n", "1", landing).split()) == 1:
        return _tree(repo, landing)
    changed = _git(repo, "diff-tree", "--no-commit-id", "--name-only", "-r", f"{landing}^1", landing)
    return tuple(changed.splitlines())


def resolve_path(repo, commit, package, path_raw, landing):
    """Return (path at the commit, rule name) for a path cited in a finding.

    After a rewrite (./x or to-do) that does not exist, the ending rules see the whole
    rewritten path, never the part after the rewrite prefix.
    """
    if not path_raw or path_raw.startswith("/") or ".." in path_raw:
        return "", "unresolved"
    path, rule = path_raw, "exact"
    if path.startswith("./"):
        path, rule = f".dev/tasks/done/{package}/{path[2:]}", "package-relative"
    elif path.startswith(".dev/tasks/to-do/"):
        path, rule = ".dev/tasks/done/" + path[len(".dev/tasks/to-do/"):], "todo-to-done"
    files = _tree(repo, commit)
    if path in files:
        return path, rule
    endings = [name for name in files if name.endswith("/" + path)]
    if len(endings) == 1:
        return endings[0], "unique-ending"
    if len(endings) > 1 and landing:
        touched = [name for name in endings if name in landing_files(repo, landing)]
        if len(touched) == 1:
            return touched[0], "landing-touched"
    return "", "unresolved"


def load_findings(repo, commit):
    """Every finding of every notes file at the commit, with path, path rule and landing commit."""
    rows = []
    for notes_path in list_notes(repo, commit):
        package, task = package_and_task(notes_path)
        landing = landing_commit(repo, commit, notes_path)
        findings, _, _ = parse_notes(read_notes(repo, commit, notes_path), package, task, notes_path)
        for row in findings:
            row["path"], row["path_rule"] = resolve_path(repo, commit, package, row["path_raw"], landing)
            row["landing_commit"] = landing
        rows.extend(findings)
    return rows


def raw_line_count(text):
    """Count the non-empty lines after line 1 straight from the text, without the parser."""
    return sum(1 for line in text.split("\n")[1:] if line.strip())


def line_check(repo, commit):
    """Compare, for every notes file at the commit, the parser's line count with the raw count."""
    check = {"files": 0, "findings": 0, "skipped": 0, "unparsed": 0, "unparsed_all": [], "mismatches": []}
    for notes_path in list_notes(repo, commit):
        text = read_notes(repo, commit, notes_path)
        findings, skipped, unparsed = parse_notes(text, *package_and_task(notes_path), notes_path)
        check["files"] += 1
        check["findings"] += len(findings)
        check["skipped"] += len(skipped)
        check["unparsed"] += len(unparsed)
        check["unparsed_all"] += [list(pair) for pair in unparsed]
        if len(findings) + len(skipped) + len(unparsed) != raw_line_count(text):
            check["mismatches"].append(notes_path)
    return check


def _sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def build_pool(repo, commit):
    """Return (pool, packages the age floor removed, packages with a notes file that has no landing commit).

    Only a package with at least one parsed finding is in any of the three.
    """
    packages = {}
    for notes_path in list_notes(repo, commit):
        package, task = package_and_task(notes_path)
        findings, skipped, unparsed = parse_notes(read_notes(repo, commit, notes_path), package, task, notes_path)
        entry = packages.setdefault(
            package, {"findings": [], "landings": [], "unparsed": [], "skipped": {"superseded": 0, "dispute": 0}}
        )
        entry["findings"] += [(row["id"], notes_path, row["line"], row["grade"]) for row in findings]
        entry["landings"].append(landing_commit(repo, commit, notes_path))
        entry["unparsed"] += [list(pair) for pair in unparsed]
        for _, _, reason in skipped:
            entry["skipped"][reason] += 1
    pool, removed, no_landing = {}, [], []
    pool_time = commit_time(repo, commit)
    for package in sorted(packages):
        entry = packages[package]
        if not entry["findings"]:
            continue
        if "" in entry["landings"]:
            no_landing.append(package)
            continue
        landed, landing = max((commit_time(repo, each), each) for each in set(entry["landings"]))
        age = (pool_time - landed) // 86400
        if age < AGE_FLOOR_DAYS:
            removed.append([package, age])
            continue
        pool[package] = {
            "age_days": age, "landing_commit": landing, "findings": entry["findings"],
            "unparsed": entry["unparsed"], "skipped": entry["skipped"],
        }
    return pool, removed, no_landing


def build_cases(repo, commit):
    """Check the line counts, build the pool, draw 33 packages and cap their findings."""
    # A shallow clone reports its boundary commit as the one that added every older file.
    if _git(repo, "rev-parse", "--is-shallow-repository").strip() != "false":
        raise ValueError("shallow clone: fetch the full history first")
    check = line_check(repo, commit)
    if check["mismatches"]:
        raise ValueError(f"line count mismatch in {check['mismatches'][0]}")
    pool, removed, no_landing = build_pool(repo, commit)
    roles = ["stage1"] * STAGE_SIZE + ["stage2"] * STAGE_SIZE + ["pilot"] * PILOT_SIZE
    if len(pool) < len(roles):
        raise ValueError(f"the pool holds {len(pool)} packages, {len(roles)} are needed")
    age_groups = {"7-13": 0, "14-20": 0, "21+": 0}
    # Per grade, over the 30 stage packages only (the pilot is never scored).
    stage_grades = {"kept": dict.fromkeys(GRADES, 0), "not_assessed": dict.fromkeys(GRADES, 0)}
    entries = []
    drawn = sorted(pool, key=lambda name: _sha(f"{SEED}:{name}"))[: len(roles)]
    for order, (package, role) in enumerate(zip(drawn, roles), 1):
        entry = pool[package]
        ranked = sorted(entry["findings"], key=lambda item: _sha(f"{SEED}:{item[1]}:{item[2]}"))
        keep = {item[0] for item in ranked[:CAP]}
        kept = [item[0] for item in entry["findings"] if item[0] in keep]
        for item in entry["findings"] if role != "pilot" else ():
            stage_grades["kept" if item[0] in keep else "not_assessed"][item[3]] += 1
        age = entry["age_days"]
        age_groups["7-13" if age < 14 else "14-20" if age < 21 else "21+"] += len(kept)
        entries.append({
            "package": package, "role": role, "order": order, "landing_commit": entry["landing_commit"],
            "age_days": age, "kept": kept,
            "not_assessed": [item[0] for item in entry["findings"] if item[0] not in keep],
            "unparsed": entry["unparsed"], "skipped": entry["skipped"],
        })
    return {
        "age_floor_days": AGE_FLOOR_DAYS, "age_groups": age_groups, "cap": CAP,
        "line_check": {
            "files": check["files"], "findings": check["findings"], "skipped": check["skipped"],
            "unparsed": check["unparsed"], "mismatches": len(check["mismatches"]),
        },
        "no_landing_commit": no_landing, "packages": entries, "pool_commit": commit, "pool_size": len(pool),
        "removed_by_floor": removed, "seed": SEED, "stage_grade_counts": stage_grades,
        "unparsed_all": sorted(check["unparsed_all"]),
    }


def write_cases(repo, commit, out_path):
    """Write the cases as JSON: sorted keys, one top-level key per line, one package per line."""
    data = build_cases(repo, commit)
    dump = functools.partial(json.dumps, sort_keys=True, ensure_ascii=False)
    lines = []
    for key in sorted(data):
        if key == "packages":
            lines.append('"packages": [\n' + ",\n".join(dump(entry) for entry in data[key]) + "\n]")
        else:
            lines.append(f"{dump(key)}: {dump(data[key])}")
    pathlib.Path(out_path).write_text("{\n" + ",\n".join(lines) + "\n}\n", encoding="utf-8")
    return data


if __name__ == "__main__":
    _here = pathlib.Path(__file__).resolve().parent
    _data = write_cases(_git(_here, "rev-parse", "--show-toplevel").strip(), POOL_COMMIT, _here / "cases.json")
    print(
        f"pool_size={_data['pool_size']} removed_by_floor={len(_data['removed_by_floor'])} "
        + " ".join(f"{key}={value}" for key, value in _data["line_check"].items())
    )

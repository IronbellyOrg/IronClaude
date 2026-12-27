"""Freeze the 12 copied packages and score the recorder on them once (issue 1666, part 02).

`python -m expcost.verdict freeze <private folder> <freeze file> <named files...>`
`python -m expcost.verdict score <private folder> <freeze file> <verdict file>`

Both refuse once scoring has started anywhere on this machine. The files written hold names, ids, model names,
counts, hashes and reason words only.
"""

import json
import sys
from pathlib import Path

from expcost import recorderrule, sessions
from expcost.eligibility import WANTED, sha256

FENCE = "```"


class Refused(Exception):
    """A freeze or a score that does not happen."""


def marker():
    """The one mark that scoring has started; no argument moves it."""
    return Path.home() / ".local/share/exp-cost-recording/scoring-started"


def _walk(private):
    walk = json.loads((private / "walk.json").read_text())
    accepted = walk["accepted"]
    if len(accepted) != WANTED or not all(row["sessions"] for row in accepted):
        raise Refused(f"walk.json does not list {WANTED} packages with at least one session each")
    return walk


def _copies(private):
    folder = private / "copies"
    return {str(path.relative_to(folder)): sha256(path) for path in folder.rglob("*") if path.is_file()}


def freeze(private, freeze_file, named):
    private, freeze_file = Path(private), Path(freeze_file)
    if marker().exists():
        raise Refused("scoring has started: there is no second freeze")
    walk = _walk(private)
    listed = {name: digest for row in walk["accepted"] for name, digest in row["files"].items()}
    copies = _copies(private)
    if copies != listed:
        raise Refused("the copies are not exactly the files walk.json lists, with the same hashes")
    frozen = {
        "walk.json": sha256(private / "walk.json"),
        "named": {str(path): sha256(path) for path in named},
        "copies": copies,
    }
    freeze_file.write_text(
        "# Freeze before the recorder verdict (issue 1666, part 02)\n\n"
        f"{len(frozen['named'])} named files, `walk.json` and {len(copies)} copied session files.\n\n"
        f"{FENCE}json\n{json.dumps(frozen, indent=1, sort_keys=True)}\n{FENCE}\n"
    )


def _matches(path, digest):
    try:
        return sha256(path) == digest
    except OSError:  # gone or unreadable is a difference, never a crash after the scoring mark
        return False


def _differences(private, frozen):
    """The names of what no longer matches the freeze."""
    found = [name for name, digest in frozen["named"].items() if not _matches(name, digest)]
    if not _matches(private / "walk.json", frozen["walk.json"]):
        found.append("walk.json")
    try:
        copies = _copies(private)
    except OSError:
        return [*found, "copies"]
    return found + sorted(name for name in {*copies, *frozen["copies"]} if copies.get(name) != frozen["copies"].get(name))


def _row(private, package, session):
    path = private / "copies" / package / session["project"] / (session["id"] + ".jsonl")
    try:
        judged = recorderrule.judge(path)
    except Exception as error:  # every fault of one session is a fail row; only the type is kept
        judged = {"result": "fail", "error": type(error).__name__}
    return {"package": package, **judged, "session": session["id"]}


def _table(rows):
    lines = ["| Package | Session | Result | Model | Sum | New input | Cached read | Cache write | Output |",
             "|---|---|---|---|---|---|---|---|---|"]
    for row in rows:
        head = f"| {row['package']} | {row['session']} | {row['result']} |"
        for model, figures in sorted(row.get("models", {}).items()):
            for name in ("F", "R", "T"):
                counts = " | ".join(str(figures[name][kind]) for kind in sessions.TOKEN_NAMES)
                lines.append(f"{head} {model} | {name} | {counts} |")
        if not row.get("models"):
            lines.append(f"{head} - | - | - | - | - | - |")
    return lines


def _report(verdict, walk, rows, differences):
    reasons = [
        f"- {row['package']} {row['session']}: {reason}"
        for row in rows
        for reason in [*row.get("reasons", []), *([row["refused"]] if "refused" in row else []),
                       *([row["error"]] if "error" in row else [])]
    ]
    return "\n".join([
        "# Recorder verdict (issue 1666, part 02)",
        "",
        f"**Verdict: {verdict}**",
        "",
        "PASS needs 12 packages in which every session passes the frozen rule. A PASS does not show that nothing is "
        "missing: a reply absent from the saved files is caught only above 3%.",
        "",
        "Frozen hashes after scoring: " + ("all still match." if not differences else "DIFFER: " + ", ".join(differences)),
        "",
        "## Every package and session",
        "",
        "F is the saved-reply sum, R the recorder's sum, T the client's running total.",
        "",
        *_table(rows),
        "",
        "## Reasons for every fail",
        "",
        *(reasons or ["None."]),
        "",
        "## Rejected packages",
        "",
        "| Package | Reason |",
        "|---|---|",
        *[f"| {row['package']} | {row['reason']} |" for row in walk["rejected"]],
        "",
    ])


def score(private, freeze_file, verdict_file):
    private, verdict_file = Path(private), Path(verdict_file)
    if marker().exists():
        raise Refused("scoring has started: there is no second score")
    if verdict_file.exists():
        raise Refused("the verdict file exists")
    text = Path(freeze_file).read_text()
    frozen = json.loads(text.split(f"{FENCE}json\n", 1)[1].rsplit(FENCE, 1)[0])
    differences = _differences(private, frozen)
    if differences:
        raise Refused("differs from the freeze: " + ", ".join(differences))
    walk = _walk(private)
    # The verdict file is opened before the mark: a path that cannot be written must not spend the one scoring.
    try:
        out = open(verdict_file, "x")
    except OSError as error:
        raise Refused(f"the verdict file cannot be created: {type(error).__name__}") from None
    with out:
        try:
            marker().parent.mkdir(parents=True, exist_ok=True)
            with open(marker(), "x") as handle:  # fails when another run got here first
                handle.write(str(verdict_file) + "\n")
        except OSError as error:
            verdict_file.unlink()
            raise Refused(f"the scoring mark cannot be created: {type(error).__name__}") from None
        rows = [_row(private, row["package"], session) for row in walk["accepted"] for session in row["sessions"]]
        after = _differences(private, frozen)
        verdict = "PASS" if not after and all(row["result"] == "pass" for row in rows) else "FAIL"
        out.write(_report(verdict, walk, rows, after))
    return {"verdict": verdict, "rows": rows, "hashes_still_match": not after}


def main(argv):
    try:
        if argv[0] == "freeze":
            freeze(argv[1], argv[2], argv[3:])
            print("frozen")
        elif argv[0] == "score":
            print("verdict", score(argv[1], argv[2], argv[3])["verdict"])
        else:
            raise Refused("first argument is freeze or score")
    except Refused as error:
        print(f"refused: {error}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

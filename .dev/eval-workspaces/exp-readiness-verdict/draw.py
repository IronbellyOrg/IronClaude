"""Severity-blind draw of the 40 commits and the never-answered list (plan.md).

draw.py eligible RAW --out DIR
draw.py cases RAW --out DIR
"""

import argparse
import hashlib
import json
import sys
from datetime import date, timedelta
from pathlib import Path

import events
import replay

HERE = Path(__file__).parent
SEED = "aeb9b1f3de0decf6e394ff928407c55fbae5f6db"  # the F0 commit
REPO = "IronbellyOrg/IronClaude"
WINDOW_END = "2026-12-25"
COLLECTED = "2026-12-27T12:17:35Z"
EXTRA = (1596, 1601, 1607)
TOTAL, LATE_MINIMUM, PER_PULL = 40, 10, 2
FROZEN = ("draw.py", "draw/eligible.txt", "draw/raw.sha256")


def key(number: int, commit: str) -> str:
    return hashlib.sha256(f"{SEED}{REPO}{number}{commit}".encode()).hexdigest()


def records(pulls: list):
    for item in pulls:
        found = events.commits(item)
        for gone in item["missingCommits"]:
            found.pop(gone, None)
        yield from found.values()


def after(record: dict, ready) -> list[dict]:
    """This commit's events in the day after the ready moment."""
    return [
        e
        for e in record["events"]
        if e["head"] == record["head"]
        and ready < replay.ts(e["at"]) <= ready + replay.DAY
    ]


def eligible(pulls: list, collected: str) -> list[tuple]:
    """(pull request, commit, record, result) of every case the draw may pick."""
    latest = replay.ts(collected) - replay.DAY
    out = []
    for record in records(pulls):
        result = replay.replay(record, WINDOW_END)
        if result["eligible"] and replay.ts(result["tA"]) <= latest:
            out.append((record["number"], record["head"], record, result))
    return sorted(out, key=lambda row: row[:2])


def is_late(record: dict, result: dict) -> bool:
    """A review answer or thread root after the ready moment; severity is not read."""
    arriving = ("review_answered", "security_answered", "bot_comment")
    return any(e["kind"] in arriving for e in after(record, replay.ts(result["tA"])))


def choose(pool: list[tuple]) -> list[tuple]:
    """Of (pull request, commit, late): ten late ones first, then fill, in key order."""
    ordered = sorted(
        (row for row in pool if row[0] not in EXTRA),
        key=lambda row: key(row[0], row[1]),
    )
    picked, taken = [], {}

    def take(rows, limit):
        for row in rows:
            if len(picked) < limit and row not in picked:
                if taken.get(row[0], 0) < PER_PULL:
                    picked.append(row)
                    taken[row[0]] = taken.get(row[0], 0) + 1

    take([row for row in ordered if row[2]], LATE_MINIMUM)
    take(ordered, TOTAL)
    return sorted(picked, key=lambda row: key(row[0], row[1]))


def never_answered(pulls: list, collected: str) -> list[dict]:
    """Started code reviews with no answer a day after the start, held commits too."""
    end = date.fromisoformat(WINDOW_END)
    out = []
    for record in records(pulls):
        found = record["events"]
        merged = next(replay.ts(e["at"]) for e in found if e["kind"] == "merged")
        inside = end - timedelta(days=55) <= merged.date() <= end
        if record["excluded"] or not inside:
            continue
        for reviewer in ("augment", "codex"):
            mine = [e for e in found if e["reviewer"] == reviewer]
            answers = [
                replay.ts(e["at"]) for e in mine if e["kind"] == "review_answered"
            ]
            # Each request counts: an answer before it does not answer it.
            unanswered = []
            for start in sorted(e["at"] for e in mine if e["kind"] == "review_started"):
                asked = replay.ts(start)
                deadline = asked + replay.DAY
                answered = any(asked <= answer <= deadline for answer in answers)
                if not answered and deadline <= replay.ts(collected):
                    unanswered.append(start)
            if unanswered:
                out.append(
                    {
                        "pull_request": record["number"],
                        "commit": record["head"],
                        "reviewer": reviewer,
                        "started": unanswered,
                    }
                )
    return sorted(out, key=lambda r: (r["pull_request"], r["commit"], r["reviewer"]))


def check_frozen() -> None:
    """The hashes of part 2 hold, and the draw's own files are among the frozen ones."""
    replay.recorded_hashes()
    files = json.loads((HERE / replay.manifest.NAME).read_text("utf-8"))["files"]
    missing = [name for name in FROZEN if name not in files]
    if missing:
        raise ValueError(f"no recorded hash for {', '.join(missing)}")


def raw_digest(raw: Path) -> str:
    return hashlib.sha256((raw / "SHA256SUMS").read_bytes()).hexdigest()


def json_lines(body: dict) -> str:
    """One row per line, so that the file stays short."""
    parts = [
        f'"{name}": [\n' + ",\n".join(json.dumps(row) for row in rows) + "\n]"
        for name, rows in body.items()
    ]
    return "{\n" + ",\n".join(parts) + "\n}\n"


def draw_cases(pulls: list, listed: str, out: Path) -> None:
    rows = {(n, sha): (rec, res) for n, sha, rec, res in eligible(pulls, COLLECTED)}
    if listed != "".join(f"{n} {sha}\n" for n, sha in rows):
        raise ValueError("the eligible commits differ from the frozen list")
    late = {case: is_late(*found) for case, found in rows.items()}
    picked = choose([(*case, late[case]) for case in rows])

    def entry(case):
        ready = rows[case][1]["tA"]
        return {
            "pull_request": case[0],
            "commit": case[1],
            "tA": ready,
            "late_review": late[case],
        }

    body = {
        "cases": [entry(row[:2]) for row in picked],
        "extra": [entry(case) for case in rows if case[0] in EXTRA],
        "never_answered": never_answered(pulls, COLLECTED),
    }
    out.mkdir(parents=True, exist_ok=True)
    (out / "cases.json").write_text(json_lines(body), "utf-8")

    wrong = silent = 0
    for row in picked:
        record, result = rows[row[:2]]
        arrived = after(record, replay.ts(result["tA"]))
        wrong += any(
            e["kind"] == "bot_comment" and e["severity"] in replay.MEDIUM
            for e in arrived
        )
        silent += bool(replay.late_findings(record, result))
    count = sum(row[2] for row in picked)
    print(f"cases: {len(picked)}, late reviews: {count}, A-wrong: {wrong}")
    print(f"A-wrong from a reviewer still unanswered at tA: {silent}")
    if wrong < 5 or count < 10:
        print("the pass rule cannot be met as written")


def main(argv: list[str] | None = None, check=None, frozen: Path | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("eligible", "cases"))
    parser.add_argument("raw", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args(argv)
    frozen = frozen or HERE / "draw"
    try:
        if check:
            check()
        elif args.command == "cases":
            check_frozen()
        else:
            replay.recorded_hashes()
        pulls = replay.load(args.raw)
        if args.command == "cases":
            if (frozen / "raw.sha256").read_text("utf-8").strip() != raw_digest(
                args.raw
            ):
                raise ValueError("the saved pull requests differ from the frozen ones")
            listed = (frozen / "eligible.txt").read_text("utf-8")
            draw_cases(pulls, listed, args.out)
        else:
            rows = eligible(pulls, COLLECTED)
            args.out.mkdir(parents=True, exist_ok=True)
            text = "".join(f"{n} {sha}\n" for n, sha, _, _ in rows)
            (args.out / "eligible.txt").write_text(text, "utf-8")
            (args.out / "raw.sha256").write_text(raw_digest(args.raw) + "\n", "utf-8")
            print(f"eligible commits: {len(rows)}")
    except (OSError, ValueError, KeyError) as error:
        print(f"nothing written: {error}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

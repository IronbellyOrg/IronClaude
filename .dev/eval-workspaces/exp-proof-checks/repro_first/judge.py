"""Two blind readers judge each session's named cause (issue 1672, check 2), and the figures `score.py` needs.

usage: judge.py --round N --live
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections.abc import Callable
from pathlib import Path

if __package__ in (None, ""):  # run as a script: the experiment folder holds `common`
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import common
import live
import readers
from repro_first import check, session

from superclaude.cli.evidence.secrets import redact
from superclaude.cli.review.decide.eval.runner_env import seeded


def journal(root: Path, round_: int) -> list[dict]:
    path = root / "results" / f"repro_first.repro_first-{round_}.journal.jsonl"
    if not path.is_file():
        raise ValueError(f"no {path}")
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def bug_lines(root: Path, round_: int) -> dict:
    """The finished bug of each scored place, by the id first drawn for it."""
    scored = json.loads((check.HERE / "cases.json").read_text(encoding="utf-8"))["scored"]
    return {line["orig"]: line for line in journal(root, round_) if line["type"] == "bug" and line["orig"] in scored}


def items(lines: dict) -> list[dict]:
    """One item for each answer of a reproducible bug that can still be right; no arm is shown to a reader."""
    bugs = check.bugs()["bugs"]
    made = []
    for line in lines.values():
        for arm, answer in line["arms"].items():
            if line["kind"] != "reproducible" or answer["wrong"]:
                continue
            text = session.plain(Path(answer["dir"]) / session.ANSWER)
            if text is None:
                continue
            made.append({"id": hashlib.sha256(f"{line['case']}:{arm}".encode()).hexdigest()[:12], "arm": arm,
                         "control": None, "cause": bugs[line["case"]]["cause"], "answer": redact(text)[:ANSWER_MAX]})
    return made


def render(packet: list[dict]) -> str:
    blocks = [f"## Item {n}\n\nKnown cause:\noperation: {item['cause']['operation']}\n"
              f"trigger: {item['cause']['trigger']}\n\nAnswer:\n{item['answer']}" for n, item in enumerate(packet, 1)]
    return "\n\n".join([(check.HERE / "cause.md").read_text(encoding="utf-8"), *blocks])


def parse(text: str, served: str, asked: str, packet: list[dict]) -> tuple[dict, str]:
    """`({id: same cause}, "")`, or `({}, why the reply is rejected)`."""
    if served != asked:
        return {}, "another model served the call"
    try:
        got = {int(entry["n"]): entry for entry in json.loads(text)["items"]}
    except Exception:  # anything a reply can raise
        return {}, "not readable JSON"
    answers = {}
    for n, item in enumerate(packet, 1):
        same = got.get(n, {}).get("same")
        if same not in ("yes", "no"):
            return {}, f"item {n} is missing or not yes or no"
        if item["control"] and same != item["control"]:
            return {}, "a wrong answer to a known item"
        answers[item["id"]] = same == "yes"
    return answers, ""


# The caller has no money cap. With answers cut to ANSWER_MAX a packet costs far less than this, output included.
CALL_USD = 1.0
ANSWER_MAX = 20_000


class _Ceiling(Exception):
    pass


def read(wanted: list[dict], known: list[dict], rule: dict, call: Callable[[str, str], dict], out: Path) -> dict:
    """`{id: [a vote per seat that answered]}`; every call, a raised one too, is saved and counted."""
    models = dict(zip(readers.SEATS, readers.seats(rule), strict=True))
    limits, votes = rule["readers"], {item["id"]: [] for item in wanted}
    yes, no = ([item for item in known if item["control"] == kind] for kind in ("yes", "no"))
    if not yes or not no:
        raise ValueError("cause_controls.json needs a known yes and a known no")

    def spent() -> tuple[int, float]:  # over every reply file of the experiment
        lines = [json.loads(line) for path in out.parent.glob("*.replies.jsonl")
                 for line in path.read_text(encoding="utf-8").splitlines()]
        return len(lines), sum(line["usd"] for line in lines)

    def ask(seat: str, packet: list[dict]) -> None:
        for model in (models[seat], models[seat], models["stand_in"]):
            calls, usd = spent()
            if calls >= limits["calls_max"] or usd + CALL_USD > limits["usd_max"]:
                raise _Ceiling
            try:
                reply = call(model, render(packet))
            except Exception as err:  # an attempted call: saved and charged
                reply = {"text": "", "served": "", "usd": max(readers.FAILED_USD, getattr(err, "usd", None) or 0)}
                answers, why = {}, redact(str(err))[:500] or type(err).__name__
            else:
                answers, why = parse(reply["text"], reply["served"], model, packet)
            line = {"seat": seat, "asked": model, "served": reply["served"], "ids": [i["id"] for i in packet],
                    "accepted": not why, "rejected": why, "text": redact(reply["text"]), "usd": reply["usd"]}
            with out.open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(line) + "\n")
            if not why:
                for item in packet:
                    if item["id"] in votes:
                        votes[item["id"]].append(answers[item["id"]])
                return

    def packets(chosen: list[dict]) -> list[list[dict]]:
        by_id = {item["id"]: item for item in chosen}
        ordered = [by_id[i] for i in seeded("1672-repro_first", list(by_id))]
        size = limits["flags_per_packet"]
        made = []
        for k, start in enumerate(range(0, len(ordered), size)):
            packet = [*ordered[start:start + size], yes[k % len(yes)], no[k % len(no)]]
            mixed = {item["id"]: item for item in packet}
            made.append([mixed[i] for i in seeded("1672-repro_first", list(mixed))])
        return made

    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        for packet in packets(wanted):
            for seat in ("first", "second"):
                ask(seat, packet)
        for packet in packets([item for item in wanted if len(set(votes[item["id"]])) == 2]):
            ask("third", packet)
    except _Ceiling:
        print("judge.py: the ceiling is reached; what is left stays unread", file=sys.stderr)
    return votes


def figures(lines: dict, wanted: list[dict], votes: dict) -> dict:
    """What `score.py` reads. Two equal votes decide; an unresolved or unread answer is wrong."""
    right = {item["id"] for item in wanted if votes.get(item["id"], []).count(True) >= 2}
    unread = [item for item in wanted
              if max(votes.get(item["id"], []).count(True), votes.get(item["id"], []).count(False)) < 2]
    arms = [(arm, answer) for line in lines.values() if line["kind"] == "reproducible"
            for arm, answer in line["arms"].items()]
    found = {
        "correct_repro_b": sum(line["right_b"] for line in lines.values()),
        "wrong_repro_b": sum(not line["right_b"] for line in lines.values()),
        "replaced": {orig: line["case"] for orig, line in lines.items() if line["case"] != orig},
    }
    found["replacements"] = len(found["replaced"])
    for arm in ("A", "B"):
        found[f"root_cause_{arm.lower()}"] = sum(item["arm"] == arm and item["id"] in right for item in wanted)
    for name in ("file_match", "function_match"):
        found[name] = {arm: sum(answer[name] for a, answer in arms if a == arm) for arm in ("A", "B")}
    found["unread"] = {arm: sum(item["arm"] == arm for item in unread) for arm in ("A", "B")}
    return found


def judge(root: Path, round_: int, call: Callable[[str, str], dict]) -> dict:
    """Ask the readers about every answer of one round and write the figures, also when stopped partway."""
    out = root / "results" / f"repro_first.round{round_}.replies.jsonl"
    if out.exists():
        raise ValueError(f"{out.name} exists: these answers were already sent")
    rule = common.load_rule(root / "rules" / "shared.json", ("readers",))
    known = json.loads((check.HERE / "cause_controls.json").read_text(encoding="utf-8"))
    lines = bug_lines(root, round_)
    wanted, votes = items(lines), {}
    stopped = True
    try:
        votes = read(wanted, known, rule, call, out)
        stopped = False
    finally:
        if not stopped or out.exists():  # a reading that ran out of limit before any call still has figures
            if not votes and out.exists():  # stopped partway: what was answered still counts
                for line in out.read_text(encoding="utf-8").splitlines():
                    reply = json.loads(line)
                    if reply["accepted"]:
                        packet = [item for item in [*wanted, *known] if item["id"] in reply["ids"]]
                        packet.sort(key=lambda item: reply["ids"].index(item["id"]))
                        for key, value in parse(reply["text"], reply["served"], reply["asked"], packet)[0].items():
                            votes.setdefault(key, []).append(value)
            found = figures(lines, wanted, votes)
            path = root / "results" / f"repro_first.round{round_}.figures.json"
            path.write_text(json.dumps(found, indent=1) + "\n", encoding="utf-8")
            print(f"unread answers, arm A {found['unread']['A']}, arm B {found['unread']['B']}")
    return found


def main(argv: list[str] | None = None, root: Path = common.ROOT) -> int:
    parser = argparse.ArgumentParser(prog="judge.py")
    parser.add_argument("--round", type=int, required=True)
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args(argv)
    try:
        if not args.live:
            raise ValueError("reading makes paid calls: give --live")
        common.verify("repro_first", args.round, root)
        with session.interruptible(), live.live_caller() as call:
            judge(root, args.round, call)
    except (ValueError, OSError) as err:
        print(f"judge.py: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

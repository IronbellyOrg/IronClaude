"""`review decide blind-score`: the verdict of the blind read and grade (spec section 1).

The reader is tools-free: the runner gives it the rendered card and the nine questions of
`refs/rubric.md`, and passes its reply and the grader's lines in here. The script writes the
verdict into `checks.json`; no agent does. A FAIL sends the card back, and after its repairs it
is BLOCKED.

Exit 0 PASS, 3 FAIL with a repair left, 20 BLOCKED, 1 a reply that cannot be read, 2 bad input.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import cards, claims, render
from superclaude.cli.review.decide.pipeline import legend as lg
from superclaude.cli.review.decide.pipeline.fences import unfence
from superclaude.cli.review.decide.pipeline.quick import Refused

QUESTIONS = tuple(range(1, 10))


class BlindError(ValueError):
    """The message starts with `E-BLIND-REPLY`."""


def _plain(name: Any) -> str:
    return str(name or "").removeprefix(claims.MARK).strip().casefold()


def _reader(text: str) -> dict[str, Any]:
    body = unfence(text)
    try:
        reply = json.loads(body)
        answers = {a["question"]: a for a in reply["answers"]}
        good = (
            sorted(answers) == list(QUESTIONS)
            and len(reply["answers"]) == len(QUESTIONS)
            and all(
                isinstance(a["answer"], str)
                and isinstance(a["quotes"], list)
                and all(isinstance(q, str) for q in a["quotes"])
                for a in answers.values()
            )
            and isinstance(reply["not_understood"], list)
        )
        if not good:
            raise ValueError("nine answers, each with its quotes, and `not_understood`")
        return {**reply, "answers": answers}
    except (ValueError, KeyError, TypeError, RecursionError) as exc:
        raise BlindError(f"E-BLIND-REPLY: reader: {exc}") from None


def _grades(text: str) -> dict[int, dict[str, Any]]:
    try:
        rows = [
            json.loads(line)
            for line in text.splitlines()
            if line.strip() and not line.startswith("```")
        ]
        grades = {row["question"]: row for row in rows}
        if len(rows) != len(QUESTIONS) or sorted(grades) != list(QUESTIONS):
            raise ValueError("one line for each of the nine questions")
        if not all(row["verdict"] in ("PASS", "FAIL") for row in rows):
            raise ValueError("a verdict is PASS or FAIL")
        return grades
    except (ValueError, KeyError, TypeError, RecursionError) as exc:
        raise BlindError(f"E-BLIND-REPLY: grader: {exc}") from None


def failures(
    card: dict[str, Any], shown: str, reader: str, grader: str
) -> list[tuple[str, str]]:
    """Why the card fails, as (fixed description, what was said); empty when it passes.

    `shown` is what the reader was given. Only the description goes into the pack: a reply may
    hold anything, so its words stay in `checks.json`."""
    reply, grades = _reader(reader), _grades(grader)
    out: list[tuple[str, str]] = []
    for n in QUESTIONS:
        answer = reply["answers"][n]
        said = answer["answer"].strip()
        if not said or said.casefold().rstrip(".") == "not stated":
            out.append((f"question {n}: the card does not state an answer", ""))
        elif not answer["quotes"]:
            out.append((f"question {n}: no quoted passage", ""))
        for quote in answer["quotes"]:
            if not quote.strip() or quote not in shown:
                out.append((f"question {n}: quotes text the card does not have", quote))
        if grades[n]["verdict"] == "FAIL":
            out.append(
                (f"question {n}: the grader failed it", str(grades[n].get("reason")))
            )
    options = cards.card_rows(card, "options")
    if reply.get("option_count") != len(options):
        counted = str(reply.get("option_count"))
        out.append(("the reader counted a different number of options", counted))
    terms = {_plain(row.get("term")) for row in cards.card_rows(card, "glossary")}
    unknown = [t for t in reply["not_understood"] if _plain(t) not in terms]
    if unknown:
        said = ", ".join(map(str, unknown))
        out.append(("the reader met a term the glossary does not explain", said))
    pick = card.get("pick")
    if isinstance(pick, dict):
        names = {o.get("id"): o.get("name") for o in options}
        if _plain(reply.get("pick")) != _plain(names.get(pick.get("option_id"))):
            took = str(reply.get("pick"))
            out.append(("the reader took a different option to be the pick", took))
    return out


def score(run_dir: Path, card_id: str, reader: str, grader: str) -> dict[str, Any]:
    """Records the verdict of one card in `checks.json`."""
    loaded, checks, entries = cards.load(run_dir)
    found = [(card, digest) for _, card, digest in loaded if card["id"] == card_id]
    if not found:
        raise lg.BadInput(f"no card {card_id}")
    card, digest = found[0]
    held = checks.get(card_id, {})
    ids = {other["id"] for _, other, _ in loaded}
    if not (held.get("state") == "passed" and held.get("sha256") == digest):
        raise lg.BadInput(f"card {card_id}: its claims were not checked as it is now")
    if cards.gate(card, ids, entries):
        raise lg.BadInput(f"card {card_id}: it fails the script gate; run `pack`")
    reasons = failures(card, render.view(card, held, entries), reader, grader)
    held["blind"] = {"verdict": "FAIL" if reasons else "PASS", "sha256": digest}
    held.pop("defects", None)
    held.pop("blind_reasons", None)
    fixed = list(dict.fromkeys(said for said, _ in reasons))
    if reasons:
        claims.send_back(held)
        held["defects"] = fixed
        held["defects_sha256"] = digest
        held["blind_reasons"] = [f"{a}: {b}" if b else a for a, b in reasons]
        claims.block_dependents(run_dir, checks)
    claims.write_run_file(run_dir / claims.CHECKS_FILE, {"cards": checks})
    return {
        "card": card_id,
        "verdict": held["blind"]["verdict"],
        "state": held["state"],
        "reasons": fixed,
    }


def blind_score_main(args: list[str]) -> None:
    parser = argparse.ArgumentParser(
        prog="superclaude review decide blind-score", allow_abbrev=False
    )
    parser.add_argument("--dir", type=Path, required=True, help="the run folder")
    parser.add_argument("--card", required=True, help="the card id")
    parser.add_argument("--reader", type=Path, required=True, help="the reader's reply")
    parser.add_argument("--grader", type=Path, required=True, help="the grader's lines")
    ns = parser.parse_args(args)
    try:
        result = score(
            ns.dir,
            ns.card,
            ns.reader.read_text(encoding="utf-8"),
            ns.grader.read_text(encoding="utf-8"),
        )
    except BlindError as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)
    except (lg.BadInput, Refused, OSError, ValueError, KeyError, TypeError) as exc:
        print(f"bad input: {exc}", file=sys.stderr)
        sys.exit(2)
    print(json.dumps(result))
    if not result["reasons"]:
        sys.exit(0)
    sys.exit(
        contract.EXIT_PARTIAL if result["state"] == "blocked" else claims.EXIT_REPAIR
    )

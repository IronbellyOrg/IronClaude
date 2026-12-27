"""Show each flag to blind readers through a passed-in `call(model, prompt)`, and decide it.

The caller returns `{"text", "served", "tokens_in", "tokens_out", "usd"}`. There is no real caller here.
An item is `{"id", "case", "shown", "description", "meaning", "history", "control"}`; `control` is None,
`"real"` or `"harmless"`, and an item without one is a location.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable
from pathlib import Path

import common

from superclaude.cli.evidence.secrets import redact
from superclaude.cli.review.decide.eval.runner_env import seeded

PROMPT = common.ROOT / "prompts" / "reader.md"
SEATS = ("first", "second", "third", "stand_in")
SMALL = re.compile("flash|ember|luna|haiku", re.I)
REFUSED = re.compile("glm|opus", re.I)
FIELDS = {"shown": "Change or command", "description": "Description", "meaning": "Meaning of a real problem",
          "history": "History"}
CONTROLS_MIN = 5
REASON_MAX = 500
FAILED_USD = 0.25  # what a call that raised is charged at least: 10 USD over 40 calls


def seats(rule: dict) -> list[str]:
    """The model of each seat; two large models, or a GLM or Opus model, are refused."""
    models = [rule["readers"][seat] for seat in SEATS]
    if any(REFUSED.search(model) for model in models):
        raise ValueError(f"a GLM or Opus model cannot read: {models}")
    if sum(not SMALL.search(model) for model in models) > 1:
        raise ValueError(f"at most one large model: {models}")
    return models


def _ordered(check: str, items: list[dict]) -> list[dict]:
    by_id = {item["id"]: item for item in items}
    return [by_id[i] for i in seeded(f"1672-{check}", list(by_id))]


def _clean(item: dict) -> dict:
    return {**item, **{field: redact(item[field]) for field in FIELDS if item[field] is not None}}


def _pools(check: str, controls: list[dict]) -> list[list[dict]]:
    pools = [_ordered(check, [c for c in controls if c["control"] == kind]) for kind in ("real", "harmless")]
    if min(map(len, pools)) < CONTROLS_MIN:
        raise ValueError(f"fewer than {CONTROLS_MIN} real or harmless controls for {check}")
    return [[_clean(c) for c in pool] for pool in pools]


def render(packet: list[dict]) -> str:
    """The prompt and the numbered items: no id, no case and no known answer."""
    blocks = [f"## Item {n}\n\n" + "\n\n".join(
        f"{label}:\n{'none' if item[field] is None else item[field]}" for field, label in FIELDS.items())
        for n, item in enumerate(packet, 1)]
    return "\n\n".join([PROMPT.read_text(encoding="utf-8"), *blocks])


def packets(check: str, locations: list[dict], controls: list[dict], rule: dict) -> list[tuple[list, str]]:
    """`(items, text)` per packet: locations in hash order, each packet with one control of each kind."""
    real, harmless = _pools(check, controls)
    ordered = [_clean(item) for item in _ordered(check, locations)]
    size = rule["readers"]["flags_per_packet"]
    made = []
    for k, start in enumerate(range(0, len(ordered), size)):
        items = _ordered(check, [*ordered[start:start + size], real[k % len(real)], harmless[k % len(harmless)]])
        made.append((items, render(items)))
    return made


def _flat(text: str) -> str:
    return " ".join(text.split())


def parse(text: str, served: str, asked: str, packet: list[dict]) -> tuple[dict, str]:
    """`({id: answer}, "")`, or `({}, why the reply is rejected)`."""
    if served != asked:
        return {}, "another model served the call"
    try:
        got = {int(entry["n"]): entry for entry in json.loads(text)["items"]}
    except Exception:  # anything a reply can raise, 1e999 as an item number included
        return {}, "not readable JSON"
    answers = {}
    for n, item in enumerate(packet, 1):
        entry = got.get(n)
        if entry is None or entry.get("real") not in ("yes", "no") or entry.get("caught") not in ("yes", "no"):
            return {}, f"item {n} is missing or not yes or no"
        real = entry["real"] == "yes"
        if item["control"] and real != (item["control"] == "real"):
            return {}, "a wrong answer to a known item"
        quote = _flat(str(entry.get("quote") or ""))
        found = bool(quote) and quote in _flat(item["history"] or "")
        answers[item["id"]] = {"real": real, "caught": entry["caught"] == "yes" and found,
                               "reason": str(entry.get("reason") or "")[:REASON_MAX]}
    return answers, ""


def decide(locations: list[dict], answers: dict) -> list[dict]:
    """One class per location from `{seat: {id: answer}}`; only the first two readers' quotes count."""
    rows = []
    for item in locations:
        got = [answers.get(seat, {}).get(item["id"]) for seat in SEATS[:3]]
        votes = [answer["real"] for answer in got if answer]
        real = True if votes.count(True) >= 2 else False if votes.count(False) >= 2 else None
        if not real:
            kind = "false_alarm"
        elif item["history"] is None:
            kind = "unknown"
        else:
            kind = "caught" if any(answer and answer["caught"] for answer in got[:2]) else "new"
        rows.append({"id": item["id"], "case": item["case"], "class": kind, "unread": real is None})
    return rows


def read(check: str, locations: list[dict], controls: list[dict], rule: dict,
         call: Callable[[str, str], dict], out: Path) -> list[dict]:
    """Ask the readers, save every call to `out`, and write the decided locations beside it."""
    models = dict(zip(SEATS, seats(rule), strict=True))
    out = Path(out)
    if not out.name.endswith(".replies.jsonl"):  # else the locations file below would overwrite the call log
        raise ValueError(f"{out}: the file name must end with .replies.jsonl")
    if out.exists():
        raise ValueError(f"{out} exists: these items were already sent")
    first_round = packets(check, locations, controls, rule)
    out.parent.mkdir(parents=True, exist_ok=True)
    limits = rule["readers"]
    spent = {"calls": 0, "usd": 0.0, "todo": len(SEATS) + 2 * len(first_round)}

    def ask(seat: str, items: list[dict], text: str) -> dict | None:
        """The accepted answers, after one repeat and then the stand-in; None when all are rejected."""
        for model in (models[seat], models[seat], models["stand_in"]):
            if spent["calls"] >= limits["calls_max"] or spent["usd"] >= limits["usd_max"]:
                raise ValueError(f"ceiling reached: {spent['calls']} calls and {spent['usd']} USD spent, "
                                 f"{spent['todo']} packets still to send")
            try:
                reply = call(model, text)
            except Exception as err:  # an attempted call: saved and counted against both ceilings
                reply = {"text": "", "served": "", "tokens_in": None, "tokens_out": None,
                         "usd": max(FAILED_USD, getattr(err, "usd", None) or 0)}
                answers, why = {}, redact(str(err))[:REASON_MAX] or type(err).__name__
            else:
                answers, why = parse(reply["text"], reply["served"], model, items)
            spent["calls"] += 1
            spent["usd"] += reply["usd"]
            line = {"seat": seat, "asked": model, "served": reply["served"], "ids": [i["id"] for i in items],
                    "accepted": not why, "rejected": why, "text": redact(reply["text"]),
                    **{key: reply[key] for key in ("tokens_in", "tokens_out", "usd")}}
            with out.open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(line) + "\n")
            if not why:
                spent["todo"] -= 1
                return answers
        spent["todo"] -= 1
        return None

    answers: dict[str, dict] = {seat: {} for seat in SEATS[:3]}
    try:
        probe = _ordered(check, [pool[0] for pool in _pools(check, controls)])
        for seat in SEATS:
            if ask(seat, probe, render(probe)) is None:
                raise ValueError(f"the {seat} seat cannot answer the known items: nothing more is sent")
        for items, text in first_round:
            for seat in ("first", "second"):
                answers[seat].update(ask(seat, items, text) or {})
        differ = [item for item in locations
                  if len({answers[s][item["id"]]["real"] for s in ("first", "second") if item["id"] in answers[s]}) == 2]
        second_round = packets(check, differ, controls, rule)
        spent["todo"] += len(second_round)
        for items, text in second_round:
            answers["third"].update(ask("third", items, text) or {})
    finally:  # also when it stops partway: what was decided can be scored
        rows = decide(locations, answers)
        decided = out.with_name(out.name.replace(".replies.jsonl", ".locations.json"))
        decided.write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
    return rows

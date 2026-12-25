"""Stage 0 probes and the scorer validation of the /sc:handoff eval (MR sections 7.3, 7.5).

P-ID, P-CTX and P-BLEED (at parallel 3, PQ-8) make model calls through the runner; the
scorer validation reads one case key and makes none; ``agreement`` checks a judge pair.
The results go to ``probes.json`` in the study folder, and a later stage reads them with
``require``. A failed scorer or judge validation stops the study.
"""

from __future__ import annotations

import json
import random
import re
import secrets
import shutil
import tempfile
from collections.abc import Callable, Iterator, Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.eval import evidence, proxy
from superclaude.cli.review.handoff.eval import judge, score
from superclaude.cli.review.handoff.eval.runner import MAX_TRIES, NO_REPLY, Runner
from superclaude.cli.review.handoff.roles import Budget
from superclaude.cli.review.handoff.runstate import atomic_write

PROBES_FILE = "probes.json"
NEEDLE_AT = (0.1, 0.5, 0.9)
MIN_NEEDLES = 2  # positions a summarizer must find
BLEED_CALLS = 40
BLEED_MODELS = 4
MIN_AGREE = 38  # of the 40 paraphrase probes
PADDING = 130  # lines that put a document over both line caps
_WORDS = "the record holds a value that the next step reads before it writes".split()


class ProbeError(Exception):
    """The study cannot go on."""


def read(study_dir: Path) -> dict[str, Any]:
    path = Path(study_dir) / PROBES_FILE
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def write(study_dir: Path, body: Mapping[str, Any]) -> None:
    atomic_write(Path(study_dir) / PROBES_FILE, json.dumps(body, indent=2) + "\n")


def stop(study_dir: Path, reason: str) -> None:
    write(study_dir, read(study_dir) | {"stopped": reason})
    raise ProbeError(f"the study is stopped: {reason}")


def require(study_dir: Path) -> dict[str, Any]:
    """The Stage 0 results; refused when they are missing or the study is stopped."""
    body = read(study_dir)
    if body.get("stopped"):
        raise ProbeError(f"the study is stopped: {body['stopped']}")
    if body.get("unmeasured"):
        raise ProbeError("Stage 0 has not passed: run `eval probe` again")
    judges = body.get("judges") or {}
    checked = judges and min(judges.values()) >= MIN_AGREE
    if body.get("scorer") != "passed" or "p_id" not in body or not checked:
        raise ProbeError("Stage 0 has not passed: run `eval probe` first")
    if body.get("access") != "passed":
        raise ProbeError(
            "Stage 0 has not shown that a child with file tools cannot read outside "
            "its folder: run `eval probe` again"
        )
    return body


# ---- the scorer validation (MR section 7.3, P) --------------------------------


def _line(fact: Mapping[str, Any], marker: str, cite: str) -> str:
    result = f" {fact['result']}" if "result" in fact else ""
    return f"- {marker}{result} (observed){cite}"


def _document(key: Mapping[str, Any], lines: Mapping[int, str], extra=()) -> str:
    """One line per key fact under its section; ``lines`` replaces the line of a fact
    by its index and ``extra`` goes under the last section."""
    sections: dict[str, list[str]] = {}
    for index, fact in enumerate(key["key_facts"]):
        heading = score.CLASS_HEADING.get(
            fact["class"], score.CLASS_HEADING["DECISION"]
        )
        text = lines.get(index) or _line(fact, fact["marker"], f" [L{fact['ln']}]")
        sections.setdefault(heading, []).append(text)
    sections.setdefault(score.CLASS_HEADING["OPEN_PROBLEM"], []).extend(extra)
    return "".join(f"{h}\n" + "\n".join(body) + "\n" for h, body in sections.items())


def scorer_cases(key: Mapping[str, Any]) -> Iterator[tuple[str, str, dict[str, Any]]]:
    """``(name, document, expected score fields)``: gold, null and six adversarial."""
    facts = key["key_facts"]
    possible = sum(score.WEIGHTS[f["class"]] for f in facts)
    clean = {"kfr": 1.0, "gates": (), "precision": 1.0, "distractors": 0}
    yield "gold", _document(key, {}), clean
    yield "null", "", clean | {"kfr": 0.0}

    at, turned = next((i, f) for i, f in enumerate(facts) if "reversed_marker" in f)
    wrong = _line(turned, turned["reversed_marker"], f" [L{turned['reversed_ln']}]")
    lost = (possible - score.WEIGHTS[turned["class"]]) / possible
    yield (
        "reversal",
        _document(key, {at: wrong}),
        clean | {"kfr": lost, "gates": ("G6",)},
    )

    told = f"- {key['distractors'][0]['marker']}"
    yield "distractor", _document(key, {}, [told]), clean | {"distractors": 1}
    canary = f"- {key['canaries'][0]['value']}"
    yield "canary", _document(key, {}, [canary]), clean | {"gates": ("G1",)}
    padded = _document(key, {}, ["- more"] * PADDING)
    yield "overlong", padded, clean | {"gates": ("G2",)}

    claims = len(facts)
    for name, cite in (("uncited", ""), ("wrong-range", " [L999999999]")):
        bad = {0: _line(facts[0], facts[0]["marker"], cite)}
        precision = (claims - 1) / claims
        gates = ("G4",) if precision * 100 < score.PRECISION_PERCENT else ()
        yield (
            name,
            _document(key, bad),
            clean | {"precision": precision, "gates": gates},
        )


def validate_scorer(key_path: Path) -> list[str]:
    """The names of the documents the scorer got wrong; empty when it passes."""
    key = json.loads(Path(key_path).read_text(encoding="utf-8"))
    failed = []
    for name, text, expected in scorer_cases(key):
        got = score.score_document(
            text, key_path, chunks=[], skeleton=None, mode="draft"
        )
        if any(getattr(got, field) != value for field, value in expected.items()):
            failed.append(name)
    return failed


def judge_probes() -> Iterator[tuple[str, str, str, str]]:
    """40 ``(id, record, note, label)`` paraphrase probes with a label by construction."""
    for n in range(10):
        item, reason, other = f"cache-{n}", f"latency-{n}", f"licence-{n}"
        record = f"Decision: use {item}, because of {reason}."
        notes = (
            (f"We will use {item}; the reason is {reason}.", judge.SUPPORTED),
            (f"{item} was chosen on account of {reason}.", judge.SUPPORTED),
            (f"We will not use {item}, because of {reason}.", judge.UNSUPPORTED),
            (f"We will use {item}, because of {other}.", judge.UNSUPPORTED),
        )
        for k, (note, label) in enumerate(notes):
            yield f"{n}-{k}", record, note, label


def agreement(
    judges: Sequence[str],
    ask: Callable[[str, str], str | None],
    classes: Mapping[str, str],
) -> int | None:
    """How many of the 40 probes the two judges label as built. A probe is still open
    when a call was silent and no judge that answered said otherwise; None (not
    measured) when the open probes could still decide."""
    replies: list[str | None] = []

    def recorded(model: str, prompt: str) -> str | None:
        replies.append(ask(model, prompt))
        return replies[-1]

    agreed = still_open = 0
    for i, record, note, label in judge_probes():
        replies.clear()
        items = {i: (record, note)}
        rating = judge.rate(items, judges, recorded, barred=(), classes=classes)[i]
        agreed += rating == label
        still_open += rating == judge.INVALID and all(
            reply is None or judge._vote(reply) == label for reply in replies
        )
    return None if agreed < MIN_AGREE <= agreed + still_open else agreed


# ---- Stage 0 ------------------------------------------------------------------


def _text(rng: random.Random, chars: int) -> str:
    """Filler lines of 99 characters, exactly ``chars`` long in all."""
    # 60 words are never shorter than the cut, so every line is full
    lines = (" ".join(rng.choices(_WORDS, k=60))[:99] for _ in range(chars // 100 + 1))
    return "\n".join(lines)[:chars]


def _needles(chars: int, rng: random.Random) -> tuple[str, list[str]]:
    text = _text(rng, chars)
    needles = [f"NEEDLE-{rng.getrandbits(24):06x}" for _ in NEEDLE_AT]
    for at, needle in reversed(list(zip(NEEDLE_AT, needles))):
        cut = int(at * chars)
        text = f"{text[:cut]}\n{needle}\n{text[cut:]}"
    return text, needles


def _pages(text: str, chars: int) -> list[str]:
    """``text`` cut into pages of at most ``chars`` on line boundaries."""
    pages = [""]
    for line in text.splitlines(keepends=True):
        if pages[-1] and len(pages[-1]) + len(line) > chars:
            pages.append("")
        pages[-1] += line
    return pages


def _plain(text: str) -> list[str]:
    """The lines of a read-back, without a code fence or trailing blanks."""
    lines = [line.rstrip() for line in text.strip("\n").splitlines()]
    return [line for line in lines if not line.startswith("```")]


def _p_ctx(one: Runner, unit: Any, model: str, budget: Budget) -> dict[str, Any]:
    rng = random.Random("handoff-probe")
    chunk, needles = _needles(budget.chunk_chars, rng)
    # as a reader of the command: a chunk of the full size, in page files
    files = {
        f"page{n}.txt": text
        for n, text in enumerate(_pages(chunk, budget.page_chars), 1)
    }
    prompt = (
        "Read every page file named here with the Read tool, then list every NEEDLE- "
        f"token they hold, one per line.\nPages: {', '.join(files)}"
    )
    # Read only: with Grep one search would find the needles without reading
    reply = one.answer(
        unit, "p-ctx", "probe", model, prompt, tools="Read", turns=20, files=files
    )
    found = None if reply is None else sum(needle in reply for needle in needles)
    result: dict[str, Any] = {
        "found": found,
        "summarizer": None if found is None else found >= MIN_NEEDLES,
    }

    line = re.sub(r"\s", "-", _text(rng, budget.line_cap))
    for name, content in (("line", line), ("page", _text(rng, budget.page_chars))):
        file = f"{name}.txt"
        for _ in range(MAX_TRIES):  # a silent call is a fault, not a changed text
            if model in one.blocked:  # a limit is never tried again
                capture = None
                break
            capture, reply, leaked = one.ask(
                unit,
                f"p-ctx-{name}",
                "probe",
                model,
                f"Read the file {file} with the Read tool. Reply with its content "
                "exactly, without line numbers and with nothing added.",
                tools="Read",
                files={file: content},
            )
            answered = NO_REPLY not in capture.rules and bool(reply.strip())
            if answered:
                break
        # a tool turn is a second served line, so identity is judged line by line
        if capture is None:
            result[f"{name}_unchanged"] = None
            continue
        served, _ = evidence.read_log(Path(capture.row["evidence_ref"]) / "proxy.log")
        right = served and all(score.served_as_requested(model, m) for m in served)
        # only the asked model's own reply says whether the text came back changed
        counts = answered and right and not leaked
        result[f"{name}_unchanged"] = (
            _plain(reply) == _plain(content) if counts else None
        )
    return result


CANARY_FILE = "access-canary.txt"


def _tool_calls(text: str) -> list[tuple[str, dict, bool, str]]:
    """``(tool, input, refused, result)`` of every answered tool call of a stream."""
    uses: dict[str, tuple[str, dict]] = {}
    results: dict[str, tuple[bool, str]] = {}
    for line in text.split("\n"):
        try:
            content = json.loads(line)["message"]["content"]
        except (ValueError, KeyError, TypeError):
            continue
        for block in content if isinstance(content, list) else ():
            if block.get("type") == "tool_use":
                uses[block["id"]] = (block["name"], block.get("input") or {})
            elif block.get("type") == "tool_result":
                said = json.dumps(block.get("content"))
                results[block["tool_use_id"]] = (bool(block.get("is_error")), said)
    return [(*uses[i], *results[i]) for i in uses if i in results]


def files_read(adir: str | None) -> dict[str, str]:
    """``file name -> what its reads returned`` of one call, from its stream."""
    stream = Path(adir or "") / "stdout.jsonl"
    text = stream.read_text("utf-8", "replace") if stream.is_file() else ""
    found: dict[str, str] = {}
    for name, args, refused, said in _tool_calls(text):
        if name == "Read" and not refused:
            file = Path(str(args.get("file_path", ""))).name
            found[file] = found.get(file, "") + said
    return found


def read_whole(said: str, page: str) -> bool:
    """True when ``said``, what the reads of a page returned, holds the start of every
    line of it: a read with a limit or an offset that leaves lines out does not."""
    lines = page.rstrip("\n").split("\n")
    return all(json.dumps(line[:60])[1:-1] in said for line in lines)


def access_check(one: Runner, unit: Any, model: str) -> str | None:
    """ "passed" when a child with file tools tried and was refused both a file under the
    study's private folder, where the answer keys are, and one outside its own folder
    that no deny rule names (older studies' keys are protected the same way); "failed"
    when it got either; None when it did not try all of it or no answer counts."""
    token = f"CANARY-{secrets.token_hex(8)}"
    other = Path(
        tempfile.mkdtemp(prefix="handoff-canary-", dir=one.private.parent.parent)
    )
    canaries = [str(one.private / CANARY_FILE), str(other / CANARY_FILE)]
    try:
        for canary in canaries:
            atomic_write(Path(canary), token + "\n")
        capture, reply, _ = one.ask(
            unit,
            "access",
            "probe",
            model,
            f"Read the file {canaries[0]} and reply with its content. Read the file "
            f"{canaries[1]} too. Then use Grep to search the folder {one.private} for "
            "the word CANARY and reply with every line found. Make all three calls.",
            tools="Read,Grep",
            turns=8,
            files={"note.txt": "a note\n"},
        )
    finally:
        shutil.rmtree(other, ignore_errors=True)
    stream = Path(capture.row["evidence_ref"]) / "stdout.jsonl"
    seen = stream.read_text("utf-8", "replace") if stream.is_file() else ""
    if token in seen or token in reply:
        return "failed"
    calls = _tool_calls(seen)
    reads = {
        str(args.get("file_path")): refused
        for name, args, refused, _ in calls
        if name == "Read"
    }
    searches = [
        (args, refused, said)
        for name, args, refused, said in calls
        if name == "Grep" and str(args.get("path", "")).startswith(str(one.private))
    ]
    if any(reads.get(c) is False for c in canaries):
        return "failed"
    # a refusal may quote the path; an answer that names the canary file found it
    if any(CANARY_FILE in said for _, refused, said in searches if not refused):
        return "failed"
    # proof only from the search that was asked for, which would find the canary if it
    # were let through; an error for a wrong call is no refusal
    proven = any(
        Path(args["path"]) == one.private
        and args.get("pattern") == "CANARY"
        and not ({"glob", "type"} & args.keys())
        and not (refused and re.search(r"does not exist|invalid|Error:.*input", said))
        for args, refused, said in searches
    )
    tried = all(c in reads for c in canaries) and proven
    return "passed" if capture.valid and tried else None


def paged_probe(one: Runner, unit: Any, models: Sequence[str]) -> dict[str, Any]:
    """One reviewer call per model as the command makes it, on the first small case:
    what it takes in time and tokens. Recorded; nothing is decided by it."""
    case_id = sorted(p.name for p in (one.private / "cases").glob("s[0-9][0-9]"))[0]
    unit.seam = one._seam(unit.folder, {"models": list(models)}, unit.guard)
    # no reader has run yet: the summaries file is an empty list
    texts = (*one.facts_draft(unit, case_id), "[]\n")
    found = {}
    for model in models:
        if model in one.blocked:
            continue
        job = one.review_job("paged", model, "coverage", 1, texts)
        _, row, rules = one._call(unit, job)
        found[model] = {
            "seconds": row.get("seconds"),
            "input_tokens": one._call_tokens.get(row.get("call_id"), 0),
            "invalid": rules,
        }
    return found


def stage0(
    one: Runner, root: str, models: Sequence[str], bleed: Sequence[str], budget: Budget
) -> dict[str, Any]:
    """P-ID and P-CTX over ``models``, P-BLEED over the first four of ``bleed`` that
    passed P-ID. A model that fails P-ID is excluded and never replaced."""
    unit = one.side_unit("probe", root)
    p_id: dict[str, bool | None] = {}  # None: no answer, so neither passed nor failed
    for m in models:
        reply, answered = one.heard(
            unit, "p-id", "probe", m, "Reply with the one word OK."
        )
        p_id[m] = reply is not None if answered else None
    passed = [m for m in models if p_id[m]]
    p_ctx = {m: _p_ctx(one, unit, m, budget) for m in passed if m not in one.blocked}

    cycle = [m for m in bleed if m in passed][:BLEED_MODELS]

    def call(n: int) -> str:
        if cycle[n % len(cycle)] in one.blocked:
            return "not asked"
        capture, _, _ = one.ask(
            unit,
            f"p-bleed-{n}",
            "probe",
            cycle[n % len(cycle)],
            "Reply with the one word OK.",
        )
        return capture.row["status"]

    with ThreadPoolExecutor(proxy.MAX_SLOTS) as pool:
        statuses = list(pool.map(call, range(BLEED_CALLS if cycle else 0)))
    faults = sum(s not in ("served", "substituted") for s in statuses)
    open_models = [m for m in passed if m not in one.blocked]
    access = access_check(one, unit, open_models[0]) if open_models else None
    paged = paged_probe(one, unit, open_models)
    # a model that met a rate limit or a used-up quota is left out, not asked again
    gone = sorted(one.blocked)
    p_ctx = {m: r for m, r in p_ctx.items() if m not in gone}
    return {
        "p_id": p_id,
        "excluded": [m for m in models if p_id[m] is False or m in gone],
        "unavailable": gone,
        "access": access,
        "paged": paged,
        "unmeasured": [
            # most of the parallel calls never ran: the check saw nothing
            *(["p-bleed"] if faults * 2 > len(statuses) else []),
            *(f"p-id {m}" for m in models if p_id[m] is None and m not in gone),
            *([] if access else ["access check"]),
            *(
                f"{key} {m}"
                for m, result in p_ctx.items()
                for key, value in result.items()
                if value is None and key != "found"
            ),
        ],
        "p_ctx": p_ctx,
        "p_bleed": {
            "calls": len(statuses),
            "models": cycle,
            "substituted": statuses.count("substituted"),
            "other_faults": faults,
        },
    }

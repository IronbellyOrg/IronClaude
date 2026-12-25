"""Size check of the reviewer models, run beside Stage 0. Rules: size-probe-rules.md.

    uv run python <this file> <study root>

Sends one Stage C reviewer prompt of a medium case (about 320,000 tokens by the GPT
count, not a full-size log of 850,000) to each model and writes
``study/size-probe.json`` after each model. Records only: it changes no locked file,
and no scored stage reads it. Run again, it asks only the models still not measured,
one call each.
"""

import json
import re
import secrets
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from superclaude.cli.review.decide.eval import proxy, runner_env
from superclaude.cli.review.handoff.eval import freeze, runner
from superclaude.cli.review.handoff.roles import load_roles

MARKER_BEFORE_END = 20  # lines
ASK = (
    "Before the findings block, write one line that copies, exactly, the line starting "
    "with CHECKPOINT- near the end of frozen.jsonl."
)
USABLE, SLOW, CUT = "usable", "too slow", "input not read whole"
REFUSED, UNMEASURED = "cannot take the input", "not measured"
NO_MARKER = "marker not returned"
FAILED = (SLOW, CUT, REFUSED)
DISTINCT_MIN = 15
CHARS_PER_TOKEN_MAX = 6  # fewer input tokens than this gives: the input was shortened
TOO_BIG = re.compile(
    r"too (long|large)|context (window|length)|maximum context|\b413\b", re.I
)
FAULT = re.compile(
    r"\b(401|403|408|429|5\d\d)\b|rate.?limit|overloaded|authenticat|unauthori[sz]ed"
    r"|ECONN|connection|network",
    re.I,
)


def build_prompt(one, unit, private: Path) -> tuple[str, str, str]:
    """``(prompt, marker, case id)`` for the largest medium case."""
    sizes = {}
    for case in sorted((private / "cases").glob("m[0-9][0-9]")):
        out = unit.folder / case.name / "handoff.md"
        prepared = one._json(
            unit, "prepare", "--log", case / "log.jsonl", "--output", out
        )
        run_dir = Path(prepared["run_dir"])
        sizes[case.name] = (len((run_dir / "frozen.jsonl").read_text("utf-8")), run_dir)
    case_id, (_, run_dir) = max(sizes.items(), key=lambda kv: kv[1][0])
    # a facts-only document of the program: a realistic draft that no model wrote
    state = runner.load(run_dir)
    for step in ("mapping", "assembling"):  # the states from which it may degrade
        runner.transition(state, step)
    runner.save(run_dir, state)
    built = one._json(unit, "fallback", "--run", run_dir, "--for", "document")
    draft = Path(built["path"]).read_text("utf-8")
    brief = (run_dir / "briefs" / "reviewer-brief.md").read_text("utf-8")
    lines = (run_dir / "frozen.jsonl").read_text("utf-8").split("\n")
    marker = f"CHECKPOINT-{secrets.token_hex(4)}"
    lines.insert(len(lines) - MARKER_BEFORE_END, marker)
    prompt = (
        f"{brief}\n\n{ASK}\n\nYour lens: coverage. Review draft-1.md against "
        f"frozen.jsonl. Both follow in full.\n\n## draft-1.md\n\n{draft}\n"
        "## frozen.jsonl\n\n" + "\n".join(lines) + "\n"
    )
    return prompt, marker, case_id


def events(stream: Path) -> list[dict]:
    found = []
    text = stream.read_text("utf-8", "replace") if stream.is_file() else ""
    for line in text.split("\n"):
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict):
            found.append(event)
    return found


def one_try(one, unit, model: str, prompt: str, marker: str) -> dict:
    capture, reply, leaked = one.ask(unit, f"size-{model}", "probe", model, prompt)
    adir = Path(capture.row["evidence_ref"])
    seen = events(adir / "stdout.jsonl")
    result = next((e for e in reversed(seen) if e.get("type") == "result"), {})
    error = bool(result.get("is_error")) or not result
    usage = result.get("usage") if isinstance(result.get("usage"), dict) else {}
    said = None
    if error or not capture.valid or not reply.strip():
        log = adir / "stderr.log"
        tail = log.read_text("utf-8", "replace")[-200:] if log.is_file() else ""
        said = runner.redact_text(
            f"{result.get('api_error_status') or ''} "
            f"{str(result.get('result') or '')[:300]} {tail}".strip(),
            source_label=runner.LABEL,
        ).text
    return {
        "call": capture.row["call_id"],
        "status": capture.row["status"],
        "rules": list(capture.rules),
        "seconds": round(capture.row["seconds"] or 0.0, 1),
        "input_tokens": sum(
            usage.get(key) or 0
            for key in (
                "input_tokens",
                "cache_creation_input_tokens",
                "cache_read_input_tokens",
            )
        )
        or None,
        "marker_found": marker in reply,
        "api_retries": sum(e.get("subtype") == "api_retry" for e in seen),
        "ran": bool(seen) or leaked,
        "error": error,
        "held_by_scanner": leaked,
        "complete": not error and capture.valid and bool(reply.strip()),
        "said": said,  # what the tool said when it gave no complete reply
    }


def ask_model(
    one,
    unit,
    model: str,
    prompt: str,
    marker: str,
    limit: int,
    tries: list,
    calls: int = runner.MAX_TRIES,
) -> str:
    """The outcome for ``model`` after at most ``calls`` calls; each try is added to
    ``tries``."""
    refused = unmarked = 0
    for _ in range(calls):
        got = one_try(one, unit, model, prompt, marker)
        tries.append(got)
        slow = got["seconds"] >= runner_env.CALL_TIMEOUT_S
        if got["held_by_scanner"]:
            return UNMEASURED
        if not got["ran"]:  # no proxy: nothing was asked
            continue
        if another_model_answered(got):
            return UNMEASURED
        if got["complete"]:
            if got["seconds"] > limit:
                if got["api_retries"]:  # waiting on the server is not the model
                    continue
                return SLOW
            if got["marker_found"]:
                return USABLE
            unmarked += 1
            continue
        if slow and not got["api_retries"]:
            return SLOW
        if TOO_BIG.search(got["said"] or ""):
            return REFUSED
        if FAULT.search(got["said"] or "") or got["api_retries"]:
            continue
        refused += 1
    if unmarked:
        seen = max((t["input_tokens"] or 0) for t in tries)
        return CUT if seen < len(prompt) / CHARS_PER_TOKEN_MAX else NO_MARKER
    return REFUSED if refused == runner.MAX_TRIES else UNMEASURED


def another_model_answered(tried: dict) -> bool:
    """A reply came back, but not from the model asked: never a result about it."""
    return tried["status"] == "substituted" and not tried["error"]


def to_ask(results: dict, models: list) -> list:
    """The models with no result that counts. A stored result that rests on another
    model's reply is put back to "not measured" first."""
    for entry in results.values():
        if any(map(another_model_answered, entry["tries"])):
            entry["outcome"] = UNMEASURED
    return [
        m for m in models if results.get(m, {}).get("outcome", UNMEASURED) == UNMEASURED
    ]


def summary(arms: list, panel: list, results: dict) -> dict:
    failed = {m for m, r in results.items() if r["outcome"] in FAILED}
    lost = [a["arm_id"] for a in arms if failed & set(a.get("models", ()))]
    distinct = {a["arm_id"] for a in arms if a.get("kind") == "panel" and a["models"]}
    unclear = sorted(m for m, r in results.items() if r["outcome"] == NO_MARKER)
    return {
        "combinations_not_measured": lost,
        "distinct_left": len(distinct - set(lost)),
        "current_panel_seats_failed": sorted(failed & set(panel)),
        "run_again_for": sorted(
            m for m, r in results.items() if r["outcome"] == UNMEASURED
        ),
        "marker_not_returned": unclear,
        "stop_and_report": len(distinct - set(lost)) < DISTINCT_MIN or bool(unclear),
    }


def main(root: str, client: runner.Client | None = None) -> dict:
    private = Path(root).resolve()
    study_dir = private / "study"
    out = study_dir / "size-probe.json"
    roles = load_roles(freeze.PACKAGE_ROOT / freeze.FROZEN_FILES[freeze.ROLES_ITEM])
    seats = roles.seats
    arms = json.loads((study_dir / "arms.json").read_text("utf-8"))["arms"]
    panel = seats["reviewer_ra"] + seats["reviewer_rb"]
    models = sorted({m for a in arms for m in a.get("models", ())} | set(panel))
    results = json.loads(out.read_text("utf-8"))["models"] if out.exists() else {}
    # a result that counts is never asked again
    todo = to_ask(results, models)
    one = runner.Runner(
        runner.Study(study_dir, private, seats["summarizer"][0], seats["assembler"][0]),
        client or runner.real_client(),
    )
    unit = one.side_unit("size", one.verify())  # the final lock must still hold
    unit.seam = one._seam(unit.folder, {"models": []}, runner_env.InputGuard())
    prompt, marker, case_id = build_prompt(one, unit, private)
    limit = roles.budget.a_review
    body = {
        "case_id": case_id,
        "prompt_chars": len(prompt),
        "limit_s": limit,
        "models": results,
    }

    def run(model: str) -> tuple[str, dict]:
        tries = list(results.get(model, {}).get("tries", ()))
        earlier = len(tries)
        fresh: list = []
        # a model asked a second time gets one call, not three
        calls = 1 if tries else runner.MAX_TRIES
        try:
            outcome = ask_model(one, unit, model, prompt, marker, limit, fresh, calls)
            error = None
        except Exception as exc:  # one model's fault must not lose the others
            outcome = UNMEASURED
            error = runner.redact_text(
                f"{type(exc).__name__}: {exc}"[:300], source_label=runner.LABEL
            ).text
        entry = {"outcome": outcome, "tries": tries[:earlier] + fresh}
        if error:
            entry["error"] = error
        return model, entry

    with ThreadPoolExecutor(proxy.MAX_SLOTS) as pool:
        for done in as_completed([pool.submit(run, m) for m in todo]):
            model, entry = done.result()
            results[model] = entry
            body.update(summary(arms, panel, results))
            runner.atomic_write(out, json.dumps(body, indent=2) + "\n")
    body.update(summary(arms, panel, results))
    return body


if __name__ == "__main__":
    shown = main(sys.argv[1])
    for model, entry in sorted(shown["models"].items()):
        last = entry["tries"][-1] if entry["tries"] else {}
        print(
            f"{model}: {entry['outcome']} ({last.get('seconds')} s, "
            f"{last.get('input_tokens')} input tokens, {len(entry['tries'])} tries)"
        )
    print(
        "combinations left:", shown["distinct_left"], "stop:", shown["stop_and_report"]
    )
    print("run again for:", shown["run_again_for"] or "none")

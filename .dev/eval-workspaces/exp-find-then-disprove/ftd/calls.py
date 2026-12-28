"""One model call of one step of one repeat (SPEC.md FR-26, FR-38).

`run_call` runs one unit through the runner's `Supervisor`, whose retries are the only retries.
The proxy-log reader, the model-name comparison and the time limit come from `evidence`. Each
attempt's folder is read back into the call entry of a repeat row (`_CALL` of `ftd/formats.py`).
"""

import json
import re
import tempfile
from dataclasses import replace
from pathlib import Path
from typing import NamedTuple

from superclaude.cli.review.decide.eval import evidence
from superclaude.cli.review.decide.eval.runner_env import RunnerError
from superclaude.cli.review.decide.eval.runner_supervisor import (
    MAX_ATTEMPTS,
    Unit,
    UnitKey,
)

# the counters of a `result` event's usage, by their name in a call entry
_COUNTERS = {
    "input": "input_tokens",
    "cache_read": "cache_read_input_tokens",
    "cache_write": "cache_creation_input_tokens",
    "output": "output_tokens",
}


def _json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _stream_path(folder):
    """The stream of an attempt; a stopped call leaves it under its partial name."""
    path = folder / "stdout.jsonl"
    return path if path.exists() else folder / "stdout.jsonl.part"


def _events(folder):
    try:
        lines = _stream_path(folder).read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return
    for line in lines:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict):
            yield event


def _counted(events):
    """The four counters (null when unknown, never 0 for it) and the reply's message identifier."""
    usage, reply_id = {}, None
    for event in events:
        message = event.get("message")
        if event.get("type") == "assistant" and isinstance(message, dict) and isinstance(message.get("id"), str):
            reply_id = message["id"]
        if event.get("type") == "result" and isinstance(event.get("usage"), dict):
            usage = event["usage"]
    found = {name: usage.get(key) for name, key in _COUNTERS.items()}
    return {name: value if type(value) is int and value >= 0 else None for name, value in found.items()}, reply_id


def _timed_out(returncode, seconds):
    return returncode == 124 or (seconds is not None and seconds >= evidence.TIMEOUT_S)


def attempt_entry(folder, step, ask, model):
    """The call entry of one attempt folder, `eval/attempt-<n>/` of a unit."""
    folder = Path(folder)
    record = _json(folder / "complete.json") or {}  # a stopped attempt has none
    seconds = record.get("seconds")
    lines, _ = evidence.read_log(folder / "proxy.log")  # the only proof of which model served
    differing = [name for name in lines if not evidence.same_model(model, name)]
    tokens, reply_id = _counted(_events(folder))
    entry = {
        "step": step,
        "ask": ask,
        "attempt": int(folder.name.rsplit("-", 1)[1]),
        "timed_out": _timed_out(record.get("returncode"), seconds),
        "requested_model": model,
        "served_model": (differing[0] if differing else model) if lines else None,
        "tokens": tokens,
        "seconds": seconds,
        "reply_id": reply_id,
    }
    # the row check takes no blank text: a served name or an identifier with nothing in it is unknown
    for key in ("served_model", "reply_id"):
        entry[key] = entry[key] if (entry[key] or "").strip() else None
    return entry


def call_deps(deps):
    """`deps` of a `Supervisor` with the two rules of this study wrapped around capture and proxy."""

    def capture(models_path, **kwargs):
        cap = deps.capture(models_path, **kwargs)
        if _timed_out(kwargs["returncode"], kwargs["seconds"]):  # judged first: never retried
            return replace(cap, valid=False, retryable=False)
        stream = Path(kwargs["stream_path"])
        if evidence.read_stream_file(stream).reply is None or None not in _counted(_events(stream.parent))[0].values():
            return cap
        return replace(
            cap, valid=False, retryable=True, rules=[*cap.rules, "P5"], reasons=[*cap.reasons, "P5: a counter is missing"]
        )

    def proxy_start(slot, **kwargs):
        # an empty cache folder: the proxy then loads the model list of the repository, not a downloaded one
        # shortcut: the folder stays in the temporary directory; remove it if a study leaves too many
        return deps.proxy_start(slot, **kwargs, env={"XDG_CACHE_HOME": tempfile.mkdtemp(prefix="ftd-cache-")})

    return replace(deps, capture=capture, proxy_start=proxy_start)


class CallResult(NamedTuple):
    reply: str | None
    valid: bool
    calls: list  # one call entry per attempt folder, in order
    reason: str | None  # of the last attempt, when invalid


def _attempts(unit):
    return sorted(unit.eval_dir.glob("attempt-*"), key=lambda folder: int(folder.name.rsplit("-", 1)[1]))


def _reply_arrived(folder):
    """The supervisor's own test for a stopped attempt."""
    part = folder / "stdout.jsonl.part"
    return (folder / "stdout.jsonl").exists() or (part.is_file() and part.stat().st_size > 0)


def _settle(supervisor, unit):
    """Close a unit whose last attempt is final but that was stopped before its completion record.

    `run_unit` does this itself unless an earlier attempt was stopped with no reply: it then
    launches a further call over the finished one.
    """
    folders = _attempts(unit)
    if unit.completion.is_file() or not folders or not (folders[-1] / "complete.json").is_file():
        return
    stopped = [folder for folder in folders if not (folder / "complete.json").is_file()]
    if not stopped or any(map(_reply_arrived, stopped)):
        return
    record = supervisor._verified(folders[-1] / "complete.json", unit)
    if record["valid"] or not record["retryable"] or record["attempt"] >= MAX_ATTEMPTS:
        supervisor._check_inputs(unit)
        for folder in stopped:
            supervisor.set_state(unit.key, int(folder.name.rsplit("-", 1)[1]), "interrupted")
        supervisor._finalize(unit, record)


def _no_reply_reason(folder):
    """Why no reply was finished, from the texts of the stream and of `stderr.log`."""
    texts = [str(event.get("result")) for event in _events(folder) if event.get("type") == "result"]
    try:
        texts.append((folder / "stderr.log").read_text(encoding="utf-8", errors="replace"))
    except OSError:
        pass
    text = "\n".join(texts)
    if "gateway unreachable" in text or "Connection error" in text:
        return "connection_fault"
    if re.search(r"\b429\b", text):
        return "rate_limit"
    return "gateway_error" if re.search(r"\b50[0234]\b", text) else "error_no_reply"


def _reason(outcome, folder, entry):
    """The reason of an invalid unit, judged from its last attempt; the first that holds."""
    if entry["timed_out"]:
        return "time_limit"
    if outcome.state == "interrupted":  # stopped by hand or killed: a request may have been sent
        return "reply_not_recorded"
    rules = outcome.record["rules"]
    if rules == ["PROXY"]:
        return "proxy_not_started"
    if evidence.read_stream_file(folder / "stdout.jsonl").reply is None:
        return _no_reply_reason(folder)
    served = entry["served_model"]
    if served is not None and not evidence.same_model(entry["requested_model"], served):
        return "other_model"
    if set(rules) - {"I8", "P5"}:
        return "model_not_proven"
    return "error_exit" if "I8" in rules else "missing_counter"


def _set_aside(supervisor, key, folder):
    """Rename the folder of an attempt whose program never started, so the next run launches it again.

    Without this the supervisor reads the empty `stdout.jsonl` as a reply that arrived. The attempt
    stays when a reply byte or a request line shows that the program may have sent something.
    """
    stream = folder / "stdout.jsonl"
    if not stream.is_file() or stream.stat().st_size or evidence.read_log(folder / "proxy.log") != ([], 0):
        return
    free = 1
    while (folder.parent / f"not-started-{free}").exists():
        free += 1
    # no call was made: the run state must not keep one, or the lost-calls guard looks for its folder
    supervisor.set_state(key, int(folder.name.rpartition("-")[2]), "pending")
    folder.rename(folder.parent / f"not-started-{free}")


def run_call(supervisor, *, private, case, arm, repeat, step, ask, prompt, model, effort):
    """Run one step's ask as one unit under `private` and return every attempt it took."""
    # the supervisor reads a saved prompt back with these endings converted, and then refuses the step
    prompt = prompt.replace("\r\n", "\n").replace("\r", "\n")
    base = Path(private) / "runs" / arm / case / f"r{repeat}" / f"{step}-{ask}"
    unit = Unit(
        key=UnitKey(arm, case, repeat, f"{step}-{ask}"),
        role="seat",
        config=f"ftd-{arm}",
        arm_kind="review",
        model=model,
        launch=model,
        effort=effort,
        prompt=prompt,
        run_id=supervisor.study_id,
        base=base,
        eval_dir=base / "eval",
        models_path=Path(private) / "models.jsonl",
        completion=base / "eval" / "complete.json",
        inputs={},
        finish=lambda *args: {},
    )
    outcome = None
    try:
        _settle(supervisor, unit)
        outcome = supervisor.run_unit(unit)
    except RunnerError as exc:
        if exc.code != "E-LAUNCH":
            raise
    folders = _attempts(unit)
    entries = [attempt_entry(folder, step, ask, model) for folder in folders]
    if outcome is None:
        if folders:
            _set_aside(supervisor, unit.key, folders[-1])  # after its entry was read
        return CallResult(None, False, entries, "program_not_started")
    reason = None if outcome.valid else _reason(outcome, folders[-1], entries[-1])
    return CallResult(outcome.reply, outcome.valid, entries, reason)


# every reason word of a failed step, with its class: a fault of the arm itself (own) or from outside it
REASONS = {
    "time_limit": "own",
    "program_not_started": "outside",
    "proxy_not_started": "outside",
    "reply_not_recorded": "outside",
    "connection_fault": "outside",
    "rate_limit": "outside",
    "gateway_error": "outside",
    "error_no_reply": "outside",
    "other_model": "outside",
    "model_not_proven": "outside",
    "error_exit": "outside",
    "missing_counter": "outside",
    "repeated_id": "outside",
    "unparseable": "own",
}


class StepResult(NamedTuple):
    parsed: object  # the reader's result, None when the step failed
    calls: list  # the call entries of every ask and attempt
    failure: str | None  # "outside" or "own"
    reason: str | None  # a word of REASONS


def _failed(entries, reason):
    return StepResult(None, entries, REASONS[reason], reason)


def run_step(supervisor, *, reader, seen, **call):
    """Run one step: ask 1, and ask 2 with the same prompt when `reader` cannot read the reply.

    `seen` holds the reply identifiers of the calls made before this step, never this step's own.
    `call` is what `run_call` takes, without `ask`.
    """
    entries, known = [], set(seen)
    for ask in (1, 2):
        found = run_call(supervisor, ask=ask, **call)
        entries += found.calls
        if not found.valid:
            return _failed(entries, found.reason)
        *discarded, used = found.calls
        known |= {entry["reply_id"] for entry in discarded}
        if used["reply_id"] is not None and used["reply_id"] in known:
            return _failed(entries, "repeated_id")
        parsed = reader(found.reply)
        if parsed.error is None:
            return StepResult(parsed, entries, None, None)
        known.add(used["reply_id"])
    return _failed(entries, "unparseable")

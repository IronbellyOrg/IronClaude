"""Case schemas, the public loader, the request builder and `build-case` (CORE layer).

Requirements: section 4.4 (case, key and request files), FR-A-027, FR-A-028
(holdback by construction), FR-A-029 and FR-A-038 (context rules), FR-A-034
(loader hygiene), FR-A-035 (private root), RV-2, RV-3.

Holdback by construction. Two registries below name functions by their dotted path:

- `MODEL_INPUT_PATH`: functions on the model-input path (the request builder, the
  runner call path, the judge-input builder, the seat and chair prompt builders). They
  may only load cases through `load_public` and never open a path under `keys/`.
- `KEY_OPENERS`: the only functions allowed to open `keys/`.

A later task that adds a model-input function (or a key opener) appends its dotted
name to the matching tuple; `tests/review/decide/eval/test_cases.py` reads both tuples,
checks that every name resolves, that no model-input function reaches a key opener
through the call graph of its own module, and that a patched `open` sees no `keys/`
path when the loader and the request builder run.

Git is reached only through `_proc.run_readonly` (read-only subcommands).
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.eval import _proc

CASE_SCHEMA = "decide-eval-case/1"
KEY_SCHEMA = "decide-eval-key/1"
KEYS_DIRNAME = "keys"
DEFAULT_BRANCH = "origin/integration"
TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

_PKG = "superclaude.cli.review.decide.eval"
# Functions on the model-input path. Append the dotted name of each new one.
MODEL_INPUT_PATH: tuple[str, ...] = (
    f"{_PKG}.cases.load_public",
    f"{_PKG}.cases.load_public_dir",
    f"{_PKG}.cases.build_request",
    f"{_PKG}.cases.render_context",
    f"{_PKG}.judge.build_judge_prompt",
    f"{_PKG}.judge.build_pair_prompts",
    f"{_PKG}.judge.build_chair_prompt",
    f"{_PKG}.runner.build_v0_prompt",
    f"{_PKG}.runner.build_chair_call_prompt",
    f"{_PKG}.runner.build_call_request",
    f"{_PKG}.runner_judge.judge_units",
    f"{_PKG}.runner_judge.build_probe_prompt",
    f"{_PKG}.case_audit.leak_reader_prompt",
    f"{_PKG}.case_audit.leak_reader_unit",
)
# The only functions that may open `keys/`. Append the dotted name of each new one.
KEY_OPENERS: tuple[str, ...] = (
    f"{_PKG}.cases.load_key",
    f"{_PKG}.cases.build_case",
    f"{_PKG}.leak.load_study_keys",
    f"{_PKG}.leak.read_build",
    f"{_PKG}.leak.read_later_text",
    f"{_PKG}.leak.check_case",
    f"{_PKG}.leak.audit_study",
    f"{_PKG}.leak.guard_staged",
    f"{_PKG}.score.load_inputs",
    f"{_PKG}.score.score_study",
    f"{_PKG}.freeze.freeze_study",
    f"{_PKG}.freeze.verify_study",
    f"{_PKG}.freeze.collect_case_items",
    f"{_PKG}.freeze._hmac_file",
    f"{_PKG}.runner_judge.build_pair_list",
    f"{_PKG}.case_audit.read_key",
    f"{_PKG}.case_audit.mapping_unit",
    f"{_PKG}.case_audit.case_verdict",
    f"{_PKG}.case_audit.drop_case",
)

DOMAINS = ("models", "process", "release", "tooling", "orchestration", "other")
EXCERPT_KINDS = ("file", "issue", "comment", "transcript-excerpt")
_DECISION_KEYS = frozenset(
    {"id", "title", "question", "options", "source_refs", "context"}
)
_UTC_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")
_HEX64_RE = re.compile(r"[0-9a-f]{64}")
_EXCERPT_ID_RE = re.compile(r"x[0-9]{2}")
_CASE_ID_RE = re.compile(r"c(?:0[1-9]|[12][0-9]|30)")
_OPTION_ID_RE = re.compile(r"o[1-9][0-9]*")
_WEEK_RE = re.compile(r"\d{4}-W\d{2}")
# FR-A-027: whole lines of agent-written text that state a recommendation are removed.
_RECOMMEND_RE = re.compile(
    r"(?i)\b(?:recommend(?:s|ed|ing|ation|ations)?|my (?:pick|choice)"
    r"|i(?:'d| would) (?:pick|choose|go with)|suggest(?:s|ed|ing)?)\b"
)
_RECOMMENDED_TAG_RE = re.compile(r"(?i)\s*\(recommended\)")
# FR-A-022: a hit fails the build.
_SECRET_RES = (
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"(?i)\b(?:api[_-]?key|secret|password|token)\b\s*[:=]\s*['\"]?[A-Za-z0-9/+_-]{16,}"),
    re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\."),
)


class CaseError(Exception):
    """A case, key or build problem; `code` is the label printed on exit 1."""

    def __init__(self, message: str, code: str = "E-CASE") -> None:
        super().__init__(message)
        self.code = code


# ---------------------------------------------------------------- strict JSON, times


def loads_strict(text: str) -> Any:
    """Parse JSON and reject a duplicate key anywhere (FR-A-034)."""
    try:
        return json.loads(text, object_pairs_hook=contract.no_duplicate_keys)
    except json.JSONDecodeError as exc:
        raise CaseError(f"invalid JSON: {exc}", "E-SCHEMA") from exc
    except ValueError as exc:
        why = str(exc).replace("duplicate key", "duplicate JSON key", 1)
        raise CaseError(why, "E-SCHEMA") from exc


def is_utc(value: Any) -> bool:
    """True for `YYYY-MM-DDTHH:MM:SSZ` only: a time without the Z is rejected."""
    if not (isinstance(value, str) and _UTC_RE.fullmatch(value)):
        return False
    try:
        datetime.strptime(value, TIME_FORMAT)
    except ValueError:
        return False
    return True


def parse_utc(value: str) -> datetime:
    return datetime.strptime(value, TIME_FORMAT).replace(tzinfo=timezone.utc)


def format_utc(moment: datetime) -> str:
    return moment.astimezone(timezone.utc).strftime(TIME_FORMAT)


def parse_iso(value: Any) -> datetime:
    """A transcript or issue time (offset or Z, optional fraction) as aware UTC."""
    if not isinstance(value, str):
        raise CaseError(f"time is not a string: {value!r}", "E-SPEC")
    try:
        moment = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise CaseError(f"bad time {value!r}", "E-SPEC") from exc
    if moment.tzinfo is None:
        raise CaseError(f"time without a zone: {value!r}", "E-SPEC")
    return moment.astimezone(timezone.utc)


# ---------------------------------------------------------------- schema checks


def _is_text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_public(obj: Any) -> list[str]:
    """Problems with a decide-eval-case/1 object (structure only; empty when valid)."""
    if not isinstance(obj, dict):
        return ["case is not a JSON object"]
    problems: list[str] = []
    if obj.get("schema") != CASE_SCHEMA:
        problems.append(f"schema must be {CASE_SCHEMA!r}")
    case_id = obj.get("case_id")
    if not (isinstance(case_id, str) and _CASE_ID_RE.fullmatch(case_id)):
        problems.append("case_id must be c01 to c30")
    cutoff = obj.get("cutoff_at")
    if not is_utc(cutoff):
        problems.append("cutoff_at must be a UTC time ending in Z")
    problems += _strata_problems(obj.get("strata"))
    problems += _decision_problems(obj.get("decision"))
    problems += _excerpt_problems(obj.get("excerpts"), cutoff)
    if obj.get("recommendation_stripped") is not True:
        problems.append("recommendation_stripped must be true")
    return problems


def _strata_problems(strata: Any) -> list[str]:
    if not isinstance(strata, dict):
        return ["strata must be an object"]
    problems = []
    count = strata.get("option_count")
    if not (isinstance(count, int) and not isinstance(count, bool) and count >= 2):
        problems.append("strata.option_count must be an integer of at least 2")
    for name in ("binary", "override"):
        if not isinstance(strata.get(name), bool):
            problems.append(f"strata.{name} must be a boolean")
    if strata.get("domain") not in DOMAINS:
        problems.append(f"strata.domain must be one of {', '.join(DOMAINS)}")
    week = strata.get("week")
    if not (isinstance(week, str) and _WEEK_RE.fullmatch(week)):
        problems.append("strata.week must look like 2026-W48")
    return problems


def _decision_problems(decision: Any) -> list[str]:
    if not isinstance(decision, dict):
        return ["decision must be an object"]
    problems = [
        f"decision has an unknown key: {k}" for k in sorted(set(decision) - _DECISION_KEYS)
    ]
    for key in ("id", "title", "question", "context"):
        if not isinstance(decision.get(key), str):
            problems.append(f"decision.{key} must be a string")
    if not _is_text(decision.get("id")):
        problems.append("decision.id must be non-empty")
    refs = decision.get("source_refs")
    if not (isinstance(refs, list) and all(isinstance(r, str) for r in refs)):
        problems.append("decision.source_refs must be a list of strings")
    options = decision.get("options")
    if not isinstance(options, list) or len(options) < 2:
        problems.append("decision.options must list at least 2 options")
    else:
        ids = [o.get("id") if isinstance(o, dict) else None for o in options]
        if ids != [f"o{i}" for i in range(1, len(options) + 1)]:
            problems.append("decision.options ids must be o1..oN in the order asked")
        if not all(isinstance(o, dict) and _is_text(o.get("text")) for o in options):
            problems.append("every option needs a non-empty text")
    return problems


def _excerpt_problems(excerpts: Any, cutoff: Any) -> list[str]:
    if not isinstance(excerpts, list):
        return ["excerpts must be a list"]
    problems: list[str] = []
    seen: set[str] = set()
    for i, ex in enumerate(excerpts):
        where = f"excerpts[{i}]"
        if not isinstance(ex, dict):
            problems.append(f"{where} is not an object")
            continue
        ex_id = ex.get("id")
        if not (isinstance(ex_id, str) and _EXCERPT_ID_RE.fullmatch(ex_id)):
            problems.append(f"{where}: id must look like x01")
        elif ex_id in seen:
            problems.append(f"{where}: duplicate excerpt id {ex_id}")
        else:
            seen.add(ex_id)
        if ex.get("kind") not in EXCERPT_KINDS:
            problems.append(f"{where}: kind must be one of {', '.join(EXCERPT_KINDS)}")
        if not _is_text(ex.get("origin_ref")):
            problems.append(f"{where}: origin_ref must be a non-empty string")
        at = ex.get("source_at")
        if not is_utc(at):
            problems.append(f"{where}: source_at must be a UTC time ending in Z")
        elif is_utc(cutoff) and at > cutoff:
            problems.append(f"{where}: source_at is later than cutoff_at")
        text_file = ex.get("text_file")
        if not (isinstance(text_file, str) and os.path.isabs(text_file)):
            problems.append(f"{where}: text_file must be an absolute path")
        digest = ex.get("sha256")
        if not (isinstance(digest, str) and _HEX64_RE.fullmatch(digest)):
            problems.append(f"{where}: sha256 must be 64 lowercase hex characters")
    return problems


def validate_key(obj: Any) -> list[str]:
    """Problems with a decide-eval-key/1 object (empty when valid)."""
    if not isinstance(obj, dict):
        return ["key is not a JSON object"]
    problems: list[str] = []
    if obj.get("schema") != KEY_SCHEMA:
        problems.append(f"schema must be {KEY_SCHEMA!r}")
    if not (isinstance(obj.get("case_id"), str) and _CASE_ID_RE.fullmatch(obj["case_id"])):
        problems.append("case_id must be c01 to c30")
    if not (
        isinstance(obj.get("human_option_id"), str)
        and _OPTION_ID_RE.fullmatch(obj["human_option_id"])
    ):
        problems.append("human_option_id must look like o2")
    if not _is_text(obj.get("owner_words")):
        problems.append("owner_words must be a non-empty string")
    if "selection_label" in obj and not (
        _is_text(obj["selection_label"])
        and _is_text(obj.get("owner_words"))
        and obj["owner_words"].startswith(obj["selection_label"])
    ):
        problems.append("selection_label must be a non-empty start of owner_words")
    ref = obj.get("owner_words_ref")
    if not (
        isinstance(ref, dict)
        and ref.get("kind") in ("transcript", "comment")
        and _is_text(ref.get("ref"))
        and is_utc(ref.get("at"))
    ):
        problems.append("owner_words_ref needs kind transcript|comment, ref and a UTC at")
    rec = obj.get("agent_recommended_option_id")
    if not (rec is None or (isinstance(rec, str) and _OPTION_ID_RE.fullmatch(rec))):
        problems.append("agent_recommended_option_id must be an option id or null")
    if not isinstance(obj.get("had_recommendation"), bool):
        problems.append("had_recommendation must be a boolean")
    elif obj["had_recommendation"] != (rec is not None):
        problems.append("had_recommendation disagrees with agent_recommended_option_id")
    if not isinstance(obj.get("later_reversed"), bool):
        problems.append("later_reversed must be a boolean")
    later = obj.get("later_answer_ref")
    if not (later is None or _is_text(later)):
        problems.append("later_answer_ref must be a string or null")
    return problems


# ---------------------------------------------------------------- loaders


def _check_not_keys(path: str | os.PathLike[str], what: str) -> None:
    parts = os.path.realpath(os.fspath(path)).split(os.sep)
    if KEYS_DIRNAME in parts:
        raise CaseError(f"{what} is under the key folder: {path}", "E-KEYS-PATH")


def render_context(excerpts: list[dict[str, Any]]) -> str:
    """The decision `context`: each excerpt in list order, prefixed with id and UTC time."""
    return "\n\n".join(f"[{e['id']} {e['source_at']}]\n{e['text']}" for e in excerpts)


def load_public(path: str | os.PathLike[str]) -> dict[str, Any]:
    """Load one public case file; never opens the key folder (FR-A-028 b).

    Checks the schema (FR-A-034), reads every excerpt text, verifies its sha256 and that
    the decision `context` is exactly `render_context(excerpts)`, and returns the case
    with a `text` entry added to each excerpt (in memory only).
    """
    _check_not_keys(path, "public case file")
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise CaseError(f"cannot read case file {path}: {exc}", "E-SCHEMA") from exc
    case = loads_strict(text)
    problems = validate_public(case)
    if problems:
        raise CaseError(f"{path}: " + "; ".join(problems), "E-SCHEMA")
    for ex in case["excerpts"]:
        ex["text"] = _read_excerpt(ex)
    if case["decision"]["context"] != render_context(case["excerpts"]):
        raise CaseError(
            f"{path}: decision.context is not the excerpts in order", "E-SCHEMA"
        )
    return case


def _read_excerpt(ex: dict[str, Any]) -> str:
    _check_not_keys(ex["text_file"], "excerpt file")
    try:
        raw = Path(ex["text_file"]).read_bytes()
    except OSError as exc:
        raise CaseError(f"cannot read excerpt {ex['id']}: {exc}", "E-SCHEMA") from exc
    if hashlib.sha256(raw).hexdigest() != ex["sha256"]:
        raise CaseError(f"excerpt {ex['id']} does not match its sha256", "E-SCHEMA")
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise CaseError(f"excerpt {ex['id']} is not UTF-8", "E-SCHEMA") from exc


def load_public_dir(folder: str | os.PathLike[str]) -> list[dict[str, Any]]:
    """Load every `<case_id>.public.json` in a folder; reject duplicate or colliding ids."""
    _check_not_keys(folder, "case folder")
    cases: list[dict[str, Any]] = []
    seen: dict[str, str] = {}
    texts: dict[str, str] = {}
    for path in sorted(Path(folder).glob("*.public.json")):
        case = load_public(path)
        case_id = case["case_id"]
        stem = path.name[: -len(".public.json")]
        if stem != case_id:
            raise CaseError(f"{path.name} holds case_id {case_id}: ids collide", "E-SCHEMA")
        if case_id.lower() in seen:
            raise CaseError(f"duplicate case id {case_id}", "E-SCHEMA")
        seen[case_id.lower()] = path.name
        for ex in case["excerpts"]:
            if ex["text_file"] in texts:
                raise CaseError(
                    f"{case_id} and {texts[ex['text_file']]} share {ex['text_file']}",
                    "E-SCHEMA",
                )
            texts[ex["text_file"]] = case_id
        cases.append(case)
    return cases


def typed_words(key: dict[str, Any]) -> str:
    """The owner words the owner typed: all of `owner_words`, or for a clicked answer
    (`selection_label` set) only what follows the option's label. The leak checks and the
    audit search for these, so a pure click has nothing to match (the issue 917 ruling)."""
    label = key.get("selection_label")
    return key["owner_words"][len(label) :].strip() if label else key["owner_words"]


def load_key(path: str | os.PathLike[str]) -> dict[str, Any]:
    """Load one key file. Key opener: never call this from the model-input path."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise CaseError(f"cannot read key file {path}: {exc}", "E-SCHEMA") from exc
    key = loads_strict(text)
    problems = validate_key(key)
    if problems:
        raise CaseError(f"{path}: " + "; ".join(problems), "E-SCHEMA")
    return key


def build_request(
    public: dict[str, Any], *, config: str, output_dir: str | os.PathLike[str]
) -> dict[str, Any]:
    """The prebuilt contract-valid decide-request/1 of one case (one decision).

    `config` has no default: an arm never relies on one (contract section 2). The runner
    replaces `run_id` and `output_dir` per call. Built only from the public case.
    """
    if not (isinstance(config, str) and config):
        raise CaseError("config must be set explicitly", "E-SPEC")
    stamp = public["cutoff_at"].replace("-", "").replace(":", "")
    request = {
        "schema": contract.SCHEMAS["request"],
        "run_id": f"{stamp}-{public['case_id']}",
        "output_dir": os.fspath(output_dir),
        "repo": contract.REPO,
        "decisions": [copy.deepcopy(public["decision"])],
        "config": config,
        "origin": {"kind": "eval"},
    }
    problems = contract.validate_request(request)
    if problems:
        raise CaseError("prebuilt request is not valid: " + "; ".join(problems), "E-SCHEMA")
    return request


# ---------------------------------------------------------------- build-case: helpers


def assert_outside_git(path: str | os.PathLike[str]) -> None:
    """FR-A-035: refuse a folder that is, or sits inside, a git checkout."""
    here = Path(os.path.realpath(os.fspath(path)))
    for folder in (here, *here.parents):
        if (folder / ".git").exists():
            raise CaseError(
                f"{path} is inside a git checkout ({folder})", "E-PRIVATE-ROOT"
            )


def data_root() -> Path:
    """The private data root: outside every checkout, shared by studies, dev/ and probes/."""
    return Path.home() / ".local" / "share" / "superclaude" / "decide-eval"


def strip_recommendation(text: str) -> str:
    """Drop every line that states a recommendation and any `(Recommended)` tag."""
    lines = [ln for ln in text.splitlines() if not _RECOMMEND_RE.search(ln)]
    return _RECOMMENDED_TAG_RE.sub("", "\n".join(lines)).strip()


_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.?!;])(\s+)")


def strip_question(text: str) -> str:
    """The case question: `strip_recommendation`, and only when that leaves nothing, drop sentences.

    A question written as one long line loses all of it to the line-level strip, so the
    fallback removes just the sentences that state a recommendation and keeps the rest.
    """
    stripped = strip_recommendation(text)
    if stripped or not text.strip():
        return stripped
    lines: list[str] = []
    for ln in text.splitlines():
        parts = _SENTENCE_SPLIT_RE.split(ln)  # sentence, spacing, sentence, ...
        sents, seps = parts[0::2], parts[1::2]
        kept = [i for i, s in enumerate(sents) if not _RECOMMEND_RE.search(s)]
        if not kept:
            continue
        lines.append(
            "".join(
                sents[i] + (seps[i] if j < len(kept) - 1 else "") for j, i in enumerate(kept)
            )
        )
    return _RECOMMENDED_TAG_RE.sub("", "\n".join(lines)).strip()


def _strip_excerpt(text: str) -> str:
    """`strip_recommendation`, but a text with no recommendation keeps its exact bytes."""
    stripped = strip_recommendation(text)
    return text if stripped == text.strip() else stripped


def secret_hit(text: str) -> bool:
    return any(rx.search(text) for rx in _SECRET_RES)


def _six_word_overlap(text: str, quote: str) -> bool:
    words = re.findall(r"\w+", text.lower())
    seen = {tuple(words[i : i + 6]) for i in range(len(words) - 5)}
    qw = re.findall(r"\w+", quote.lower())
    return any(tuple(qw[i : i + 6]) in seen for i in range(len(qw) - 5))


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_transcript(path: str | os.PathLike[str]) -> dict[int, dict[str, Any]]:
    """Session JSONL as {1-based line number: entry}; lines that are not objects are skipped."""
    entries: dict[int, dict[str, Any]] = {}
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise CaseError(f"cannot read transcript {path}: {exc}", "E-SPEC") from exc
    for number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(entry, dict):
            entries[number] = entry
    return entries


def as_dict(value: Any) -> dict[str, Any]:
    return value if isinstance(value, dict) else {}


def as_list(value: Any) -> list[Any]:
    return value if isinstance(value, list) else []


def content_blocks(entry: dict[str, Any]) -> list[Any]:
    content = as_dict(entry.get("message")).get("content")
    if isinstance(content, str):
        return [{"type": "text", "text": content}]
    return content if isinstance(content, list) else []


def entry_text(entry: dict[str, Any]) -> str:
    texts = [
        b["text"]
        for b in content_blocks(entry)
        if isinstance(b, dict) and b.get("type") == "text" and isinstance(b.get("text"), str)
    ]
    return "\n\n".join(t for t in texts if t.strip())


def entry_role(entry: dict[str, Any]) -> str:
    return str(as_dict(entry.get("message")).get("role") or entry.get("type") or "")


def is_owner_turn(entry: dict[str, Any]) -> bool:
    """An owner-typed turn: a user entry with text of its own (not a tool result or meta)."""
    return (
        entry_role(entry) == "user" and not entry.get("isMeta") and bool(entry_text(entry))
    )


# A clicked answer to an AskUserQuestion call. These three live here (harvest imports
# them from here) because `build_case` reads clicked answers the way harvest does.
DECISION_RE = re.compile(r"(?m)^[ \t>*_-]*DECISION NEEDED:")
PAIR_RE = re.compile(r'"([^"]+)"="([^"]*)"')


def result_text(block: dict[str, Any]) -> str:
    content = block.get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(
            b["text"]
            for b in content
            if isinstance(b, dict)
            and b.get("type") == "text"
            and isinstance(b.get("text"), str)
        )
    return ""


def _selection_answer(
    ask_entry: dict[str, Any], answer_entry: dict[str, Any], index: int
) -> tuple[str, str, bool] | None:
    """(label, typed note, label is an option) of a clicked answer, or None when the answer
    entry holds no tool result for a question call of the ask entry.

    `index` counts the asks of the ask entry as harvest does: a DECISION NEEDED text first
    (when there is one), then every AskUserQuestion question in order. The label is the
    answer paired with that question's text; no pair is `E-SPEC`. A label that is not one of
    the question's option labels is the owner's own "Other" text, so the third item is False.
    """
    asks: list[tuple[Any, dict[str, Any]]] = [(None, {})] if DECISION_RE.search(entry_text(ask_entry)) else []
    for block in content_blocks(ask_entry):
        if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == "AskUserQuestion":
            tool_id = block.get("id") if isinstance(block.get("id"), str) else None
            questions = as_list(as_dict(block.get("input")).get("questions"))
            asks += [(tool_id, q) for q in questions if isinstance(q, dict)]
    ids = {tool_id for tool_id, _ in asks if tool_id}
    results = {
        b.get("tool_use_id"): b
        for b in content_blocks(answer_entry)
        if isinstance(b, dict)
        and b.get("type") == "tool_result"
        and isinstance(b.get("tool_use_id"), str)
        and b["tool_use_id"] in ids
    }
    if not results:
        return None
    if not 0 <= index < len(asks) or asks[index][0] not in results:
        raise CaseError("spec: ask_index names no question that the answer clicked", "E-SPEC")
    tool_id, question = asks[index]
    label = dict(PAIR_RE.findall(result_text(results[tool_id]))).get(str(question.get("question", "")), "")
    if not label:
        raise CaseError("spec: the answer has no pair for the question at ask_index", "E-SPEC")
    options = [
        _RECOMMENDED_TAG_RE.sub("", str(o.get("label", ""))).strip()
        for o in as_list(question.get("options"))
        if isinstance(o, dict)
    ]
    label = _RECOMMENDED_TAG_RE.sub("", label).strip()  # the tag is the agent's, not the owner's
    return label, entry_text(answer_entry), label in options


def _agent_blob(entry: dict[str, Any]) -> str:
    """Assistant text plus tool-call inputs, searched for a standing-rule use."""
    parts = [entry_text(entry)]
    for b in content_blocks(entry):
        if isinstance(b, dict) and b.get("type") == "tool_use":
            parts.append(json.dumps(b.get("input", {}), sort_keys=True))
    return "\n".join(parts)


def _git(repo: str, *args: str) -> str:
    result = _proc.run_readonly(["git", *args], cwd=repo)
    if result.returncode != 0:
        raise CaseError(f"git {args[0]} failed: {result.stderr.strip()[:200]}", "E-GIT")
    return result.stdout


def snapshot_commit(
    repo: str, cutoff_at: str, cutoff: datetime, *, branch: str, commit: str | None
) -> tuple[str, datetime]:
    """FR-A-029: the last `branch` commit before the cutoff, or the named commit."""
    for ref in (branch, commit or ""):
        if ref.startswith("-"):
            raise CaseError(f"refusing a ref that looks like an option: {ref}", "E-SPEC")
    if commit:
        sha = _git(repo, "rev-parse", "--verify", f"{commit}^{{commit}}").strip()
    else:
        sha = _git(repo, "rev-list", "-1", f"--before={cutoff_at}", branch).strip()
    if not sha:
        raise CaseError(f"no commit of {branch} before {cutoff_at}", "E-GIT")
    when = datetime.fromtimestamp(
        int(_git(repo, "log", "-1", "--format=%ct", sha).strip()), tz=timezone.utc
    )
    if when >= cutoff:
        raise CaseError(f"snapshot commit {sha[:12]} is not before the cutoff", "E-LEAK")
    return sha, when


def _git_file(repo: str, sha: str, path: str) -> str:
    if os.path.isabs(path) or ".." in Path(path).parts:
        raise CaseError(f"repository path must be relative and inside it: {path}", "E-SPEC")
    try:
        return _git(repo, "show", f"{sha}:{path}")
    except UnicodeDecodeError as exc:
        raise CaseError(f"{path} is not UTF-8 text", "E-GIT") from exc


# ---------------------------------------------------------------- build-case


def _require(spec: dict[str, Any], key: str, kind: type | tuple[type, ...]) -> Any:
    value = spec.get(key)
    if not isinstance(value, kind) or isinstance(value, bool) and kind is not bool:
        raise CaseError(f"spec: {key} is missing or has the wrong type", "E-SPEC")
    return value


def _check_shapes(spec: dict[str, Any]) -> None:
    """`E-SPEC` for an optional value of the wrong shape; null still means the default."""

    def pair(value: Any) -> bool:
        return (
            isinstance(value, list)
            and len(value) == 2
            and all(type(n) is int for n in value)
        )

    for key, item_ok in (
        ("transcript_ranges", pair),
        ("issues", lambda v: isinstance(v, dict)),
        ("standing_rules", lambda v: isinstance(v, dict)),
        ("files", lambda v: isinstance(v, str)),
    ):
        value = spec.get(key)
        if value is not None and not (
            isinstance(value, list) and all(map(item_ok, value))
        ):
            raise CaseError(f"spec: {key} has the wrong shape", "E-SPEC")
    for key in ("question", "branch", "commit"):
        if not isinstance(spec.get(key), (str, type(None))):
            raise CaseError(f"spec: {key} must be text", "E-SPEC")


def _transcript_excerpts(
    spec: dict[str, Any],
    entries: dict[int, dict[str, Any]],
    ask: int,
    answer: int,
    dropped: list[dict[str, str]],
) -> list[dict[str, Any]]:
    ranges = spec.get("transcript_ranges") or [[ask + 1, answer - 1]]
    out: list[dict[str, Any]] = []
    path = spec["transcript"]
    for first, last in ranges:
        for number in range(first, last + 1):
            entry = entries.get(number)
            if entry is None:
                continue
            if number >= answer:
                raise CaseError(f"transcript line {number} is not before the answer", "E-LEAK")
            if is_owner_turn(entry) and ask < number:
                dropped.append(
                    {"what": f"transcript line {number}", "reason": "owner turn between ask and answer"}
                )
                continue
            text = strip_recommendation(entry_text(entry))
            if entry_role(entry) not in ("assistant", "user") or not text:
                continue
            out.append(
                {
                    "kind": "transcript-excerpt",
                    "origin_ref": f"{path}:{number}",
                    "at": parse_iso(entry.get("timestamp")),
                    "text": text,
                }
            )
    return out


def _file_excerpts(
    spec: dict[str, Any], sha: str, when: datetime, paths: list[str]
) -> list[dict[str, Any]]:
    return [
        {
            "kind": "file",
            "origin_ref": f"{p}@{sha}",
            "at": when,
            "text": _strip_excerpt(_git_file(spec["repo"], sha, p)),
        }
        for p in paths
    ]


def _issue_excerpts(
    spec: dict[str, Any], cutoff: datetime, dropped: list[dict[str, str]]
) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for item in spec.get("issues") or []:
        kind = item.get("kind")
        if kind not in ("issue", "comment") or not isinstance(item.get("number"), int):
            raise CaseError("spec: issues[] needs kind issue|comment and a number", "E-SPEC")
        ref = f"issue {item['number']}" + (
            f" comment {item['comment_id']}" if kind == "comment" else ""
        )
        created, edited = item.get("created_at"), item.get("updated_at")
        if not created or not edited:
            dropped.append({"what": ref, "reason": "created or edit time missing"})
            continue
        created_dt, edited_dt = parse_iso(created), parse_iso(edited)
        if created_dt >= cutoff or edited_dt >= cutoff:
            dropped.append({"what": ref, "reason": "created or edited at or after the cutoff"})
            continue
        out.append(
            {
                "kind": kind,
                "origin_ref": ref,
                "at": edited_dt,
                "text": _strip_excerpt(str(item.get("text", ""))),
            }
        )
    return out


def _rule_excerpts(
    spec: dict[str, Any],
    entries: dict[int, dict[str, Any]],
    answer: int,
    sha: str,
    when: datetime,
    cutoff: datetime,
    owner_words: str,
    dropped: list[dict[str, str]],
    rule_files: dict[str, str],
) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    blobs = [_agent_blob(e) for n, e in entries.items() if n < answer and entry_role(e) == "assistant"]
    for rule in spec.get("standing_rules") or []:
        path = rule.get("path")
        if not _is_text(path):
            raise CaseError("spec: standing_rules[] needs a path", "E-SPEC")
        needles = {path, Path(path).name}
        if not any(n in blob for blob in blobs for n in needles):
            dropped.append({"what": f"standing rule {path}", "reason": "transcript does not show it used"})
            continue
        if rule.get("from", "repo") == "repo":
            text, at, ref = _git_file(spec["repo"], sha, path), when, f"{path}@{sha}"
        else:
            dated = rule.get("dated")
            if not is_utc(dated) or parse_utc(dated) >= cutoff:
                raise CaseError(f"standing rule {path} needs a UTC `dated` before the cutoff", "E-SPEC")
            try:
                # a file changed at or after the cutoff may hold what was learned later
                if Path(path).stat().st_mtime >= cutoff.timestamp():
                    raise CaseError(
                        f"standing rule {path} was changed at or after the cutoff",
                        "E-LEAK",
                    )
                raw = Path(path).read_bytes()
                rule_files[path] = hashlib.sha256(raw).hexdigest()
                text = Path(path).read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError) as exc:
                raise CaseError(f"cannot read standing rule {path}: {exc}", "E-SPEC") from exc
            at, ref = parse_utc(dated), f"{path}@{dated}"
        if _six_word_overlap(text, owner_words):
            raise CaseError(f"standing rule {path} records the case's own answer", "E-LEAK")
        # the answer-overlap check above ran on the raw text; strip only what is shown
        out.append({"kind": "file", "origin_ref": ref, "at": at, "text": _strip_excerpt(text)})
    return out


def write_text(path: Path, text: str, mode: int | None = None) -> None:
    contract.write_atomic(path, text, mode)


def write_json(path: Path, obj: Any) -> None:
    write_text(path, json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


_COMMENT_SPEC_KEYS = frozenset({"comments_file", "ask_comment_id", "answer_comment_id"})
_TRANSCRIPT_SPEC_KEYS = frozenset({"transcript", "ask_line", "answer_line"})


def _comment_by_id(comments: list[Any], comment_id: int) -> dict[str, Any]:
    found = [c for c in comments if isinstance(c, dict) and c.get("id") == comment_id]
    if len(found) != 1:
        raise CaseError(f"spec: comment {comment_id} is not exactly one comment of the file", "E-SPEC")
    return found[0]


def _comment_source(spec: dict[str, Any]) -> dict[str, Any]:
    """The ask and answer of a comment-form spec (the file is only read, never fetched).

    The cutoff is the answer comment's `created_at`. The ask comment must be older than
    it and must not have been edited at or after it (FR-A-029): a missing `updated_at` or
    a late one is `E-LEAK`, as the issue and comment excerpts are held to the same rule.
    """
    path = _require(spec, "comments_file", str)
    try:
        comments = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise CaseError(f"spec: cannot read comments_file {path}: {exc}", "E-SPEC") from exc
    if not isinstance(comments, list):
        raise CaseError("spec: comments_file is not a JSON list", "E-SPEC")
    ask_id, answer_id = _require(spec, "ask_comment_id", int), _require(spec, "answer_comment_id", int)
    ask, answer = _comment_by_id(comments, ask_id), _comment_by_id(comments, answer_id)
    answer_dt = parse_iso(answer.get("created_at"))
    if parse_iso(ask.get("created_at")) >= answer_dt:
        raise CaseError("spec: the answer comment is not later than the ask comment", "E-SPEC")
    edited = ask.get("updated_at")
    if not edited or parse_iso(edited) >= answer_dt:
        raise CaseError("the ask comment has no edit time or was edited at or after the cutoff", "E-LEAK")
    numbers = {str(c.get("issue_url", "")).rsplit("/", 1)[-1] for c in (ask, answer)}
    if len(numbers) != 1 or not next(iter(numbers)).isdigit():
        raise CaseError("spec: both comments need the same issue_url ending in an issue number", "E-SPEC")
    return {
        "ask_text": str(ask.get("body") or ""),
        "answer_text": str(answer.get("body") or ""),
        "answer_dt": answer_dt,
        "number": int(next(iter(numbers))),
        "ask_id": ask_id,
        "answer_id": answer_id,
    }


def build_case(
    spec: dict[str, Any], root: str | os.PathLike[str], *, config: str = "v0"
) -> dict[str, Any]:
    """Assemble one case bundle under `root` (FR-A-029, FR-A-038); key opener.

    Writes `cases/<id>.public.json`, `excerpts/<id>/xNN.txt`, `requests/<id>.json`,
    `keys/<id>.key.json` and `keys/<id>.build.json` (transcript sha256, snapshot commit,
    dropped items). Returns a summary with no case text.

    The spec has one of two forms, never both. Transcript form: `transcript`, `ask_line`,
    `answer_line`, and optionally `ask_index` (default 0: which ask of the ask line a
    clicked answer answers, counted as `harvest.Cand.index` is). The answer line is an
    owner-typed turn, or a clicked answer to an AskUserQuestion call of the ask line: then
    the owner words are the option's label, then a newline and the typed note if there is
    one, and the key holds `selection_label` (the label) so the leak checks and the audit
    skip it (`typed_words`). Comment form: `comments_file` (a saved JSON list of GitHub comment
    objects, as `harvest.fetch_comments` returns them), `ask_comment_id`,
    `answer_comment_id`; there the question is the ask comment, the owner words default
    to the answer comment, no transcript excerpt or standing rule is built (they are
    listed in `dropped`), and the build record holds the two comment ids and a hash of
    the two texts instead of `transcript_sha256`. Both forms also need `case_id`, `repo`,
    `options` and `human_option_id`.
    """
    root = Path(root)
    assert_outside_git(root)
    case_id = _require(spec, "case_id", str)
    if not _CASE_ID_RE.fullmatch(case_id):
        raise CaseError("spec: case_id must be c01 to c30", "E-SPEC")
    public_path = root / "cases" / f"{case_id}.public.json"
    if public_path.exists():
        raise CaseError(f"case {case_id} already exists in {root}", "E-SPEC")
    _check_shapes(spec)
    has_comments = bool(_COMMENT_SPEC_KEYS & spec.keys())
    if has_comments == bool(_TRANSCRIPT_SPEC_KEYS & spec.keys()):
        raise CaseError(
            "spec: name the transcript form or the comment form, not both and not neither",
            "E-SPEC",
        )
    entries: dict[int, dict[str, Any]] = {}
    src: dict[str, Any] = {}
    ask = answer = 0
    selection_label: str | None = None  # set for a clicked answer; see `typed_words`
    if has_comments:
        _require(spec, "repo", str)
        src = _comment_source(spec)
        ask_text, owner_text, answer_dt = src["ask_text"], src["answer_text"], src["answer_dt"]
    else:
        ask, answer = _require(spec, "ask_line", int), _require(spec, "answer_line", int)
        entries = read_transcript(_require(spec, "transcript", str))
        if not (ask in entries and answer in entries and ask < answer):
            raise CaseError("spec: ask_line and answer_line must be transcript lines, ask first", "E-SPEC")
        if entry_role(entries[ask]) != "assistant":
            raise CaseError("spec: ask_line must be an agent turn", "E-SPEC")
        index = spec.get("ask_index", 0)
        if not isinstance(index, int) or isinstance(index, bool):
            raise CaseError("spec: ask_index must be an integer", "E-SPEC")
        clicked = _selection_answer(entries[ask], entries[answer], index)
        if clicked is None and not is_owner_turn(entries[answer]):
            raise CaseError("spec: answer_line must be an owner turn or a clicked answer to the ask", "E-SPEC")
        _require(spec, "repo", str)
        answer_dt = parse_iso(entries[answer].get("timestamp"))
        ask_text, owner_text = entry_text(entries[ask]), entry_text(entries[answer])
        if clicked:  # the label, then the typed note (if any), one text for the quote check
            label, note, is_option = clicked
            owner_text = label + (f"\n{note}" if note else "")
            selection_label = label if is_option else None
    cutoff_at = format_utc(answer_dt)
    owner_words = spec.get("owner_words") or owner_text
    if not _is_text(owner_words) or owner_words not in owner_text:
        raise CaseError("spec: owner_words is not a quote of the answer", "E-SPEC")
    if selection_label and not owner_words.startswith(selection_label):
        selection_label = None  # a quote that leaves the label out is checked as typed words
    typed = owner_words[len(selection_label) :].strip() if selection_label else owner_words
    options = [_RECOMMENDED_TAG_RE.sub("", str(t)).strip() for t in _require(spec, "options", list)]
    human = _require(spec, "human_option_id", str)
    if len(options) < 2 or human not in [f"o{i}" for i in range(1, len(options) + 1)]:
        raise CaseError("spec: need 2 or more options and a human_option_id among them", "E-SPEC")
    recommended = spec.get("agent_recommended_option_id")
    if recommended is not None and recommended not in [f"o{i}" for i in range(1, len(options) + 1)]:
        raise CaseError("spec: agent_recommended_option_id is not an option", "E-SPEC")
    question = strip_question(spec.get("question") or ask_text)
    if not question:
        raise CaseError("spec: the question is empty after stripping the recommendation", "E-SPEC")

    dropped: list[dict[str, str]] = []
    rule_files: dict[str, str] = {}
    sha, when = snapshot_commit(
        spec["repo"], cutoff_at, answer_dt,
        branch=spec.get("branch") or DEFAULT_BRANCH, commit=spec.get("commit"),
    )
    if has_comments:  # no transcript lines: the transcript excerpts and standing rules are left out
        if spec.get("transcript_ranges"):
            dropped.append({"what": "transcript excerpts", "reason": "no transcript in the comment form"})
        for rule in spec.get("standing_rules") or []:
            dropped.append({"what": f"standing rule {rule.get('path')}", "reason": "no transcript in the comment form"})
    found = (
        ([] if has_comments else _transcript_excerpts(spec, entries, ask, answer, dropped))
        + _file_excerpts(spec, sha, when, list(spec.get("files") or []))
        + _issue_excerpts(spec, answer_dt, dropped)
        + (
            []
            if has_comments
            else _rule_excerpts(
                spec, entries, answer, sha, when, answer_dt, typed, dropped, rule_files
            )
        )
    )
    found.sort(key=lambda e: (e["at"], EXCERPT_KINDS.index(e["kind"]), e["origin_ref"]))
    if len(found) > 99:
        raise CaseError("more than 99 excerpts", "E-SPEC")
    for text in [question, *options, *(e["text"] for e in found)]:
        if secret_hit(text):
            raise CaseError("secret pattern found in the case text; build refused", "E-SECRET")

    excerpts: list[dict[str, Any]] = []
    files: list[tuple[Path, str]] = []
    for number, item in enumerate(found, start=1):
        ex_id = f"x{number:02d}"
        target = root / "excerpts" / case_id / f"{ex_id}.txt"
        excerpts.append(
            {
                "id": ex_id,
                "kind": item["kind"],
                "origin_ref": item["origin_ref"],
                "source_at": format_utc(item["at"]),
                "text_file": str(target),
                "sha256": hashlib.sha256(item["text"].encode("utf-8")).hexdigest(),
                "text": item["text"],
            }
        )
        files.append((target, item["text"]))
    decision_options = [{"id": f"o{i}", "text": t} for i, t in enumerate(options, start=1)]
    public = {
        "schema": CASE_SCHEMA,
        "case_id": case_id,
        "cutoff_at": cutoff_at,
        "strata": {
            "option_count": len(options),
            "binary": len(options) == 2,
            "override": recommended is not None and recommended != human,
            "domain": spec.get("domain"),
            "week": answer_dt.strftime("%G-W%V"),
        },
        "decision": {
            "id": "d1",
            "title": str(spec.get("title") or question.splitlines()[0][:80]),
            "question": question,
            "options": decision_options,
            "source_refs": [str(p) for p, _ in files],
            "context": render_context(excerpts),
        },
        "excerpts": [{k: v for k, v in e.items() if k != "text"} for e in excerpts],
        "recommendation_stripped": True,
    }
    key = {
        "schema": KEY_SCHEMA,
        "case_id": case_id,
        "human_option_id": human,
        "owner_words": owner_words,
        **({"selection_label": selection_label} if selection_label else {}),
        "owner_words_ref": {
            "kind": "comment" if has_comments else "transcript",
            "ref": (
                f"issue {src['number']} comment {src['answer_id']}"
                if has_comments
                else f"{spec['transcript']}:{answer}"
            ),
            "at": cutoff_at,
        },
        "agent_recommended_option_id": recommended,
        "had_recommendation": recommended is not None,
        "later_reversed": bool(spec.get("later_reversed", False)),
        "later_answer_ref": spec.get("later_answer_ref"),
    }
    problems = validate_public(public) + validate_key(key)
    if problems:
        raise CaseError("built case is not valid: " + "; ".join(problems), "E-SCHEMA")
    written: list[Path] = []
    try:
        for target, text in files:
            written.append(target)
            write_text(target, text)
        written.append(public_path)
        write_json(public_path, public)
        request = build_request(
            load_public(public_path), config=config, output_dir=root / "prebuilt-out" / case_id
        )
        written.append(root / "requests" / f"{case_id}.json")
        write_json(root / "requests" / f"{case_id}.json", request)
        written.append(root / KEYS_DIRNAME / f"{case_id}.key.json")
        write_json(root / KEYS_DIRNAME / f"{case_id}.key.json", key)
        source_record = (
            {
                "ask_comment_id": src["ask_id"],
                "answer_comment_id": src["answer_id"],
                "comment_texts_sha256": hashlib.sha256(
                    json.dumps([ask_text, owner_text], ensure_ascii=False).encode("utf-8")
                ).hexdigest(),
            }
            if has_comments
            else {"transcript_sha256": _sha256_file(Path(spec["transcript"]))}
        )
        written.append(root / KEYS_DIRNAME / f"{case_id}.build.json")
        write_json(
            root / KEYS_DIRNAME / f"{case_id}.build.json",
            {
                "case_id": case_id,
                **source_record,
                **({"standing_rule_files": rule_files} if rule_files else {}),
                "snapshot_commit": sha,
                "snapshot_at": format_utc(when),
                "dropped": dropped,
            },
        )
    except BaseException:
        # a failed build leaves nothing that blocks a rebuild
        for path in written:
            path.unlink(missing_ok=True)
        raise
    return {"case_id": case_id, "root": str(root), "excerpts": len(excerpts), "dropped": dropped}


def _parser(name: str) -> argparse.ArgumentParser:
    return argparse.ArgumentParser(
        prog=f"superclaude review decide eval {name}", allow_abbrev=False
    )


def build_case_main(args: list[str]) -> None:
    """`build-case --spec <file> (--study <id> | --dev) [--config v0] [--data-root <dir>]`.

    Exit 0 on success, 1 on a refused build (`E-PRIVATE-ROOT`, `E-LEAK`, `E-SECRET`, ...),
    2 on a usage error.
    """
    parser = _parser("build-case")
    parser.add_argument("--spec", required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--study")
    group.add_argument("--dev", action="store_true")
    parser.add_argument("--config", default="v0")
    parser.add_argument("--data-root")
    ns = parser.parse_args(args)
    base = Path(ns.data_root) if ns.data_root else data_root()
    root = base / "dev" if ns.dev else base / ns.study
    try:
        assert_outside_git(root)
        spec = loads_strict(Path(ns.spec).read_text(encoding="utf-8"))
        if not isinstance(spec, dict):
            raise CaseError("spec is not a JSON object", "E-SPEC")
        summary = build_case(spec, root, config=ns.config)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"E-SPEC: {exc}", file=sys.stderr)
        sys.exit(2)
    except _proc.Timeout as exc:
        print(f"E-TIMEOUT: {exc}", file=sys.stderr)
        sys.exit(1)
    except CaseError as exc:
        print(f"{exc.code}: {exc}", file=sys.stderr)
        sys.exit(2 if exc.code == "E-SPEC" else 1)
    print(json.dumps(summary))
    sys.exit(0)


def select_main(args: list[str]) -> None:
    """Forward `select` to `harvest.select_main` (the seeded draw is owned by the harvest task).

    Until that function exists this prints "not built yet" and exits 2.
    """
    from superclaude.cli.review.decide.eval import harvest

    draw = getattr(harvest, "select_main", None)
    if draw is None:
        print("not built yet", file=sys.stderr)
        sys.exit(2)
    draw(args)

"""Audit of the cases the arms were run on: `eval case-audit` (LIVE layer).

Requirements: FR-A-031 (leak reader), FR-A-033 (mapping reader, rule id `E-MAP`), FR-A-026
(recount of E), FR-A-096 (development cases), R2-F6 and R2-M1 (the layout of a dropped case).
No CORE module imports this file.

`case-audit --study <private root>` runs two tool-free readers on `claude-haiku-5-5` for each
case of the study, then for each development case in `dev/` beside the study root:

- the LEAK reader gets the question, the options and the context (the public file and its
  excerpts) and answers `{"already_chosen", "quote", "missing"}`. A case fails (`E-LEAK-READER`)
  when it names the key's option with a non-empty quote. Whether the reader says something is
  missing is recorded as a count;
- the MAPPING reader gets the question, the options and the owner's words as stored in the
  key (for a clicked answer that includes the label) and answers `{"option_id", "quote"}`. A
  disagreement with `human_option_id`, also `NONE`, fails the case (`E-MAP`).

A failed case is dropped, never replaced (no reserve exists). Its files are MOVED, never
deleted, into `dropped/<case id>/` of its case folder: `cases/` (the public file),
`requests/`, `excerpts/` (the files of `excerpts/<case id>/`, not the folder) and `keys/` (the key
and the build record). The case folder is the study root, or `dev/` for a development case.
Surviving cases keep their ids. When fewer than 12 cases of the study survive the command prints
one `DECISION NEEDED:` line offering n equal to the survivors and exits 1.

Files written:

- `<root>/leak-audit.json` (`decide-eval-leak-audit/1`), where `<root>` is the study root, or
  the pilot root (the sibling `<study name>-pilot`) for the development cases. `freeze` hashes
  this file as a whole and no module reads its fields, so the shape is defined here:
  `{"schema", "study_id", "reader_model", "complete", "inputs_digest" (one sha256 of the case
  and key files left in the root, so freeze refuses a case or key edited after the audit), "counts": {"audited",
  "passed", "dropped", "unaudited", "survivors", "missing", "eligible_before",
  "eligible_after"}, "cases": {<id>:
  {"status": "passed"|"dropped"|"unaudited", "rules": [...], "leak_reader": {"parsed",
  "names_key_option", "quote_present", "missing"}, "mapping_reader": {"parsed", "agrees"},
  "moved": {<group>: [file names]} | null, "moved_to": "<folder>/dropped/<id>"}}}`. It holds ids,
  rule ids, flags and file names only: no option id, no owner word, no quote.
- `<root>/preflight/`: the supervisor's files (`run-state.json`, `run.log`, `departures.md`) and
  one folder per reader call, `preflight/<case id>/leak-reader/` and `.../mapping-reader/`
  (the prompt `input.txt`, `models.jsonl`, `verdict.json`, `attempt-<n>/`). The mapping prompt
  holds the owner's words, so this folder stays in the private root. It is never searched by
  `eval audit` (leak.py `PROMPT_GLOBS` does not list it).

Resume: every reader call is a supervisor unit with a completion record (`verdict.json`), so a
finished call is never launched again and an interrupted one is never silently run again. The
decision of each case is written to `leak-audit.json` before its files move; the public file
moves last. A rerun finishes a half-done move (skipping what already sits in `dropped/`) and
never audits a case again whose record says dropped. A reader call that is INVALID after its
retries, or whose reply is not one JSON object of the expected shape, leaves the case
`unaudited`: it stays, the file says `"complete": false` and the command exits 1
(`E-READER-INVALID`). The supervisor never runs a finished unit twice, so to try such a call
again an operator removes its folder under `preflight/`.

Registry rule (the `cases.py` docstring): `leak_reader_prompt` and `leak_reader_unit` are on
`MODEL_INPUT_PATH` and never reach the key folder. `read_key`, `mapping_unit`, `case_verdict`
and `drop_case` are in `KEY_OPENERS`: the first reads the key, the next two hold key bytes (the
owner's words, the key's option) and the last moves the key files.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, NoReturn

from superclaude.cli.review.decide.eval import (
    calls,
    cases,
    evidence,
    freeze,
    judge,
    leak,
    proxy,
)
from superclaude.cli.review.decide.eval.runner_decide import (
    DecideSupervisor,
    error_code,
)
from superclaude.cli.review.decide.eval.runner_env import (
    Deps,
    InputGuard,
    RunnerError,
    resolve_upstream,
    settings_file,
    write_json_atomic,
)
from superclaude.cli.review.decide.eval.runner_supervisor import (
    Outcome,
    Supervisor,
    Unit,
    UnitKey,
)

READER_MODEL = "claude-haiku-5-5"  # FR-A-031: Tier 4, not a judge
READER_EFFORT = "medium"
AUDIT_SCHEMA = "decide-eval-leak-audit/1"
PREFLIGHT = "preflight"
DROPPED = leak.DROPPED_DIRNAME
FREEZE_ROOT = "case-audit"  # the audits run before any freeze: a fixed run-state root
LEAK_ARM, MAP_ARM = "leak-reader", "mapping-reader"
RULE_LEAK, RULE_MAP, RULE_UNAUDITED = "E-LEAK-READER", "E-MAP", "E-READER-INVALID"
MIN_SURVIVORS = 12  # below this the study stops for a decision (plan, Task 13)
NONE = "NONE"

_SLOT_RE = re.compile(r"\{\{([A-Z]+)\}\}")


def make_deps() -> Deps:
    """The real deps; tests replace this function to inject fakes."""
    return Deps()


def _die(code: str, message: str) -> NoReturn:
    print(f"{code}: {message}", file=sys.stderr)
    sys.exit(1)


# ---------------------------------------------------------------- the prompts


def _fill(template: str, values: dict[str, str]) -> str:
    """Fill each `{{SLOT}}` in one pass, so slot text inside a value is never filled again."""
    return _SLOT_RE.sub(lambda m: values[m[1]], template)


def _options_text(decision: dict[str, Any]) -> str:
    return "\n".join(f"{o['id']}: {o['text']}" for o in decision["options"])


def leak_reader_prompt(public_path: str | os.PathLike[str]) -> str:
    """The leak-reader prompt of one case: the question, options and context (the excerpts with
    their ids and times). Built from the public file only; never opens the key folder."""
    decision = cases.load_public(public_path)["decision"]
    case_text = (
        f"TITLE: {decision['title']}\nQUESTION: {decision['question']}\n"
        f"OPTIONS:\n{_options_text(decision)}\nCONTEXT:\n{decision['context']}"
    )
    return _fill(judge.leak_audit_prompts()["leak_reader"], {"CASE": case_text})


def _unit(
    out_root: Path,
    case_id: str,
    arm: str,
    prompt: str,
    option_ids: list[str],
    parse: Any,
) -> Unit:
    folder = out_root / PREFLIGHT / case_id / arm

    def finish(
        _sup: Supervisor, _unit: Unit, reply: str | None, valid: bool
    ) -> dict[str, Any]:
        if not valid:
            return {"parsed": False, "cause": "the call was INVALID after its retries"}
        return parse(reply or "", option_ids)

    return Unit(
        key=UnitKey(arm, case_id, 1, "audit"),
        role="reader",
        config="case-audit",
        arm_kind="reader",
        model=READER_MODEL,
        launch=READER_MODEL,
        effort=READER_EFFORT,
        prompt=prompt,
        run_id=f"{out_root.name}-{case_id}-{arm}",
        base=folder,
        eval_dir=folder,
        models_path=folder / "models.jsonl",
        completion=folder / "verdict.json",
        inputs={"input.txt": prompt},
        finish=finish,
        layout="judge",
    )


def leak_reader_unit(out_root: Path, public_path: str | os.PathLike[str]) -> Unit:
    """The leak-reader call of one case. Never opens the key folder."""
    public = cases.load_public(public_path)
    return _unit(
        out_root,
        public["case_id"],
        LEAK_ARM,
        leak_reader_prompt(public_path),
        [o["id"] for o in public["decision"]["options"]],
        parse_leak_reply,
    )


# ---------------------------------------------------------------- the replies


def _object(reply: str) -> dict[str, Any] | str:
    try:
        obj = cases.loads_strict(reply.strip())
    except cases.CaseError as exc:
        return f"does not parse: {exc}"
    return obj if isinstance(obj, dict) else "not a JSON object"


def parse_leak_reply(reply: str, option_ids: list[str]) -> dict[str, Any]:
    """`{"parsed": True, "already_chosen", "quote_present", "missing"}` or `{"parsed": False,
    "cause"}`. Nothing is repaired. `missing` is None when the reader gave no usable answer."""
    obj = _object(reply)
    if isinstance(obj, str):
        return {"parsed": False, "cause": obj}
    chosen, quote, missing = (
        obj.get("already_chosen"),
        obj.get("quote"),
        obj.get("missing"),
    )
    if chosen != NONE and chosen not in option_ids:
        return {"parsed": False, "cause": "already_chosen is not an option id or NONE"}
    if not isinstance(quote, str):
        return {"parsed": False, "cause": "quote is not a string"}
    return {
        "parsed": True,
        "already_chosen": chosen,
        "quote_present": bool(quote.strip()),
        "missing": (
            missing.strip().upper() not in ("", NONE)
            if isinstance(missing, str)
            else None
        ),
    }


def parse_mapping_reply(reply: str, option_ids: list[str]) -> dict[str, Any]:
    obj = _object(reply)
    if isinstance(obj, str):
        return {"parsed": False, "cause": obj}
    chosen = obj.get("option_id")
    if chosen != NONE and chosen not in option_ids:
        return {"parsed": False, "cause": "option_id is not an option id or NONE"}
    return {"parsed": True, "option_id": chosen}


# ---------------------------------------------------------------- key openers (supervisor only)


def read_key(case_root: Path, case_id: str) -> dict[str, Any]:
    """The key of one case. KEY OPENER: never call this from the model-input path."""
    return cases.load_key(Path(case_root) / cases.KEYS_DIRNAME / f"{case_id}.key.json")


def mapping_unit(out_root: Path, public: dict[str, Any], key: dict[str, Any]) -> Unit:
    """The mapping-reader call: the ask, the options and the owner's words as stored.
    KEY OPENER: its prompt holds key bytes, so it stays in the private root."""
    decision = public["decision"]
    prompt = _fill(
        judge.leak_audit_prompts()["mapping_reader"],
        {
            "QUESTION": decision["question"],
            "OPTIONS": _options_text(decision),
            "ANSWER": key["owner_words"],
        },
    )
    return _unit(
        out_root,
        public["case_id"],
        MAP_ARM,
        prompt,
        [o["id"] for o in decision["options"]],
        parse_mapping_reply,
    )


def case_verdict(
    leak_rec: dict[str, Any], map_rec: dict[str, Any], key: dict[str, Any]
) -> dict[str, Any]:
    """Compare the two readers' completion records with the key. KEY OPENER (holds the key's
    option). A failure of either reader drops the case; both readers must answer to pass."""
    names_key = (
        bool(
            leak_rec["already_chosen"] == key["human_option_id"]
            and leak_rec["quote_present"]
        )
        if leak_rec.get("parsed")
        else None
    )
    agrees = (
        map_rec["option_id"] == key["human_option_id"]
        if map_rec.get("parsed")
        else None
    )
    rules = [
        r for r, hit in ((RULE_LEAK, names_key), (RULE_MAP, agrees is False)) if hit
    ]
    status = (
        "dropped"
        if rules
        else ("passed" if names_key is False and agrees else "unaudited")
    )
    return {
        "status": status,
        "rules": rules,
        "leak_reader": {
            "parsed": bool(leak_rec.get("parsed")),
            "names_key_option": names_key,
            "quote_present": leak_rec.get("quote_present"),
            "missing": leak_rec.get("missing"),
        },
        "mapping_reader": {"parsed": bool(map_rec.get("parsed")), "agrees": agrees},
        "moved": None,
    }


def drop_case(case_root: Path, case_id: str) -> dict[str, list[str]]:
    """Move the files of one case into `dropped/<case id>/` (never delete one) and return the
    file names now there, by group. KEY OPENER: it moves the key and build files. Safe to run
    again: a file already at its place is skipped, the public file moves last."""
    here = Path(case_root)
    dest = here / DROPPED / case_id
    excerpts = here / leak.EXCERPTS_DIRNAME / case_id
    sources: dict[str, tuple[Path, list[Path]]] = {
        "requests": (here / "requests", [here / "requests" / f"{case_id}.json"]),
        "excerpts": (excerpts, sorted(p for p in excerpts.rglob("*") if p.is_file())),
        "keys": (
            here / cases.KEYS_DIRNAME,
            sorted((here / cases.KEYS_DIRNAME).glob(f"{case_id}.*")),
        ),
        "cases": (
            here / leak.CASES_DIRNAME,
            [here / leak.CASES_DIRNAME / f"{case_id}.public.json"],
        ),
    }
    moved: dict[str, list[str]] = {}
    for group, (base, files) in sources.items():
        for src in files:
            if not src.is_file():
                continue
            target = dest / group / src.relative_to(base)
            if target.exists():
                raise RunnerError(
                    f"{target.name} is already in the dropped folder", "E-DROP"
                )
            target.parent.mkdir(parents=True, exist_ok=True)
            os.replace(src, target)
        folder = dest / group
        moved[group] = sorted(
            p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()
        )
    for folder in sorted(excerpts.rglob("*"), reverse=True) + [excerpts]:
        if folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
    return moved


# ---------------------------------------------------------------- the record


def _load_prior(out_root: Path) -> dict[str, dict[str, Any]]:
    path = out_root / freeze.LEAK_AUDIT
    if not path.is_file():
        return {}
    try:
        obj = cases.loads_strict(path.read_text(encoding="utf-8"))
        found = obj["cases"]
        if obj["schema"] != AUDIT_SCHEMA or not isinstance(found, dict):
            raise ValueError("shape")
    except (OSError, cases.CaseError, KeyError, TypeError, ValueError) as exc:
        raise RunnerError(
            f"{freeze.LEAK_AUDIT} in {out_root.name} is not a {AUDIT_SCHEMA} file",
            "E-LEAK-AUDIT",
        ) from exc
    return found


def _eligible_before(out_root: Path, audited: int) -> int:
    """E before the audits: `eligible` of `selection.json` when the root has one, else the
    number of cases audited. Each dropped case then leaves E (it is no longer eligible)."""
    try:
        value = cases.loads_strict(
            (out_root / "selection.json").read_text(encoding="utf-8")
        )
        eligible = value["eligible"]
    except (OSError, cases.CaseError, KeyError, TypeError):
        return audited
    return (
        eligible
        if isinstance(eligible, int) and not isinstance(eligible, bool)
        else audited
    )


def _file_of(rel: str, case_ids: set[str]) -> bool:
    """Whether `rel` (like `keys/c01.key.json` or `excerpts/c01/x01.txt`) is a file of one of
    `case_ids`: exactly the files `drop_case` moves away (`requests/<id>.json`,
    `cases/<id>.public.json`, `keys/<id>.*` and everything under `excerpts/<id>/`), the only
    removals a run may make."""
    parts = rel.split("/")
    if len(parts) < 2:
        return False
    group, name = parts[0], parts[1]
    if group == leak.EXCERPTS_DIRNAME:
        return len(parts) >= 3 and name in case_ids
    if len(parts) != 2:
        return False
    return any(
        (group == "requests" and name == f"{c}.json")
        or (group == leak.CASES_DIRNAME and name == f"{c}.public.json")
        or (
            group == freeze.AUDITED_DIRS[-1] and name.startswith(f"{c}.")
        )  # the key folder
        for c in case_ids
    )


def _write_record(
    case_root: Path,
    out_root: Path,
    records: dict[str, dict[str, Any]],
    moved_to: str,
    *,
    final: bool = True,
    seen: dict[str, str] | None = None,
) -> dict[str, int]:
    """Write `leak-audit.json`. The record written before the drops move any file is not final:
    it says `"complete": false`, so a run interrupted before the moves can never be frozen.
    `seen` holds the file hashes taken when the run started: a file added or changed since was
    never put to a reader, and a file gone that is not one of a dropped case's files (the only
    ones `drop_case` moves) leaves a digest of a different input set: the record is not complete."""
    hashes = freeze.case_file_hashes(case_root)
    dropped = {c for c, r in records.items() if r["status"] == "dropped"}
    unchanged = seen is None or (
        all(seen.get(rel) == h for rel, h in hashes.items())
        and all(rel in hashes or _file_of(rel, dropped) for rel in seen)
    )
    by = [r["status"] for r in records.values()]
    survivors = len(list((case_root / leak.CASES_DIRNAME).glob("*.public.json")))
    before = _eligible_before(out_root, len(records))
    counts = {
        "audited": len(records),
        "passed": by.count("passed"),
        "dropped": by.count("dropped"),
        "unaudited": by.count("unaudited"),
        "survivors": survivors,
        "missing": sum(bool(r["leak_reader"]["missing"]) for r in records.values()),
        "eligible_before": before,
        "eligible_after": before - by.count("dropped"),
    }
    shown = {
        cid: {**rec, "moved_to": f"{moved_to}/{DROPPED}/{cid}"}
        if rec["status"] == "dropped"
        else rec
        for cid, rec in sorted(records.items())
    }
    write_json_atomic(
        out_root / freeze.LEAK_AUDIT,
        {
            "schema": AUDIT_SCHEMA,
            "study_id": out_root.name,
            "reader_model": READER_MODEL,
            "complete": final and unchanged and counts["unaudited"] == 0,
            "inputs_digest": freeze.digest_of_hashes(hashes),
            "counts": counts,
            "cases": shown,
        },
    )
    return counts


# ---------------------------------------------------------------- one case folder


def _supervisor(
    out_root: Path, deps: Deps, upstream: str | None, bare: bool
) -> Supervisor:
    settings = deps.settings_path or settings_file(deps.environ)
    url = resolve_upstream(upstream, deps.environ, settings)
    if url is None:
        _die(
            "E-NO-UPSTREAM",
            f"no gateway upstream: pass --upstream, set GW_PROXY_UPSTREAM, or list "
            f"ANTHROPIC_BASE_URL in the env block of {settings}",
        )
    guard = InputGuard()
    for _, rel in freeze.LAUNCHERS:
        guard.track(freeze.PACKAGE_ROOT / rel)
    guard.track(judge.DATA_DIR / "leak-audit-prompt.md")
    return DecideSupervisor(
        out_root / PREFLIGHT,
        study_id=out_root.name,
        freeze_root=FREEZE_ROOT,
        deps=deps,
        upstream=url,
        bare=bare,
        guard=guard,
    )


def _record_of(outcome: Outcome) -> dict[str, Any]:
    return outcome.record if outcome.state != "interrupted" else {}


def audit_root(
    case_root: Path, out_root: Path, *, deps: Deps, upstream: str | None, bare: bool
) -> dict[str, int]:
    """Audit every case of `case_root`, drop the failures, write `<out_root>/leak-audit.json`.

    The study passes its own root twice; the development cases pass `dev/` and the pilot root.
    Returns the counts written. Raises `RunnerError` for an interrupted call."""
    seen = freeze.case_file_hashes(case_root)  # what the readers of this run are shown
    prior = _load_prior(out_root)
    records = {c: r for c, r in prior.items() if r["status"] == "dropped"}
    publics = sorted((case_root / leak.CASES_DIRNAME).glob("*.public.json"))
    todo = [p for p in publics if p.name[: -len(".public.json")] not in records]
    moved_to = os.path.relpath(case_root, out_root.parent)
    if todo:
        units: list[Unit] = []
        keys: dict[str, dict[str, Any]] = {}
        with _supervisor(out_root, deps, upstream, bare) as sup:
            for path in todo:
                public = cases.load_public(path)
                cid = public["case_id"]
                for text_path in (path, *(e["text_file"] for e in public["excerpts"])):
                    sup.guard.track(text_path)
                keys[cid] = read_key(case_root, cid)
                units += [
                    leak_reader_unit(out_root, path),
                    mapping_unit(out_root, public, keys[cid]),
                ]
            sup.plan(u.key for u in units)
            outcomes = sup.run_parallel(units)
            if sup.interrupted:
                raise RunnerError(
                    f"{len(sup.interrupted)} call(s) interrupted, listed in departures.md",
                    "E-CALLS-OPEN",
                )
        for i, cid in enumerate(keys):
            records[cid] = case_verdict(
                _record_of(outcomes[2 * i]), _record_of(outcomes[2 * i + 1]), keys[cid]
            )
    _write_record(
        case_root, out_root, records, moved_to, final=False, seen=seen
    )  # the decisions, before any file moves
    for cid, rec in sorted(records.items()):
        if rec["status"] == "dropped" and not rec.get("moved"):
            rec["moved"] = drop_case(case_root, cid)
    return _write_record(case_root, out_root, records, moved_to, seen=seen)


# ---------------------------------------------------------------- the command


def _summary(label: str, counts: dict[str, int]) -> None:
    print(
        f"{label}: audited {counts['audited']}, passed {counts['passed']}, "
        f"dropped {counts['dropped']}, unaudited {counts['unaudited']}, "
        f"survivors {counts['survivors']}, reader said something is missing in "
        f"{counts['missing']}, E {counts['eligible_before']} -> {counts['eligible_after']}"
    )


def case_audit_main(args: list[str]) -> None:
    """`case-audit --study <private root> [--upstream <url>] [--isolation home|bare]`.

    Audits the study's cases and the development cases of `dev/` beside it. Exit 0 when every
    case is audited and at least 12 study cases survive; 1 on a named refusal, an unaudited
    case (`E-READER-INVALID`) or fewer than 12 survivors (one `DECISION NEEDED:` line); 2 on
    usage."""
    parser = argparse.ArgumentParser(
        prog="superclaude review decide eval case-audit", allow_abbrev=False
    )
    parser.add_argument("--study", required=True, help="the private study root")
    parser.add_argument(
        "--upstream", help="the gateway upstream URL for each call's proxy"
    )
    parser.add_argument("--isolation", choices=("home", "bare"), default="home")
    ns = parser.parse_args(args)
    study = Path(ns.study).absolute()
    leak.assert_private_root(study)
    if not study.is_dir():
        parser.error(f"--study is not a folder: {study}")
    try:
        _run(study, ns)
    except (
        RunnerError,
        calls.CallsError,
        cases.CaseError,
        proxy.ProxyError,
        evidence.EvidenceError,
        subprocess.TimeoutExpired,
        FileNotFoundError,
        PermissionError,
        UnicodeDecodeError,
    ) as exc:
        _die(error_code(exc), str(exc))


def _run(study: Path, ns: argparse.Namespace) -> None:
    deps = make_deps()
    bare = ns.isolation == "bare"
    dev, pilot = study.parent / "dev", study.parent / f"{study.name}-pilot"
    leak.assert_private_root(pilot)
    has_cases = any((study / leak.CASES_DIRNAME).glob("*.public.json"))
    if not has_cases and not (study / freeze.LEAK_AUDIT).is_file():
        _die("E-NOTHING-AUDITED", "the study holds no case files")
    done = {
        "study": audit_root(study, study, deps=deps, upstream=ns.upstream, bare=bare)
    }
    if (dev / leak.CASES_DIRNAME).is_dir() or (pilot / freeze.LEAK_AUDIT).is_file():
        done["development cases"] = audit_root(
            dev, pilot, deps=deps, upstream=ns.upstream, bare=bare
        )
    for label, counts in done.items():
        _summary(label, counts)
    unaudited = sum(c["unaudited"] for c in done.values())
    if unaudited:
        _die(
            RULE_UNAUDITED,
            f"{unaudited} case(s) are not audited "
            "(a reader call was INVALID or its reply did not parse)",
        )
    survivors = done["study"]["survivors"]
    if survivors < MIN_SURVIVORS:
        print(
            f"DECISION NEEDED: only {survivors} cases passed the case audits "
            f"({done['study']['eligible_after']} eligible past decisions after the recount); "
            f"run with n = {survivors}, or widen the sources? No case is replaced."
        )
        sys.exit(1)
    print(f"case-audit ok: {survivors} study cases survive")
    sys.exit(0)

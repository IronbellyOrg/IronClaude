"""Live runner of the grader evaluation (issue 1438).

One model call per model, batch and repeat, in the judge layout of the Decide evaluation runner
(`role="judge"`, `arm_kind="judge"`), run by `Supervisor` of `runner_supervisor.py`: each attempt
gets its own proxy and its own proxy log, so the served model of every call is attributable. A
call whose served model differs from the requested one, or is unknown, is INVALID and stays in
the results as an INVALID row; it is never counted as valid.

`tests/review/grader_eval/results.jsonl` gets exactly one terminal row per study, stage, model,
batch and repeat. Every attempt's files stay under `.dev/evals/grader-eval-1438/` and are not
committed. `run` refuses unless the full `verify` passes and the stages run in order.
"""

from __future__ import annotations

import dataclasses
import json
import socket
import threading
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.eval import calls, proxy
from superclaude.cli.review.decide.eval import freeze as decide_freeze
from superclaude.cli.review.decide.eval.runner_env import (
    Deps,
    InputGuard,
    launcher_files,
)
from superclaude.cli.review.decide.eval.runner_supervisor import (
    Outcome,
    Supervisor,
    Unit,
    UnitKey,
)
from superclaude.cli.review.grader_eval import arms as arms_mod
from superclaude.cli.review.grader_eval import batches, validity
from superclaude.cli.review.grader_eval import freeze as freeze_mod

STAGES = ("gold", "h1", "h2")
STAGE_SIZE = {"gold": "gold", "h1": "larger", "h2": "smaller"}
PRIVATE_BASE = ".dev/evals/grader-eval-1438"
RESULTS_FILE = "results.jsonl"
PREFLIGHT_ROOT = "preflight-placeholder-root"
PREFLIGHT_PROMPT = "Reply with the single word ok and nothing else.\n"
_ROW_LOCK = threading.Lock()


class RunnerError(Exception):
    """A run was refused; `code` is the label printed on exit 1."""

    def __init__(self, message: str, code: str = "E-GRADER-RUN") -> None:
        super().__init__(message)
        self.code = code


def private_root(layout: freeze_mod.Layout, study_id: str) -> Path:
    return layout.repo / PRIVATE_BASE / study_id


def stage_models(doc: Mapping[str, Any], stage: str) -> list[str]:
    if stage not in STAGES:
        raise RunnerError(f"unknown stage {stage}", "E-STAGE")
    return [m for m, v in doc["models"].items() if v["size"] == STAGE_SIZE[stage]]


def stage_repeats(doc: Mapping[str, Any], stage: str) -> int:
    """Calls per model and batch, from the confirmed configuration of `arms.json`."""
    return int(doc["repeats"][STAGE_SIZE[stage]])


def expected_keys(
    doc: Mapping[str, Any], data: Mapping[str, Any], stage: str
) -> set[tuple[str, str, int]]:
    return {
        (m, b["batch"], n)
        for m in stage_models(doc, stage)
        for b in data["batches"]
        for n in range(1, stage_repeats(doc, stage) + 1)
    }


def stage_rows(
    layout: freeze_mod.Layout, study_id: str, stage: str
) -> list[dict[str, Any]]:
    return [
        r
        for r in freeze_mod.read_rows(layout, study_id)
        if r.get("stage") == stage and r.get("scored") is True
    ]


def stage_complete(
    layout: freeze_mod.Layout,
    doc: Mapping[str, Any],
    data: Mapping[str, Any],
    study_id: str,
    stage: str,
) -> bool:
    have = {
        (r["model"], r["case"], int(r["repeat"]))
        for r in stage_rows(layout, study_id, stage)
    }
    return expected_keys(doc, data, stage) <= have


def check_order(
    layout: freeze_mod.Layout,
    doc: Mapping[str, Any],
    data: Mapping[str, Any],
    study_id: str,
    stage: str,
) -> None:
    """Stage h1 needs the gold stage complete and stage h2 needs h1 complete."""
    previous = {"h1": "gold", "h2": "h1"}.get(stage)
    if previous and not stage_complete(layout, doc, data, study_id, previous):
        raise RunnerError(
            f"stage {stage} needs the {previous} stage to be complete first",
            "E-STAGE-ORDER",
        )


def _launch_id(doc: Mapping[str, Any], model: str) -> str:
    return str(doc["models"][model].get("launch") or validity.launch_id(model))


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        probe.bind(("127.0.0.1", 0))
        return int(probe.getsockname()[1])


def retry_on_busy_port(start: Callable[..., Any]) -> Callable[..., Any]:
    """The proxy of slot n listens on a fixed port that other programs on this machine use too.
    When that port is taken, start once more on a free port. Any other fault is not retried."""

    def wrapped(slot: int, **kwargs: Any) -> Any:
        try:
            return start(slot, **kwargs)
        except proxy.ProxyError as exc:
            if "already has a listener" not in str(exc):
                raise
            return start(slot, base_port=_free_port() - slot, **kwargs)

    return wrapped


def _finish(batch: Mapping[str, Any]) -> Any:
    """The completion extras of one call: the checked grades, or why the reply was rejected."""

    def finish(
        _sup: Any, _unit: Unit, reply: str | None, valid: bool
    ) -> dict[str, Any]:
        out: dict[str, Any] = {
            "reply_valid": False,
            "parsed": False,
            "canary_ok": False,
            "reply_error": None,
            "verdicts": None,
        }
        if not valid:
            out["reply_error"] = "the call was INVALID after its retries"
            return out
        if reply is None:
            out["reply_error"] = "no reply"
            return out
        parsed, _ = batches.stoprule().parse_grader_reply(reply, list(batch["map"]))
        out["parsed"] = parsed is not None
        grades, error = batches.check_reply(batch, reply)
        out["canary_ok"] = out["parsed"] and error is None
        out["reply_error"] = error
        if grades is not None:
            out["reply_valid"] = True
            out["verdicts"] = batches.claim_verdicts(batch, grades)
        return out

    return finish


def _unit(
    *,
    private: Path,
    stage: str,
    model: str,
    batch: Mapping[str, Any],
    prompt: str,
    repeat: int,
    doc: Mapping[str, Any],
    study_id: str,
) -> Unit:
    base = private / "calls" / stage / model / batch["batch"] / f"r{repeat}"
    return Unit(
        key=UnitKey(stage, batch["batch"], repeat, model),
        role="judge",
        config="grader",
        arm_kind="judge",
        model=model,
        launch=_launch_id(doc, model),
        effort=str(doc["models"][model]["effort"]),
        prompt=prompt,
        run_id=f"{study_id}-{stage}-{batch['batch']}-{model}-r{repeat}",
        base=base,
        eval_dir=base,
        models_path=base / "models.jsonl",
        completion=base / "verdict.json",
        inputs={"input.txt": prompt},
        finish=_finish(batch),
        layout="judge",
    )


def build_units(
    layout: freeze_mod.Layout,
    doc: Mapping[str, Any],
    data: Mapping[str, Any],
    study_id: str,
    stage: str,
    models: Sequence[str] | None = None,
) -> list[Unit]:
    """One unit per model, batch and repeat of the stage; refuses a model that is not in `arms.json`."""
    allowed = stage_models(doc, stage)
    chosen = list(models) if models else allowed
    for model in chosen:
        if model not in doc["models"]:
            raise RunnerError(f"model {model} is not in arms.json", "E-MODEL")
        if model not in allowed:
            raise RunnerError(
                f"model {model} does not belong to stage {stage}", "E-MODEL"
            )
    prompts = batches.rendered_prompts(dict(data))
    private = private_root(layout, study_id)
    return [
        _unit(
            private=private,
            stage=stage,
            model=model,
            batch=b,
            prompt=prompts[b["batch"]],
            repeat=n,
            doc=doc,
            study_id=study_id,
        )
        for model in chosen
        for b in data["batches"]
        for n in range(1, stage_repeats(doc, stage) + 1)
    ]


def _call_row(unit: Unit, record: Mapping[str, Any]) -> dict[str, Any]:
    try:
        rows = calls.read_calls(unit.models_path)
    except calls.CallsError:
        return {}
    for row in reversed(rows):
        if row.get("call_id") == record.get("call_id"):
            return dict(row)
    return {}


def _started_at(unit: Unit) -> str | None:
    try:
        return json.loads((unit.eval_dir / "timing.json").read_text("utf-8")).get(
            "started_at"
        )
    except (OSError, ValueError, AttributeError):
        return None


def terminal_row(
    unit: Unit,
    outcome: Outcome,
    *,
    study_id: str,
    stage: str,
    scored: bool,
    freeze_root: str,
) -> dict[str, Any]:
    """The one result row of a finished call. A valid row carries every field; an invalid row
    carries the requested model, the status and the failed rule."""
    rec = outcome.record
    row = _call_row(unit, rec)
    ok = outcome.valid and not outcome.failed and bool(rec.get("reply_valid"))
    failed = None
    if not ok:
        reasons = list(rec.get("rules") or [])
        if rec.get("reply_error"):
            reasons.append(str(rec["reply_error"]))
        failed = ", ".join(reasons) or outcome.cause or "failed"
    return {
        "study": study_id,
        "stage": stage,
        "scored": scored,
        "started_at": _started_at(unit),
        "freeze_root": freeze_root,
        "case": unit.key.case_id,
        "model": unit.model,
        "repeat": unit.key.repeat,
        "call_id": rec.get("call_id"),
        "requested_model": unit.model,
        "served_model": row.get("served_model"),
        "status": "valid" if ok else "INVALID",
        "seconds": row.get("seconds"),
        "tokens_in": row.get("tokens_in"),
        "tokens_out": row.get("tokens_out"),
        "verdicts": rec.get("verdicts") if ok else None,
        "reply_valid": bool(rec.get("reply_valid")),
        "parsed": bool(rec.get("parsed")),
        "canary_ok": bool(rec.get("canary_ok")),
        "failed_rule": failed,
    }


def _append_new(path: Path, rows: Sequence[Mapping[str, Any]], keys: Any) -> int:
    """Append the rows whose key is not in the file yet; one terminal row per key."""
    with _ROW_LOCK:
        path.parent.mkdir(parents=True, exist_ok=True)
        seen = set()
        if path.exists():
            seen = {
                keys(json.loads(line))
                for line in path.read_text(encoding="utf-8").splitlines()
                if line.strip()
            }
        added = 0
        with path.open("a", encoding="utf-8") as fh:
            for row in rows:
                k = keys(row)
                if k in seen:
                    continue
                seen.add(k)
                fh.write(json.dumps(row, ensure_ascii=False) + "\n")
                added += 1
        return added


def _result_key(row: Mapping[str, Any]) -> tuple[Any, ...]:
    return (
        row.get("study"),
        row.get("stage"),
        row.get("model"),
        row.get("case"),
        int(row.get("repeat", 0)),
    )


def make_supervisor(
    layout: freeze_mod.Layout,
    deps: Deps,
    *,
    private: Path,
    study_id: str,
    freeze_root: str,
    upstream: str,
    slots: int = 3,
    bare: bool = False,
    echo: bool = False,
) -> Supervisor:
    script = decide_freeze.PACKAGE_ROOT / decide_freeze.PROXY_REL
    guard = InputGuard()
    if script.is_file():
        guard.track(script)
    for path in launcher_files():
        guard.track(path)
    deps = dataclasses.replace(
        deps,
        proxy_start=retry_on_busy_port(deps.proxy_start),
        capture=validity.with_study_rules(deps.capture),
    )
    return Supervisor(
        private,
        study_id=study_id,
        freeze_root=freeze_root,
        deps=deps,
        upstream=upstream,
        proxy_script=script if script.is_file() else None,
        slots=slots,
        bare=bare,
        guard=guard,
        echo=echo,
    )


def run_stage(
    layout: freeze_mod.Layout,
    stage: str,
    deps: Deps,
    *,
    upstream: str,
    models: Sequence[str] | None = None,
    slots: int = 3,
    bare: bool = False,
    echo: bool = False,
) -> dict[str, Any]:
    """Run one stage. Refuses unless the full `verify` passes and the earlier stage is complete."""
    study = freeze_mod.study_id_of(layout)
    try:
        freeze_mod.verify(layout, study)
    except freeze_mod.FreezeError as exc:
        raise RunnerError(f"the freeze does not verify: {exc}", "E-NOT-FROZEN") from exc
    doc = arms_mod.load_arms(
        layout.path(freeze_mod.ARMS_FILE), layout.path(freeze_mod.TIERS_FILE)
    )
    data = batches.load_cases(layout.path(freeze_mod.CASES_FILE))
    check_order(layout, doc, data, study, stage)
    root = freeze_mod.stored_root(layout, study)
    units = build_units(layout, doc, data, study, stage, models)
    results = freeze_mod.storage_dir(layout, study) / RESULTS_FILE
    with make_supervisor(
        layout,
        deps,
        private=private_root(layout, study),
        study_id=study,
        freeze_root=root,
        upstream=upstream,
        slots=slots,
        bare=bare,
        echo=echo,
    ) as sup:
        sup.plan(u.key for u in units)
        outcomes = sup.run_parallel(units)
        rows = [
            terminal_row(
                u, o, study_id=study, stage=stage, scored=True, freeze_root=root
            )
            for u, o in zip(units, outcomes)
            if o.state != "interrupted"
        ]
        added = _append_new(results, rows, _result_key)
        interrupted = [
            u.call_id(1) for u, o in zip(units, outcomes) if o.state == "interrupted"
        ]
    return {
        "study": study,
        "stage": stage,
        "units": len(units),
        "rows_added": added,
        "invalid": sum(r["status"] == "INVALID" for r in rows),
        "interrupted": interrupted,
        "complete": stage_complete(layout, doc, data, study, stage),
    }


def preflight(
    layout: freeze_mod.Layout,
    deps: Deps,
    *,
    upstream: str,
    models: Sequence[str] | None = None,
    slots: int = 3,
    bare: bool = False,
    echo: bool = False,
) -> list[dict[str, Any]]:
    """One tiny unscored call per model with its frozen effort. It uses its own private folder, a
    placeholder freeze root and its own unscored file, and deletes nothing, so the first frozen
    run is unaffected. Every run makes new calls, in a folder of its own."""
    study = freeze_mod.study_id_of(layout)
    doc = arms_mod.load_arms(
        layout.path(freeze_mod.ARMS_FILE), layout.path(freeze_mod.TIERS_FILE)
    )
    chosen = list(models) if models else list(doc["models"])
    for model in chosen:
        if model not in doc["models"]:
            raise RunnerError(f"model {model} is not in arms.json", "E-MODEL")
    private = private_root(layout, study) / "preflight"

    def finish(
        _sup: Any, _unit: Unit, reply: str | None, valid: bool
    ) -> dict[str, Any]:
        return {"reply_text": (reply or "")[:200]}

    units = []
    for model in chosen:
        effort = str(doc["models"][model]["effort"])
        # The supervisor never launches a finished call again, and a preflight answers "is the
        # model served now", so each run gets a new folder and key.
        earlier = private / "calls" / model / f"effort-{effort}"
        run = 1 + len(list(earlier.glob("run-*")))
        base = earlier / f"run-{run}"
        units.append(
            Unit(
                key=UnitKey("preflight", "p1", run, f"{model}-{effort}"),
                role="judge",
                config="preflight",
                arm_kind="judge",
                model=model,
                launch=_launch_id(doc, model),
                effort=effort,
                prompt=PREFLIGHT_PROMPT,
                run_id=f"{study}-preflight-{model}-{effort}-run{run}",
                base=base,
                eval_dir=base,
                models_path=base / "models.jsonl",
                completion=base / "verdict.json",
                inputs={"input.txt": PREFLIGHT_PROMPT},
                finish=finish,
                layout="judge",
            )
        )
    with make_supervisor(
        layout,
        deps,
        private=private,
        study_id=f"{study}-preflight",
        freeze_root=PREFLIGHT_ROOT,
        upstream=upstream,
        slots=slots,
        bare=bare,
        echo=echo,
    ) as sup:
        sup.plan(u.key for u in units)
        outcomes = sup.run_parallel(units)
    rows = []
    for u, o in zip(units, outcomes):
        row = _call_row(u, o.record)
        rows.append(
            {
                "study": study,
                "stage": "preflight",
                "scored": False,
                "model": u.model,
                "requested_model": u.model,
                "served_model": row.get("served_model"),
                "effort": u.effort,
                "run": u.key.repeat,
                "status": "served" if o.valid else o.state.upper(),
                "rules": list(o.record.get("rules") or []),
                "reasons": list(o.record.get("reasons") or []),
                "seconds": row.get("seconds"),
            }
        )
    _append_new(
        private / "preflight.jsonl",
        rows,
        lambda r: (r["model"], r["effort"], r.get("run")),
    )
    return rows


def format_preflight(rows: Sequence[Mapping[str, Any]]) -> str:
    """The preflight rows as a markdown table: requested and served identity, effort and result."""
    lines = [
        "| Model requested | Model served | Effort | Result | Reasons |",
        "|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['requested_model']} | {r['served_model'] or 'unknown'} | {r['effort']} | {r['status']} | {'; '.join(r['reasons']) or '-'} |"
        )
    return "\n".join(lines) + "\n"

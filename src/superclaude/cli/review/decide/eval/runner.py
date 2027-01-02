"""Arm and judge launches: `run`, `calibrate`, `judge` and `score` (LIVE layer, entry module).

Requirements: FR-A-040, FR-A-046, FR-A-050 to FR-A-059, FR-A-066, FR-A-083, FR-A-086, FR-A-089,
FR-A-100 to FR-A-105, RV-1, RV-2, RV-4, M04, M05, L3, NFR-A-002.

The work is split over four LIVE modules (no CORE module imports any of them):

- `runner.py` (this file): the four commands, the study prelude, arm dispatch, the arm
  cells (`v0`, `v0-panel`), arm stop, the calibration gate.
- `runner_supervisor.py`: lock, run state, one call with retries, completion records, resume.
- `runner_judge.py`: the pair list (the ONLY key opener of the runner modules), judge units,
  calibration.
- `runner_env.py`: call environment, private HOME, redaction, atomic files, the `Deps`.

Prelude of every command (`open_study`): the private root is checked, `verify` runs (exit 1
with `E-FREEZE-MISMATCH` on any changed frozen scorer, case or prompt byte), the installed
scorer modules and prompts are compared with their frozen copies (`E-FROZEN-DIFFERS`), and the
entry script of `frozen/` is run (`frozen_entry.py modules`) to show the frozen copies load
(`E-FROZEN-ENTRY`). `score` then runs the frozen entry script itself, which calls
`score.score_study` with its guards. `run` calls `verify` again before each repeat.

Interpretations where the requirements are open (each is also listed in the task report):

- The launch id is the resolved model id (a reviewer's `launch_model`, an arm's
  `launch_models` or a judge's `launch_model` may override it): a `claude-gw-` alias on the
  wire is a `REQUEST alias=` line, which evidence rule A2 makes INVALID.
- `--bare` is chosen with `--isolation bare` (after the LR-0 smoke run shows it reaches the
  gateway); the default builds the minimal private HOME. Nothing here tries `--bare` live.
- The seat order of a chair prompt is the seat names sorted by
  `sha256(sha256(freeze_root|case|repeat)|seat)`; each seat's raw reply is shown as `Seat A`...
- A cell whose seats and chair all ran has one result row from the chair; a cell with a failed
  seat row gets a failed result row naming the seat and no chair entry; a cell with an INVALID
  seat or a seat-independence failure gets a `complete-invalid` chair entry.
- Resume: a unit whose completion record exists and matches is skipped; one whose record
  does not match stops the run with `E-RESUME-MISMATCH`.
- `--isolation-ok` is passed by the person who ran the smoke gate; calibration is read from
  `calibration.json`.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
import threading
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import dataclass
from pathlib import Path
from typing import Any, NoReturn

from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.eval import (
    calls,
    cases,
    decide_arm,
    evidence,
    freeze,
    judge,
    leak,
    proxy,
)
from superclaude.cli.review.decide.eval import runner_judge as rj
from superclaude.cli.review.decide.eval.case_view import case_view
from superclaude.cli.review.decide.eval.runner_decide import (
    DecideSupervisor,
    error_code,
)
from superclaude.cli.review.decide.eval.runner_env import (
    Deps,
    InputChanged,
    InputGuard,
    RunnerError,
    atomic_write,
    resolve_upstream,
    run_order,
    seeded,
    settings_file,
    sha256_bytes,
    sha256_file,
    write_json_atomic,
)
from superclaude.cli.review.decide.eval.runner_supervisor import (
    COMPLETE_SCHEMA,
    Supervisor,
    Unit,
    UnitKey,
)

MIN_VALID_REPEATS = 2  # FR-A-057: a case is valid for an arm with 2 of 3 VALID repeats
ARM_STATUS_FILE = "arm-status.json"
DECIDE_REFUSAL = "Track B has not registered this configuration"
_RESULT_LOCK = threading.Lock()  # contract.write_result prints; stdout is process-wide


# ---------------------------------------------------------------- exits and arguments


def die(code: str, message: str) -> NoReturn:
    print(f"{code}: {message}", file=sys.stderr)
    sys.exit(1)


def make_deps() -> Deps:
    """The real deps; tests replace this function to inject fakes."""
    return Deps()


def _parser(name: str, *, launches: bool = True) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog=f"superclaude review decide eval {name}", allow_abbrev=False
    )
    parser.add_argument("--study", required=True, help="the committed study folder")
    parser.add_argument(
        "--private", help="the private root (default <data root>/<study_id>)"
    )
    parser.add_argument(
        "--probes-dir", help="default <data root>/<study.json probes_dir or probes>"
    )
    parser.add_argument("--require-committed", action="store_true")
    if launches:
        parser.add_argument(
            "--upstream", help="the gateway upstream URL for each call's proxy"
        )
        parser.add_argument("--isolation", choices=("home", "bare"), default="home")
    return parser


def guarded(fn: Any) -> Any:
    """Turn a named refusal into `CODE: message` on stderr and exit 1."""

    def wrapper(args: list[str]) -> None:
        try:
            fn(args)
        except (
            RunnerError,
            freeze.FreezeError,
            calls.CallsError,
            cases.CaseError,
            proxy.ProxyError,
            evidence.EvidenceError,
            subprocess.TimeoutExpired,
            FileNotFoundError,
            PermissionError,
            UnicodeDecodeError,
        ) as exc:
            die(error_code(exc), str(exc))

    wrapper.__name__, wrapper.__doc__ = fn.__name__, fn.__doc__
    return wrapper


# ---------------------------------------------------------------- the study prelude


@dataclass
class Study:
    committed: Path
    private: Path
    case_root: Path
    cfg: dict[str, Any]
    arms: list[dict[str, Any]]
    root: str
    frozen: Path
    probes_dir: Path | None

    @property
    def pilot(self) -> bool:
        return bool(self.cfg.get("pilot"))

    @property
    def study_id(self) -> str:
        return str(self.cfg["study_id"])

    @property
    def repeats(self) -> int:
        return int(self.cfg.get("repeats", 3))


def frozen_differs(frozen: Path) -> list[str]:
    """Frozen scorer modules and prompts that differ from the installed ones (FR-A-089)."""
    root = frozen / "superclaude"
    bad = []
    for path in sorted(root.rglob("*")):
        if (
            path.is_file()
            and path.suffix in (".py", ".md")
            and path.name != "__init__.py"
        ):
            rel = path.relative_to(root)
            try:
                same = (freeze.PACKAGE_ROOT / rel).read_bytes() == path.read_bytes()
            except OSError:
                same = False
            if not same:
                bad.append(rel.as_posix())
    return bad


def entry_argv(frozen: Path, *args: str) -> list[str]:
    return [
        "uv",
        "run",
        "--no-project",
        "python",
        str(frozen / freeze.ENTRY_FILE),
        *args,
    ]


def _check_entry(frozen: Path, deps: Deps) -> None:
    """Run the frozen entry script and require every module it loads to lie under `frozen/`."""
    if not (frozen / freeze.ENTRY_FILE).is_file():
        die("E-FROZEN-ENTRY", f"{freeze.ENTRY_FILE} is missing from the frozen folder")
    code, out, _ = deps.entry_runner(entry_argv(frozen, "modules"), frozen)
    try:
        modules = json.loads(out.strip().splitlines()[-1])["modules"]
    except (ValueError, IndexError, KeyError, TypeError):
        modules = None
    if (
        code != 0
        or not modules
        or any(not str(m).startswith(str(frozen)) for m in modules)
    ):
        die(
            "E-FROZEN-ENTRY",
            "the frozen entry script did not load its modules from frozen/",
        )


def open_study(
    ns: argparse.Namespace,
    deps: Deps,
    *,
    only_arms: list[str] | None = None,
    check_kinds: bool = False,
    entry: bool = True,
) -> Study:
    """The prelude every command runs first (see the module docstring)."""
    committed = Path(ns.study).absolute()
    try:
        cfg = cases.loads_strict((committed / "study.json").read_text(encoding="utf-8"))
        study_id = cfg["study_id"]
        if not (isinstance(study_id, str) and study_id):
            raise ValueError("study_id")
    except (OSError, cases.CaseError, KeyError, TypeError, ValueError):
        die("E-FREEZE-INPUT", "study.json is missing or has no study_id")
    private = (
        Path(ns.private).absolute() if ns.private else cases.data_root() / study_id
    )
    leak.assert_private_root(private)
    try:
        arms = freeze.load_arms(committed)
    except freeze.FreezeError as exc:
        die(exc.code, str(exc))
    unknown = [a for a in (only_arms or []) if a not in {x["arm_id"] for x in arms}]
    if unknown:
        print(f"unknown arm: {', '.join(unknown)}", file=sys.stderr)
        sys.exit(2)
    if only_arms:
        arms = [a for a in arms if a["arm_id"] in only_arms]
    if check_kinds:
        for arm in arms:
            if arm["kind"] not in ARM_RUNNERS:
                die(
                    "E-ARM-KIND",
                    f"arm {arm['arm_id']} (kind {arm['kind']}): {DECIDE_REFUSAL}",
                )
            for field in ("config", "effort"):
                if not (isinstance(arm.get(field), str) and arm[field]):
                    die(
                        "E-ARMS", f"arm {arm['arm_id']}: {field} must be set explicitly"
                    )
    probes_dir = Path(ns.probes_dir).absolute() if ns.probes_dir else None
    try:
        result = deps.verify(committed, private, probes_dir, bool(ns.require_committed))
    except freeze.FreezeError as exc:
        die(exc.code, str(exc))
    frozen = private / freeze.FROZEN
    differs = frozen_differs(frozen)
    if differs:
        die(
            "E-FROZEN-DIFFERS",
            f"installed copy differs from the frozen copy: {differs[0]}",
        )
    if entry:
        _check_entry(frozen, deps)
    case_root = freeze.case_root_of(private, cfg)  # noqa: SLF001 - one rule for the case folder
    return Study(
        committed,
        private,
        case_root,
        cfg,
        arms,
        str(result["root"]),
        frozen,
        probes_dir,
    )


def calibration_status(study: Study) -> str:
    """`ok`, `failed`, `stale` (another freeze_root) or `missing`."""
    try:
        obj = json.loads(
            (study.private / rj.CALIBRATION_FILE).read_text(encoding="utf-8")
        )
    except (OSError, ValueError):
        return "missing"
    if not isinstance(obj, dict) or obj.get("freeze_root") != study.root:
        return "stale"
    return "ok" if obj.get("passed") is True else "failed"


def _judges(study: Study) -> list[dict[str, Any]]:
    judges = study.cfg.get("judges")
    ok = (
        isinstance(judges, list)
        and judges
        and all(
            isinstance(j, dict)
            and all(
                isinstance(j.get(k), str) and j[k] for k in ("id", "model", "effort")
            )
            for j in judges
        )
    )
    if not ok:
        die("E-NO-JUDGES", "study.json holds no judges with id, model and effort")
    for judge_ in judges:  # refused before any call
        for model in (judge_["model"], str(judge_.get("launch_model") or "")):
            if any(name in model for name in freeze.OUT_OF_TESTING):
                die(
                    "E-NO-JUDGES",
                    f"judge {judge_['id']} is {model}, which is out of all testing",
                )
    return judges


def _supervisor(study: Study, deps: Deps, ns: argparse.Namespace) -> Supervisor:
    settings = deps.settings_path or settings_file(deps.environ)
    upstream = resolve_upstream(ns.upstream, deps.environ, settings)
    if upstream is None:
        die(
            "E-NO-UPSTREAM",
            f"no gateway upstream: pass --upstream, set GW_PROXY_UPSTREAM, or list "
            f"ANTHROPIC_BASE_URL in the env block of {settings}",
        )
    script = study.frozen / "proxy" / freeze.PROXY_REL.name
    if not script.is_file():
        die("E-NO-PROXY", "the frozen proxy script is missing")
    try:
        text = (study.committed / freeze.MANIFEST).read_text(encoding="utf-8")
        want = json.loads(text)["environment"]["proxy_copy"]
    except (FileNotFoundError, KeyError, TypeError):
        want = None  # a study with no record of the copy (hand-made test studies)
    if want and sha256_bytes(script.read_bytes()) != want:
        die("E-FREEZE-MISMATCH", "the frozen proxy script differs from freeze.json")
    guard = InputGuard()
    guard.track(script)
    for _, rel in freeze.LAUNCHERS:
        guard.track(freeze.PACKAGE_ROOT / rel)
    return DecideSupervisor(
        study.private,
        study_id=study.study_id,
        freeze_root=study.root,
        deps=deps,
        upstream=upstream,
        proxy_script=script,
        slots=int(study.cfg.get("proxy_slots", 3)),
        bare=ns.isolation == "bare",
        guard=guard,
    )


# ---------------------------------------------------------------- model-input path builders


def build_v0_prompt(v0_text: str, request: dict[str, Any]) -> str:
    """The v0 prompt (from the frozen copy) with the request JSON after `REQUEST:`."""
    return v0_text + json.dumps(request, indent=2, ensure_ascii=False) + "\n"


def build_chair_call_prompt(
    v0_text: str, request: dict[str, Any], seats: list[tuple[str, str]]
) -> str:
    """The chair prompt (`judge.build_chair_prompt`), the request, then `Seat A:`... with each
    seat's raw reply in the seeded order (FR-A-040). Nothing names a model."""
    head = judge.build_chair_prompt(v0_text).rstrip("\n")
    shown = "\n\n".join(f"Seat {label}:\n{reply.strip()}" for label, reply in seats)
    return f"{head}\n\n{json.dumps(request, indent=2, ensure_ascii=False)}\n\n{shown}\n"


def build_call_request(
    base: dict[str, Any], *, run_id: str, out_dir: Path, config: str, sources: list[str]
) -> dict[str, Any]:
    """The prebuilt `decide-request/1` of a case, made ready for one call (FR-A-050)."""
    request = copy.deepcopy(base)
    request.update(
        run_id=run_id,
        output_dir=str(out_dir),
        config=config,
        origin={"kind": "eval", "requested_by": "decide-eval"},
        sources=sources,
    )
    problems = contract.validate_request(request)
    if problems:
        raise RunnerError(
            "the call request is not valid: " + "; ".join(problems), "E-REQUEST"
        )
    return request


def _request_text(request: dict[str, Any]) -> str:
    # Key order is kept (not sorted): the prompt shows the request in this order, and a resumed
    # call rebuilds its prompt from this file, so a reloaded request must dump the same way.
    return json.dumps(request, indent=2) + "\n"


def _rows_of(reply: str | None) -> list[Any] | None:
    """The reply's `decisions` list, or None when it is not one JSON object with that list.
    Nothing is repaired (a failed row follows from None)."""
    try:
        obj = cases.loads_strict((reply or "").strip())
    except cases.CaseError:
        return None
    rows = obj.get("decisions") if isinstance(obj, dict) else None
    return rows if isinstance(rows, list) else None


def _write_result(
    path: Path,
    request: dict[str, Any],
    rows: list[Any] | None,
    models: Path,
    started: str,
    finished: str,
) -> None:
    with _RESULT_LOCK, redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
        code = contract.write_result(path, request, rows, models, started, finished)
    if code not in (contract.EXIT_READY, contract.EXIT_PARTIAL):
        raise RunnerError(
            f"result.json could not be written (contract exit {code})", "E-RESULT"
        )


def _finish_arm(request: dict[str, Any]) -> Any:
    def finish(
        sup: Supervisor, unit: Unit, reply: str | None, valid: bool
    ) -> dict[str, Any]:
        """A VALID call gets its `result.json`; a parse failure is a failed row, never a retry."""
        if not valid:
            return {}
        path = unit.base / "out" / "result.json"
        if not path.exists():
            stamp = sup.deps.stamp()
            started = json.loads(
                (unit.eval_dir / "timing.json").read_text(encoding="utf-8")
            )
            _write_result(
                path,
                request,
                _rows_of(reply),
                unit.models_path,
                started["started_at"],
                stamp,
            )
        row = json.loads(path.read_text(encoding="utf-8"))["decisions"][0]
        failed = row["status"] == "failed"
        return {"failed": failed, "cause": row["rationale"] if failed else None}

    return finish


# ---------------------------------------------------------------- one study run


class Run:
    """The state of one `run` command: cases, requests, models and the arm cells."""

    def __init__(
        self, study: Study, sup: Supervisor, arms: list[dict[str, Any]]
    ) -> None:
        self.study, self.sup, self.deps = study, sup, sup.deps
        self.arm_ids = [a["arm_id"] for a in arms]
        self.arms = {a["arm_id"]: a for a in arms}
        self.stopped: dict[str, dict[str, Any]] = {}
        guard = sup.guard
        self.v0_text = guard.read(study.frozen / "v0-prompt.md").decode("utf-8")
        if any(a["kind"] == "v0-panel" for a in arms):
            frozen_chair = (
                study.frozen
                / "superclaude/cli/review/decide/eval/data"
                / freeze.CHAIR_NAME
            )
            if guard.read(frozen_chair).decode("utf-8") != judge.read_prompt(
                freeze.CHAIR_NAME
            ):
                raise InputChanged(
                    "the installed chair paragraph differs from its frozen copy"
                )
        self.models: dict[str, list[str]] = {}
        self.preflight_refused: set[tuple[str, int]] = set()  # decide arm, repeat
        for arm in arms:
            if (
                arm["kind"] == "decide"
            ):  # an unknown configuration stops before any call
                try:
                    decide_arm.check_config(arm["config"])
                except ValueError as exc:
                    raise RunnerError(f"arm {arm['arm_id']}: {exc}", "E-ARMS") from exc
            if arm["kind"] == "decide" and arm["config"] in decide_arm.rs.DIRECT_SEATS:
                self.models[arm["arm_id"]] = []  # a direct seat: nothing is resolved
                continue
            raw = guard.read(study.committed / "resolved" / f"{arm['arm_id']}.json")
            reviewers = json.loads(raw)["reviewers"]
            self.models[arm["arm_id"]] = [str(r["model"]) for r in reviewers]
        for arm in arms:  # refused before any call
            direct = decide_arm.rs.DIRECT_SEATS.get(arm["config"], "")
            seats = self.models[arm["arm_id"]] or [direct]
            if arm["kind"] == "decide" and decide_arm.ORCHESTRATOR in seats:
                raise RunnerError(
                    f"arm {arm['arm_id']} seats {decide_arm.ORCHESTRATOR}, the model "
                    "that runs the session",
                    "E-ARMS",
                )
            for seat in [*seats, *map(str, (arm.get("launch_models") or {}).values())]:
                if any(name in seat for name in freeze.OUT_OF_TESTING):
                    raise RunnerError(
                        f"arm {arm['arm_id']} seats {seat}, which is out of all testing",
                        "E-ARMS",
                    )
        folder = study.case_root / "cases"
        self.publics = {c["case_id"]: c for c in cases.load_public_dir(folder)}
        self.requests: dict[str, dict[str, Any]] = {}
        for cid, public in self.publics.items():
            guard.track(folder / f"{cid}.public.json")
            for ex in public["excerpts"]:
                guard.track(ex["text_file"])
            try:
                self.requests[cid] = json.loads(
                    guard.read(study.case_root / "requests" / f"{cid}.json")
                )
            except OSError as exc:
                raise RunnerError(
                    f"no prebuilt request for {cid}", "E-NO-REQUEST"
                ) from exc
        self.case_ids = sorted(self.publics)

    # ------------------------------------------------------------ paths and units

    def run_dir(self, arm_id: str, case_id: str, repeat: int) -> Path:
        return self.study.private / "runs" / arm_id / case_id / f"run-{repeat}"

    def keys_of(self, arm_id: str, case_id: str, repeat: int) -> list[UnitKey]:
        if self.arms[arm_id]["kind"] == "v0":
            names = ["v0"]
        elif self.arms[arm_id]["kind"] == "decide":
            names = decide_arm.unit_names(self.models[arm_id])
        else:
            names = [f"seat-{i}" for i in range(1, len(self.models[arm_id]) + 1)] + [
                "chair"
            ]
        return [UnitKey(arm_id, case_id, repeat, n) for n in names]

    def planned_keys(self, arm_id: str, case_id: str, repeat: int) -> list[UnitKey]:
        """`keys_of`, minus the chair of a cell already recorded `failed` (its chair never runs)."""
        keys = self.keys_of(arm_id, case_id, repeat)
        try:
            rec = json.loads(
                (
                    self.run_dir(arm_id, case_id, repeat) / "eval/complete.json"
                ).read_text(encoding="utf-8")
            )
        except (OSError, ValueError):
            return keys  # no record, or one `verified` will refuse when the cell is reached
        if isinstance(rec, dict) and rec.get("unit") == "cell" and rec.get("failed"):
            return [k for k in keys if k.unit != "chair"]
        return keys

    def arm_unit(
        self, arm: dict[str, Any], cid: str, rep: int, name: str, *, role: str, model: str,
        base: Path, builder: Any,
    ) -> Unit:  # fmt: skip
        out_dir, eval_dir = base / "out", base / "eval"
        saved = out_dir / "request.json"
        if saved.is_file():  # a resumed call keeps its first request (identical inputs)
            request = json.loads(saved.read_text(encoding="utf-8"))
        else:
            stamp = self.deps.now().strftime("%Y%m%dT%H%M%SZ")
            tail = "" if name in ("v0", "chair") else f"-{name}"
            run_id = re.sub(
                r"[^A-Za-z0-9._-]",
                "_",
                f"{stamp}-{self.study.study_id}-{arm['arm_id']}-{cid}-r{rep}{tail}",
            )
            request = build_call_request(
                self.requests[cid],
                run_id=run_id,
                out_dir=out_dir,
                config=arm["config"],
                sources=[e["text_file"] for e in self.publics[cid]["excerpts"]],
            )
        return Unit(
            key=UnitKey(arm["arm_id"], cid, rep, name),
            role=role,
            config=arm["config"],
            arm_kind=arm["kind"],
            model=model,
            launch=str((arm.get("launch_models") or {}).get(model, model)),
            effort=arm["effort"],
            prompt=builder(request),
            run_id=request["run_id"],
            base=base,
            eval_dir=eval_dir,
            models_path=out_dir / "models.jsonl",
            completion=eval_dir / "complete.json",
            inputs={"out/request.json": _request_text(request)},
            finish=_finish_arm(request),
        )

    # ------------------------------------------------------------ cells

    def cell(self, arm: dict[str, Any], cid: str, rep: int) -> None:
        ARM_RUNNERS[arm["kind"]](self, arm, cid, rep)

    def marker(
        self,
        base: Path,
        started: str,
        *,
        valid: bool,
        reason: str,
        failed: bool = False,
    ) -> None:
        """The cell's completion record when no chair ran (a failed or INVALID seat)."""
        files = [
            rel
            for rel in ("out/result.json", "out/request.json")
            if (base / rel).is_file()
        ]
        rec = {
            "schema": COMPLETE_SCHEMA,
            "freeze_root": self.study.root,
            "complete": True,
            "unit": "cell",
            "valid": valid,
            "failed": failed,
            "reason": reason,
            "outputs": {rel: sha256_file(base / rel) for rel in files},
        }
        write_json_atomic(
            base / "eval" / "timing.json",
            {
                "freeze_root": self.study.root,
                "started_at": started,
                "ended_at": self.deps.stamp(),
            },
        )
        write_json_atomic(base / "eval" / "complete.json", rec)

    def seat_failed(
        self,
        arm: dict[str, Any],
        cid: str,
        rep: int,
        base: Path,
        failed: list[tuple[str, Any]],
        started: str,
    ) -> None:
        """FR-A-046: a VALID seat whose row failed makes the repeat `failed`, with the seat named."""
        out_dir = base / "out"
        request = build_call_request(
            self.requests[cid],
            run_id=re.sub(
                r"[^A-Za-z0-9._-]",
                "_",
                f"{started}-{self.study.study_id}-{arm['arm_id']}-{cid}-r{rep}",
            ),
            out_dir=out_dir,
            config=arm["config"],
            sources=[e["text_file"] for e in self.publics[cid]["excerpts"]],
        )
        atomic_write(out_dir / "request.json", _request_text(request))
        scratch = base / "eval" / "scratch-result"
        shutil.rmtree(scratch, ignore_errors=True)  # a rerun after a stop starts clean
        _write_result(
            scratch / "result.json",
            request,
            None,
            out_dir / "models.jsonl",
            started,
            self.deps.stamp(),
        )
        result = json.loads((scratch / "result.json").read_text(encoding="utf-8"))
        names = ", ".join(n for n, _ in failed)
        result["decisions"][0]["rationale"] = (
            f"seat {names} failed: {failed[0][1].cause}"
        )
        write_json_atomic(out_dir / "result.json", result)
        for leftover in scratch.iterdir():
            leftover.unlink()
        scratch.rmdir()
        self.marker(
            base, started, valid=True, failed=True, reason=f"seat {names} failed"
        )

    # ------------------------------------------------------------ the repeats

    def verify(self) -> None:
        try:
            now = self.deps.verify(
                self.study.committed, self.study.private, self.study.probes_dir, False
            )
        except freeze.FreezeError as exc:
            raise RunnerError(str(exc), exc.code) from exc
        if str(now["root"]) != self.study.root:
            raise RunnerError(
                "the freeze root changed during the run", "E-FREEZE-MISMATCH"
            )

    def stop_arms(self) -> None:
        """FR-A-057: an arm whose INVALID cases exceed 10 percent of n is stopped and reported."""
        n = len(self.case_ids)
        units = calls.effective_units(self.sup.snapshot())
        for aid in self.arm_ids:
            if aid in self.stopped:
                continue
            bad: Counter[str] = Counter()
            for (arm, cid, _), cell in units.items():
                if arm == aid and any(
                    e["state"] == "complete-invalid" for e in cell.values()
                ):
                    bad[cid] += 1
            needed = min(MIN_VALID_REPEATS, self.study.repeats)
            invalid_cases = sum(
                1 for c in self.case_ids if self.study.repeats - bad[c] < needed
            )
            if invalid_cases * 10 > n:
                self.stopped[aid] = {
                    "status": "INVALID",
                    "invalid_cases": invalid_cases,
                    "n": n,
                }
                closed = self.sup.close_pending(aid)
                self.sup.departure(
                    f"arm {aid} stopped: {invalid_cases} of {n} cases INVALID after retries "
                    f"(more than 10 percent); {closed} pending call(s) closed"
                )

    def execute(self, repeats: list[int]) -> None:
        sup = self.sup
        sup.plan(
            key
            for rep in repeats
            for aid in self.arm_ids
            for cid in self.case_ids
            for key in self.planned_keys(aid, cid, rep)
        )
        # A resumed run (an explicit later `--repeat`) starts with an empty stopped set: derive
        # it from the recorded calls first, so a stopped arm's calls are not launched again.
        self.stop_arms()
        for rep in repeats:
            self.verify()  # before each repeat, the first included
            active = [a for a in self.arm_ids if a not in self.stopped]
            with ThreadPoolExecutor(max_workers=sup.slot_count) as pool:
                futures = [
                    pool.submit(self.cell, self.arms[aid], cid, rep)
                    for cid, aid in run_order(
                        self.study.root, rep, self.case_ids, active
                    )
                ]
                sup.gather(futures)
            self.stop_arms()
        if self.stopped:
            write_json_atomic(
                self.study.private / ARM_STATUS_FILE,
                {"freeze_root": self.study.root, "arms": self.stopped},
            )


def _cell_v0(run: Run, arm: dict[str, Any], cid: str, rep: int) -> None:
    aid = arm["arm_id"]
    unit = run.arm_unit(
        arm, cid, rep, "v0", role="v0", model=run.models[aid][0],
        base=run.run_dir(aid, cid, rep), builder=lambda req: build_v0_prompt(run.v0_text, req),
    )  # fmt: skip
    run.sup.run_unit(unit)


def _cell_panel(run: Run, arm: dict[str, Any], cid: str, rep: int) -> None:
    """Seats in parallel, then the chair on their replies (FR-A-040, FR-A-046)."""
    aid, sup = arm["arm_id"], run.sup
    base = run.run_dir(aid, cid, rep)
    done = base / "eval" / "complete.json"
    chair_key = UnitKey(aid, cid, rep, "chair")
    if done.is_file():
        rec = sup.verified(done, base, f"{aid}/{cid}/run-{rep}")
        if rec.get("unit") == "cell" and rec.get("failed"):
            sup.drop(
                chair_key
            )  # a stop after the cell record, before the chair was dropped
        return
    models = run.models[aid]
    names = [f"seat-{i}" for i in range(1, len(models) + 1)]
    seats = [
        run.arm_unit(
            arm, cid, rep, name, role="seat", model=model, base=base / "seats" / name,
            builder=lambda req: build_v0_prompt(run.v0_text, req),
        )
        for name, model in zip(names, models)
    ]  # fmt: skip
    started = run.deps.stamp()
    with ThreadPoolExecutor(max_workers=len(seats)) as pool:
        outcomes = sup.gather([pool.submit(sup.run_unit, u) for u in seats])
    if any(o.state == "interrupted" for o in outcomes):
        return  # listed by the supervisor; blocks scoring
    invalid = [n for n, o in zip(names, outcomes) if o.state == "invalid"]
    if invalid:
        sup.set_state(chair_key, 1, "complete-invalid")
        run.marker(
            base, started, valid=False, reason=f"seat INVALID: {', '.join(invalid)}"
        )
        return
    failed = [(n, o) for n, o in zip(names, outcomes) if o.failed]
    if failed:
        # The result row and the cell record come first; the chair's pending entry (which blocks
        # scoring) is dropped last, so a stop in between never leaves an answered repeat with
        # no result and nothing open.
        run.seat_failed(arm, cid, rep, base, failed, started)
        sup.drop(chair_key)  # the chair never runs on fewer drafts
        return
    rows = []
    for name, outcome in zip(names, outcomes):
        mine = calls.read_calls(base / "seats" / name / "out" / "models.jsonl")
        rows.extend(r for r in mine if r["call_id"] == outcome.record["call_id"])
    reasons = evidence.panel_independence(rows)
    if reasons:
        sup.set_state(chair_key, 1, "complete-invalid")
        run.marker(base, started, valid=False, reason="; ".join(reasons))
        return
    seed = hashlib.sha256(f"{run.study.root}|{cid}|{rep}".encode()).hexdigest()
    replies = dict(zip(names, (o.reply or "" for o in outcomes)))
    shown = [(chr(ord("A") + i), replies[n]) for i, n in enumerate(seeded(seed, names))]
    chair = run.arm_unit(
        arm, cid, rep, "chair", role="chair", model=models[0], base=base,
        builder=lambda req: build_chair_call_prompt(run.v0_text, req, shown),
    )  # fmt: skip
    sup.run_unit(chair)


ARM_RUNNERS = {"v0": _cell_v0, "v0-panel": _cell_panel, "decide": decide_arm.run_cell}


# ---------------------------------------------------------------- the commands


@guarded
def run_main(args: list[str]) -> None:
    """`run --study <dir> [--private <dir>] [--arm <id>]... [--repeat <i>]... [--upstream <url>]`.

    Verifies, refuses a scored study that has not passed calibration (`E-CALIBRATION-FAILED`,
    `E-CALIBRATION-REQUIRED`; a `pilot: true` study is exempt from that and nothing else),
    refuses a `decide` arm whose configuration has no panel file and is not direct, then runs
    every (repeat, case, arm) cell under one supervisor. Exit 0; 1 on a named refusal, an arm stopped INVALID or a call left
    interrupted; 2 on usage.
    """
    parser = _parser("run")
    parser.add_argument("--arm", action="append", default=[])
    parser.add_argument("--repeat", action="append", type=int, default=[])
    ns = parser.parse_args(args)
    deps = make_deps()
    study = open_study(ns, deps, only_arms=ns.arm or None, check_kinds=True)
    if not study.pilot:
        status = calibration_status(study)
        if status == "failed":
            die(
                "E-CALIBRATION-FAILED",
                "calibration.json says a judge failed; a scored study does not run",
            )
        if status != "ok":
            die(
                "E-CALIBRATION-REQUIRED",
                f"calibration is {status}: run eval calibrate first",
            )
    repeats = sorted(set(ns.repeat)) or list(range(1, study.repeats + 1))
    if any(r < 1 or r > study.repeats for r in repeats):
        print(f"--repeat must be from 1 to {study.repeats}", file=sys.stderr)
        sys.exit(2)
    sup = _supervisor(study, deps, ns)
    with sup:
        run = Run(study, sup, study.arms)
        run.execute(repeats)
        arm_ids = {a["arm_id"] for a in study.arms}
        open_units = [
            e
            for e in calls.blocking_calls(sup.state)
            if e["arm_id"] in arm_ids and e["repeat"] in repeats
        ]
    if run.stopped:
        die(
            "E-ARM-INVALID", "arm(s) stopped INVALID: " + ", ".join(sorted(run.stopped))
        )
    if sup.interrupted:
        die(
            "E-CALLS-OPEN",
            f"{len(sup.interrupted)} call(s) interrupted, listed in departures.md",
        )
    if open_units:
        die(
            "E-UNITS-PENDING",
            f"{len(open_units)} unit(s) of this run are not finished, listed in departures.md",
        )
    print(f"run ok freeze_root={study.root}")
    sys.exit(0)


@guarded
def calibrate_main(args: list[str]) -> None:
    """`calibrate --study <dir> [--private <dir>] [--probes-dir <dir>] [--upstream <url>]`.

    LR-2 (FR-A-066): each judge, both orders, over the frozen probes; writes
    `calibration.json` and prints the sets present. Exit 0 when every judge passes every set
    present (the 19-item form or the 14-item form with no real set); 1 with
    `E-CALIBRATION-FAILED` otherwise (also when the set counts match neither form)."""
    ns = _parser("calibrate").parse_args(args)
    deps = make_deps()
    study = open_study(ns, deps)
    judges = _judges(study)
    folder = study.probes_dir or freeze.probes_folder(study.private, study.cfg)
    try:
        probe_list = rj.load_probes(folder)
    except cases.CaseError as exc:
        die("E-CALIBRATION-FAILED", f"the probes cannot be read: {exc}")
    sup = _supervisor(study, deps, ns)
    with sup:
        units = rj.calibration_units(
            private=study.private, study_id=study.study_id, freeze_root=study.root,
            probe_list=probe_list, judges=judges,
        )  # fmt: skip
        if rj.probe_counts_ok(probe_list):
            sup.plan(u.key for u in units)
            sup.run_parallel(units)
        result = rj.evaluate_calibration(
            study.private, probe_list, judges, study.study_id, study.root
        )
        write_json_atomic(study.private / rj.CALIBRATION_FILE, result)
    print(f"calibrate sets_present={','.join(result['sets_present']) or 'none'}")
    if sup.interrupted:
        die("E-CALLS-OPEN", f"{len(sup.interrupted)} call(s) interrupted")
    if not result["passed"]:
        failed = sorted(j for j, r in result["judges"].items() if not r["passed"])
        die(
            "E-CALIBRATION-FAILED",
            f"judge(s) failed calibration: {', '.join(failed) or 'probe set'}",
        )
    print(f"calibrate ok freeze_root={study.root}")
    sys.exit(0)


@guarded
def judge_main(args: list[str]) -> None:
    """`judge --study <dir> [--private <dir>] [--upstream <url>]`.

    Verifies, builds the pair list from the results and the keys (supervisor only), then runs
    the four judge calls of each pair and writes `judgments/<case>/<pair_key>/<judge>-<order>/`.
    Exit 0; 1 on a named refusal or an interrupted call; 2 on usage."""
    ns = _parser("judge").parse_args(args)
    deps = make_deps()
    study = open_study(ns, deps)
    judges = _judges(study)
    sup = _supervisor(study, deps, ns)
    with sup:
        arm_ids = [a["arm_id"] for a in study.arms if a["kind"] in ARM_RUNNERS]
        pairs = rj.build_pair_list(
            study.case_root, study.private, arm_ids, sup.state, study.repeats
        )
        units = rj.judge_units(
            private=study.private, case_root=study.case_root, study_id=study.study_id,
            freeze_root=study.root, pairs=pairs, judges=judges, guard=sup.guard,
        )  # fmt: skip
        sup.plan(u.key for u in units)
        sup.run_parallel(units)
    if sup.interrupted:
        die("E-CALLS-OPEN", f"{len(sup.interrupted)} call(s) interrupted")
    print(f"judge ok calls={len(units)} freeze_root={study.root}")
    sys.exit(0)


@guarded
def score_main(args: list[str]) -> None:
    """`score --study <dir> [--private <dir>] [--public-dir <dir>] [--isolation-ok] [--now <t>]`.

    Verifies, then runs `frozen_entry.py score` from `frozen/`, which calls
    `score.score_study` and its guards (`E-ALREADY-SCORED`, `E-CALLS-OPEN`, `E-FREEZE-ROOT`...).
    The study files the scorer reads are copied beside the cases when the committed folder
    and the private root differ. A study with `case_dir` has its `cases/` and `keys/` linked into
    the private root for the length of the call (`case_view`), so the audit and the frozen scorer
    read the hashed case folder. Exit 0; 1 on a named refusal; 2 on usage."""
    parser = _parser("score", launches=False)
    parser.add_argument("--public-dir")
    parser.add_argument("--isolation-ok", action="store_true")
    parser.add_argument("--now")
    ns = parser.parse_args(args)
    deps = make_deps()
    study = open_study(ns, deps, entry=False)
    with case_view(study.private, study.case_root):
        _score_frozen(study, ns, deps)


def _score_frozen(study: Study, ns: argparse.Namespace, deps: Deps) -> NoReturn:
    """The audit, the study-file copy and the frozen scorer run of `score_main` (always ends
    with `sys.exit`, so `case_view` removes its links on the way out)."""
    # The six-word audit gates scoring: `eval audit` says "scoring is blocked" on a hit, so
    # scoring runs the same audit and refuses on a hit (it never reads a saved result).
    try:
        audit_hits, _, _ = leak.audit_study(study.private)
    except cases.CaseError as exc:
        die(exc.code, str(exc))
    if audit_hits:
        die(
            "E-AUDIT-HIT",
            f"{len(audit_hits)} hit(s) of owner words in the arm and judge prompts; scoring is blocked",
        )
    public_dir = ns.public_dir or (
        str(study.committed) if study.committed != study.private else None
    )
    if public_dir:  # the frozen entry runs inside `frozen/`
        public_dir = str(Path(public_dir).resolve())
    if study.committed != study.private:
        for name in ("study.json", "arms.json", "analysis-plan.md"):
            src, dst = study.committed / name, study.private / name
            if not src.is_file():
                continue
            if dst.exists() and dst.read_bytes() != src.read_bytes():
                die(
                    "E-STUDY-COPY",
                    f"{name} in the private root differs from the committed copy",
                )
            if not dst.exists():
                dst.write_bytes(src.read_bytes())
    extra = ["--public-dir", public_dir] if public_dir else []
    if ns.now:
        extra += ["--now", ns.now]
    if calibration_status(study) == "ok":
        extra.append("--calibration-passed")
    if ns.isolation_ok:
        extra.append("--isolation-ok")
    code, _, err = deps.entry_runner(
        entry_argv(
            study.frozen,
            "score",
            "--study",
            str(study.private),
            "--freeze-root",
            study.root,
            *extra,
        ),
        study.frozen,
    )
    if code != 0:
        print(err.strip(), file=sys.stderr)
        die("E-SCORE", f"the frozen scorer exited {code}")
    print(f"score ok freeze_root={study.root}")
    sys.exit(0)

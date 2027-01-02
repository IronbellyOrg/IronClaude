"""The `decide` arm kind of the eval (LIVE layer): one Claude session runs the pipeline of one case.

`freeze` copies the skill, the command, the seat files and the tier file into `frozen/decide/`
and resolves the arm's panel there. `run` then, for each cell:

1. writes one `preflight-record.json` per arm and repeat (one smoke call per picker id), which
   the case request names as `preflight_ref`;
2. builds a launch profile outside the private root: a private HOME holding the frozen copies, an
   empty working folder, the case's excerpts in a small checkout, and the run folder;
3. starts one session with its own proxy and log, and reads back only `result.json` and the file
   it names as `models_path`.

The units of a cell are the seats of the arm's configuration (`seat-1`, ...). Each gets one
evidence row in `seats/<unit>/out/models.jsonl` that sums every pipeline call of that seat.
Served means proven by the runner's own proxy log, never by the session's rows. A call of no
seat (collector, reader, grader) counts with none; when the log does not prove it, every unit
of the cell is invalid.
`score` adds only the input and output tokens and the seconds of these rows. The cost of a
`decide` arm is not that number: it is the four token counters and `wall_s` summed over the
pipeline's own rows, kept as `eval/attempt-N/session-models.jsonl`. `score` also adds the
tokens and seconds of the calls of no seat, which the runner writes to `out/helpers.json`.

A cell is invalid when the session ran another panel than the frozen one. An infrastructure
fault (a seat served by another model, by none or by an unknown one, a timeout, a crash before
any reply) is retried at most twice.

The permission rules limit Claude's own tools. They do not bind a file that a program opens
itself, so the session's `superclaude` is a launcher (`guarded_cli`) that limits the files the
program opens. `test_decide_permissions.py` checks the rules against the installed `claude`
command with a local stub and is skipped where none is installed (CI); `test_decide_arm.py`
checks the launcher everywhere; Task 11 still checks the profile live.
"""

from __future__ import annotations

import contextlib
import errno
import json
import math
import os
import platform
import re
import sys
import tempfile
import threading
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from superclaude.cli.review import panel as pnl
from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.eval import calls, case_audit, cases, evidence
from superclaude.cli.review.decide.eval.runner_env import (
    ISOLATION_ARGS,
    MODEL_ENV,
    RETRY_DELAYS,
    RunnerError,
    atomic_write,
    build_call_env,
    redact,
    write_json_atomic,
)
from superclaude.cli.review.decide.eval.runner_supervisor import UnitKey, call_prefix
from superclaude.cli.review.decide.pipeline import models
from superclaude.cli.review.decide.pipeline import preflight as pf
from superclaude.cli.review.decide.pipeline import resolve as rs

ORCHESTRATOR = "muse-spark-1.3"  # a model no seat of a study uses
SESSION_TIMEOUT_S = 1800
MAX_TURNS = 80
MAX_ATTEMPTS = 1 + len(RETRY_DELAYS)
# `Skill` and `Write` are what `/sc:decide` itself needs to load its skill and save replies.
TOOLS = "Agent,Skill,Read,Grep,Glob,Write,Bash"
SKILL = "sc-decide-protocol"
FROZEN_DIR = "decide"  # under `frozen/`
TIERS_NAME = "tiers.json"
FLAGS = {
    "env": rs.ENV,
    "strict_distinct": rs.STRICT_DISTINCT,
    "kind": rs.KIND,
    "hard_exclude_class": [],
}
INFRA = ("substituted", "unserved", "unknown")  # served-model statuses that are retried
_SERIAL = (
    threading.Lock()
)  # one decide session at a time: one call per picker id in flight


# ---------------------------------------------------------------- freeze


def source_files(pkg: Path) -> dict[str, Path]:
    """What a decide arm loads, by its path under `frozen/decide/`."""
    skill = pkg / "skills" / SKILL
    files = {
        f"skills/{SKILL}/{p.relative_to(skill).as_posix()}": p
        for p in sorted(skill.rglob("*"))
        if p.is_file() and "__pycache__" not in p.parts
    }
    files["commands/sc/decide.md"] = pkg / "commands" / "decide.md"
    for p in sorted((pkg / "agents").glob("decide-*.md")):
        files[f"agents/{p.name}"] = p
    files[TIERS_NAME] = pkg / "cli" / "review" / "data" / "review-tiers.default.json"
    return files


def write_frozen(frozen: Path, pkg: Path) -> None:
    for rel, src in source_files(pkg).items():
        dest = frozen / FROZEN_DIR / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(src.read_bytes())


def frozen_files(frozen: Path) -> list[Path]:
    return sorted(p for p in (frozen / FROZEN_DIR).rglob("*") if p.is_file())


def check_config(config: Any) -> None:
    """A decide arm runs a configuration of the skill's `panels/` folder or a direct one."""
    if not (
        isinstance(config, str) and (rs.needs_panel(config) or rs.is_direct(config))
    ):
        raise ValueError(
            f"configuration {config!r} is not defined in the skill's panels"
        )


def resolve(config: str, study_id: str, frozen: Path) -> dict[str, Any]:
    root = frozen / FROZEN_DIR
    resolution, _ = rs.resolve_panel(
        config,
        run_id=study_id,
        panel_dir=root / "skills" / SKILL / "panels",
        tiers_path=root / TIERS_NAME,
    )
    if any(r["model"] == ORCHESTRATOR for r in resolution["reviewers"]):
        raise ValueError(f"a seat resolves to {ORCHESTRATOR}, the orchestrator model")
    return resolution


def environment() -> str:
    return platform.python_version()


# ---------------------------------------------------------------- units


def unit_names(seat_models: list[str]) -> list[str]:
    """One unit per seat; a direct configuration has one seat and no resolution."""
    return [f"seat-{i}" for i in range(1, max(1, len(seat_models)) + 1)]


def _reviewers(run: Any, arm: dict[str, Any]) -> list[dict[str, Any]]:
    """The frozen reviewers, the `quick` anchor first (the order `quick-run` calls them in)."""
    if rs.is_direct(arm["config"]):
        return []
    path = run.study.committed / "resolved" / f"{arm['arm_id']}.json"
    reviewers = json.loads(run.sup.guard.read(path))["reviewers"]
    return sorted(reviewers, key=lambda r: r.get("slot_id") != "quick")


# ---------------------------------------------------------------- what the session may run

_WRITE = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND
_TWO_PATHS = ("os.rename", "os.link", "os.symlink")


def bash_allow(config: str) -> tuple[str, ...]:
    """The Bash rules of an arm: only the `decide` subcommands its depth needs."""
    names = ["intake", "preflight"]
    if config in rs.FULL_PIPELINE:
        names += ["contract", "legend", "evidence", "deps", "claims", "pack", "render"]
        names += ["blind-score", "finalize", "models-ledger"]
    else:
        names.append("quick-run")
    return (
        "Bash(superclaude review decide --help*)",
        "Bash(test *)",  # the skill's link checks
        *(f"Bash(superclaude review decide {name} *)" for name in names),
    )


def guarded_cli(scratch: str, log: str, closed: list[str], home: str) -> None:
    """The session's `superclaude`: permission rules do not bind files a program opens itself.

    It writes only in the run folder. It does not read `closed` or the real home, except the
    session's scratch folder, its own proxy log and the program's own code.
    shortcut: the hook does not follow a child process. The quick paths an arm runs start
    none; the full pipeline's evidence check starts `gh` to read a listed comment."""
    from superclaude.cli.main import main

    # The eval measures every quick and direct path, most of them switched off for normal
    # use, and refuses the full pipeline: so a request with no `config` and no `depth` is `v0`.
    contract.NOT_READY = rs.FULL_PIPELINE

    def real(p: Any) -> Path:
        return Path(os.path.realpath(os.fsdecode(p)))

    def under(p: Path, roots: list[Path]) -> bool:
        return any(p.is_relative_to(r) for r in roots)

    mine, out = [real(scratch)], [real(Path(scratch) / "run")]
    logs = {real(log), real(log + ".1")}
    shut, own_home = [real(p) for p in closed], [real(home)]
    code = [real(p) for p in (*sys.path, sys.prefix, sys.base_prefix) if p]

    def may(p: Path, write: bool) -> bool:
        if write:
            return under(p, out) or str(p) == os.devnull
        if under(p, mine) or p in logs:
            return True
        return not (under(p, shut) or (under(p, own_home) and not under(p, code)))

    def check(event: str, args: tuple[Any, ...]) -> None:
        if event == "open":
            paths, write = args[:1], bool((args[2] or 0) & _WRITE)
        elif event in ("os.mkdir", "os.remove"):
            paths, write = args[:1], True
        elif event in _TWO_PATHS:
            paths, write = args[:2], True
        else:
            return
        for given in paths:
            if not isinstance(given, int) and not may(real(given), write):
                raise PermissionError(errno.EACCES, "outside this session's folders")

    sys.dont_write_bytecode = True
    sys.addaudithook(check)
    main()


def _write_cli(scratch: Path, log: Path, closed: list[str], home: str) -> None:
    """`scratch/bin/superclaude`, the launcher the session's `PATH` finds first."""
    launcher = scratch / "bin" / "superclaude"
    launcher.parent.mkdir(parents=True, exist_ok=True)
    launcher.write_text(
        f"#!{sys.executable} -B\n"
        f"from {__name__} import guarded_cli\n"
        f"guarded_cli({str(scratch)!r}, {str(log)!r}, {closed!r}, {home!r})\n",
        encoding="utf-8",
    )
    launcher.chmod(0o755)


# ---------------------------------------------------------------- the launch profile


def build_profile(
    run: Any,
    arm: dict[str, Any],
    scratch: Path,
    url: str,
    proxy_log: Path,
) -> dict[str, str]:
    """The private HOME, the settings and the call environment of one session.

    Every value is set by override: the process class copies the parent environment."""
    sup, deps = run.sup, run.deps
    env = build_call_env(scratch, url, ORCHESTRATOR, sup.gateway)
    claude = scratch / "home" / ".claude"
    frozen = run.study.frozen / FROZEN_DIR
    for path in frozen_files(run.study.frozen):
        rel = path.relative_to(frozen)
        dest = scratch / TIERS_NAME if rel.as_posix() == TIERS_NAME else claude / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        data = sup.guard.read(path)
        if rel.parts[0] in ("skills", "commands") and path.suffix == ".md":
            # it grants tools on top of the settings below, `Write` anywhere among them
            data = re.sub(rb"(?m)^allowed-tools:.*\n", b"", data)
        dest.write_bytes(data)
    _generate_seats(claude / "agents", _reviewers(run, arm), scratch / TIERS_NAME)
    for name in MODEL_ENV[
        1:
    ]:  # keep the parent's targets for the other aliases; `haiku` is pinned below
        env.pop(name, None)
    # the constant agents launch `haiku`, which a tier workspace may answer with GLM
    env["ANTHROPIC_DEFAULT_HAIKU_MODEL"] = case_audit.READER_MODEL
    env[pf.REMAP_VAR] = ""  # empty, not removed: see the docstring
    env["SUPERCLAUDE_REVIEW_TIERS"] = str(scratch / TIERS_NAME)
    env["GW_PROXY_LOGFILE"] = str(proxy_log)
    private = str(run.study.private)
    real_home = str(deps.environ.get("HOME") or Path.home())
    # the answer keys sit in the private root and the case folder, which a study may name apart
    closed = [private, str(run.study.case_root)]
    _write_cli(scratch, proxy_log, closed, real_home)
    # `superclaude` is the launcher, which runs the code of the eval's own interpreter
    parent = deps.environ.get("PATH") or os.environ.get("PATH", "")
    env["PATH"] = os.pathsep.join(
        [str(scratch / "bin"), str(Path(sys.executable).parent), parent]
    )
    out = str(scratch / "run").lstrip("/")
    write_json_atomic(
        claude / "settings.json",
        {
            "env": {"ANTHROPIC_BASE_URL": url},
            "permissions": {
                "allow": [
                    "Agent",
                    "Skill",
                    "Read",
                    "Grep",
                    "Glob",
                    f"Edit(//{out}/**)",
                    f"Write(//{out}/**)",
                    *bash_allow(arm["config"]),
                ],
                "deny": [
                    *(f"Read(//{p.lstrip('/')}/**)" for p in [*closed, real_home]),
                    f"Edit(//{private.lstrip('/')}/**)",
                    "Bash(superclaude review decide eval *)",
                ],
            },
        },
    )
    return env


def _generate_seats(
    agents: Path, reviewers: list[dict[str, Any]], tiers_file: Path
) -> None:
    """A seat file for a resolved model that ships none (the Opus seat of `deep-opus`), in this
    HOME only: a shipped seat file with the name and the tier's picker alias replaced."""
    for reviewer in reviewers:
        name = rs.seat_agent(reviewer["model"])
        if (agents / f"{name}.md").is_file():
            continue
        template = sorted(agents.glob("decide-seat-*.md"))[0]
        tiers = pnl.load_tiers(str(tiers_file))
        alias = tiers["aliases"][reviewer["tier"]]["alias"]
        shown = tiers.get("names", {}).get(reviewer["model"], reviewer["model"])
        text = template.read_text(encoding="utf-8")
        text = re.sub(r"(?m)^name:.*$", f"name: {name}", text, count=1)
        text = re.sub(r"(?m)^model:.*$", f"model: {alias}", text, count=1)
        text = re.sub(
            r"(?m)^description:.*$",
            f"description: Decide review-panel seat served by {shown}. Read-only; "
            "answers one brief at a time in the format the brief names.",
            text,
            count=1,
        )
        (agents / f"{name}.md").write_text(text, encoding="utf-8")


def _persisting(cls: Any) -> Any:
    """The process class without `--no-session-persistence`: the pipeline reads each call's
    tokens and time from the session's agent transcripts, in the private HOME."""
    if not (isinstance(cls, type) and hasattr(cls, "build_command")):
        return cls

    class Persisting(cls):  # type: ignore[misc, valid-type]
        def build_command(self) -> list[str]:
            return [
                a for a in super().build_command() if a != "--no-session-persistence"
            ]

    return Persisting


def _launch(
    run: Any,
    scratch: Path,
    env: dict[str, str],
    *,
    prompt: str,
    model: str,
    effort: str,
    tools: str,
    max_turns: int,
    output: Path,
) -> tuple[int | None, float]:
    """Start one `claude` process and wait for it: `(return code, seconds)`."""
    deps = run.deps
    (scratch / "cwd").mkdir(exist_ok=True)
    process = _persisting(deps.process_cls)(
        prompt=prompt,
        output_file=output,
        error_file=scratch / "stderr.log",
        max_turns=max_turns,
        model=model,
        timeout_seconds=SESSION_TIMEOUT_S,
        output_format="stream-json",
        extra_args=[*ISOLATION_ARGS, "--tools", tools, "--effort", effort],
        env_vars=env,
        reviewer_profile=True,  # no permission bypass: the allow and deny rules apply
        cwd=scratch / "cwd",
    )
    popen: Any = None
    rc: int | None = None
    begun = deps.monotonic()
    try:
        popen = process.start()
        rc = process.wait()
    finally:
        if rc is None:
            process.terminate()
        run.decide_child = popen
    return rc, deps.monotonic() - begun


class _Proxy:
    """One proxy with its own log for one process, on a free slot."""

    def __init__(self, run: Any, log: Path) -> None:
        self.run, self.log = run, log

    def __enter__(self) -> tuple[str, int]:
        sup = self.run.sup
        self.run.decide_child = None
        self.slot = sup.slots.get()
        args: dict[str, Any] = {"upstream": sup.upstream, "logfile": self.log}
        if sup.proxy_script:
            args["script"] = sup.proxy_script
        try:
            sup.begin_call()
            try:
                url, _ = self.run.deps.proxy_start(self.slot, **args)
            except BaseException:
                sup.end_call()
                raise
        except BaseException:
            sup.slots.put(self.slot)
            raise
        return url, self.slot

    def __exit__(self, *exc: object) -> None:
        self.run.sup.end_call()
        sup = self.run.sup
        try:
            self.run.deps.proxy_stop(self.slot, child=self.run.decide_child)
        except Exception as error:  # the log may be incomplete: evidence will say so
            sup.log(f"proxy stop failed: {type(error).__name__}")
        finally:
            sup.slots.put(self.slot)


def _case_request(
    run: Any,
    arm: dict[str, Any],
    cid: str,
    rep: int,
    out: Path,
    *,
    checkout: Path,
    group: str,
    preflight_ref: Path | None = None,
) -> dict[str, Any]:
    """The case's request for this arm. Excerpt files are copied into a small checkout outside
    the private root, which the session may not read."""
    from superclaude.cli.review.decide.eval import runner

    (checkout / "sources").mkdir(parents=True, exist_ok=True)
    (checkout / ".git").write_text(
        "", encoding="utf-8"
    )  # makes `origin.worktree` usable
    moved: dict[str, str] = {}
    for i, excerpt in enumerate(run.publics[cid]["excerpts"], 1):
        dest = checkout / "sources" / f"x{i:02d}.txt"
        dest.write_bytes(run.sup.guard.read(excerpt["text_file"]))
        moved[excerpt["text_file"]] = str(dest)
    stamp = run.deps.now().strftime("%Y%m%dT%H%M%SZ")
    request = runner.build_call_request(
        run.requests[cid],
        run_id=re.sub(
            r"[^A-Za-z0-9._-]",
            "_",
            f"{stamp}-{run.study.study_id}-{arm['arm_id']}-{cid}-r{rep}",
        ),
        out_dir=out,
        config=arm["config"],
        sources=list(moved.values()),
    )
    text = json.dumps(request)
    for (
        old,
        new,
    ) in moved.items():  # a `source_refs` entry may name the private path too
        text = text.replace(json.dumps(old)[1:-1], json.dumps(new)[1:-1])
    request = json.loads(text)
    request["origin"] = {
        **request["origin"],
        "worktree": str(checkout),
        "session": group,
    }
    if preflight_ref is not None:
        request["preflight_ref"] = str(preflight_ref)
    problems = contract.validate_request(request)
    if problems:
        raise RunnerError(
            "the decide request is not valid: " + "; ".join(problems), "E-REQUEST"
        )
    return request


# ---------------------------------------------------------------- preflight (per arm, repeat)


def preflight_record(
    run: Any, arm: dict[str, Any], rep: int, group: str
) -> tuple[Path | None, bool]:
    """`(preflight-record.json of one arm and repeat, smoke call failed)`; no path when refused."""
    folder = run.study.private / "preflight" / arm["arm_id"] / f"run-{rep}"
    record = folder / "preflight-record.json"
    if record.is_file():
        return record, False
    smoked = False
    folder.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="decide-arm-") as tmp:
        scratch = Path(tmp)
        # no call is made with this profile: the checks read its files and environment
        env = build_profile(run, arm, scratch, "", folder / "proxy.log")
        claude = scratch / "home" / ".claude"
        request = _case_request(
            run,
            arm,
            run.case_ids[0],
            rep,
            folder,
            checkout=scratch / "wt",
            group=group,
        )
        checks: dict[str, Any] = {
            "session_group": group,
            "agent_dirs": [claude / "agents"],
            "settings_files": [claude / "settings.json"],
            "environ": {**run.deps.environ, **env},
            "panel_dir": claude / "skills" / SKILL / "panels",
            "tiers_path": scratch / TIERS_NAME,
            "frozen": _frozen_values(run, arm),
        }
        outcome = pf.run_preflight(request, **checks)
        if outcome.state == "smoke-needed":
            # a new folder per try: the proxy refuses a log that exists
            tries = folder / f"try-{len(list(folder.glob('try-*'))) + 1}"
            smoked = True
            results = [
                _smoke(run, arm, call, tries / f"smoke-{i}")
                for i, call in enumerate(outcome.smoke, 1)
            ]
            outcome = pf.run_preflight(
                request, smoke_results={"calls": results}, **checks
            )
    if outcome.code != pf.EXIT_OK or not record.is_file():
        run.sup.departure(
            f"arm {arm['arm_id']} repeat {rep}: preflight refused "
            f"({'; '.join(outcome.problems) or outcome.state})"
        )
        return None, smoked
    return record, False


def _preflight(run: Any, arm: dict[str, Any], rep: int, group: str) -> Path | None:
    """The preflight record, retried only when a smoke call failed. A final refusal is
    remembered for this run, so later cells of the arm and repeat do not wait again."""
    key = (arm["arm_id"], rep)
    if key in run.preflight_refused:
        return None
    for n in range(MAX_ATTEMPTS):
        record, smoke_failed = preflight_record(run, arm, rep, group)
        if record is not None:
            return record
        if not smoke_failed or n + 1 == MAX_ATTEMPTS:
            break
        run.deps.sleep(RETRY_DELAYS[n])
    run.preflight_refused.add(key)
    return None


def _frozen_values(run: Any, arm: dict[str, Any]) -> dict[str, Any] | None:
    """What `resolved/<arm_id>.json` fixes, in the form preflight checks; None for a direct arm."""
    if rs.is_direct(arm["config"]):
        return None
    path = run.study.committed / "resolved" / f"{arm['arm_id']}.json"
    frozen = json.loads(run.sup.guard.read(path))
    return {
        "template_sha256": frozen.get("template_sha256"),
        "tiers_sha256": frozen.get("tiers_sha256"),
        "flags": FLAGS,
        "models": [r.get("model") for r in frozen.get("reviewers", [])],
    }


def _ran_frozen_panel(run: Any, arm: dict[str, Any], out: Path) -> bool:
    """True when the panel the session resolved is the frozen one."""
    frozen = _frozen_values(run, arm)
    if frozen is None:
        return True
    try:
        got = json.loads((out / "panel-resolution.json").read_text(encoding="utf-8"))
        if not isinstance(got, dict):
            raise _Bad("the panel resolution is not an object")
        return not pf.check_frozen(got, FLAGS, frozen)
    except (
        OSError,
        ValueError,
        TypeError,
        KeyError,
        AttributeError,
        RecursionError,
    ) as exc:
        raise _Bad(
            f"the panel resolution cannot be read ({type(exc).__name__})"
        ) from exc


def _smoke(
    run: Any,
    arm: dict[str, Any],
    call: dict[str, Any],
    folder: Path,
) -> dict[str, Any]:
    """One trivial call to a picker id through its own proxy; its served model from that log."""
    folder.mkdir(parents=True)
    log = folder / "proxy.log"
    with tempfile.TemporaryDirectory(prefix="decide-smoke-") as tmp:
        scratch = Path(tmp)
        with _Proxy(run, log) as (url, _):
            call_env = build_profile(run, arm, scratch, url, log)
            _launch(
                run,
                scratch,
                call_env,
                prompt="Reply with the word ok.",
                model=call["picker_id"],
                effort=call["effort"],
                tools="",
                max_turns=1,
                output=folder / "stdout.jsonl",
            )
    text = log.read_text(encoding="utf-8", errors="replace") if log.is_file() else ""
    if call["requested_model"]:
        served = models.read_served(text, call["picker_id"], call["requested_model"])
    else:  # a constant agent names an alias: this proxy saw only this call
        lines = evidence.read_log(log)[0] if log.is_file() else []
        one = len(lines) == 1 and bool(lines[0])
        served = {
            "served_model": lines[0] if one else None,
            "status": "served" if one else "unknown",
        }
    return {
        "picker_id": call["picker_id"],
        "served_model": served["served_model"] or "unknown",
        "status": served["status"],
    }


# ---------------------------------------------------------------- one cell


class _Bad(Exception):
    """A file the session wrote that cannot be used; the message names the fault only."""


RESULT_FIELDS = ("status", "pick_option_id", "pick_text", "rationale")


def _walk_clean(source: Path) -> bool:
    """False when the run folder holds a symbolic link or cannot be walked."""

    def unreadable(error: OSError) -> None:
        raise error  # `os.walk` and `rglob` otherwise skip a folder they cannot list

    try:
        return not any(
            os.path.islink(os.path.join(folder, name))
            for folder, dirs, files in os.walk(source, onerror=unreadable)
            for name in dirs + files
        )
    except (OSError, RecursionError):
        return False


def _text(value: Any) -> bool:
    if value is None:
        return True
    if not isinstance(value, str):
        return False
    try:
        value.encode("utf-8")
    except UnicodeError:
        return False
    return True


def _take_result(
    out: Path, base: Path, adir: Path, options: set[str]
) -> tuple[dict[str, Any] | None, str]:
    """`(result.json of the session, fault)`. Only the checked fields reach the study, in a
    file the runner writes itself; the session's bytes are kept beside the attempt."""
    path = out / "result.json"
    try:
        if path.is_symlink() or not path.is_file():
            return None, "no result.json"
        raw = path.read_bytes()
        atomic_write(adir / "session-result.json", raw)
        result = cases.loads_strict(raw.decode("utf-8"))
        rows = result.get("decisions") if isinstance(result, dict) else None
        if not (isinstance(rows, list) and rows and isinstance(rows[0], dict)):
            return None, "result.json has no decision row"
        row = {k: rows[0][k] for k in RESULT_FIELDS if k in rows[0]}
    except (OSError, ValueError, RecursionError, cases.CaseError) as exc:
        return None, f"result.json cannot be read ({type(exc).__name__})"
    if not all(_text(v) for v in row.values()):
        return None, "result.json has a field that is not text"
    pick = row.get("pick_option_id")
    status = row.get("status", "ok")
    if status not in contract.STATUSES or (status != "ok" and pick is not None):
        return None, "result.json has a status that does not fit its pick"
    if (
        pick is not None
        and pick not in options
        and not (row.get("pick_text") or "").strip()
    ):
        return None, "result.json picks no option and has no pick_text"
    if row.get("pick_text"):
        # a carriage return would change the judge input when it is read back
        row["pick_text"] = row["pick_text"].replace("\r\n", "\n").replace("\r", "\n")
    atomic_write(
        base / "out" / "result.json",
        json.dumps({"decisions": [row]}, ensure_ascii=False, indent=2) + "\n",
    )
    return result, ""


def _number(value: Any, top: float, whole: bool) -> bool:
    if value is None:
        return True
    if isinstance(value, bool) or not isinstance(value, int if whole else (int, float)):
        return False
    return 0 <= value <= top and math.isfinite(value)


def _check_row(row: Any) -> None:
    if not isinstance(row, dict):
        raise _Bad("a models row is not an object")
    seen = row.get("call_evidence")
    if not (
        isinstance(seen, dict)
        and seen.get("status") in calls.STATUSES
        and seen.get("proof") in calls.PROOFS
        and "served_model" in seen
        and isinstance(seen["served_model"], (str, type(None)))
    ):
        raise _Bad("a models row has no usable call_evidence")
    if not isinstance(row.get("panel_role"), (str, type(None))):
        raise _Bad("a models row has a panel_role that is not text")
    if not _number(row.get("wall_s"), 1e9, False):
        raise _Bad("a models row has a wall_s that is not a usable number")
    for name in ("tokens_in", "tokens_out"):
        if not _number(row.get(name), 10**12, True):
            raise _Bad(f"a models row has a {name} that is not a usable count")


def _pipeline_rows(
    result: dict[str, Any] | None, out: Path, adir: Path
) -> list[dict[str, Any]]:
    """The rows of the file `result.json` names as `models_path`, when it is in the run folder."""
    # a bad result still leaves the session's rows to keep for diagnosis
    named = out / "models.jsonl" if result is None else result.get("models_path")
    if named is None:
        return []
    try:
        path = Path(str(named))
        if not (path.is_file() and path.resolve().is_relative_to(out.resolve())):
            return []
        raw = path.read_bytes()
        atomic_write(adir / "session-models.jsonl", raw)
        rows = [
            json.loads(line)
            for line in raw.decode("utf-8").splitlines()
            if line.strip()
        ]
    except (OSError, ValueError, RecursionError) as exc:
        raise _Bad(f"the models file cannot be read ({type(exc).__name__})") from exc
    for row in rows:
        _check_row(row)
    return rows


def _total(values: list[Any]) -> Any:
    return None if not values or any(v is None for v in values) else sum(values)


_ASKED = re.compile(
    r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\S* AGENT asked=(\S+) agent=(\S+) served=\S+\s*$"
)
UNSERVED = {"served_model": None, "proof": "none", "status": "unserved"}


def _log_agents(path: Path) -> dict[str, dict[str, list[str]]]:
    """`AGENT` lines of the runner's log, rotated part first, by asked name and agent id."""
    found: dict[str, dict[str, list[str]]] = {}
    for part in (path.with_name(path.name + ".1"), path):
        if not part.is_file():
            continue
        for line in part.read_text(encoding="utf-8", errors="replace").splitlines():
            m = _ASKED.match(line)
            if m:
                found.setdefault(m.group(1), {}).setdefault(m.group(2), []).append(line)
    return found


def _verdict(
    agents: dict[str, list[str]], needed: int, requested: str, picker: str
) -> dict[str, Any]:
    """What the log proves of one claimant: every agent that asked its name must have been
    served the expected model, and there must be an agent for every row of that name.
    `logged` holds every served model: a shared name (a tier) may be answered by several."""
    seen = []
    for agent_id, lines in agents.items():
        try:
            seen.append(models.served("\n".join(lines), agent_id, requested, picker))
        except models.LedgerError:
            seen.append({**UNSERVED, "status": "unknown"})
    got = next(
        (g for s in ("substituted", "unknown") for g in seen if g["status"] == s), None
    )
    if got is None and (not seen or len(seen) < needed):
        got = {**UNSERVED, "status": "unknown"}
    got = got or seen[0]
    return {
        **{k: got[k] for k in UNSERVED},
        "logged": [g["served_model"] for g in seen],
    }


def _agrees(rows: list[dict[str, Any]], logged: list[str | None]) -> bool:
    """False when a session row names a served model the log does not show."""
    named = (r["call_evidence"]["served_model"] for r in rows)
    return all(
        n in (None, "unknown") or any(models.same_model(n, m) for m in logged)
        for n in named
    )


def _prove(
    run: Any,
    log: Path,
    entries: dict[str, dict[str, Any]],
    by_slot: dict[str, list[dict[str, Any]]],
    helpers: list[dict[str, Any]],
) -> tuple[dict[str, dict[str, Any]], list[str], list[str]]:
    """`(verdict by slot, problems of calls of no seat, their statuses)`."""
    logged = _log_agents(log)
    claims: dict[tuple[str, str, str], list[dict[str, Any]]] = {}
    seats = {}
    for slot, entry in entries.items():
        picker = str(entry.get("picker_id") or "")
        claim = (picker.removesuffix("[1m]"), str(entry.get("requested_model")), picker)
        seats[slot] = claim
        claims.setdefault(claim, []).extend(by_slot.get(slot, []))
    helped = []
    for row in helpers:
        launched = row.get("launched")
        agent = launched.get("agent") if isinstance(launched, dict) else None
        if agent not in rs.CONSTANT_AGENTS:
            raise _Bad("a models row of no seat names no constant agent")
        picker = (
            pf.picker_of(run.study.frozen / FROZEN_DIR / "agents" / f"{agent}.md") or ""
        )
        if picker == "haiku":
            claim = (case_audit.READER_MODEL, case_audit.READER_MODEL, picker)
        else:
            claim = (picker.removesuffix("[1m]"), picker, picker)
        helped.append(claim)
        claims.setdefault(claim, []).append(row)
    needed: dict[str, int] = {}
    for (name, _, _), rows in claims.items():
        needed[name] = needed.get(name, 0) + len(rows)
    verdicts = {
        claim: _verdict(logged.get(claim[0], {}), needed[claim[0]], claim[1], claim[2])
        for claim in claims
    }
    problems, statuses = [], []
    for claim in dict.fromkeys(helped):
        got = verdicts[claim]
        statuses.append(got["status"])
        if got["status"] != "served" or not _agrees(claims[claim], got["logged"]):
            problems.append(f"a call of no seat ({claim[0]}) is not proven served")
    return {s: verdicts[c] for s, c in seats.items()}, problems, statuses


def _seat_row(
    rows: list[dict[str, Any]],
    entry: dict[str, Any],
    verdict: dict[str, Any],
    **fields: Any,
) -> tuple[dict[str, Any], bool]:
    """The evidence row of one seat; a seat with no session row stays unproven."""
    shown = verdict if rows else UNSERVED
    row = {
        **fields,
        "role": "seat",
        "requested_model": (rows and entry.get("requested_model")) or ORCHESTRATOR,
        "launched_model": (rows and entry.get("picker_id")) or ORCHESTRATOR,
        "served_model": shown["served_model"],
        "proof": shown["proof"],
        "status": shown["status"],
        "seconds": _total([r.get("wall_s") for r in rows]),
        "tokens_in": _total([r.get("tokens_in") for r in rows]),
        "tokens_out": _total([r.get("tokens_out") for r in rows]),
    }
    proven = shown["status"] == "served" and _agrees(
        rows, shown["logged"] if rows else []
    )
    return row, bool(rows) and proven


def _entries(run: Any, arm: dict[str, Any], record: Path) -> dict[str, dict[str, Any]]:
    """The entry of each seat in the runner's own preflight record, by slot."""
    by_agent = {
        c["agent"]: c for c in json.loads(record.read_text(encoding="utf-8"))["calls"]
    }
    if rs.is_direct(arm["config"]):
        return {"quick": by_agent.get(rs.DIRECT_SEATS[arm["config"]], {})}
    return {
        r["slot_id"]: by_agent.get(rs.seat_agent(r["model"]), {})
        for r in _reviewers(run, arm)
    }


@contextlib.contextmanager
def _scratch(faults: list[str]) -> Iterator[Path]:
    """The session's temporary folder; one nested too deeply to remove is a named fault."""
    tmp = tempfile.TemporaryDirectory(prefix="decide-arm-")
    try:
        yield Path(tmp.name)
    finally:
        try:
            tmp.cleanup()
        except RecursionError:
            faults.append("the run folder is nested too deeply to remove")


def _attempt(
    run: Any,
    arm: dict[str, Any],
    cid: str,
    rep: int,
    n: int,
    keys: list[UnitKey],
    record: Path,
    group: str,
) -> tuple[list[bool], str, bool]:
    """One session: `(unit validity, reason, retry)`."""
    sup = run.sup
    base = run.run_dir(arm["arm_id"], cid, rep)
    adir = base / "eval" / f"attempt-{n}"
    adir.mkdir(parents=True)  # exclusive: a unit is never launched twice on one attempt
    if (base / "out").exists():
        os.replace(base / "out", adir / "previous-out")
    sup.guard.check()
    for key in keys:
        sup.set_state(key, n, "running")
    part, final = adir / "stdout.jsonl.part", adir / "stdout.jsonl"
    faults: list[str] = []
    with _scratch(faults) as scratch:
        out = scratch / "run"
        out.mkdir()
        ref = (
            scratch / "preflight-record.json"
        )  # not the private path: reading it is denied
        ref.write_bytes(record.read_bytes())
        with _Proxy(run, adir / "proxy.log") as (url, slot):
            env = build_profile(run, arm, scratch, url, adir / "proxy.log")
            request = _case_request(
                run,
                arm,
                cid,
                rep,
                out,
                checkout=scratch / "wt",
                group=group,
                preflight_ref=ref,
            )
            text = json.dumps(request, indent=2) + "\n"
            atomic_write(out / "request.json", text)
            sup.log(f"start {call_prefix(keys[0])} decide session slot={slot}")
            try:
                rc, _ = _launch(
                    run,
                    scratch,
                    env,
                    prompt=f"/sc:decide --request {out / 'request.json'}",
                    model=ORCHESTRATOR,
                    effort=arm["effort"],
                    tools=TOOLS,
                    max_turns=MAX_TURNS,
                    output=part,
                )
            finally:
                if part.exists():
                    os.replace(part, final)
        errors = scratch / "stderr.log"
        if errors.is_file():
            noted = errors.read_text(encoding="utf-8", errors="replace")
            atomic_write(adir / "stderr.log", redact(noted, sup.secrets))
        leaks: list[str] = []
        leaks_checked = False
        try:
            stream = evidence.read_stream_file(final)
            leaks = evidence.leak_hits(stream.tool_inputs, run.study.private)
            leaks_checked = True
        except RecursionError:
            stream = evidence.Stream()
            faults.append("the session's output is nested too deeply")
        clean = _walk_clean(out)
        options = {o["id"] for o in run.publics[cid]["decision"]["options"]}
        result, fault = _take_result(out, base, adir, options)
        if fault:
            faults.append(fault)
        try:
            calls_made = _pipeline_rows(result, out, adir)
        except _Bad as exc:
            calls_made = []
            faults.append(str(exc))
        try:
            frozen_panel = _ran_frozen_panel(run, arm, out)
        except _Bad as exc:
            frozen_panel = True  # not a proven drift: the fault is retried
            faults.append(str(exc))
    atomic_write(base / "out" / "request.json", text)
    reasons = []
    if rc != 0:
        reasons.append(f"exit code {rc}")
    if not stream.complete:
        reasons.append("the session did not complete")
    if leaks:
        reasons.append("a tool touched " + ", ".join(leaks))
    if not clean:
        reasons.append(
            "a symbolic link in the run folder or a folder that cannot be read"
        )
    reasons += faults
    if result is not None and not frozen_panel:
        reasons.append("the session's panel differs from the frozen resolution")
    session_ok = not reasons
    slots = [r["slot_id"] for r in _reviewers(run, arm)] or ["quick"]
    by_slot: dict[str, list[dict[str, Any]]] = {s: [] for s in slots}
    for row in calls_made:
        if row.get("panel_role") in by_slot:
            by_slot[row["panel_role"]].append(row)
    helpers = [r for r in calls_made if r.get("panel_role") not in by_slot]
    entries = _entries(run, arm, record)
    try:
        verdicts, problems, statuses = _prove(
            run, adir / "proxy.log", entries, by_slot, helpers
        )
    except _Bad as exc:
        verdicts, problems, statuses = {}, [str(exc)], []
        faults.append(str(exc))
    reasons += problems
    if helpers:  # they join no seat row, yet the scorer counts their cost
        cost = {
            "tokens": _total(
                [r.get(k) for r in helpers for k in ("tokens_in", "tokens_out")]
            ),
            "seconds": _total([r.get("wall_s") for r in helpers]),
        }
        atomic_write(base / "out" / "helpers.json", json.dumps(cost) + "\n")
    valid = []
    for key, slot_id in zip(keys, slots):
        row, served = _seat_row(
            by_slot[slot_id],
            entries.get(slot_id, {}),
            verdicts.get(slot_id, UNSERVED),
            run_id=request["run_id"],
            config=arm["config"],
            call_id=f"{call_prefix(key)}-a{n}",
            effort=arm["effort"],
            proxy_slot=slot,
            outcome="timeout" if rc == 124 else ("ok" if session_ok else "incomplete"),
            evidence_ref=str(adir.resolve()),
        )
        atomic_write(
            base / "seats" / key.unit / "out" / "models.jsonl", json.dumps(row) + "\n"
        )
        if not served:
            reasons.append(f"{key.unit} is not proven served")
        valid.append(session_ok and served and not problems)
        statuses.append(row["status"])
    unproven = any(s in INFRA for s in statuses)
    retry = (
        leaks_checked
        and not leaks
        and (
            rc == 124 or (rc != 0 and stream.reply is None) or unproven or bool(faults)
        )
    )
    return valid, "; ".join(reasons), retry


def _arrived(folder: Path) -> bool:
    """A reply that arrived in an attempt with no completion record: never launched again."""
    part = folder / "stdout.jsonl.part"
    return (folder / "stdout.jsonl").exists() or (
        part.is_file() and part.stat().st_size > 0
    )


def run_cell(run: Any, arm: dict[str, Any], cid: str, rep: int) -> None:
    """The `ARM_RUNNERS` entry of kind `decide`."""
    aid, sup = arm["arm_id"], run.sup
    base = run.run_dir(aid, cid, rep)
    done = base / "eval" / "complete.json"
    keys = run.keys_of(aid, cid, rep)
    if done.is_file():
        rec = sup.verified(done, base, f"{aid}/{cid}/run-{rep}")
        # a stop after the record and before the states leaves units open for good
        state = "complete-valid" if rec.get("valid") else "complete-invalid"
        for key in keys:
            for entry in sup.entries_of(key):
                if entry["state"] in calls.OPEN_STATES:
                    sup.set_state(key, entry["attempt"], state)
        return
    with _SERIAL:
        if sup.abort.is_set():  # a queued cell launches nothing after a stop
            raise RunnerError("the run is stopping", "E-STOPPED")
        group = f"{run.study.study_id}-{aid}-r{rep}"
        earlier = sorted(base.glob("eval/attempt-*"))

        def closed_invalid(folder: Path) -> bool:
            number = folder.name.rsplit("-", 1)[1]
            states = [
                e["state"]
                for key in keys
                for e in sup.entries_of(key)
                if str(e["attempt"]) == number
            ]
            return bool(states) and all(s == "complete-invalid" for s in states)

        if any(_arrived(p) and not closed_invalid(p) for p in earlier):
            for key in keys:
                sup.set_state(key, len(earlier), "interrupted")
            sup.departure(
                f"{aid}/{cid}/run-{rep}: a reply arrived without a completion record; "
                "it blocks scoring and is not launched again"
            )
            return
        started = run.deps.stamp()
        n = len(earlier) + 1
        record = _preflight(run, arm, rep, group)
        if record is None:  # no marker: the units stay pending and a rerun tries again
            sup.departure(f"{aid}/{cid}/run-{rep}: preflight refused; not run")
            return
        for (
            key
        ) in keys:  # an earlier attempt a stop left open is superseded by this one
            for entry in sup.entries_of(key):
                if entry["attempt"] < n and entry["state"] in calls.OPEN_STATES:
                    sup.set_state(key, entry["attempt"], "interrupted")
        while True:
            valid, reason, retry = _attempt(run, arm, cid, rep, n, keys, record, group)
            if not retry or n >= MAX_ATTEMPTS:
                break
            for key in keys:
                sup.set_state(key, n, "complete-invalid")
            if not sup.abort.is_set():
                sup.departure(f"{call_prefix(keys[0])}: {reason}; retry")
                run.deps.sleep(RETRY_DELAYS[n - 1])
            n += 1
            if sup.abort.is_set():
                # no completion record: the retry that is due stays open (and blocks
                # scoring) until the next run launches it
                for key in keys:
                    sup.set_state(key, n, "pending")
                raise RunnerError("the run is stopping", "E-STOPPED")
        # `marker` hashes `out/result.json` and `out/request.json`; the states close last
        run.marker(base, started, valid=all(valid), reason=reason)
        for key, ok in zip(keys, valid):
            sup.set_state(key, n, "complete-valid" if ok else "complete-invalid")

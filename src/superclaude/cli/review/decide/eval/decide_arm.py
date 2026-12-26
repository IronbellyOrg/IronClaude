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
evidence row in `seats/<unit>/out/models.jsonl` that sums every pipeline call of that seat (a
call of no seat counts with the first), so a unit is served only when all of its calls are.
`score` adds only the input and output tokens and the seconds of these rows. The cost of a
`decide` arm is not that number: it is the four token counters and `wall_s` summed over the
pipeline's own rows in `out/models.jsonl`.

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

import errno
import json
import os
import platform
import re
import sys
import tempfile
import threading
from pathlib import Path
from typing import Any

from superclaude.cli.review import panel as pnl
from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.eval import case_audit, evidence
from superclaude.cli.review.decide.eval.runner_env import (
    ISOLATION_ARGS,
    MODEL_ENV,
    RETRY_DELAYS,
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
            url, _ = self.run.deps.proxy_start(self.slot, **args)
        except BaseException:
            sup.slots.put(self.slot)
            raise
        return url, self.slot

    def __exit__(self, *exc: object) -> None:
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
        raise ValueError("the decide request is not valid: " + "; ".join(problems))
    return request


# ---------------------------------------------------------------- preflight (per arm, repeat)


def preflight_record(
    run: Any, arm: dict[str, Any], rep: int, group: str
) -> Path | None:
    """`preflight-record.json` of one arm and repeat, with its smoke calls; None when refused."""
    folder = run.study.private / "preflight" / arm["arm_id"] / f"run-{rep}"
    record = folder / "preflight-record.json"
    if record.is_file():
        return record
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
            results = [
                _smoke(run, arm, call, tries / f"smoke-{i}", env)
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
        return None
    return record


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
    except (OSError, ValueError):
        return False
    return not pf.check_frozen(got, FLAGS, frozen)


def _smoke(
    run: Any,
    arm: dict[str, Any],
    call: dict[str, Any],
    folder: Path,
    env: dict[str, str],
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


def _copy_run(source: Path, dest: Path) -> bool:
    """Copy the run folder's regular files; False when it holds a symbolic link."""
    clean = True
    for path in sorted(source.rglob("*")):
        if path.is_symlink():
            clean = False
        elif path.is_file() and not path.name.endswith(".tmp"):
            atomic_write(dest / path.relative_to(source), path.read_bytes())
    return clean


def _pipeline_rows(result: dict[str, Any] | None, out: Path) -> list[dict[str, Any]]:
    """The rows of the file `result.json` names as `models_path`, when it is in the run folder."""
    path = Path(str((result or {}).get("models_path", "")))
    if not (path.is_file() and path.resolve().is_relative_to(out.resolve())):
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]


def _total(values: list[Any]) -> Any:
    return None if not values or any(v is None for v in values) else sum(values)


def _seat_row(rows: list[dict[str, Any]], **fields: Any) -> tuple[dict[str, Any], bool]:
    """The evidence row of one seat: served only when every one of its calls is."""
    checks = [r["call_evidence"] for r in rows]
    bad = next(
        (c for c in checks if c["status"] != "served" or c["proof"] != "gateway"), None
    )
    none = {"served_model": None, "proof": "none", "status": "unserved"}
    shown = bad or (checks[0] if checks else none)
    first = rows[0] if rows else {}
    row = {
        **fields,
        "role": "seat",
        "requested_model": first.get("requested_model") or ORCHESTRATOR,
        "launched_model": (first.get("launched") or {}).get("picker_id")
        or ORCHESTRATOR,
        "served_model": shown["served_model"],
        "proof": shown["proof"],
        "status": shown["status"],
        "seconds": _total([r.get("wall_s") for r in rows]),
        "tokens_in": _total([r.get("tokens_in") for r in rows]),
        "tokens_out": _total([r.get("tokens_out") for r in rows]),
    }
    return row, bool(rows) and bad is None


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
    with tempfile.TemporaryDirectory(prefix="decide-arm-") as tmp:
        scratch = Path(tmp)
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
        stream = evidence.read_stream_file(final)
        leaks = evidence.leak_hits(stream.tool_inputs, run.study.private)
        clean = _copy_run(out, base / "out")
        try:
            result = json.loads((out / "result.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            result = None
        calls_made = _pipeline_rows(result, out)
        frozen_panel = _ran_frozen_panel(run, arm, out)
    atomic_write(base / "out" / "request.json", text)
    reasons = []
    if rc != 0:
        reasons.append(f"exit code {rc}")
    if not stream.complete:
        reasons.append("the session did not complete")
    if leaks:
        reasons.append("a tool touched " + ", ".join(leaks))
    if not clean:
        reasons.append("a symbolic link in the run folder")
    if result is None:
        reasons.append("no result.json")
    elif not frozen_panel:
        reasons.append("the session's panel differs from the frozen resolution")
    session_ok = not reasons
    slots = [r["slot_id"] for r in _reviewers(run, arm)] or ["quick"]
    by_slot: dict[str, list[dict[str, Any]]] = {s: [] for s in slots}
    for row in calls_made:
        by_slot.get(row.get("panel_role"), by_slot[slots[0]]).append(row)
    valid, statuses = [], []
    for key, slot_id in zip(keys, slots):
        row, served = _seat_row(
            by_slot[slot_id],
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
        valid.append(session_ok and served)
        statuses.append(row["status"])
    unproven = any(s in INFRA for s in statuses)
    retry = not leaks and (rc == 124 or (rc != 0 and stream.reply is None) or unproven)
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
        sup.verified(done, base, f"{aid}/{cid}/run-{rep}")
        return
    with _SERIAL:
        group = f"{run.study.study_id}-{aid}-r{rep}"
        earlier = sorted(base.glob("eval/attempt-*"))
        if any(_arrived(p) for p in earlier):
            for key in keys:
                sup.set_state(key, len(earlier), "interrupted")
            sup.departure(
                f"{aid}/{cid}/run-{rep}: a reply arrived without a completion record; "
                "it blocks scoring and is not launched again"
            )
            return
        started = run.deps.stamp()
        n = len(earlier) + 1
        record = preflight_record(run, arm, rep, group)
        if record is None:
            valid, reason = [False] * len(keys), "preflight refused"
        while record is not None:
            valid, reason, retry = _attempt(run, arm, cid, rep, n, keys, record, group)
            if not retry or n >= MAX_ATTEMPTS:
                break
            for key in keys:
                sup.set_state(key, n, "complete-invalid")
            sup.departure(f"{call_prefix(keys[0])}: {reason}; retry")
            run.deps.sleep(RETRY_DELAYS[n - 1])
            n += 1
        # `marker` hashes `out/result.json` and `out/request.json`; the states close last
        run.marker(base, started, valid=all(valid), reason=reason)
        for key, ok in zip(keys, valid):
            sup.set_state(key, n, "complete-valid" if ok else "complete-invalid")

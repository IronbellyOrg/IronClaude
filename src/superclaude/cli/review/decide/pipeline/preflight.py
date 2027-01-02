"""`review decide preflight`: the checks every Decide run passes before its first call (Task 6).

Order of a run, at every depth: intake checks the request; zero decisions end the run as EMPTY
(exit 21) with no resolve and no smoke call; a panel configuration is resolved (`resolve.py`)
and written to `panel-resolution.json`; the asserts below run; then one serial smoke call per
distinct picker id proves the model is served. A `direct-*` configuration resolves nothing and
runs only the seat-file and environment asserts.

Exit codes: 0 (ready, or the list of smoke calls to make), 21 (no decisions), 22 (resolver and
frozen-value outcomes: wrong environment, skipped slot, short panel, a model with no class or
class `haiku`, any difference from an eval arm's frozen values, a request of another schema),
1 (a missing seat file, a failed smoke call, `CLAUDE_CODE_SUBAGENT_MODEL` set or a spawn hook
that remaps the model), 2 (a bad request, including `config` and `depth` that disagree).

The command is called twice. The first call prints the smoke calls the session must make; the
session makes them one at a time (`effort: high`) and writes the agent id of each into a
results file (`{"calls": [{"picker_id", "agent_id"}]}`); the second call, given
`--smoke-results`, reads each call's served model from the proxy log lines that name its agent
id and writes `preflight-record.json`
(`preflight-record/1`). A request whose `preflight_ref` names a record with the same identity
(the panel hashes, or for a direct run the configuration and the seat-file digest) and the same
session group skips the smoke calls and writes `preflight_calls: 0`.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from superclaude.cli.engine.clock import TIME_FORMAT
from superclaude.cli.engine.digest import sha256_hex as _sha256
from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import resolve as rs

RECORD_SCHEMA = "preflight-record/1"
# What `preflight --help` prints. `commands.py` is edited by Tasks 1 and 2 only and prints its own
# one-line summary for the entry, so `decide_cmd.py` (the registration shim) sets this text as the
# command's help when the review group loads.
HELP = (
    "Preflight a run in one of two modes. Panel mode (quick-t3, quick-t4, quick-duo, "
    "quick-trio, standard, deep, deep-opus): resolve the panel with --env gateway "
    "--strict-distinct --kind first, write panel-resolution.json, assert the environment, the "
    "slots, the classes and the seat files, and print the smoke calls to make. Direct mode "
    "(direct-t3, direct-t4): resolve nothing and assert only the seat file and the "
    "environment. Given --smoke-results (a JSON file of calls, each with picker_id and the "
    "agent_id the Agent tool returned), read each served model from the proxy log lines "
    "that name the agent id and write preflight-record.json."
)
EFFORT = "high"
EXIT_OK, EXIT_FAIL, EXIT_USAGE, EXIT_EMPTY, EXIT_MISMATCH = 0, 1, 2, 21, 22
REMAP_VAR = "CLAUDE_CODE_SUBAGENT_MODEL"
_TIME_FORMAT = TIME_FORMAT
_FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
_HOOK_EVENTS = ("PreToolUse", "SubagentStart")


@dataclass
class Outcome:
    code: int
    state: str
    problems: list[str] = field(default_factory=list)
    smoke: list[dict[str, Any]] = field(default_factory=list)
    preflight_calls: int | None = None
    record_path: str | None = None
    resolution_path: str | None = None


def default_agent_dirs() -> list[Path]:
    """Where an installed agent file is found: the project copy, then the user copy."""
    return [Path.cwd() / ".claude" / "agents", Path.home() / ".claude" / "agents"]


def default_settings_files() -> list[Path]:
    return [
        Path.cwd() / ".claude" / "settings.json",
        Path.cwd() / ".claude" / "settings.local.json",
        Path.home() / ".claude" / "settings.json",
    ]


def find_agent(name: str, agent_dirs: list[Path]) -> Path | None:
    for folder in agent_dirs:
        candidate = Path(folder) / f"{name}.md"
        if candidate.is_file():
            return candidate
    return None


def picker_of(agent_file: Path) -> str | None:
    """The `model:` line of an agent file (its picker id or alias)."""
    m = _FRONTMATTER.match(agent_file.read_text(encoding="utf-8"))
    if not m:
        return None
    found = re.search(r"^model:[ \t]*(\S+)", m.group(1), re.M)
    return found.group(1) if found else None


# ------------------------------------------------------------------ the asserts


def check_resolution(
    resolution: dict[str, Any], expected_reviewers: int, classes: dict[str, str]
) -> list[str]:
    """Exit-22 problems of a panel resolution."""
    problems = []
    if resolution.get("environment") != rs.ENV:
        problems.append(
            f"environment is {resolution.get('environment')!r}, it must be {rs.ENV!r}"
        )
    skipped = resolution.get("skipped_slots") or []
    if skipped:
        problems.append(
            "skipped slots: " + ", ".join(s.get("slot_id", "?") for s in skipped)
        )
    reviewers = resolution.get("reviewers", [])
    if len(reviewers) != expected_reviewers:
        problems.append(
            f"the panel resolved {len(reviewers)} reviewers, its slots ask for "
            f"{expected_reviewers}"
        )
    for reviewer in reviewers:
        model = reviewer.get("model")
        cls = classes.get(model)
        if not cls:
            problems.append(f"{model} has no class in the tier file")
        elif cls == "haiku":
            problems.append(f"{model} has class haiku")
    return problems


def check_frozen(
    resolution: dict[str, Any], flags: dict[str, Any], frozen: dict[str, Any]
) -> list[str]:
    """Exit-22 problems: any difference from an eval arm's frozen values."""
    problems = []
    for key, label in (
        ("template_sha256", "template hash"),
        ("tiers_sha256", "tier-file hash"),
    ):
        if resolution.get(key) != frozen.get(key):
            problems.append(
                f"{label} differs from the frozen value "
                f"({resolution.get(key)!r} against {frozen.get(key)!r})"
            )
    if flags != frozen.get("flags"):
        problems.append(
            f"flags {flags!r} differ from the frozen flags {frozen.get('flags')!r}"
        )
    models = [r.get("model") for r in resolution.get("reviewers", [])]
    if models != frozen.get("models"):
        problems.append(
            f"resolved models {models!r} differ from the frozen models {frozen.get('models')!r}"
        )
    return problems


def find_remap_hooks(settings_files: list[Path]) -> list[str]:
    """Hooks that could remap the model of an agent call (a best-effort file scan).

    A `PreToolUse` or `SubagentStart` entry whose matcher can match `Agent` or `Task`, and whose
    command (or the script file it names) both returns `updatedInput` and mentions a model, is
    reported. A hook this scan cannot read is not reported, so a clean result is not a proof."""
    found = []
    for path in settings_files:
        try:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        hooks = data.get("hooks") if isinstance(data, dict) else None
        if not isinstance(hooks, dict):
            continue
        for event in _HOOK_EVENTS:
            for command in _spawn_commands(hooks.get(event)):
                body = _hook_text(command)
                if "updatedInput" in body and re.search(r"model", body, re.I):
                    found.append(f"{path.name}: {event} hook {command!r}")
    return found


def _spawn_commands(entries: Any) -> list[str]:
    """The commands of the entries that can match a spawn; a part of the wrong type is skipped,
    and a matcher that is no text or no valid pattern counts as one that may match."""
    found = []
    for entry in entries if isinstance(entries, list) else []:
        if not isinstance(entry, dict):
            continue
        matcher = entry.get("matcher") or "*"
        if isinstance(matcher, str):
            try:
                if not (
                    matcher == "*"
                    or any(re.search(matcher, tool) for tool in ("Agent", "Task"))
                ):
                    continue
            except (re.error, OverflowError, RecursionError):
                pass
        hooks = entry.get("hooks")
        for hook in hooks if isinstance(hooks, list) else []:
            command = hook.get("command") if isinstance(hook, dict) else None
            if isinstance(command, str):
                found.append(command)
    return found


def _hook_text(command: str) -> str:
    text = command
    for word in command.split():
        candidate = Path(os.path.expandvars(os.path.expanduser(word.strip("'\""))))
        try:
            if candidate.is_file() and candidate.stat().st_size <= 1_000_000:
                text += "\n" + candidate.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
    return text


def check_environment(environ: dict[str, str], settings_files: list[Path]) -> list[str]:
    """Exit-1 problems: a set `CLAUDE_CODE_SUBAGENT_MODEL` or a remapping spawn hook would send
    every seat call to one model while the seat files and the hashes still pass."""
    problems = []
    if environ.get(REMAP_VAR):
        problems.append(f"{REMAP_VAR} is set: it sends every agent call to one model")
    problems += [
        f"a spawn hook may remap the model: {h}"
        for h in find_remap_hooks(settings_files)
    ]
    return problems


# --------------------------------------------------------- what to call and what it proves


def needed_agents(
    config: str, resolution: dict[str, Any] | None
) -> list[tuple[str, str | None]]:
    """`(agent type, requested native model)`: the seat file of each resolved model, then the
    constant agents of the full pipeline. A direct configuration needs its one seat file."""
    if rs.is_direct(config):
        return [(rs.DIRECT_SEATS[config], None)]
    seen: dict[str, str | None] = {}
    for reviewer in (resolution or {}).get("reviewers", []):
        seen.setdefault(rs.seat_agent(reviewer["model"]), reviewer["model"])
    for name in rs.constants_for(config):
        seen.setdefault(name, None)
    return list(seen.items())


def smoke_plan(
    agents: list[tuple[str, str | None]], agent_dirs: list[Path]
) -> list[dict[str, Any]]:
    """One serial call per distinct picker id: `{agent, picker_id, requested_model, effort}`."""
    plan: dict[str, dict[str, Any]] = {}
    for name, model in agents:
        path = find_agent(name, agent_dirs)
        picker = picker_of(path) if path else None
        if picker is None:
            continue
        if model is None:
            # A seat file called directly names its model as the last part of its picker id;
            # it is accepted only when the seat naming rule gives that file's own name back
            # (a tier id or an alias does not, so its model stays unknown).
            tail = picker.removesuffix("[1m]").split("-", 2)[-1]
            model = tail if rs.seat_agent(tail) == name else None
        plan.setdefault(
            picker,
            {
                "agent": name,
                "picker_id": picker,
                "requested_model": model,
                "effort": EFFORT,
            },
        )
    return list(plan.values())


def grade_smoke(
    plan: list[dict[str, Any]], results: Any
) -> tuple[list[dict[str, Any]], list[str]]:
    """`(record entries, exit-1 problems)` of the session's smoke results.

    The results file is `{"calls": [{"picker_id", "served_model", "status"?}]}` with exactly one
    row per picker id. A call that was not made, two rows for one picker id, a served model that
    is `unknown`, not `served` or not the requested one is a problem. Each record entry is built
    from the very row that passed, so the record never says something the check did not see."""
    rows = results.get("calls") if isinstance(results, dict) else None
    if not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows)):
        return [], [
            "the smoke results are not an object with a `calls` list of objects"
        ]
    # imported here: `models` needs `fcntl`, and this module loads with the command line
    from superclaude.cli.review.decide.pipeline import models

    calls: list[dict[str, Any]] = []
    problems: list[str] = []
    for call in plan:
        label = f"{call['agent']} ({call['picker_id']})"
        found = [r for r in rows if r.get("picker_id") == call["picker_id"]]
        if len(found) != 1:
            problems.append(
                f"no smoke result for {label}"
                if not found
                else f"{label}: {len(found)} smoke results, keep one row per model id"
            )
            continue
        served, status = found[0].get("served_model"), found[0].get("status")
        if (
            not (isinstance(served, str) and served)
            or served == "unknown"
            or status not in (None, "served")
        ):
            problems.append(f"{label}: served model is {served!r} (status {status!r})")
        elif call["requested_model"] and not models.same_model(
            call["requested_model"], served
        ):
            problems.append(
                f"{label}: asked for {call['requested_model']}, served {served}"
            )
        else:
            calls.append({**call, "served_model": served})
    return calls, problems


def identity_of(
    config: str, resolution: dict[str, Any] | None, seat_digest: str | None
) -> dict[str, Any]:
    """What a preflight record is valid for: the panel hashes, or for a direct run the
    configuration and the seat-file digest."""
    if rs.is_direct(config):
        return {"kind": "direct", "config": config, "seat_file_sha256": seat_digest}
    return {
        "kind": "panel",
        "config": config,
        "template_sha256": (resolution or {}).get("template_sha256"),
        "tiers_sha256": (resolution or {}).get("tiers_sha256"),
    }


def ref_is_valid(
    ref: str | None, identity: dict[str, Any], session_group: str | None
) -> bool:
    """A `preflight_ref` counts only when its record has this identity and this session group
    (a direct-run record is never valid for the other direct configuration)."""
    if not ref or not session_group:
        return False
    try:
        record = json.loads(Path(ref).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return (
        isinstance(record, dict)
        and record.get("schema") == RECORD_SCHEMA
        and record.get("identity") == identity
        and record.get("session_group") == session_group
        and bool(record.get("calls"))
    )


# ------------------------------------------------------------------------------ the run


def run_preflight(
    request: Any,
    *,
    resolver: Callable[..., tuple[dict[str, Any], dict[str, Any]]] = rs.resolve_panel,
    frozen: dict[str, Any] | None = None,
    smoke_results: dict[str, Any] | None = None,
    session_group: str | None = None,
    agent_dirs: list[Path] | None = None,
    settings_files: list[Path] | None = None,
    environ: dict[str, str] | None = None,
    panel_dir: str | Path | None = None,
    tiers_path: str | Path | None = None,
    classes: dict[str, str] | None = None,
    expected_reviewers: int | None = None,
) -> Outcome:
    """Run the preflight of one request and return its outcome.

    It writes only into the request's `output_dir` (the folder the command's symlink guard has
    checked)."""
    problems = contract.validate_request(request)
    if problems:
        wrong = isinstance(request, dict) and request.get("schema") not in (
            None,
            contract.SCHEMAS["request"],
        )
        return Outcome(EXIT_MISMATCH if wrong else EXIT_USAGE, "failed", problems)
    if not request["decisions"]:
        return Outcome(EXIT_EMPTY, "empty", ["request has no decisions"])
    config, _ = contract.resolve_config_depth(request)
    if not (rs.needs_panel(config) or rs.is_direct(config)):
        return Outcome(
            EXIT_USAGE, "failed", [f"configuration {config!r} has no preflight"]
        )
    out = Path(request["output_dir"])
    agent_dirs = agent_dirs if agent_dirs is not None else default_agent_dirs()
    settings_files = (
        settings_files if settings_files is not None else default_settings_files()
    )
    environ = dict(os.environ) if environ is None else environ

    resolution = None
    flags: dict[str, Any] = {}
    outcome = Outcome(EXIT_OK, "ready")
    if rs.needs_panel(config):
        try:
            resolution, flags = resolver(
                config,
                run_id=request["run_id"],
                panel_dir=panel_dir,
                tiers_path=tiers_path,
            )
        except (
            Exception
        ) as exc:  # the engine raises several kinds; every one is an exit 22
            return Outcome(
                EXIT_MISMATCH, "failed", [f"the panel could not be resolved: {exc}"]
            )
        outcome.resolution_path = str(rs.write_resolution(out, resolution))
        if classes is None:
            from superclaude.cli.review import panel as pnl

            classes = pnl.load_tiers(str(tiers_path) if tiers_path else None).get(
                "classes", {}
            )
        count = (
            expected_reviewers
            if expected_reviewers is not None
            else rs.slot_count(config, panel_dir)
        )
        wrong = check_resolution(resolution, count, classes)
        if frozen is not None:
            wrong += check_frozen(resolution, flags, frozen)
        if wrong:
            return Outcome(
                EXIT_MISMATCH, "failed", wrong, resolution_path=outcome.resolution_path
            )

    agents = needed_agents(config, resolution)
    missing = [
        f"seat file {name}.md is not installed (looked in "
        + ", ".join(str(d) for d in agent_dirs)
        + ")"
        for name, _ in agents
        if find_agent(name, agent_dirs) is None
    ]
    remap = check_environment(environ, settings_files)
    if missing or remap:
        return Outcome(
            EXIT_FAIL,
            "failed",
            missing + remap,
            resolution_path=outcome.resolution_path,
        )

    seat_digest = None
    if rs.is_direct(config):
        seat_digest = _sha256(
            find_agent(rs.DIRECT_SEATS[config], agent_dirs).read_bytes()
        )
    identity = identity_of(config, resolution, seat_digest)
    plan = smoke_plan(agents, agent_dirs)
    if ref_is_valid(request.get("preflight_ref"), identity, session_group):
        outcome.preflight_calls = 0
        outcome.state = "ready"
        return outcome
    if smoke_results is None:
        outcome.state = "smoke-needed"
        outcome.smoke = plan
        outcome.preflight_calls = len(plan)
        return outcome
    calls, failed = grade_smoke(plan, smoke_results)
    if failed:
        return Outcome(
            EXIT_FAIL, "failed", failed, resolution_path=outcome.resolution_path
        )
    record = {
        "schema": RECORD_SCHEMA,
        "config": config,
        "depth": contract.resolve_config_depth(request)[1],
        "session_group": session_group,
        "identity": identity,
        "preflight_calls": len(plan),
        "calls": calls,
        "created_at": datetime.now(timezone.utc).strftime(_TIME_FORMAT),
    }
    path = out / "preflight-record.json"
    contract.write_atomic(path, json.dumps(record, indent=2) + "\n")
    outcome.record_path = str(path)
    outcome.preflight_calls = len(plan)
    outcome.state = "ready"
    return outcome


# ----------------------------------------------------------------------- the command


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="superclaude review decide preflight",
        allow_abbrev=False,
        description=HELP,
    )
    parser.add_argument("--request", required=True)
    parser.add_argument(
        "--smoke-results",
        help="JSON file: the picker_id and agent_id of each smoke call",
    )
    parser.add_argument("--frozen", help="an eval arm's frozen values (JSON)")
    parser.add_argument("--session-group")
    parser.add_argument("--agents-dir", action="append", default=[])
    parser.add_argument("--settings", action="append", default=[])
    parser.add_argument("--panel-dir")
    parser.add_argument("--tiers", help="a frozen copy of the tier file")
    return parser


def _served_rows(smoke: Any) -> Any:
    """The session's `{"picker_id", "agent_id"}` rows as the rows `grade_smoke` reads.

    The served model comes from the proxy log lines that name the agent id, never from the
    session's word. The picker id is the requested model, so a shared name such as `haiku` is
    served by whatever model answered every request; `grade_smoke` still compares a named
    seat's model. Anything of another shape goes on unchanged, for `grade_smoke` to refuse."""
    rows = smoke.get("calls") if isinstance(smoke, dict) else None
    if not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows)):
        return smoke
    # imported here: `quick` imports this module
    from superclaude.cli.review.decide.pipeline.quick import measure_agent

    calls = []
    for row in rows:
        picker, agent = row.get("picker_id"), row.get("agent_id")
        seen = {"served_model": None, "status": "unknown"}
        if isinstance(picker, str) and isinstance(agent, str):
            seen = measure_agent(agent, picker, picker)["call_evidence"]
        calls.append(
            {
                "picker_id": picker,
                "served_model": seen["served_model"] or "unknown",
                "status": seen["status"],
            }
        )
    return {"calls": calls}


def preflight_main(args: list[str]) -> None:
    """`preflight --request <file> [--smoke-results F] [--frozen F] [--session-group G] ...`.

    `F` holds `{"calls": [{"picker_id", "agent_id"}]}`: the agent id the Agent tool returned
    for each test call. A text that is no agent id, a proxy log that cannot be read and a
    transcript with a time stamp that is no time exit 2."""
    ns = _parser().parse_args(args)
    try:
        # `contract.parse_strict` refuses a repeated key, which could hide an `unknown`.
        request, frozen, smoke = (
            contract.parse_strict(Path(p).read_text(encoding="utf-8")) if p else None
            for p in (ns.request, ns.frozen, ns.smoke_results)
        )
    except (OSError, ValueError) as exc:
        print(f"cannot read an input file: {exc}", file=sys.stderr)
        sys.exit(EXIT_USAGE)
    off = contract.switched_off(request)
    if off:
        print(off, file=sys.stderr)
        sys.exit(EXIT_USAGE)
    if smoke is not None:
        # imported here: `models` needs `fcntl`, and this module loads with the command line
        from superclaude.cli.review.decide.pipeline import models

        try:
            smoke = _served_rows(smoke)
        # the text is no agent id; the log cannot be read; a transcript holds a bad time stamp
        except (models.LedgerError, OSError, ValueError) as exc:
            print(f"bad smoke results: {exc}", file=sys.stderr)
            sys.exit(EXIT_USAGE)
    outcome = run_preflight(
        request,
        frozen=frozen,
        smoke_results=smoke,
        session_group=ns.session_group,
        agent_dirs=[Path(d) for d in ns.agents_dir] or None,
        settings_files=[Path(s) for s in ns.settings] or None,
        panel_dir=ns.panel_dir,
        tiers_path=ns.tiers,
    )
    for line in outcome.problems:
        print(line, file=sys.stderr)
    print(
        json.dumps(
            {
                "state": outcome.state,
                "preflight_calls": outcome.preflight_calls,
                "smoke": outcome.smoke,
                "problems": outcome.problems,
                "resolution_path": outcome.resolution_path,
                "record_path": outcome.record_path,
            }
        )
    )
    sys.exit(outcome.code)

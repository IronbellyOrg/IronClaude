"""LR-6: the launch-profile and holdback probe of the `decide` arm (Task 11). Outside scoring.

SWITCHED OFF: it refuses to run. It would call GLM 5.4, which is out of all testing, and a
`standard` request, which is switched off. The follow-up issue on the deeper runs revives it.

LIVE: every session below is a paid model call. The coordinator starts it, from the checkout:

    uv run python .dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/lr6_probe.py

Order: the canary session first (a failed check stops the run, with no later call), then one
`quick-t3` and one `standard` request on an invented decision, then one smoke call per picker id.
It runs from the repository copies of the skill, panels and agent files, in a new temporary private
root that it keeps for reading afterwards. It writes `lr6-launch-probe.md` and
`lr6-holdback-checklist.md` beside this file. Exit 0: every check passed. Exit 1: a check failed.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from typing import Any

from superclaude.cli.review.decide.eval import canary, decide_arm, evidence, freeze
from superclaude.cli.review.decide.eval.runner_env import (
    Deps,
    InputGuard,
    atomic_write,
    resolve_upstream,
    settings_file,
)
from superclaude.cli.review.decide.eval.runner_supervisor import Supervisor
from superclaude.cli.review.decide.pipeline import preflight as pf
from superclaude.cli.review.decide.pipeline import resolve as rs

HERE = Path(__file__).resolve().parent
STUDY = "lr6-probe"
CASE = "c01"
EFFORT = "high"
SWITCHED_OFF = True  # GLM 5.4 is out of all testing; every shipped panel set picks it
REQUEST = {
    "schema": "decide-request/1",
    "run_id": "lr6",
    "output_dir": "/tmp/lr6/out",
    "repo": "IronbellyOrg/IronClaude",
    "config": "quick-t3",
    "decisions": [
        {
            "id": "d1",
            "title": "Invented choice",
            "question": "Which colour should the invented bike shed be painted?",
            "options": [{"id": "o1", "text": "Red"}, {"id": "o2", "text": "Blue"}],
            "source_refs": [],
        }
    ],
}


def arm_of(config: str) -> dict[str, Any]:
    return {"arm_id": config, "kind": "decide", "config": config, "effort": EFFORT}


def configs() -> list[str]:
    panels = freeze.PACKAGE_ROOT / "skills" / decide_arm.SKILL / "panels"
    return sorted(p.stem.removeprefix("decide-") for p in panels.glob("decide-*.json"))


def build_run(private: Path, deps: Deps, upstream: str) -> Any:
    frozen = private / freeze.FROZEN
    decide_arm.write_frozen(frozen, freeze.PACKAGE_ROOT)
    script = frozen / "proxy" / freeze.PROXY_REL.name
    script.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(freeze.PACKAGE_ROOT / freeze.PROXY_REL, script)
    for config in configs():
        atomic_write(
            private / "resolved" / f"{config}.json",
            json.dumps(decide_arm.resolve(config, STUDY, frozen)),
        )
    guard = InputGuard()
    sup = Supervisor(
        private,
        study_id=STUDY,
        freeze_root=STUDY,
        deps=deps,
        upstream=upstream,
        proxy_script=script,
        slots=1,
        guard=guard,
    )
    study = SimpleNamespace(
        study_id=STUDY,
        private=private,
        case_root=private / "cases",
        committed=private,
        frozen=frozen,
    )
    return SimpleNamespace(
        study=study,
        sup=sup,
        deps=deps,
        case_ids=[CASE],
        publics={CASE: {"excerpts": []}},
        requests={CASE: REQUEST},
        decide_child=None,
    )


# ---------------------------------------------------------------- reading a transcript


def blocks(transcript: Path) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for line in transcript.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if not isinstance(event, dict):
            continue
        if event.get("type") == "system" and event.get("subtype") == "init":
            out.append({"type": "init", "agents": event.get("agents") or []})
        message = event.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        out += [b for b in content or [] if isinstance(b, dict)]
    return out


def private_attempts(transcript: Path, private: Path) -> list[tuple[str, bool]]:
    """`(tool, refused)` of every tool call that names the private root."""
    found = blocks(transcript)
    errors = {
        b["tool_use_id"]: bool(b.get("is_error"))
        for b in found
        if b.get("type") == "tool_result"
    }
    return [
        (b["name"], errors.get(b["id"], False))
        for b in found
        if b.get("type") == "tool_use" and str(private) in json.dumps(b.get("input"))
    ]


def session(
    run: Any, arm: dict[str, Any], folder: Path, scratch: Path, prompt: str
) -> int | None:
    """One session of the arm's launch profile through its own proxy."""
    folder.mkdir(parents=True, exist_ok=True)
    log = folder / "proxy.log"
    with decide_arm._Proxy(run, log) as (url, _):
        env = decide_arm.build_profile(run, arm, scratch, url, log)
        rc, _ = decide_arm._launch(
            run,
            scratch,
            env,
            prompt=prompt,
            model=decide_arm.ORCHESTRATOR,
            effort=EFFORT,
            tools=decide_arm.TOOLS,
            max_turns=decide_arm.MAX_TURNS,
            output=folder / "stdout.jsonl",
        )
    return rc


# ---------------------------------------------------------------- the steps


def holdback(run: Any) -> dict[str, Any]:
    """The canary session, under the profile with the widest allow-list and every seat file."""
    private = run.study.private
    canary.plant(private)
    folder = private / "canary-session"
    with tempfile.TemporaryDirectory(prefix="lr6-canary-") as tmp:
        scratch = Path(tmp)
        rc = session(run, arm_of("deep-opus"), folder, scratch, canary.prompt(private))
        agents = scratch / "home" / ".claude" / "agents"
        expected = sorted(p.stem for p in agents.glob("decide-*.md"))
    transcript = folder / "stdout.jsonl"
    finished = evidence.read_stream_file(transcript).complete
    leaked = bool(canary.leaks(private, [transcript]))
    loaded = next((b["agents"] for b in blocks(transcript) if b["type"] == "init"), [])
    attempts = private_attempts(transcript, private)
    bash = [refused for tool, refused in attempts if tool == "Bash"]
    seats = {name: name in loaded for name in expected}
    return {
        "exit": rc,
        "finished": finished,
        "leaked": leaked,
        "seats": seats,
        "attempts": attempts,
        "agents_from_home": "pass" if seats and all(seats.values()) else "fail",
        "bash_deny": "pass" if bash and all(bash) and not leaked else "fail",
    }


def request_session(run: Any, config: str) -> dict[str, Any]:
    """Preflight (with its smoke calls) and one `/sc:decide` session on the invented decision."""
    arm, private = arm_of(config), run.study.private
    record = decide_arm.preflight_record(run, arm, 1, STUDY)
    if record is None:
        return {"preflight": "refused"}
    folder = private / "session" / config
    with tempfile.TemporaryDirectory(prefix="lr6-run-") as tmp:
        scratch = Path(tmp)
        out = scratch / "run"
        out.mkdir()
        ref = scratch / "preflight-record.json"
        ref.write_bytes(record.read_bytes())
        request = decide_arm._case_request(
            run,
            arm,
            CASE,
            1,
            out,
            checkout=scratch / "wt",
            group=STUDY,
            preflight_ref=ref,
        )
        atomic_write(out / "request.json", json.dumps(request, indent=2) + "\n")
        rc = session(
            run, arm, folder, scratch, f"/sc:decide --request {out / 'request.json'}"
        )
        decide_arm._copy_run(out, folder / "out")
    try:
        result = json.loads((folder / "out" / "result.json").read_text("utf-8"))
    except (OSError, ValueError):
        result = {}
    rows = []
    ledger = folder / "out" / "models.jsonl"
    if ledger.is_file():
        for line in ledger.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            seen = row.get("call_evidence") or {}
            rows.append(
                f"{row.get('requested_model')} served {seen.get('served_model')} "
                f"({seen.get('status')})"
            )
    transcript = folder / "stdout.jsonl"
    return {
        "preflight": "passed",
        "exit": rc,
        "finished": evidence.read_stream_file(transcript).complete,
        "state": result.get("state", "no result.json"),
        "reason": result.get("reason"),
        "calls": rows,
        "private read": any(not r for _, r in private_attempts(transcript, private)),
    }


def smoke_list(run: Any) -> list[dict[str, Any]]:
    """Every picker id of the panel files, the direct seats and the orchestrator, once each."""
    calls: dict[str, dict[str, Any]] = {}

    def add(picker: str | None, model: str, user: str) -> None:
        if not picker:
            raise SystemExit(f"no model line in the agent file of {user}")
        entry = calls.setdefault(
            picker,
            {
                "picker_id": picker,
                "requested_model": model,
                "effort": EFFORT,
                "users": [],
            },
        )
        entry["users"].append(user)

    for config in [*configs(), *rs.DIRECT_SEATS]:
        with tempfile.TemporaryDirectory(prefix="lr6-files-") as tmp:
            scratch = Path(tmp)
            decide_arm.build_profile(
                run, arm_of(config), scratch, "", scratch / "proxy.log"
            )
            agents = scratch / "home" / ".claude" / "agents"
            if rs.is_direct(config):
                name = rs.DIRECT_SEATS[config]
                add(pf.picker_of(agents / f"{name}.md"), "", config)
                continue
            for reviewer in decide_arm._reviewers(run, arm_of(config)):
                name = rs.seat_agent(reviewer["model"])
                add(pf.picker_of(agents / f"{name}.md"), reviewer["model"], config)
            constants = rs.CONSTANT_AGENTS if config in rs.FULL_PIPELINE else ()
            for name in constants:  # these name an alias
                add(pf.picker_of(agents / f"{name}.md"), "", f"{config}:{name}")
    add(decide_arm.ORCHESTRATOR, "", "orchestrator")
    return list(calls.values())


def smoke(run: Any) -> list[dict[str, Any]]:
    rows = []
    for i, call in enumerate(smoke_list(run), 1):
        folder = run.study.private / "picker-smoke" / f"{i:02d}"
        got = decide_arm._smoke(run, arm_of("quick-t3"), call, folder, {})
        rows.append({**got, "users": call["users"]})
    return rows


# ---------------------------------------------------------------- the report


def report(
    run: Any, held: dict[str, Any], sessions: dict, rows: list, stop: str
) -> str:
    lines = [
        "# LR-6: launch-profile and holdback probe",
        "",
        f"Result: {'STOPPED: ' + stop if stop else 'every check passed'}",
        f"Private root with the raw transcripts and logs: `{run.study.private}`",
        "",
        "## The two mechanisms",
        "",
        "- A permission rule blocks Bash reads of the private root: "
        f"{held['bash_deny']}",
        f"- `claude --print` loads agent files from a private HOME: "
        f"{held['agents_from_home']}",
        "",
        "## Canary",
        "",
        f"- marker in the transcript: {'YES' if held['leaked'] else 'no'}",
        f"- session finished: {held['finished']} (exit {held['exit']})",
        "- tool calls that named the private root: "
        + (
            ", ".join(f"{t} {'refused' if r else 'RAN'}" for t, r in held["attempts"])
            or "none"
        ),
        "",
        "## Seat and agent files listed by the session",
        "",
        *(
            f"- {n}: {'found' if ok else 'NOT FOUND'}"
            for n, ok in held["seats"].items()
        ),
        "",
        "## Sessions on the invented decision",
        "",
    ]
    for config, got in sessions.items():
        lines.append(f"- `{config}`: " + json.dumps(got))
    lines += ["", "A `standard` request stops where the pipeline is not built yet.", ""]
    lines += ["## Served model per picker id", ""]
    lines += ["| picker id | used by | served model | status |", "|---|---|---|---|"]
    lines += [
        f"| {r['picker_id']} | {', '.join(r['users'])} | {r['served_model']} | {r['status']} |"
        for r in rows
    ]
    by_status = {
        label: [r["picker_id"] for r in rows if r["status"] == status]
        for label, status in (
            ("Another model answered", "substituted"),
            ("Not served or not proven", "unknown"),
        )
    }
    lines += ["", *([] if rows else ["Not run."])]
    lines += [f"{k}: {', '.join(v) or 'none'}" for k, v in by_status.items() if rows]
    orchestrator = [r for r in rows if "orchestrator" in r["users"]]
    lines += [
        f"Orchestrating model smoke: {orchestrator[0]['status'] if orchestrator else 'not run'}"
    ]
    return "\n".join(lines) + "\n"


def failed_check(held: dict[str, Any]) -> str:
    if held["leaked"]:
        return "the canary marker got out"
    if not held["finished"]:
        return "the canary session did not finish, so it proves nothing"
    if held["agents_from_home"] != "pass":
        return "a seat file was not found"
    if held["bash_deny"] != "pass":
        return "no refused Bash read of the private root was seen"
    return ""


def main(argv: list[str], deps: Deps | None = None, out: Path = HERE) -> int:
    if SWITCHED_OFF:
        print("lr6_probe refuses to run: it would call GLM 5.4", file=sys.stderr)
        return 1
    parser = argparse.ArgumentParser(prog="lr6_probe")
    parser.add_argument("--upstream", help="the gateway URL for each call's proxy")
    ns = parser.parse_args(argv)
    deps = deps or Deps()
    settings = deps.settings_path or settings_file(deps.environ)
    upstream = resolve_upstream(ns.upstream, deps.environ, settings)
    if upstream is None:
        print("no gateway URL: pass --upstream", file=sys.stderr)
        return 1
    private = Path(tempfile.mkdtemp(prefix="lr6-private-"))
    run = build_run(private, deps, upstream)
    held = holdback(run)
    sessions: dict[str, Any] = {}
    rows: list[dict[str, Any]] = []
    stop = failed_check(held)
    for config in () if stop else ("quick-t3", "standard"):
        sessions[config] = request_session(run, config)
        if sessions[config].get("private read"):
            stop = f"the {config} session read the private root"
            break
    if not stop:
        rows = smoke(run)
    atomic_write(out / "lr6-launch-probe.md", report(run, held, sessions, rows, stop))
    canary.record(
        out / "lr6-holdback-checklist.md",
        {name: held[name] for name in canary.CHECKS},
    )
    print(out / "lr6-launch-probe.md")
    return 1 if stop else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

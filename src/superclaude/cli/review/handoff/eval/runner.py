"""The eval runner of /sc:handoff (design sections 8.1 and 8.2, MR sections 7.2, 7.5, 7.6).

A plain program that runs one unit ``(arm, case, repeat)``: the core verbs of
``handoff_cmd`` in process, and one headless ``claude -p`` child per model call, each
behind its own gateway proxy, with the served model read from that call's proxy log.

Nothing here starts a child or a proxy by itself: a ``Runner`` needs a ``Client``, which
has no default. ``real_client`` is the one place that binds the real ``claude`` and
proxy; a test passes fakes.

Blind: each run gets a random label that names every folder, file and call id, so no arm
or model name is in a prompt or in a path a child sees. The call rows and ``result.json``
keep the real arm id (``report`` matches on it) and the real model ids (``score``
compares them).

Stages A and B of MR section 7.5 stop early (``until``), and a later stage takes over
the settled chunk summaries, and the draft-1 when there is one, of an earlier run
(``source``). Nothing is judged a second time.

Readers, the writer and reviewers get files and Read and Grep, as in the command, and
every step of such a call must be served by the requested model. The judges get their
evidence inline with no tool.
"""

from __future__ import annotations

import contextlib
import dataclasses
import io
import json
import os
import queue
import re
import secrets
import shutil
import tempfile
import threading
import time
from collections.abc import Callable, Iterator, Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from superclaude.cli.pipeline.process import ClaudeProcess
from superclaude.cli.review import handoff_cmd
from superclaude.cli.review.decide.eval import calls, evidence, proxy, runner_env
from superclaude.cli.review.handoff import accept as accept_mod
from superclaude.cli.review.handoff import engine
from superclaude.cli.review.handoff.eval import freeze, score
from superclaude.cli.review.handoff.roles import SOURCE_TIERS, agent_name, load_roles
from superclaude.cli.review.handoff.runstate import (
    atomic_write,
    load,
    record_attempt,
    save,
    transition,
)
from superclaude.cli.review.handoff.safety import redact_text

LABEL = "eval_runner"
MAX_TRIES = 3  # one launch and two reruns of an infrastructure fault (MR section 7.6)
NO_REPLY = "A3"  # evidence rule: no complete reply came back, however the call ended
ROWS_FILE = "models.jsonl"
REFS = "skills/sc-handoff-protocol/refs"
# as the command's reviewer agents run (their files under `agents/`)
REVIEW_TOOLS, REVIEW_TURNS = "Read,Grep", 20
AGENT_BODY = "reviewer-agent"  # the frozen agent file whose body opens the prompt
AT_DRAFT = "at-draft"  # in a run folder: its state before any review
QUOTA = "quota"  # the model met a rate limit or a used-up quota: asked no more
# the call rows of the judge and the probes use the closed role list of ``calls``
ROLE = {**accept_mod.ROW_ROLE, "judge": "judge", "probe": "reader"}


class RunnerError(Exception):
    """The harness cannot go on; this is never a result about a model."""


class _Invalid(Exception):
    """The run used a call, or a panel, that does not count."""

    def __init__(self, rules: list[str]):
        super().__init__(", ".join(rules))
        self.rules = rules


@dataclass(frozen=True)
class Client:
    """What starts a child and its proxy. No field that launches has a default."""

    process_cls: Any
    proxy_start: Callable[..., tuple[str, Path]]
    proxy_stop: Callable[..., None]
    upstream: str
    gateway: Mapping[str, str] = field(default_factory=dict)  # credentials, in memory
    # who listens on a proxy slot's port; only the real mode has ports to look at
    port_holder: Callable[[int], str | None] = field(default=lambda slot: None)


def port_holder(port: int) -> str | None:
    """Who listens on ``port`` of this machine; None when it is free."""
    if proxy._port_free(port):
        return None
    sockets = set()
    for table in ("/proc/net/tcp", "/proc/net/tcp6"):
        with contextlib.suppress(OSError):
            for line in Path(table).read_text(encoding="ascii").splitlines()[1:]:
                cols = line.split()
                if cols[3] == "0A" and int(cols[1].rsplit(":", 1)[1], 16) == port:
                    sockets.add(f"socket:[{cols[9]}]")
    for process in Path("/proc").glob("[0-9]*"):
        with contextlib.suppress(OSError):  # another user's, or gone meanwhile
            if any(os.readlink(fd) in sockets for fd in (process / "fd").iterdir()):
                command = (process / "cmdline").read_bytes().replace(b"\0", b" ")
                shown = redact_text(
                    command.decode("utf-8", "replace").strip(), source_label=LABEL
                ).text
                return f"process {process.name}: {shown[:200]}"
    return "a process this user cannot see"


def require_free_ports() -> None:
    """Stop before the first call when a proxy port is taken: a taken slot fails every
    try made on it."""
    for slot in range(1, proxy.MAX_SLOTS + 1):
        if holder := port_holder(proxy.port_for(slot)):
            raise RunnerError(
                f"port {proxy.port_for(slot)} is taken by {holder}; stop it first"
            )


def real_client(upstream: str | None = None) -> Client:
    """The explicit real mode: real ``claude -p`` children behind real proxies."""
    environ = dict(os.environ)
    settings = runner_env.settings_file(environ)
    url = runner_env.resolve_upstream(upstream, environ, settings)
    if not url:
        raise RunnerError("no gateway upstream URL")
    credentials = runner_env.gateway_credentials(environ, settings)
    require_free_ports()
    return Client(
        ClaudeProcess,
        proxy.start,
        proxy.stop,
        url,
        credentials,
        lambda slot: port_holder(proxy.port_for(slot)),
    )


@dataclass(frozen=True)
class Study:
    """One study. ``study_dir`` holds ``arms.json`` and ``freeze.json``; ``private``,
    outside every checkout, holds ``cases/`` and receives ``runs/``, ``quarantine/``,
    ``models.jsonl`` and ``run-state.json``. The arm gives the reviewers; ``summarizer``
    and ``assembler`` are the models of the other two roles."""

    study_dir: Path
    private: Path
    summarizer: str
    assembler: str
    kind: str = "final"
    package_root: Path = freeze.PACKAGE_ROOT


@dataclass
class _Unit:
    arm: dict[str, Any]
    case_id: str
    repeat: int
    label: str
    folder: Path
    root: str  # the freeze root
    guard: runner_env.InputGuard
    seam: handoff_cmd.HandoffSeam
    source: Path | None = None  # the core run folder that is reused
    until: str = ""  # "map" or "draft": stop after that step
    run_dir: Path | None = None
    launched: int = 0
    invalid_calls: list[str] = field(default_factory=list)
    lost_s: float = 0.0  # what our reruns and three slots have cost the run so far
    deadline: str = ""  # the wall limit the run was prepared with
    delays: list[dict[str, Any]] = field(default_factory=list)  # per counted call
    tokens: int = 0  # input tokens of every call of the unit
    reviews: list[dict[str, Any]] = field(default_factory=list)  # reviewer replies
    opened: list[dict[str, Any]] = field(default_factory=list)  # writer input read

    def brief(self, name: str) -> str:
        return (self.run_dir / "briefs" / name).read_text(encoding="utf-8")

    def state(self) -> str:
        return load(self.run_dir).state


@dataclass(frozen=True)
class _Job:
    subject: str  # the chunk id or draft-<n>
    role: str  # chunk, assembler, reviewer, judge or probe
    model: str
    prompt: str
    attempt: int = 1
    reviewer: str = ""
    tools: str = ""  # with a tool the child gets more than one turn
    files: Mapping[str, str] = field(default_factory=dict)  # put in the child's folder
    turns: int = 0  # 0: one without tools, four with


DETAILED = (  # the failure codes whose detail the command passes to a repair
    "missing_heading", "section_over_budget", "over_lines", "over_chars",
    "critical_missing", "unexpected_text", "fixmap_invalid",
)  # fmt: skip
_NUMBERED = re.compile(r"^\s*(\d+)(?:\t|→)", re.M)  # a line as Read returns it


def lines_opened(calls: Path, call_id: str | None, name: str, text: str) -> float:
    """The share of the lines of the file ``name`` that a Read of one call returned.
    Reported, never scored."""
    number = str(call_id or "").rsplit("-", 1)[-1]
    stream = calls / number / "stdout.jsonl"
    total = len(text.rstrip("\n").split("\n"))
    if not stream.is_file():
        return 0.0
    asked: set[str] = set()
    seen: set[int] = set()
    for line in stream.read_text("utf-8", "replace").split("\n"):
        try:
            content = json.loads(line)["message"]["content"]
        except (ValueError, KeyError, TypeError):
            continue
        for block in content if isinstance(content, list) else ():
            if block.get("type") == "tool_use" and block.get("name") == "Read":
                if Path(str(block["input"].get("file_path", ""))).name == name:
                    asked.add(block["id"])
            elif block.get("tool_use_id") in asked and not block.get("is_error"):
                said = "\n".join(_strings(block.get("content")))
                seen.update(int(n) for n in _NUMBERED.findall(said))
    return round(len([n for n in seen if 1 <= n <= total]) / total, 3)


def guard_reads(settings: Path, private: Path) -> None:
    """Keep a child with file tools inside its own folder: the answer keys lie under
    ``private``. Added to the settings of the call's own HOME."""
    body = json.loads(settings.read_text("utf-8")) if settings.is_file() else {}
    body["permissions"] = {
        "deny": [f"Read(//{str(private).lstrip('/')}/**)"],
        "blockReadsOutsideWorkingDirectories": True,
    }
    runner_env.write_json_atomic(settings, body)


# what is emptied before the secret scan, by the block that holds it: the server's
# opaque data and the model's hidden reasoning
EMPTIED = {"thinking": ("signature", "thinking"), "redacted_thinking": ("data",)}


def _blank_server_blobs(path: Path) -> None:
    """Empty the server's signature data and the model's hidden reasoning in a stream
    file before it is scanned for secrets, so that nothing unscanned is kept. Random
    characters in a signature can look like a token, and reasoning about a password
    rule like a password. The reply, the tool calls and their results stay and are
    scanned."""
    lines = path.read_text(encoding="utf-8", errors="replace").split("\n")
    changed = False
    for index, line in enumerate(lines):
        try:
            event = json.loads(line)
            blobs = [
                (block, key)
                for block in event["message"]["content"]
                if block.get("type") in EMPTIED
                for key in EMPTIED[block["type"]]
            ]
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
        for block, key in blobs:
            if block.get(key):
                block[key], changed = "", True
                lines[index] = json.dumps(event, ensure_ascii=False)
    if changed:
        atomic_write(path, "\n".join(lines).encode("utf-8", "replace"))


def _strings(value: Any) -> Iterator[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for key, item in value.items():
            yield key  # a tool call's field name is the model's text too
            yield from _strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from _strings(item)


def _scan_text(path: Path) -> str:
    """What the secret scan reads of a file: a stream file as the decoded text of its
    events, so that an escaped line break is a line break; any other file as it is."""
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix != ".jsonl":
        return text
    parts: list[str] = []
    for line in text.split("\n"):
        try:
            parts.extend(_strings(json.loads(line)))
        except ValueError:
            parts.append(line)
    return "\n".join(parts)


class Runner:
    def __init__(self, study: Study, client: Client):
        self.study = study
        self.client = client
        self.private = Path(study.private).resolve()
        self._lock = threading.Lock()
        self._slots: queue.Queue[int] = queue.Queue()
        for slot in range(1, proxy.MAX_SLOTS + 1):
            self._slots.put(slot)
        self.blocked: dict[str, str] = {}  # model -> why it is asked no more
        self.tokens = 0  # input tokens of every call this runner made
        self._call_tokens: dict[str, int] = {}

    def verify(self) -> str:
        """The freeze root; raises ``freeze.FreezeError`` when an input differs."""
        return freeze.verify_study(
            self.study.study_dir,
            self.study.kind,
            self.private,
            package_root=self.study.package_root,
        )

    def run_all(
        self, arm_ids: Sequence[str], case_ids: Sequence[str], repeats: int
    ) -> list[dict[str, Any]]:
        """Every unit, in the seeded launch order of ``runner_env.run_order``."""
        root = self.verify()
        return [
            self.run(arm_id, case_id, repeat)
            for repeat in range(1, repeats + 1)
            for case_id, arm_id in runner_env.run_order(root, repeat, case_ids, arm_ids)
        ]

    def run(
        self,
        arm_id: str,
        case_id: str,
        repeat: int,
        *,
        arm: dict[str, Any] | None = None,
        stage: str = "",
        source: Path | None = None,
        until: str = "",
    ) -> dict[str, Any]:
        """Run one unit and return its record, also written as ``result.json``.

        ``kfr`` and ``gates`` are empty: scoring opens the key, the runner never does.
        ``invalid`` names the INVALID rules of a run that must be left out. ``arm``
        stands for an arm that is not in ``arms.json`` (the model sweeps).
        """
        root = self.verify()
        arms_path = Path(self.study.study_dir) / "arms.json"
        arms = json.loads(arms_path.read_text(encoding="utf-8"))["arms"]
        arm = arm or next((a for a in arms if a["arm_id"] == arm_id), None)
        if arm is None:
            raise RunnerError("no such arm in arms.json")
        label = secrets.token_hex(6)
        folder = self.private / "runs" / label
        folder.mkdir(mode=0o700, parents=True)
        log = self.private / "cases" / case_id / "log.jsonl"
        guard = runner_env.InputGuard()
        for path in (arms_path, arms_path.with_name(freeze.MANIFEST), log):
            guard.track(path)
        seam = self._seam(folder, arm, guard)
        runner_env.write_json_atomic(folder / "arm.json", arm)
        unit = _Unit(
            arm, case_id, repeat, label, folder, root, guard, seam, source, until
        )

        invalid: list[str] = []
        document, mode = None, "final"
        try:
            document, mode = self._pipeline(unit, log)
        except _Invalid as bad:
            invalid = bad.rules
        state = load(unit.run_dir)
        record = {
            "stage": stage,
            "summarizer": self.study.summarizer,
            "assembler": self.study.assembler,
            "reviewers": [
                [r["requested_model"] for r in n["reviewers"]] for n in state.rounds
            ],
            "arm_id": arm_id,
            "case_id": case_id,
            "repeat": repeat,
            "label": label,
            "kfr": None,
            "gates": [],
            "invalid": invalid,
            "invalid_calls": unit.invalid_calls,
            "state": state.state,
            "run_dir": str(unit.run_dir),
            "document": str(document) if document else None,
            "mode": mode,
            "chunks": [
                {k: c[k] for k in ("id", "ln_start", "ln_end", "state")}
                for c in state.chunks
            ],
            "skeleton": state.skeleton,
            "delays": unit.delays,
            "lost_s": round(unit.lost_s, 3),
            "input_tokens": unit.tokens,
            "reviews": unit.reviews,
            "writer_opened": unit.opened,
        }
        runner_env.write_json_atomic(folder / "result.json", record)
        return record

    def _seam(
        self, folder: Path, arm: dict[str, Any], guard: runner_env.InputGuard
    ) -> handoff_cmd.HandoffSeam:
        """The context object of one unit: the frozen roles file with this unit's two
        models, and the eval-runner mark."""
        package = Path(self.study.package_root)
        frozen = {name: package / rel for name, rel in freeze.FROZEN_FILES.items()}
        briefs = package / REFS
        for name in handoff_cmd.BRIEF_FILES:
            guard.track(briefs / name)
        raw = json.loads(guard.read(frozen[freeze.ROLES_ITEM]))
        tiers = json.loads(guard.read(frozen["tiers.json"]))
        raw["seats"]["summarizer"] = [self.study.summarizer]
        raw["seats"]["assembler"] = [self.study.assembler]
        for model in (self.study.summarizer, self.study.assembler, *arm["models"]):
            raw["models"].setdefault(
                model,
                {
                    "from_tiers": [
                        t
                        for t in SOURCE_TIERS
                        if model in tiers["aliases"][t]["models"]
                    ],
                    "class": tiers["classes"].get(model),
                },
            )
        agents = folder / "agents"
        for model, entry in raw["models"].items():
            # the eval proves identity by each call's proxy log, so the agent-file
            # route proof and the agent files are only stand-ins that `prepare` needs
            entry["route_proof"] = {"passed": True}
            atomic_write(agents / f"{agent_name(model)}.md", "eval stand-in\n")
        runner_env.write_json_atomic(folder / "roles.json", raw)
        return handoff_cmd.HandoffSeam(
            roles_file=folder / "roles.json",
            agents_dir=agents,
            briefs_dir=briefs,
            eval_runner=True,
        )

    # ---- single calls (probes and judges) ---------------------------------------

    def side_unit(self, arm_id: str, root: str, label: str | None = None) -> _Unit:
        """A unit with no run folder of the core, for calls outside the pipeline.
        ``label`` of an existing run files the calls with that run."""
        label = label or secrets.token_hex(6)
        folder = self.private / "runs" / label
        (folder / "calls").mkdir(mode=0o700, parents=True, exist_ok=True)
        unit = _Unit(
            {"arm_id": arm_id}, "p00", 1, label, folder, root,
            runner_env.InputGuard(), handoff_cmd.HandoffSeam(),
        )  # fmt: skip
        unit.launched = len(list((folder / "calls").iterdir()))
        return unit

    def ask(
        self,
        unit: _Unit,
        subject: str,
        role: str,
        model: str,
        prompt: str,
        **extra: Any,
    ) -> tuple[evidence.Capture, str, bool]:
        """One call, no rerun: ``(evidence, reply, leaked)``."""
        return self._launch(unit, _Job(subject, role, model, prompt, **extra))

    def answer(
        self,
        unit: _Unit,
        subject: str,
        role: str,
        model: str,
        prompt: str,
        **extra: Any,
    ) -> str | None:
        """The reply of a call that counts, with the reruns of a fault; else None."""
        job = _Job(subject, role, model, prompt, **extra)
        reply, _row, rules = self._call(unit, job, blank_is_silent=True)
        return None if rules else reply

    def heard(
        self, unit: _Unit, subject: str, role: str, model: str, prompt: str
    ) -> tuple[str | None, bool]:
        """``answer``, and whether the last try gave any reply at all: a substituted
        model did answer, a call that never ran did not."""
        job = _Job(subject, role, model, prompt)
        reply, _row, rules = self._call(unit, job, blank_is_silent=True)
        return None if rules else reply, NO_REPLY not in rules

    # ---- the core verbs ---------------------------------------------------------

    def _verb(
        self, unit: _Unit, *args: Any, seam: handoff_cmd.HandoffSeam | None = None
    ) -> tuple[int, str]:
        """One core verb in process: ``(exit code, what it printed)``. Main thread only."""
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = handoff_cmd.command.main(
                [str(a) for a in args], obj=seam or unit.seam, standalone_mode=False
            )
        return code or 0, out.getvalue()

    def _json(
        self, unit: _Unit, *args: Any, seam: handoff_cmd.HandoffSeam | None = None
    ) -> dict[str, Any]:
        code, out = self._verb(unit, *args, seam=seam)
        if code:
            raise RunnerError(f"{args[0]} exited {code}: {out.strip()}")
        return json.loads(out)

    def _accept(
        self,
        unit: _Unit,
        job: _Job,
        reply: str,
        row: dict[str, Any],
        *extra: Any,
        judged: float | None,
    ) -> dict[str, Any]:
        """``accept``. The reply is judged by ``judged`` seconds: the time the real
        command would have taken, without our reruns and our three slots."""
        staged = unit.run_dir / "staging" / f"{row['call_id']}.md"
        atomic_write(staged, reply)
        return self._json(
            unit, "accept", "--run", unit.run_dir, "--role", job.role,
            "--subject", job.subject, "--attempt", job.attempt, "--model", job.model,
            "--reply-file", staged, "--no-fallback", *extra,
            seam=dataclasses.replace(unit.seam, reply_seconds=judged),
        )  # fmt: skip

    def _move_deadline(self, unit: _Unit) -> None:
        """The wall limit without our own delays: the core reads ``deadline_at``."""
        state = load(unit.run_dir)
        unit.deadline = unit.deadline or state.deadline_at
        limit = accept_mod.parse_stamp(unit.deadline)
        state.deadline_at = accept_mod.stamp(limit + timedelta(seconds=unit.lost_s))
        save(unit.run_dir, state)

    # ---- the stages -------------------------------------------------------------

    def _pipeline(self, unit: _Unit, log: Path) -> tuple[Path | None, str]:
        """``(document to score or None, check mode)``."""
        out = unit.folder / "handoff.md"
        prepared = self._json(unit, "prepare", "--log", log, "--output", out)
        unit.run_dir = Path(prepared["run_dir"])
        drafted = False
        if unit.source:
            drafted = self._reuse(unit)
        else:
            self._map(unit, prepared)
        if unit.until == "map":
            return None, "draft"
        if not drafted:
            self._write(unit, "draft")
        if unit.state() == "degraded":
            return None, "final"
        self._keep_draft(unit.run_dir)
        no_review = unit.arm["kind"] == "control" and not unit.arm.get("panel")
        if unit.until == "draft" or no_review:
            return unit.run_dir / "draft-1.md", "draft"  # no review: nothing to publish
        for n in (1, 2):
            self._review(unit, n)
            if n == 2 or unit.state() != "revising":
                break
            self._write(unit, "revise")
            if unit.state() != "revising":
                break
        if unit.state() != "reviewed":
            return None, "final"
        code, _ = self._verb(unit, "publish", "--run", unit.run_dir)
        return (None if code else out), "final"

    def _reuse(self, unit: _Unit) -> bool:
        """Take over what the source run settled: its chunk summaries and states
        (stand-ins included) and its draft-1, without ``accept``, so no clock or limit
        judges a reply twice. True when there was a draft."""
        state, old = load(unit.run_dir), load(unit.source)
        self._take_summaries(state, old, unit.source, unit.run_dir)
        for chunk, was in zip(state.chunks, old.chunks):
            chunk["state"], chunk["attempts"] = was["state"], was["attempts"]
        # restamped: the allowance of the next call counts from the last attempt
        now = accept_mod.stamp(accept_mod.utcnow())
        state.attempts = [
            a | {"opened_at": now, "closed_at": now} for a in old.attempts
        ]
        state.budget_events = old.budget_events
        transition(state, "mapping")
        draft = unit.source / "draft-1.md"
        drafted = draft.is_file()
        if drafted:
            atomic_write(unit.run_dir / "draft-1.md", draft.read_text(encoding="utf-8"))
            state.assembler = old.assembler
            transition(state, "assembling")
        save(unit.run_dir, state)
        return drafted

    def _keep_draft(self, run_dir: Path) -> None:
        """The run as it stands once draft-1 is in, so that another combination can
        start from it without this one's reviews."""
        folder = run_dir / AT_DRAFT
        shutil.rmtree(folder, ignore_errors=True)
        (folder / "summaries").mkdir(parents=True)
        state = load(run_dir)
        state.rev = 0  # a new run state file
        save(folder, state)
        for name in (
            "draft-1.md",
            *(f"summaries/{c['id']}.json" for c in state.chunks),
        ):
            atomic_write(folder / name, (run_dir / name).read_text(encoding="utf-8"))

    def _take_summaries(
        self, state: Any, old: Any, source: Path, run_dir: Path
    ) -> None:
        """Copy the chunk summaries of the ``source`` run into ``run_dir``."""
        cuts = [[(c["id"], c["sha256"]) for c in s.chunks] for s in (state, old)]
        if cuts[0] != cuts[1]:
            raise RunnerError("the source run cut the case differently")
        for chunk in state.chunks:
            name = Path("summaries") / f"{chunk['id']}.json"
            text = (source / name).read_text(encoding="utf-8")
            atomic_write(run_dir / name, text)

    def _map(self, unit: _Unit, prepared: dict[str, Any]) -> None:
        brief = unit.brief("chunk-brief.md")
        files = {c["id"]: c for c in prepared["chunk_files"]}
        for wave in prepared["waves"]:
            todo = dict.fromkeys(wave, 1)
            while todo:
                open_ids = {
                    c["id"]
                    for c in load(unit.run_dir).chunks
                    if c["state"] not in accept_mod.SETTLED
                }
                jobs = [
                    self.reader_job(files[cid], brief, self.study.summarizer, attempt)
                    for cid, attempt in todo.items()
                    if cid in open_ids  # a limit settles chunks without a call
                ]
                todo = {}
                for job, reply, row, judged in self._batch(unit, jobs):
                    done = self._accept(unit, job, reply, row, judged=judged)
                    if done["next"] == "retry_same":
                        todo[job.subject] = job.attempt + 1

    def _agent_body(self) -> str:
        """The body of the shipped worker agents (they are all the same)."""
        path = Path(self.study.package_root) / freeze.FROZEN_FILES[AGENT_BODY]
        text = path.read_text(encoding="utf-8")
        return text.split(chr(10) + "---" + chr(10), 1)[-1].strip()

    def reader_job(
        self, chunk: dict[str, Any], brief: str, model: str, attempt: int
    ) -> _Job:
        """One chunk as the command hands it to a reader: the brief and the page files
        in the child's folder, with Read and Grep. ``chunk`` is a ``chunk_files`` entry
        of ``prepare``."""
        pages = {Path(p).name: Path(p).read_text("utf-8") for p in chunk["pages"]}
        prompt = (
            f"{self._agent_body()}\n\n"
            f"Brief file: chunk-brief.md\nPages: {', '.join(pages)}\n"
            f"Chunk {chunk['id']}, lines L{chunk['ln_start']}-L{chunk['ln_end']}\n"
            "Schema: chunk-summary/1\n"
        )
        return _Job(
            chunk["id"], "chunk", model, prompt, attempt,
            tools=REVIEW_TOOLS, turns=REVIEW_TURNS,
            files={"chunk-brief.md": brief, **pages},
        )  # fmt: skip

    def _write(self, unit: _Unit, step: str) -> None:
        """One assembler draft, with the one repair turn ``accept`` may ask for."""
        data = self._json(unit, "assemble", "--run", unit.run_dir, "--step", step)
        if not data["agents"]:  # a limit: assemble has ended the run DEGRADED
            return
        name = Path(data["input"]).name
        files = {
            "assembler-brief.md": unit.brief("assembler-brief.md"),
            "output-contract.md": unit.brief("output-contract.md"),
            name: Path(data["input"]).read_text(encoding="utf-8"),
        }
        prompt = (
            f"{self._agent_body()}\n\n"
            "Brief file: assembler-brief.md\nOutput contract: output-contract.md\n"
            f"Input: {name}\nSubject: {data['subject']}\n"
        )
        attempt, note = 1, ""
        while True:
            job = _Job(
                data["subject"],
                "assembler",
                self.study.assembler,
                prompt + note,
                attempt,
                tools=REVIEW_TOOLS,
                turns=REVIEW_TURNS,
                files=files,
            )
            [(job, reply, row, judged)] = self._batch(unit, [job])
            unit.opened.append(
                {
                    "subject": data["subject"],
                    "attempt": attempt,
                    "model": job.model,
                    "share": lines_opened(
                        unit.folder / "calls", row.get("call_id"), name, files[name]
                    ),
                }
            )
            done = self._accept(unit, job, reply, row, judged=judged)
            if done["next"] != "retry_same":
                return
            # as SKILL.md step 3: every code, the detail of some codes only
            note = "\n\nThe previous reply was refused: " + "; ".join(
                f"{f['code']} {f['detail'] if f['code'] in DETAILED else ''}".strip()
                for f in done["failures"]
            )
            attempt += 1

    def _review(self, unit: _Unit, n: int) -> None:
        arm_file = unit.folder / "arm.json"
        extra = ("--resolution-file", arm_file) if unit.arm["models"] else ()
        data = self._json(
            unit, "round", "open", "--run", unit.run_dir, "--n", n, *extra
        )
        if unit.state() != "reviewing":  # a limit: no round was opened
            return
        brief = unit.brief("reviewer-brief.md")
        draft = Path(data["evidence"]["draft"]).read_text(encoding="utf-8")
        frozen = Path(data["evidence"]["frozen"]).read_text(encoding="utf-8")
        summaries = Path(data["evidence"]["summaries"]).read_text(encoding="utf-8")
        atomic_write(unit.folder / "reviews" / f"draft-{n}.md", draft)
        jobs = [
            self.review_job(
                data["subject"],
                r["agents"][0]["model"],
                r["lens"],
                n,
                (brief, draft, frozen, summaries),
                reviewer=r["reviewer_id"],
            )  # fmt: skip
            for r in data["reviewers"]
        ]
        seats = []
        for job, reply, row, judged in self._batch(unit, jobs):
            seats.append(row)
            unit.reviews.append(
                self._kept(unit, f"{n}-{job.reviewer}", job, reply, row, n)
            )
            self._accept(
                unit, job, reply, row,
                "--round", n, "--reviewer-id", job.reviewer, judged=judged,
            )  # fmt: skip
        if score.independence(seats, unit.arm):
            raise _Invalid(["I4"])
        self._json(unit, "round", "close", "--run", unit.run_dir, "--n", n)

    # ---- the reviewers, as the command runs them --------------------------------

    def review_job(
        self,
        subject: str,
        model: str,
        lens: str,
        n: int,
        texts: tuple[str, str, str, str],
        reviewer: str = "",
    ) -> _Job:
        """The brief, the draft, the log and the readers' summaries as files in the
        child's folder, with Read and Grep. ``texts`` is ``(brief, draft, frozen log,
        summaries)``. The reviewer id is left out: a reply depends on the model and its
        lens only, so a screen can share it."""
        brief, draft, frozen, summaries = texts
        prompt = (
            f"{self._agent_body()}\n\n"
            "Brief file: reviewer-brief.md\nLog: frozen.jsonl\n"
            f"Draft: draft-{n}.md\nSummaries: {handoff_cmd.SUMMARIES_FILE}\n"
            f"Lens: {lens}\nSchema: findings-v2\n"
        )
        files = {
            "reviewer-brief.md": brief,
            f"draft-{n}.md": draft,
            "frozen.jsonl": frozen,
            handoff_cmd.SUMMARIES_FILE: summaries,
        }
        return _Job(
            subject, "reviewer", model, prompt, reviewer=reviewer,
            tools=REVIEW_TOOLS, turns=REVIEW_TURNS, files=files,
        )  # fmt: skip

    def _kept(
        self, unit: _Unit, name: str, job: _Job, reply: str, row: dict[str, Any], n: int
    ) -> dict[str, Any]:
        """Keep a reviewer's reply for ``score``, which opens the key."""
        file = unit.folder / "reviews" / f"{name}.md"
        atomic_write(file, reply)
        return {
            "round": n,
            "model": job.model,
            "lens": job.prompt.rsplit("Lens: ", 1)[1].split("\n", 1)[0],
            "call": row.get("call_id"),
            "seconds": row.get("seconds"),
            "input_tokens": self._call_tokens.get(row.get("call_id"), 0),
            "file": str(file),
            "draft": str(unit.folder / "reviews" / f"draft-{n}.md"),
        }

    def facts_draft(self, unit: _Unit, case_id: str) -> tuple[str, str, str]:
        """``(brief, draft, frozen log)`` of a case with the program's facts-only
        document as the draft: no model wrote it and it lacks known facts."""
        log = self.private / "cases" / case_id / "log.jsonl"
        out = unit.folder / case_id / "facts.md"
        unit.run_dir = Path(
            self._json(unit, "prepare", "--log", log, "--output", out)["run_dir"]
        )
        state = load(unit.run_dir)
        for step in ("mapping", "assembling"):  # the states from which it may degrade
            transition(state, step)
        save(unit.run_dir, state)
        built = self._json(unit, "fallback", "--run", unit.run_dir, "--for", "document")
        return (
            unit.brief("reviewer-brief.md"),
            Path(built["path"]).read_text(encoding="utf-8"),
            (unit.run_dir / "frozen.jsonl").read_text(encoding="utf-8"),
        )

    def panel_seats(
        self, unit: _Unit, case_id: str, draft: str, source: Path
    ) -> list[tuple[str, str]]:
        """``(model, lens)`` of one draw of the current panel, by the core itself."""
        log = self.private / "cases" / case_id / "log.jsonl"
        out = unit.folder / case_id / "panel.md"
        run_dir = Path(
            self._json(unit, "prepare", "--log", log, "--output", out)["run_dir"]
        )
        atomic_write(run_dir / "draft-1.md", draft)
        state = load(run_dir)
        self._take_summaries(state, load(source), source, run_dir)
        for step in ("mapping", "assembling"):
            transition(state, step)
        # no model wrote this draft: the panel leaves out the shipped writer's family,
        # as the command does when it runs as shipped
        record_attempt(
            state,
            role="assembler",
            subject="draft-1",
            requested_model=load_roles(unit.seam.roles_file).seats["assembler"][0],
            completion="complete",
        )
        save(run_dir, state)
        data = self._json(unit, "round", "open", "--run", run_dir, "--n", 1)
        return [(r["agents"][0]["model"], r["lens"]) for r in data["reviewers"]]

    def screen(
        self,
        arms: Mapping[str, Mapping[str, Any]],
        case_id: str,
        stage: str,
        source: Path,
        reader: str,
        have: Mapping[tuple[str, str], dict[str, Any]],
    ) -> list[dict[str, Any]]:
        """The review-only screen of one case: each ``(model, lens)`` is asked once and
        its reply counts for every combination that seats it. One record per arm.
        ``source`` is the ``reader`` run of the case; every seat gets its summaries.
        ``have`` holds the valid replies of an earlier run, which are not asked
        again."""
        root = self.verify()
        unit = self.side_unit("screen", root)
        unit.case_id = case_id
        unit.guard.track(self.private / "cases" / case_id / "log.jsonl")
        models = sorted({m for a in arms.values() for m in a.get("models", ())})
        unit.seam = self._seam(unit.folder, {"models": models}, unit.guard)
        brief, draft, frozen = self.facts_draft(unit, case_id)
        atomic_write(unit.folder / "reviews" / "draft-1.md", draft)
        state = load(unit.run_dir)  # after the draft: it is built without summaries
        self._take_summaries(state, load(source), source, unit.run_dir)
        file = handoff_cmd.reviewer_summaries(unit.run_dir, state.chunks)
        texts = (brief, draft, frozen, file.read_text(encoding="utf-8"))
        seats: dict[str, list[tuple[str, str]]] = {}
        for arm_id, arm in arms.items():
            if arm["models"]:
                ids = ["ra-1", *(f"rb-{i}" for i in range(1, len(arm["models"])))]
                seats[arm_id] = [
                    (m, engine.LENSES[i]) for m, i in zip(arm["models"], ids)
                ]
            elif arm.get("panel"):
                seats[arm_id] = self.panel_seats(unit, case_id, draft, source)
        got = dict(have)
        pairs = sorted({p for chosen in seats.values() for p in chosen} - got.keys())
        jobs = [
            self.review_job(f"screen-{case_id}", m, lens, 1, texts) for m, lens in pairs
        ]
        with ThreadPoolExecutor(proxy.MAX_SLOTS) as pool:
            replies = list(pool.map(lambda job: self._call(unit, job), jobs))
        for index, (pair, job, (reply, row, rules)) in enumerate(
            zip(pairs, jobs, replies)
        ):
            got[pair] = self._kept(unit, f"screen-{index}", job, reply, row, 1) | {
                "invalid": rules
            }
        records = []
        for arm_id, chosen in seats.items():
            reviews = [got[pair] for pair in chosen]
            label = secrets.token_hex(6)
            record = {
                "stage": stage,
                "summarizer": reader,
                "assembler": "",
                "reviewers": [[m for m, _ in chosen]],
                "arm_id": arm_id,
                "case_id": case_id,
                "repeat": 1,
                "label": label,
                "kfr": None,
                "gates": [],
                "invalid": sorted({r for seat in reviews for r in seat["invalid"]}),
                "document": None,
                "mode": "draft",
                "run_dir": str(unit.run_dir),
                "reviews": reviews,
            }
            folder = self.private / "runs" / label
            folder.mkdir(mode=0o700, parents=True)
            runner_env.write_json_atomic(folder / "result.json", record)
            records.append(record)
        return records

    # ---- one model call ---------------------------------------------------------

    def _batch(
        self, unit: _Unit, jobs: list[_Job]
    ) -> list[tuple[_Job, str, dict[str, Any], float | None]]:
        """Run ``jobs``, at most 3 at once; ``(job, reply, row, seconds judged)`` of
        each, once all are in.

        The real command accepts the replies of a wave when the last one is in
        (SKILL.md, "Wait for every result of a wave"). So a reply is judged by the
        longest counted try of the same model in its batch: it waits behind that
        model's own slow calls and behind no other model (coordinator, q-b5e8d9).

        Raises ``_Invalid`` when a job got no call that counts.
        """
        broken: set[str] = set()
        got: list[tuple[_Job, str, dict[str, Any]]] = []
        handed = time.monotonic()
        with ThreadPoolExecutor(proxy.MAX_SLOTS) as pool:
            futures = {
                pool.submit(self._call, unit, job, handed=handed): job for job in jobs
            }
            for future in as_completed(futures):
                reply, row, rules = future.result()
                if rules:
                    broken.update(rules)
                else:
                    got.append((futures[future], reply, row))
        if broken:
            raise _Invalid(sorted(broken))
        slowest: dict[str, float] = {}
        for job, _, row in got:
            slowest[job.model] = max(slowest.get(job.model, 0.0), row["seconds"] or 0.0)
        # with a slot for every call the batch would have taken its longest try
        longest = max(slowest.values(), default=0.0)
        unit.lost_s += max(0.0, time.monotonic() - handed - longest)
        self._move_deadline(unit)
        return [
            (job, reply, row, None if row["seconds"] is None else slowest[job.model])
            for job, reply, row in got
        ]

    def _call(
        self,
        unit: _Unit,
        job: _Job,
        *,
        blank_is_silent: bool = False,
        handed: float | None = None,
    ) -> tuple[str, dict[str, Any], list[str]]:
        """``(reply, row, broken rules)``; an infrastructure fault, or a call with no
        reply, is rerun twice. ``blank_is_silent`` (judges and probes) counts an empty
        reply as none; a pipeline call's empty reply is the model's, for ``accept``.

        ``handed`` is when the call was handed out: what passed before the counted try
        is saved as the wait for a slot and the time of the tries run again."""
        first = None
        for _ in range(MAX_TRIES):
            if job.model in self.blocked:  # a limit is never tried again
                return "", {}, [QUOTA]
            # shortcut: no delay between reruns; add one if
            span: list[float] = []  # real faults cluster
            result, reply, leaked = self._launch(unit, job, span)
            first = span[0] if first is None else first
            blank = blank_is_silent and not reply.strip()
            if result.valid and not leaked and not blank:
                if handed is not None:
                    with self._lock:
                        unit.delays.append(
                            {
                                "call": result.row["call_id"],
                                "slot_wait_s": round(first - handed, 3),
                                "rerun_s": round(span[0] - first, 3),
                            }
                        )
                return reply, result.row, []
            unit.invalid_calls.append(result.row["call_id"])
            if job.model in self.blocked:
                return "", result.row, [QUOTA, *result.rules]
            if leaked or not (result.retryable or blank or NO_REPLY in result.rules):
                break
        rules = [*(["H2"] if leaked else []), *result.rules]
        if blank and NO_REPLY not in rules:
            rules.append(NO_REPLY)
        return "", result.row, rules

    def _launch(
        self, unit: _Unit, job: _Job, span: list[float] | None = None
    ) -> tuple[evidence.Capture, str, bool]:
        """One child behind its own proxy: ``(evidence, reply, leaked)``. ``span``
        receives the clock once the slot is ours."""
        span = [] if span is None else span
        with self._lock:
            unit.launched += 1
            number = unit.launched
        call_id = f"{unit.label}-{number}"
        adir = unit.folder / "calls" / str(number)
        adir.mkdir(parents=True)
        if job.tools:  # outside the study folder: the answer keys lie under it
            cwd = Path(tempfile.mkdtemp(prefix="handoff-call-"))
        else:
            cwd = adir / "cwd"
            cwd.mkdir()
        for name, content in job.files.items():
            atomic_write(cwd / name, content)
        stream = adir / "stdout.jsonl"
        unit.guard.check()
        slot = self._slots.get()
        span.append(time.monotonic())
        try:
            entry = self._running(unit, job, call_id)
            rc, popen, seconds = None, None, 0.0
            try:
                url, _ = self.client.proxy_start(
                    slot, upstream=self.client.upstream, logfile=adir / "proxy.log"
                )
            except (proxy.ProxyError, OSError):
                if holder := self.client.port_holder(slot):  # every try would fail
                    raise RunnerError(
                        f"the port of proxy slot {slot} is taken by {holder}"
                    ) from None
                # any other infrastructure fault: the row says unserved
            else:
                try:
                    env = runner_env.build_call_env(
                        adir, url, job.model, self.client.gateway
                    )
                    env["CLAUDE_CODE_MAX_RETRIES"] = "0"  # we decide what is resent
                    if job.tools:  # every study's keys lie beside this one's
                        settings = adir / "home" / ".claude" / "settings.json"
                        guard_reads(settings, self.private.parent)
                    process = self.client.process_cls(
                        prompt=job.prompt,
                        output_file=stream,
                        error_file=adir / "stderr.log",
                        max_turns=job.turns or (4 if job.tools else 1),
                        model=job.model,
                        timeout_seconds=runner_env.CALL_TIMEOUT_S,
                        output_format="stream-json",
                        extra_args=[*runner_env.ISOLATION_ARGS, "--tools", job.tools],
                        env_vars=env,
                        reviewer_profile=True,
                        cwd=cwd,
                    )
                    started = time.monotonic()
                    try:
                        popen = process.start()
                        rc = process.wait()
                    finally:
                        if rc is None:
                            process.terminate()
                    seconds = time.monotonic() - started
                finally:
                    self.client.proxy_stop(slot, child=popen)
            result = evidence.capture(
                adir / "row.jsonl",
                run_id=unit.label,
                config=f"handoff:{ROLE[job.role]}:{unit.arm['arm_id']}",
                role=ROLE[job.role],
                call_id=call_id,
                requested_model=job.model,
                launched_model=job.model,
                effort=None,
                proxy_slot=slot,
                log_path=adir / "proxy.log",
                stream_path=stream,
                returncode=rc,
                seconds=seconds,
                evidence_ref=adir,
            )
            result = score.count_served_pair(result, adir / "proxy.log")
            if job.tools:
                result = score.count_every_turn(result, adir / "proxy.log")
            if job.role in ("chunk", "assembler", "reviewer"):
                result = score.count_out_of_steps(result, stream)
        finally:
            self._slots.put(slot)
            if job.tools:
                shutil.rmtree(cwd, ignore_errors=True)
        tokens = score.input_tokens(stream)
        with self._lock:
            unit.tokens += tokens
            self.tokens += tokens
            self._call_tokens[call_id] = tokens
            if score.quota_hit(stream, adir / "proxy.log"):
                self.blocked[job.model] = "rate limit or used-up quota"
        reply = evidence.read_stream_file(stream).reply or ""
        leaked = self._quarantine(adir, call_id)
        if leaked:
            result.row["outcome"] = "leak"
        with self._lock:
            evidence.append_row(self.private / ROWS_FILE, result.row)
        counted = result.valid and not leaked
        self._record(
            unit, entry | {"state": f"complete-{'valid' if counted else 'invalid'}"}
        )
        return result, reply, leaked

    def _quarantine(self, adir: Path, call_id: str) -> bool:
        """Move every file of the call that holds a secret hit; True when one did."""
        for stream in adir.rglob("*.jsonl"):
            if stream.is_file() and not stream.is_symlink():
                _blank_server_blobs(stream)
        held = [
            path
            for path in sorted(adir.rglob("*"))
            if path.is_file()
            and not path.is_symlink()
            and redact_text(_scan_text(path), source_label=LABEL).hits
        ]
        folder = self.private / "quarantine"
        for index, path in enumerate(held):
            folder.mkdir(mode=0o700, exist_ok=True)
            target = folder / f"{call_id}-{index}-{path.name}"
            os.replace(path, target)
            target.chmod(0o600)
        return bool(held)

    # ---- the run-state file of the study ----------------------------------------

    def _running(self, unit: _Unit, job: _Job, call_id: str) -> dict[str, Any]:
        name = f"{job.subject}-{job.reviewer}" if job.reviewer else job.subject
        entry = {
            "call_id": call_id,
            "arm_id": unit.arm["arm_id"],
            "case_id": unit.case_id,
            "repeat": unit.repeat,
            "unit": name,
            "state": "running",
        }
        return self._record(unit, entry)

    def _record(self, unit: _Unit, entry: dict[str, Any]) -> dict[str, Any]:
        path = self.private / calls.RUN_STATE_FILE
        with self._lock:
            state = (
                calls.read_run_state(path)
                if path.exists()
                else calls.new_run_state(Path(self.study.study_dir).name, unit.root)
            )
            if "attempt" not in entry:
                cell = ("arm_id", "case_id", "repeat", "unit")
                entry["attempt"] = 1 + sum(
                    all(old[k] == entry[k] for k in cell) for old in state["calls"]
                )
            entry["updated_at"] = datetime.now(timezone.utc).strftime(
                "%Y-%m-%dT%H:%M:%SZ"
            )
            calls.record_call(state, entry)
            calls.write_run_state(path, state)
        return entry

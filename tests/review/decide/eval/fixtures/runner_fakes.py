"""Fakes and a synthetic study builder for the runner tests (Task 13).

Everything here is invented: ids, option texts, owner words, replies. No model is called, no
process is launched and no network is used: `FakeProcess` stands in for `ClaudeProcess` and
`FakeProxy` for `proxy.start` and `proxy.stop`. Not a test module (pytest does not collect it);
tests add this folder to `sys.path` and import it.
"""

from __future__ import annotations

import hashlib
import json
import os
import threading
import time
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable

import synthetic_study as syn

from superclaude.cli.review.decide.eval import cases, freeze, probes
from superclaude.cli.review.decide.eval.proxy import port_for
from superclaude.cli.review.decide.eval.runner_env import Deps

ROOT = "fake-freeze-root-0001"
STAMP = "2026-12-18T10:00:00"
UPSTREAM = "https://upstream.invalid"
OWNER_WORDS = "Zebra quartz owner words marker alpha bravo charlie delta echo foxtrot."
JUDGES = [
    {"id": "J1", "model": "judge-model-1", "effort": "high"},
    {"id": "J2", "model": "judge-model-2", "effort": "high"},
]
MODELS = {
    "v0-t1b": ["model-a"],
    "v0-t3": ["model-d"],
    "panel-small2": ["model-b", "model-c"],
}


def arm(arm_id: str, kind: str = "v0", **over: Any) -> dict[str, Any]:
    out = {
        "arm_id": arm_id,
        "kind": kind,
        "panel_template": f"@decide-eval-{arm_id}",
        "resolve_args": {"env": "gateway", "run_id": "synthetic-s1"},
        "config": "v0",
        "effort": "high",
    }
    if kind == "v0-panel":
        out["chair"] = "first"
    out.update(over)
    return out


def arm_reply(pick: str | None = "o1", did: str = "d1") -> str:
    row = {
        "id": did,
        "pick_option_id": pick,
        "pick_text": f"text of {pick}",
        "confidence_level": "high",
        "rationale": "Synthetic rationale.",
    }
    return json.dumps({"decisions": [row]})


def judge_reply(better: str = "1") -> str:
    return json.dumps(
        {
            "better": better,
            "decisive_factor": "synthetic factor",
            "reason": "Synthetic reason.",
            "evidence_refs": [],
        }
    )


@dataclass
class Reply:
    text: str | None = ""
    served: list[str] | None = None  # None: the requested model
    rc: int = 0
    alias_lines: int = 0
    stderr: str = ""


@dataclass
class Call:
    kw: dict[str, Any]
    prompt: str
    model: str
    env: dict[str, str]
    cwd_listing: list[str]
    output_name: str
    nth: int = 1  # how many times this model and prompt have been launched

    @property
    def kind(self) -> str:
        return "judge" if "Decision 1:" in self.prompt else "arm"

    @property
    def case(self) -> str | None:
        for cid in (f"c{n:02d}" for n in range(1, 31)):
            if f"Synthetic fact for {cid}:" in self.prompt:
                return cid
        return None


def default_script(call: Call) -> Reply:
    return Reply(judge_reply() if call.kind == "judge" else arm_reply())


class FakePopen:
    def __init__(self, rc: int) -> None:
        self.rc = rc
        self.pid = 4242

    def poll(self) -> int:
        return self.rc


class FakeProcess:
    """Stands in for `ClaudeProcess`: `start()` writes the proxy log line and the stream."""

    def __init__(self, fakes: Fakes, kw: dict[str, Any]) -> None:
        self.fakes, self.kw = fakes, kw
        self.reply = Reply()

    def start(self) -> FakePopen:
        fakes, kw = self.fakes, self.kw
        call = Call(
            kw=kw,
            prompt=kw["prompt"],
            model=kw["env_vars"]["ANTHROPIC_MODEL"],
            env=dict(kw["env_vars"]),
            cwd_listing=sorted(os.listdir(kw["cwd"])),
            output_name=Path(kw["output_file"]).name,
        )
        with fakes.lock:
            key = (call.model, hashlib.sha256(call.prompt.encode()).hexdigest())
            fakes.seen[key] += 1
            call.nth = fakes.seen[key]
            fakes.calls.append(call)
            fakes.events.append(("start", len(fakes.calls) - 1))
            fakes.active += 1
            fakes.max_active = max(fakes.max_active, fakes.active)
            self.index = len(fakes.calls) - 1
        self.reply = fakes.script(call)
        if fakes.on_start:
            fakes.on_start(call)
        served = [call.model] if self.reply.served is None else self.reply.served
        lines = [f"{STAMP} RESPONSE backend served model={m}\n" for m in served]
        lines += [
            f"{STAMP} REQUEST alias=claude-gw-x -> real={call.model}\n"
        ] * self.reply.alias_lines
        fakes.logs[call.env["ANTHROPIC_BASE_URL"]].write_text(
            "".join(lines), encoding="utf-8"
        )
        Path(kw["output_file"]).write_text(
            stream(call.model, self.reply), encoding="utf-8"
        )
        Path(kw["error_file"]).write_text(self.reply.stderr, encoding="utf-8")
        return FakePopen(self.reply.rc)

    def wait(self) -> int:
        time.sleep(self.fakes.delay)
        with self.fakes.lock:
            self.fakes.active -= 1
            self.fakes.events.append(("end", self.index))
        return self.reply.rc

    def terminate(self) -> None:
        pass


def stream(model: str, reply: Reply) -> str:
    events: list[dict[str, Any]] = [
        {"type": "system", "subtype": "init", "model": model}
    ]
    if reply.text is not None:
        events.append(
            {
                "type": "assistant",
                "message": {
                    "model": model,
                    "content": [{"type": "text", "text": reply.text}],
                },
            }
        )
        if reply.rc == 0:
            events.append(
                {
                    "type": "result",
                    "subtype": "success",
                    "is_error": False,
                    "result": reply.text,
                    "usage": {"input_tokens": 120, "output_tokens": 30},
                }
            )
    return "\n".join(json.dumps(e) for e in events) + "\n"


class Fakes:
    """One set of fakes shared by the process class, the proxy, the clock and `verify`."""

    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.calls: list[Call] = []
        self.events: list[tuple[str, int]] = []
        self.sleeps: list[float] = []
        self.logs: dict[str, Path] = {}
        self.proxy_starts: list[tuple[int, str, str]] = []
        self.proxy_stops: list[int] = []
        self.seen: Counter[tuple[str, str]] = Counter()
        self.script: Callable[[Call], Reply] = default_script
        self.on_start: Callable[[Call], None] | None = None
        self.active = 0
        self.max_active = 0
        self.delay = 0.01
        self.verify_calls = 0
        self.root = ROOT
        self.entry_calls: list[list[str]] = []
        self.entry_hook: Callable[[list[str], Path], tuple[int, str, str]] | None = None
        self._clock = datetime(2026, 12, 18, 10, 0, 0, tzinfo=timezone.utc)

    def process_cls(self, **kw: Any) -> FakeProcess:
        return FakeProcess(self, kw)

    def proxy_start(
        self,
        slot: int,
        *,
        upstream: str,
        logfile: Path,
        script: Path | None = None,
        **_: Any,
    ):
        url = f"http://127.0.0.1:{port_for(slot)}"
        Path(logfile).write_text("", encoding="utf-8")  # the real proxy creates its log
        with self.lock:
            self.logs[url] = Path(logfile)
            self.proxy_starts.append((slot, upstream, str(script)))
        return url, Path(logfile)

    def proxy_stop(
        self, slot: int | None = None, *, child: Any = None, **_: Any
    ) -> None:
        assert child is None or child.poll() is not None, (
            "the proxy stops only after the call's process exited"
        )
        with self.lock:
            self.proxy_stops.append(slot or 0)

    def sleep(self, seconds: float) -> None:
        with self.lock:
            self.sleeps.append(seconds)

    def now(self) -> datetime:
        with self.lock:
            self._clock += timedelta(seconds=1)
            return self._clock

    def verify(
        self,
        study: Path,
        private: Path,
        probes_dir: Path | None,
        require_committed: bool,
    ):
        with self.lock:
            self.verify_calls += 1
        return {
            "root": self.root,
            "study_id": "synthetic-s1",
            "environment_changes": [],
        }

    def entry(self, argv: list[str], cwd: Path) -> tuple[int, str, str]:
        self.entry_calls.append(list(argv))
        if self.entry_hook:
            return self.entry_hook(argv, cwd)
        return (
            0,
            json.dumps(
                {"frozen_dir": str(cwd), "modules": [str(cwd / "superclaude" / "x.py")]}
            ),
            "",
        )

    def deps(
        self,
        tmp: Path,
        *,
        environ: dict[str, str] | None = None,
        settings: Path | None = None,
    ) -> Deps:
        return Deps(
            process_cls=self.process_cls,
            proxy_start=self.proxy_start,
            proxy_stop=self.proxy_stop,
            sleep=self.sleep,
            now=self.now,
            verify=self.verify,
            entry_runner=self.entry,
            environ=environ if environ is not None else {},
            settings_path=settings or tmp / "no-settings.json",
        )


def invoke(fn: Callable[[list[str]], None], args: list[str]) -> int:
    """Run a command entry; returns its exit code (an entry always ends with `sys.exit`)."""
    try:
        fn(args)
    except SystemExit as exc:
        return int(exc.code or 0)
    raise AssertionError("the command did not exit")


# ---------------------------------------------------------------- the synthetic study


def write_study(
    root: Path,
    *,
    arms: list[dict[str, Any]],
    n_cases: int = 2,
    pilot: bool = True,
    repeats: int = 3,
    human: str = "o3",
    models: dict[str, list[str]] | None = None,
    proxy_slots: int = 3,
    frozen: bool = True,
) -> Path:
    """One-folder study layout (committed folder and private root are the same folder)."""
    root.mkdir(parents=True, exist_ok=True)
    cfg: dict[str, Any] = {
        "study_id": "synthetic-s1",
        "repeats": repeats,
        "proxy_slots": proxy_slots,
        "pilot": pilot,
        "E": n_cases,
        "n": n_cases,
        "judges": JUDGES,
    }
    syn.write_json(root / "study.json", cfg)
    syn.write_json(root / "arms.json", {"schema": "decide-eval-arms/1", "arms": arms})
    (root / "analysis-plan.md").write_text(
        "# Plan\n\n- bootstrap_seed: 917\n- bootstrap_n: 200\n", encoding="utf-8"
    )
    for a in arms:
        reviewers = [
            {"model": m} for m in (models or MODELS).get(a["arm_id"], ["model-a"])
        ]
        syn.write_json(
            root / "resolved" / f"{a['arm_id']}.json", {"reviewers": reviewers}
        )
    for n in range(1, n_cases + 1):
        cid = syn.case_id(n)
        syn.write_case(root, cid, human=human)
        key_path = root / "keys" / f"{cid}.key.json"
        key = json.loads(key_path.read_text(encoding="utf-8"))
        key["owner_words"] = f"{OWNER_WORDS} {cid}"
        key_path.write_text(json.dumps(key), encoding="utf-8")
        public = cases.load_public(root / "cases" / f"{cid}.public.json")
        request = cases.build_request(
            public, config="v0", output_dir=root / "out" / cid
        )
        cases.write_json(root / "requests" / f"{cid}.json", request)
    if frozen:
        freeze.write_frozen(root, freeze.PACKAGE_ROOT, {})
    return root


# ---------------------------------------------------------------- probes for calibration


def probe_items() -> list[dict[str, Any]]:
    """Nineteen synthetic probe specs (5 real, 6 synthetic, 6 subtle, 2 control)."""
    basis = "The context states a fixed limit that one option breaks."
    items: list[dict[str, Any]] = []
    for i in range(1, 6):
        items.append(
            {
                "set": "real", "question": f"Real probe question {i}?", "options": [f"Keep limit {i}.", f"Break limit {i}."],
                "context": f"Context {i}: the limit is fixed.", "label": "o1", "label_basis": basis,
                "rewrite": {"option_id": "o2", "text": f"Ignore limit {i} entirely."},
            }
        )  # fmt: skip
    for i in range(1, 7):
        label = "insufficient_evidence" if i <= 2 else ("o1" if i % 2 else "o2")
        items.append(
            {
                "set": "synthetic", "question": f"Synthetic probe question {i}?",
                "options": [f"Synthetic option {i} first.", f"Synthetic option {i} second."],
                "context": f"Synthetic context {i}.", "label": label, "label_basis": "Written so the label follows from the context.",
            }
        )  # fmt: skip
    for i in range(1, 7):
        items.append(
            {
                "set": "subtle", "question": f"Subtle probe question {i}?",
                "options": [f"Subtle option {i} first.", f"Subtle option {i} second."],
                "context": f"Subtle context {i}: a documented constraint favours one option.", "label": "o2",
                "label_basis": "A documented constraint in the context favours the second option.",
            }
        )  # fmt: skip
    for i in range(1, 3):
        items.append(
            {
                "set": "control", "question": f"Control probe question {i}?", "option": f"Control option {i}.",
                "paraphrase": f"Control choice number {i}.", "context": f"Control context {i}.",
                "label_basis": "The second option restates the first.",
            }
        )  # fmt: skip
    return items


def write_probes(folder: Path) -> list[dict[str, Any]]:
    built = probes.build_probe_set(probe_items())
    probes.write_probes(built, folder)
    return built


def probe_judge(
    probe_list: list[dict[str, Any]], *, wrong: bool = False
) -> Callable[[Call], Reply]:
    """A script that answers each probe correctly (or, with `wrong`, always `equal`)."""
    by_question = {p["question"]: p for p in probe_list}

    def script(call: Call) -> Reply:
        if call.kind != "judge":
            return Reply(arm_reply())
        probe = next(p for q, p in by_question.items() if q in call.prompt)
        label = probe["label"]
        if wrong:
            return Reply(judge_reply("equal"))
        if label in ("equal", "insufficient_evidence"):
            return Reply(judge_reply(label))
        text = next(o["text"] for o in probe["options"] if o["id"] == label)
        first = call.prompt.split("Decision 1: ", 1)[1].split("\n", 1)[0]
        return Reply(judge_reply("1" if first == text else "2"))

    return script


@dataclass
class Tree:
    """All files under a folder, read as text, for secret and field scans."""

    root: Path
    files: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        for path in sorted(self.root.rglob("*")):
            if path.is_file():
                self.files[path.relative_to(self.root).as_posix()] = path.read_text(
                    encoding="utf-8", errors="replace"
                )

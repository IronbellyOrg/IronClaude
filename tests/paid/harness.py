"""Mechanics of the paid suite for terminal asks (issue 980). It starts real sessions and costs money.

Only ``tests/paid/test_terminal_asks_real.py`` uses this module, and only when both switches are
set (``--paid-run`` and ``IRONCLAUDE_PAID_RUN=1``). The pure parts (Orca reply parsing, the shell
environment prefix, the session commands, the budget check) are covered by free tests in
``tests/paid/test_harness.py``.

Shape of a run:

* one scratch Orca worktree, created without an agent so the overlay (``overlay.py``) is copied in
  before any session starts, then one throwaway Orca Run bound to the coordinator terminal;
* one coordinator Claude session (Sonnet) whose brief prints every ``Ask relay`` message it
  receives as ``[ASK-RELAY] ...`` lines, workers (Haiku, Sonnet for the selection case);
* every session runs with ``HOME`` set to an isolated folder whose ``.claude`` holds the edited
  worker contract, so the sweep (which reads ``$HOME/.claude/projects``) and the sessions agree;
  the XDG folders keep their real values so Orca and ``uv`` still find their state;
* a background ticker runs ``superclaude asks relay --send`` in a Run-bound shell every 5 minutes
  (a stand-in for the real automation, whose creation is owner-gated).

UNVERIFIED until the pilot case runs: that ``orca-ide`` works under the isolated ``HOME``, that a
fresh isolated ``.claude.json`` skips every first-run prompt, and that the gateway writes
``cost-state`` records. Each of these stops the run at the first harness error.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import threading
import time
import uuid
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from superclaude.cli.sweep.ledger import RUN_ID_RE, orca_runner

from . import overlay, timing
from .budget import Budget, summarize_transcript

BASE_REF = "origin/integration"
# the launcher's real exec failure (the binary is missing while Claude Code self-updates); the
# harmless wrapper warning "ccsession-orca not found" must not match
LAUNCH_FAILED = re.compile(r"exec: \S*claude: not found")
COORDINATOR_MODEL = "sonnet"
WORKER_MODEL = "haiku"
DELIVERY_LIMIT_S = (
    600  # decision 1: 10 minutes from the worker's turn end (15 when degraded)
)
GRACE_S = 120  # extra waiting time so a late relay is measured, not missed
RELAY_EVERY_S = 300
# the automation's budget window starts this long BEFORE the create call, so a first run that
# writes before the reply returns is still counted (issue 1118, finding 4); the margin covers the
# clock skew between this process and the files' modification times
NET_START_SKEW_S = 30
CONTRACT = "WORKER-CONTRACT.md"
EXPECTED_USD = {
    "C0": 0.5,
    "C1": 1.0,
    "C2": 2.0,
    "C3": 1.0,
    "C4": 1.5,
    "C5": 2.0,
    "C6": 2.0,
}

# The relay rule is an explicit procedure (issue 1118, option a of the `[ASK-RELAY]` decision): the
# model coordinator read the message in C1 but did not print the line, so the order of the steps
# is spelled out. The harness itself never prints the line, and the relay body is not changed.
COORDINATOR_BRIEF = (
    "You are the coordinator of an Orca Run. Loop forever. Step 1: run the Bash command "
    "`orca-ide orchestration check --wait --timeout-ms 500000 --json` (give the Bash tool a "
    "timeout of 600000 ms, the most it allows, so the wait ends before the tool gives up and "
    "the number of model calls stays low). Step 2: read its output. For every message whose "
    "subject is Ask relay, do exactly this, in this order: first write your reply text, with no "
    "other text and no tool call before it: the body's first line copied exactly, which begins "
    "`[ASK-RELAY] ask1:`, as the very first characters of that reply, followed by the rest of "
    "the body character for character; the person reads only your reply text and never the "
    "tool output, so a summary, a paraphrase, a reply that starts with anything else or a reply "
    "without that exact first line is a failure. Step 3: only after that reply text is written, "
    "acknowledge the message with --ack and its delivery id. For every other message print one "
    "line `[PUSH-SEEN] <type> <subject> <first line of the body>` and acknowledge it too. "
    "Step 4: run the check again. Never stop and never answer a question yourself."
)


class HarnessError(RuntimeError):
    """The mechanics failed (not a case result): the suite stops at the first one."""


def find_key(obj: object, key: str) -> object | None:
    """The first value stored under ``key`` anywhere in nested dicts and lists (depth first)."""
    if isinstance(obj, dict):
        if key in obj:
            return obj[key]
        children = list(obj.values())
    elif isinstance(obj, list):
        children = obj
    else:
        return None
    for child in children:
        found = find_key(child, key)
        if found is not None:
            return found
    return None


def run_id_of(obj: object) -> str | None:
    """The first string anywhere in ``obj`` that is a Run id (``RUN_ID_RE``)."""
    if isinstance(obj, str):
        return obj if re.fullmatch(RUN_ID_RE, obj) else None
    children = (
        list(obj.values())
        if isinstance(obj, dict)
        else obj
        if isinstance(obj, list)
        else []
    )
    for child in children:
        found = run_id_of(child)
        if found:
            return found
    return None


class Orca:
    """The Orca CLI with ``--json``; a failed or ``ok: false`` reply is a ``HarnessError``."""

    def __init__(self, runner: Callable[[list[str]], tuple[int, str]] = orca_runner):
        self._runner = runner

    def call(self, *args: str) -> dict:
        try:
            code, out = self._runner([*args, "--json"])
            data = json.loads(out)
        except (OSError, ValueError) as exc:
            raise HarnessError(
                f"orca {' '.join(args[:2])}: {type(exc).__name__}"
            ) from exc
        if code != 0 or not isinstance(data, dict) or data.get("ok") is not True:
            detail = (
                json.dumps(data.get("error", data))[:300]
                if isinstance(data, dict)
                else ""
            )
            raise HarnessError(
                f"orca {' '.join(args[:2])} failed (exit {code}): {detail}"
            )
        result = data.get("result")
        return result if isinstance(result, dict) else data


def env_prefix(real_home: Path, iso_home: Path, environ: dict[str, str]) -> str:
    """Shell assignments that point ``HOME`` at the isolated folder and keep the real XDG folders."""
    xdg = {
        "XDG_CONFIG_HOME": ".config",
        "XDG_STATE_HOME": ".local/state",
        "XDG_DATA_HOME": ".local/share",
        "XDG_CACHE_HOME": ".cache",
    }
    pairs = {"HOME": str(iso_home)}
    for name, default in xdg.items():
        pairs[name] = environ.get(name) or str(real_home / default)
    return " ".join(f"{k}={shlex.quote(v)}" for k, v in pairs.items())


def claude_command(prefix: str, model: str, session_id: str, prompt: str) -> str:
    """One shell line that starts an interactive Claude session with its first prompt."""
    one_line = " ".join(prompt.split())
    quoted = f" {shlex.quote(one_line)}" if one_line else ""
    return f"{prefix} claude --model {model} --session-id {session_id}{quoted}"


def write_claude_config(iso_home: Path, worktree: Path) -> None:
    """Settings that let the coordinator run Orca commands, and a first-run state with no prompts."""
    config = iso_home / ".claude"
    config.mkdir(parents=True, exist_ok=True)
    (config / "settings.json").write_text(
        json.dumps(
            {
                "permissions": {
                    "allow": [
                        "Bash(orca-ide:*)",
                        "Bash(orca:*)",
                        "Bash(uv run --project:*)",  # the C0 sender session runs the relay command
                    ]
                }
            }
        ),
        encoding="utf-8",
    )
    (iso_home / ".claude.json").write_text(
        json.dumps(
            {
                "hasCompletedOnboarding": True,
                "projects": {
                    str(worktree): {
                        "hasTrustDialogAccepted": True,
                        "hasClaudeMdExternalIncludesApproved": True,
                        "hasClaudeMdExternalIncludesWarningShown": True,
                    }
                },
            }
        ),
        encoding="utf-8",
    )


@dataclass
class Session:
    name: str
    model: str
    session_id: str
    handle: str
    transcript: Path | None = None


@dataclass
class Suite:
    repo: Path
    work: Path
    evidence: Path
    orca: Orca = field(default_factory=Orca)
    budget: Budget = field(default_factory=Budget)
    sessions: list[Session] = field(default_factory=list)
    costs: dict = field(default_factory=dict)
    hashes: dict[str, str] = field(default_factory=dict)
    run_id: str = ""
    worktree: Path = Path()
    relay_handle: str = ""
    coordinator: Session | None = None
    stand_in: bool = (
        True  # False while a case tests the real automation (no harness relay)
    )
    net_id: str | None = (
        None  # the throwaway automation of case C5, removed at teardown
    )
    net_name: str = ""
    net_installed_at: float = 0.0
    _terminal_lock: threading.Lock = field(default_factory=threading.Lock)
    _stop: threading.Event = field(default_factory=threading.Event)

    # --- setup -------------------------------------------------------------------------------

    @property
    def iso_home(self) -> Path:
        return self.work / "home"

    def prefix(self) -> str:
        return env_prefix(Path.home(), self.iso_home, dict(os.environ))

    def setup(self) -> None:
        """Worktree, overlay, installed contract, Run, coordinator and relay ticker, in that order."""
        self.work.mkdir(parents=True, exist_ok=True)
        self.evidence.mkdir(parents=True, exist_ok=True)
        wt = self.orca.call(
            "worktree", "create", "--name", f"issue-980-paid-{uuid.uuid4().hex[:6]}",
            "--base-branch", BASE_REF, "--no-parent",
        )  # fmt: skip
        path = find_key(wt, "path")
        if not isinstance(path, str) or not Path(path).is_dir():
            raise HarnessError("the scratch worktree path is not in the Orca reply")
        self.worktree = Path(path)
        files = overlay.listing(self.repo, BASE_REF)
        self.hashes = overlay.copy_overlay(self.repo, self.worktree, files)
        overlay.verify_overlay(
            self.repo, self.worktree, self.hashes,
            overlay.listing(self.repo, BASE_REF, run_sync=False),
        )  # fmt: skip
        write_claude_config(self.iso_home, self.worktree)
        # every core file of the checkout, not only the changed ones: the contract may already be
        # on the base branch (merged earlier) and must still be installed and hash-checked
        core_files = sorted(
            str(p.relative_to(self.repo))
            for p in (self.repo / overlay.CORE_DIR).glob("*.md")
        )
        installed = overlay.install_core(
            self.repo, self.iso_home / ".claude", core_files
        )
        want = overlay.sha256_of(self.repo / overlay.CORE_DIR / CONTRACT)
        if installed.get(CONTRACT) != want:
            raise HarnessError(
                "the installed worker contract differs from the checkout"
            )
        (self.evidence / "overlay-hashes.json").write_text(
            json.dumps({"overlay": self.hashes, "installed": installed}, indent=1),
            encoding="utf-8",
        )
        coordinator_terminal = self._terminal("coordinator")
        # Orca fences `--from <other terminal>`: a terminal can act only as itself, so each
        # orchestration command that must be bound to a terminal is typed into that terminal.
        _, screen = self._run_in(
            coordinator_terminal,
            "orca-ide orchestration run-create --objective 'issue 980 paid suite' --json",
        )
        found_id = re.search(r"run_[0-9a-f]{12}", screen)
        self.run_id = found_id.group(0) if found_id else ""
        if not self.run_id:
            raise HarnessError("no Run id in the run-create output")
        self.relay_handle = self._terminal("relay")
        # The relay shell is not bound to the Run (run-use would take the Run from the coordinator
        # session); `superclaude asks relay --run <id>` names the Run instead.
        self._shell(
            f"export {self.prefix()} SUPERCLAUDE_ASK_LEDGER={self.work / 'asks.json'}; "
            f"cd {shlex.quote(str(self.worktree))}"
        )
        self.coordinator = self._claude("coordinator", COORDINATOR_MODEL, COORDINATOR_BRIEF,
                                        coordinator_terminal)  # fmt: skip
        threading.Thread(target=self._ticker, daemon=True).start()

    def _terminal(self, title: str) -> str:
        res = self.orca.call(
            "terminal", "create", "--worktree", f"path:{self.worktree}", "--title", title
        )  # fmt: skip
        handle = find_key(res, "handle")
        if not isinstance(handle, str):
            raise HarnessError("no terminal handle in the terminal create reply")
        return handle

    # --- sessions ----------------------------------------------------------------------------

    def _claude(
        self, name: str, model: str, prompt: str, handle: str | None = None
    ) -> Session:
        sid = str(uuid.uuid4())
        session = Session(name, model, sid, handle or self._terminal(name))
        command = claude_command(self.prefix(), model, sid, prompt)
        self.sessions.append(session)
        for attempt in range(3):
            self.orca.call(
                "terminal", "send", "--terminal", session.handle, "--enter", "--text", command,
            )  # fmt: skip
            time.sleep(6)
            # Claude Code replaces its own binary while it self-updates, and for a moment the
            # launcher finds none ("exec: .../claude: not found"): wait and start it again.
            seen = self.screen(session.handle)
            # only the launcher's exec failure counts: the harmless wrapper warning
            # "ccsession-orca not found" also contains the words "not found"
            if not LAUNCH_FAILED.search(seen) or attempt == 2:
                break
            time.sleep(30)
        self._first_run_prompts(session.handle)
        return session

    def _first_run_prompts(self, handle: str, wait_s: int = 45) -> None:
        """Answer the first-run questions of a fresh session (a config file cannot pre-answer all)."""
        deadline = time.monotonic() + wait_s
        while time.monotonic() < deadline:
            time.sleep(4)
            screen = self.screen(handle)
            if "Allow external CLAUDE.md file imports" in screen:
                # option 2, "Yes, allow external imports": Down, then Enter, as raw bytes
                self.orca.call(
                    "terminal", "send", "--terminal", handle, "--text", "\x1b[B\r"
                )
            elif "trust the files in this folder" in screen or "Do you trust" in screen:
                self.orca.call("terminal", "send", "--terminal", handle, "--text", "\r")
            elif (
                "[ASK-RELAY]" in screen
                or "esc to interrupt" in screen
                or "? for shortcuts" in screen
            ):
                return

    def start_worker(
        self, name: str, prompt: str, model: str = WORKER_MODEL
    ) -> Session:
        return self._claude(name, model, prompt)

    def transcript(self, session: Session, wait_s: int = 120) -> Path:
        pattern = f"projects/*/{session.session_id}.jsonl"
        found = self.wait_for(
            lambda: next((self.iso_home / ".claude").glob(pattern), None), wait_s
        )  # fmt: skip
        if found is None:
            raise HarnessError(f"no transcript for session {session.name}")
        session.transcript = found
        return found

    def screen(self, handle: str) -> str:
        res = self.orca.call("terminal", "read", "--terminal", handle, "--screen")
        tail = find_key(res, "tail")
        return "\n".join(tail) if isinstance(tail, list) else ""

    def _run_in(self, handle: str, command: str, wait_s: int = 150) -> tuple[int, str]:
        """Type a command into a shell terminal; return ``(exit code, screen text)``."""
        mark = f"__END_{uuid.uuid4().hex[:8]}__"
        with self._terminal_lock:
            self.orca.call(
                "terminal", "send", "--terminal", handle, "--enter", "--text",
                f"{command}; echo {mark} $?",
            )  # fmt: skip
            hit = self.wait_for(
                lambda: re.search(rf"{mark} (\d+)", self.screen(handle)), wait_s, every=3
            )  # fmt: skip
            if hit is None:
                raise HarnessError(f"the shell did not finish: {command[:60]}")
            return int(hit.group(1)), self.screen(handle)

    def _shell(self, command: str, wait_s: int = 150) -> tuple[int, str]:
        """Run a command in the relay shell (bound to the Run)."""
        return self._run_in(self.relay_handle, command, wait_s)

    def relay_pass(self) -> tuple[int, str]:
        return self._shell(
            f"uv run --project {shlex.quote(str(self.repo))} superclaude asks relay --send "
            f"--run {self.run_id}"
        )

    def precheck(self) -> int:
        return self._shell(
            f"uv run --project {shlex.quote(str(self.repo))} superclaude asks relay --check "
            f"--run {self.run_id}"
        )[0]

    def _ticker(self) -> None:
        while not self._stop.wait(RELAY_EVERY_S):
            if not self.stand_in:
                continue  # the real automation is under test: the harness relays nothing
            try:
                self.relay_pass()
            except (HarnessError, OSError):
                pass  # a failed pass is seen as a missing relay by the case that waits for it

    # --- the real automation (case C5) ----------------------------------------------------------

    def net_command(self, verb: str) -> str:
        """The relay command the automation runs: the suite's isolated HOME, ledger and Run."""
        return (
            f"{self.prefix()} SUPERCLAUDE_ASK_LEDGER={shlex.quote(str(self.work / 'asks.json'))} "
            f"uv run --project {shlex.quote(str(self.repo))} superclaude asks relay "
            f"--{verb} --run {self.run_id}"
        )

    def install_real_net(self) -> str:
        """Create the real recurring automation in THIS suite's scratch worktree only.

        It is the ``superclaude asks install-net`` job (``superclaude.cli.asks.net.create_args``)
        with three test-only changes: a unique name (the owner's own job name is never touched),
        the precheck and prompt run through this checkout and the suite's isolated HOME, and
        ``--run`` names the throwaway Run. It is removed at teardown whatever happens.
        """
        from superclaude.cli.asks import net

        argv = net.create_args(f"path:{self.worktree}")
        name = f"{net.NET_NAME}-c5-{uuid.uuid4().hex[:6]}"
        argv[argv.index("--name") + 1] = name
        argv[argv.index("--precheck") + 1] = self.net_command("check")
        argv[argv.index("--prompt") + 1] = (
            f"Run this command once and report its output, nothing else: {self.net_command('send')}"
        )
        argv.remove("--json")
        # taken BEFORE the create call: the automation's first run can start and write its
        # transcript before the reply returns, and that spend must still be counted
        started_at = time.time() - NET_START_SKEW_S
        reply = self.orca.call(*argv)
        net_id = find_key(reply, "id")
        if not isinstance(net_id, str):
            raise HarnessError("no automation id in the automations create reply")
        self.net_id = net_id
        self.net_name = name
        self.net_installed_at = started_at
        return net_id

    def adopt_automation_sessions(self) -> list[Session]:
        """Count the automation's agent sessions in the budget.

        The automation starts its agent under the REAL home (only the relay command it runs gets
        the isolated HOME), so its transcripts land in the real Claude projects folder of the
        scratch worktree. Every transcript there written since the automation was created joins
        ``sessions``, so its calls, cost and model ids count against the caps like any session.
        """
        key = re.sub(r"[^A-Za-z0-9]", "-", str(self.worktree))
        folder = Path.home() / ".claude" / "projects" / key
        known = {s.session_id for s in self.sessions}
        adopted = []
        for path in sorted(folder.glob("*.jsonl")) if folder.is_dir() else []:
            if path.stem in known or path.stat().st_mtime < self.net_installed_at:
                continue
            session = Session(
                f"automation-{path.stem[:8]}", "sonnet", path.stem, "", path
            )
            self.sessions.append(session)
            adopted.append(session)
        return adopted

    def remove_net(self) -> bool:
        """Remove the throwaway automation; True when it is gone afterwards."""
        if self.net_id is None:
            return True
        try:
            self.orca.call("automations", "remove", self.net_id)
        except HarnessError:
            pass
        from superclaude.cli.asks import net

        gone = all(
            r.get("id") != self.net_id for r in net.list_automations(orca_runner)
        )
        if gone:
            self.net_id = None
        return gone

    # --- waiting and checking ------------------------------------------------------------------

    @staticmethod
    def wait_for(
        probe: Callable[[], object], timeout_s: float, every: float = 10.0
    ) -> object | None:
        deadline = time.monotonic() + timeout_s
        while True:
            value = probe()
            if value:
                return value
            if time.monotonic() >= deadline:
                return None
            time.sleep(every)

    def coordinator_transcript(self) -> Path:
        assert self.coordinator is not None
        return self.coordinator.transcript or self.transcript(self.coordinator)

    def wait_relay(self, ask_id: str) -> bool:
        """Wait for the first ``[ASK-RELAY] <ask_id>`` line, up to the limit plus the grace time."""
        return bool(
            self.wait_for(
                lambda: timing.relay_count(self.coordinator_transcript(), ask_id),
                DELIVERY_LIMIT_S + GRACE_S,
            )
        )

    def check_budget(self, case: str | None = None) -> None:
        """Re-read every transcript, enforce the caps and the no-Opus rule, update the totals."""
        # an earlier attempt's spend counts against the same caps (set by the person who reruns)
        fresh = Budget(
            usd=float(os.environ.get("IRONCLAUDE_PAID_SPENT_USD") or 0),
            calls=int(os.environ.get("IRONCLAUDE_PAID_SPENT_CALLS") or 0),
        )
        for session in self.sessions:
            if session.transcript is None:
                continue
            summary = summarize_transcript(session.transcript)
            fresh.record(summary)
            self.costs[session.name] = {
                "cost_usd": round(summary.cost_usd or 0, 4),
                "basis": "estimate" if summary.estimated else "exact",
                "calls": summary.calls,
                "models": sorted(summary.models),
            }
        self.budget.usd, self.budget.calls, self.budget.models = (
            fresh.usd,
            fresh.calls,
            fresh.models,
        )
        if case:
            self.budget.admit(EXPECTED_USD[case])

    def save(self, case: str, data: dict) -> None:
        """Write the case evidence, the session screens and copies of the transcripts."""
        data = {**data, "costs": self.costs, "total_usd": round(self.budget.usd, 4)}
        (self.evidence / f"{case}.json").write_text(
            json.dumps(data, indent=1, default=str), encoding="utf-8"
        )
        shots = self.evidence / "screens"
        shots.mkdir(exist_ok=True)
        for s in self.sessions:
            try:
                if s.handle:  # an automation session has no terminal of ours
                    (shots / f"{case}-{s.name}.txt").write_text(
                        self.screen(s.handle), encoding="utf-8"
                    )
            except HarnessError:
                pass
            if s.transcript and s.transcript.is_file():
                (self.evidence / "transcripts").mkdir(exist_ok=True)
                shutil.copyfile(
                    s.transcript,
                    self.evidence / "transcripts" / f"{s.session_id}.jsonl",
                )

    def teardown(self) -> None:
        self._stop.set()
        self.remove_net()  # the throwaway automation never outlives the suite
        if self.worktree != Path():
            try:
                self.orca.call(
                    "worktree", "rm", "--worktree", f"path:{self.worktree}", "--force"
                )
            except HarnessError:
                pass

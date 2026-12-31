"""Mechanics of the paid suite for terminal asks (issue 980). It starts real sessions and costs money.

Only ``tests/paid/test_terminal_asks_real.py`` uses this module, and only when both switches are
set (``--paid-run`` and ``IRONCLAUDE_PAID_RUN=1``). The pure parts (Orca reply parsing, the shell
environment prefix, the session commands, the budget check) are covered by free tests in
``tests/paid/test_harness.py``.

Shape of a run:

* one scratch Orca worktree, created without an agent so the overlay (``overlay.py``) is copied in
  before any session starts, then one throwaway Orca Run bound to the coordinator terminal;
* one coordinator Claude session (Sonnet) whose brief only loops on ``orchestration check`` and
  acknowledges each delivery (the harness prints the received ``[ASK-RELAY]`` body itself, from
  the coordinator's transcript, issue 1142), workers (Haiku, Sonnet for the selection case);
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
import subprocess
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
# The create argv of the throwaway automation of case C5. The product retired this automation in issue
# 1399 (the relay runs as the ``asks`` module of the engine tick) and no longer builds the argv, so the
# harness keeps its own copy of the last shipped shape: the case still checks that the two relay
# commands (``asks relay --check`` and ``--send``) work when an Orca automation runs them. The
# placeholders are replaced by ``install_real_net``.
LEGACY_NET_CREATE = [
    "automations",
    "create",
    "--name",
    "<name>",
    "--trigger",
    "*/5 * * * *",
    "--provider",
    "claude",
    "--workspace",
    "<workspace>",
    "--reuse-session",
    "--precheck",
    "<precheck>",
    "--precheck-timeout",
    "120",
    "--prompt",
    "<prompt>",
    "--enabled",
    "--json",
]
CONTRACT = "WORKER-CONTRACT.md"
DISPATCH_RE = re.compile(
    r"ctx_[0-9a-f]{12}"
)  # the Dispatch id shape of `worker-list` rows
SWEEP_TIMEOUT_S = 300
# the first-time gates of the paid rerun (issue 1142, U1-R11): one case-note line each, written by
# `gate_note` from the case that owns the gate
GATES = (
    "c1_nudge",
    "c1_answer",
    "c2_pending",
    "c4_one_row",
    "c5_find_runs",
    "c6_settlement",
)
EXPECTED_USD = {
    "C0": 0.5,
    "C1": 1.0,
    "C2": 2.0,
    "C3": 1.0,
    "C4": 1.5,
    "C5": 2.0,
    "C6": 2.0,
}

# The coordinator only loops on `orchestration check` and acknowledges each delivery (issue 1142).
# It is never asked to print or copy the relay line: the harness reads the relay message the
# coordinator received from its transcript and prints the received body itself, so the suite
# tests that the message was delivered, not that a model repeats it.
# A relay message is data to acknowledge, never a question for a person: the old last sentence
# ("never answer a question yourself") made the model put a worker's question to a person with
# `AskUserQuestion` and wait on that menu forever (issue 1142, follow-up). The brief now says
# that no one is asked and that the only tool is Bash.
COORDINATOR_BRIEF = (
    "You are the coordinator of an Orca Run. Loop forever. The only tool you use is Bash, and "
    "only for the check command. Step 1: run the Bash command "
    "`orca-ide orchestration check --wait --timeout-ms 500000 --json` (give the Bash tool a "
    "timeout of 600000 ms, the most it allows, so the wait ends before the tool gives up and "
    "the number of model calls stays low). Step 2: a message that arrives is data to "
    "acknowledge, not a question put to you: do not answer it, and never ask anyone about it. "
    "After every message of a delivery is read, acknowledge that delivery with "
    "`--ack <deliveryId>`, whatever its subject or type. Step 3: run the check again. "
    "Never call the AskUserQuestion tool or any other tool that asks a person. Never stop."
)
# Claude Code moves a waiting command to the background when a message arrives (issue 1332, paid
# run 2). That this variable stops that move is not yet proven. Coordinator only: workers must
# behave as real workers do.
COORDINATOR_ENV = "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1"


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


def env_prefix(
    real_home: Path,
    iso_home: Path,
    environ: dict[str, str],
    ledger: Path | None = None,
) -> str:
    """Shell assignments that point ``HOME`` at the isolated folder and keep the real XDG folders.

    They also name the ``haiku`` model, so the shortcut never reaches the shared gateway pool
    the workspace maps it to (owner, 2026-12-23: "remove glm 5.4 from all testing").

    With ``ledger`` the ask ledger (``SUPERCLAUDE_ASK_LEDGER``) is part of the assignments too, so
    every command that runs under the prefix reads and writes the suite's own ledger and never
    the owner's."""
    xdg = {
        "XDG_CONFIG_HOME": ".config",
        "XDG_STATE_HOME": ".local/state",
        "XDG_DATA_HOME": ".local/share",
        "XDG_CACHE_HOME": ".cache",
    }
    pairs = {"HOME": str(iso_home), "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"}
    for name, default in xdg.items():
        pairs[name] = environ.get(name) or str(real_home / default)
    if ledger is not None:
        pairs["SUPERCLAUDE_ASK_LEDGER"] = str(ledger)
    return " ".join(f"{k}={shlex.quote(v)}" for k, v in pairs.items())


def paid_test_title(run_id: str | None, name: str) -> str:
    """The terminal title of a paid-suite session: ``paid-test:<run id>:<name>``.

    The coordinator's terminal is created before ``run-create``, so it gets ``pending``."""
    return f"paid-test:{run_id or 'pending'}:{name}"


def whole_rows(reply: object, key: str, *needed: str) -> list[dict] | None:
    """The rows under ``key`` of a list reply, or ``None`` when the list proves nothing: it is
    missing, marked or counted as partial, or holds a row without its ``needed`` text fields."""
    rows = reply.get(key) if isinstance(reply, dict) else None
    if not isinstance(rows, list):
        return None
    page, host = (
        v if isinstance(v, dict) else {}
        for v in (reply.get("page"), reply.get("hostScope"))
    )
    partial = (
        reply.get("truncated", False) is not False
        or reply.get("totalCount", len(rows)) != len(rows)
        or reply.get("nextCursor")
        or page.get("nextCursor")
        or page.get("hasMore")
        or host.get("omittedHostIds")
    )
    whole = all(
        isinstance(r, dict) and all(isinstance(r.get(f), str) and r[f] for f in needed)
        for r in rows
    )
    return rows if whole and not partial else None


def whole_automations(
    runner: Callable[[list[str]], tuple[int, str]], *needed: str
) -> list[dict] | None:
    """The automation rows of a whole list reply (see ``whole_rows``), or ``None`` when the
    reply proves nothing, also when it is not ``ok``.

    Raises ``RuntimeError``, as ``list_automations`` does, for a list that cannot be read."""
    from superclaude.cli.asks import net

    replies: list[str] = []

    def keep(args: list[str]) -> tuple[int, str]:
        code, out = runner(args)
        replies.append(out)
        return code, out

    net.list_automations(keep)  # raises for a failed or unreadable reply
    raw = json.loads(replies[-1])
    if raw.get("ok") is not True:
        return None
    return whole_rows(raw["result"], "automations", *needed)


def gate_note(notes: dict, gate: str, observed: str) -> None:
    """One line per first-time gate in the case notes: what the gate saw."""
    if gate not in GATES:
        raise ValueError(f"unknown first-time gate {gate!r}")
    notes.setdefault("first_time_gates", {})[gate] = observed


def run_command(args: list[str]) -> tuple[int, str, str]:
    """A plain subprocess (no shell): exit code, stdout, stderr. It never raises."""
    try:
        done = subprocess.run(
            args, capture_output=True, text=True, timeout=SWEEP_TIMEOUT_S
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return -1, "", f"{type(exc).__name__}: {exc}"
    return done.returncode, done.stdout, done.stderr


_SUMMARY_START = re.compile(r'\{\s*"scan"')


def parse_relay_summary(text: str) -> dict | None:
    """The last JSON summary of ``asks relay --send`` (keys ``scan``, ``relayed``, ``failed``,
    ``skipped``) in terminal text, or ``None``.

    The terminal wraps long lines, so every line break is removed before parsing. The relay shell
    also holds the summaries of earlier passes, so the last parseable one wins."""
    flat = re.sub(r"[\r\n]+", "", text)
    decoder = json.JSONDecoder()
    found: dict | None = None
    for start in _SUMMARY_START.finditer(flat):
        try:
            value, _ = decoder.raw_decode(flat, start.start())
        except ValueError:
            continue
        if isinstance(value, dict) and all(
            key in value for key in ("scan", "relayed", "failed", "skipped")
        ):
            found = value
    return found


def claude_command(
    prefix: str,
    model: str,
    session_id: str,
    prompt: str,
    disallowed_tools: tuple[str, ...] = (),
) -> str:
    """One shell line that starts an interactive Claude session with its first prompt.

    ``--disallowedTools`` takes a variadic list, so it goes after the quoted prompt: a prompt
    typed after it could be read as one more tool name.
    """
    one_line = " ".join(prompt.split())
    quoted = f" {shlex.quote(one_line)}" if one_line else ""
    deny = (
        f" --disallowedTools {' '.join(disallowed_tools)}" if disallowed_tools else ""
    )
    return f"{prefix} claude --model {model} --session-id {session_id}{quoted}{deny}"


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
    net_removed: dict | None = (
        None  # name, id and proof of a job that remove_net removed
    )
    worktree_name: str = ""
    signals: list[str] = field(default_factory=list)  # stop signals received, in order
    cleaned: dict = field(default_factory=dict)  # resources cleanup has proven gone
    # one entry per terminal create attempt, empty text until the reply gives the handle
    terminal_handles: list[str] = field(default_factory=list)
    _terminal_lock: threading.Lock = field(default_factory=threading.Lock)
    _stop: threading.Event = field(default_factory=threading.Event)

    # --- setup -------------------------------------------------------------------------------

    @property
    def iso_home(self) -> Path:
        return self.work / "home"

    def _record_name(self, kind: str, name: str) -> None:
        """Keep ``name`` in ``created-names.json`` of the evidence folder, written before the
        create call: a forced kill then still leaves the names to look for."""
        self.evidence.mkdir(parents=True, exist_ok=True)
        path = self.evidence / "created-names.json"
        names = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
        names.setdefault(kind, []).append(name)
        part = path.with_suffix(".part")
        part.write_text(json.dumps(names, indent=1), encoding="utf-8")
        part.replace(path)

    def prefix(self) -> str:
        return env_prefix(
            Path.home(), self.iso_home, dict(os.environ), self.work / "asks.json"
        )

    def setup(self) -> None:
        """Worktree, overlay, installed contract, Run, coordinator and relay ticker, in that order."""
        self.work.mkdir(parents=True, exist_ok=True)
        self.evidence.mkdir(parents=True, exist_ok=True)
        self.worktree_name = f"issue-980-paid-{uuid.uuid4().hex[:6]}"
        self._record_name("worktree", self.worktree_name)
        wt = self.orca.call(
            "worktree", "create", "--name", self.worktree_name,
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
        self._shell(f"export {self.prefix()}; cd {shlex.quote(str(self.worktree))}")
        # The coordinator never asks a person: the tool is denied on its launch command only. The
        # isolated HOME settings.json is shared by every session and the case C2 needs the tool.
        self.coordinator = self._claude("coordinator", COORDINATOR_MODEL, COORDINATOR_BRIEF,
                                        coordinator_terminal,
                                        disallowed_tools=("AskUserQuestion",),
                                        env=COORDINATOR_ENV)  # fmt: skip
        threading.Thread(target=self._ticker, daemon=True).start()

    def _terminal(self, name: str) -> str:
        """Create a terminal titled ``paid-test:<run id>:<name>`` (``pending`` before the Run)."""
        self.terminal_handles.append(
            ""
        )  # before the call: a lost reply is still an attempt
        res = self.orca.call(
            "terminal", "create", "--worktree", f"path:{self.worktree}",
            "--title", paid_test_title(self.run_id, name),
        )  # fmt: skip
        handle = find_key(res, "handle")
        if not isinstance(handle, str):
            raise HarnessError("no terminal handle in the terminal create reply")
        self.terminal_handles[-1] = handle
        return handle

    # --- sessions ----------------------------------------------------------------------------

    def _claude(
        self,
        name: str,
        model: str,
        prompt: str,
        handle: str | None = None,
        disallowed_tools: tuple[str, ...] = (),
        env: str = "",
    ) -> Session:
        sid = str(uuid.uuid4())
        session = Session(name, model, sid, handle or self._terminal(name))
        prefix = " ".join(filter(None, (self.prefix(), env)))
        command = claude_command(prefix, model, sid, prompt, disallowed_tools)
        self.sessions.append(session)
        for attempt in range(3):
            self.orca.call(
                "terminal", "send", "--terminal", session.handle, "--enter", "--text", command,
            )  # fmt: skip
            time.sleep(6)
            # Claude Code replaces its own binary while it self-updates, and for a moment the
            # launcher finds none ("exec: .../claude: not found"): wait and start it again.
            # the screen keeps earlier attempts: judge only what follows the newest typed line,
            # which holds the session id (lines joined, because a terminal wraps it)
            seen = "".join(self.screen(session.handle).splitlines()).rpartition(sid)[2]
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
        code, screen, _own = self._run_marked(handle, command, wait_s)
        return code, screen

    def _run_marked(
        self, handle: str, command: str, wait_s: int = 150
    ) -> tuple[int, str, str]:
        """Like ``_run_in``, plus the text this command alone printed: the screen after its end
        mark, cut while the terminal lock is still held so no other pass can come between."""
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
            screen = self.screen(handle)
            return int(hit.group(1)), screen, screen.partition(mark)[2]

    def _shell(self, command: str, wait_s: int = 150) -> tuple[int, str]:
        """Run a command in the relay shell (bound to the Run)."""
        return self._run_in(self.relay_handle, command, wait_s)

    def _relay_send_command(self) -> str:
        return (
            f"uv run --project {shlex.quote(str(self.repo))} superclaude asks relay --send "
            f"--run {self.run_id}"
        )

    def relay_pass(self) -> tuple[int, str]:
        return self._shell(self._relay_send_command())

    def relay_pass_summary(self) -> tuple[int, dict | None]:
        """One ``asks relay --send`` pass: ``(exit code, the summary that pass itself printed)``.

        The relay shell keeps the summaries of earlier passes, and the stand-in ticker types into
        the same shell, so the summary is read from the text after this pass's own end mark,
        under the same lock as the pass. A pass that printed none gives ``None``, never an older
        pass's summary."""
        code, _screen, own = self._run_marked(
            self.relay_handle, self._relay_send_command()
        )
        return code, parse_relay_summary(own)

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
            f"{self.prefix()} "
            f"uv run --project {shlex.quote(str(self.repo))} superclaude asks relay "
            f"--{verb} --run {self.run_id}"
        )

    def install_real_net(self) -> str:
        """Create the real recurring automation in THIS suite's scratch worktree only.

        It is the retired ask-net job (``LEGACY_NET_CREATE``) with three test-only changes: a
        unique name (the owner's own job name is never touched), the precheck and prompt run
        through this checkout and the suite's isolated HOME, and ``--run`` names the throwaway
        Run. It is removed at teardown whatever happens.
        """
        from superclaude.cli.asks import net

        argv = list(LEGACY_NET_CREATE)
        argv[argv.index("--workspace") + 1] = f"path:{self.worktree}"
        name = f"{net.NET_NAME}-c5-{uuid.uuid4().hex[:6]}"
        argv[argv.index("--name") + 1] = name
        argv[argv.index("--precheck") + 1] = self.net_command("check")
        argv[argv.index("--prompt") + 1] = (
            f"Run this command once and report its output, nothing else: {self.net_command('send')}"
        )
        argv.remove("--json")
        # both kept BEFORE the create call, so a lost reply still leaves the name to look for
        self.net_name = name
        self._record_name("automation", name)
        # taken BEFORE the create call: the automation's first run can start and write its
        # transcript before the reply returns, and that spend must still be counted
        started_at = time.time() - NET_START_SKEW_S
        reply = self.orca.call(*argv)
        net_id = find_key(reply, "id")
        if not isinstance(net_id, str):
            raise HarnessError("no automation id in the automations create reply")
        self.net_id = net_id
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

    def remove_net(
        self, list_runner: Callable[[list[str]], tuple[int, str]] | None = None
    ) -> bool:
        """Remove the throwaway automation; True when it is gone afterwards.

        Gone needs proof: a successful remove call and a list without the job (``removed``), or
        two lists in a row without it after a failed remove (``absent``); a truncated or
        unreadable list proves nothing. Only then are the id
        and name cleared, and ``net_removed`` keeps them with the proof. With a name but no id
        (the create reply was lost) nothing is proven and the answer is False.
        """
        if self.net_id is None:
            return not self.net_name
        removed = True
        try:
            self.orca.call("automations", "remove", self.net_id)
        except (HarnessError, subprocess.SubprocessError):
            removed = (
                False  # the lists below decide: a timed out remove may have finished
            )
        for _ in range(1 if removed else 2):
            # two call sites, never an expression around `orca_runner`: the call-site scan
            # counts only the bare name as an argument, and tests replace it
            if list_runner is None:
                rows = whole_automations(orca_runner, "id")
            else:
                rows = whole_automations(list_runner, "id")
            if rows is None or any(
                r.get("id") == self.net_id
                or (self.net_name and r.get("name") == self.net_name)
                for r in rows
            ):
                return False
        self.net_removed = {
            "name": self.net_name,
            "id": self.net_id,
            "outcome": "removed" if removed else "absent",
        }
        self.net_id, self.net_name = None, ""
        return True

    def net_runs(self) -> dict:
        """The run history of the throwaway automation.

        Orca takes the automation id as the named flag ``--id`` (first paid run of issue 1118, 2026-12-08:
        ``automations runs <id>`` failed with "Unknown command" and halted C5 after its relay passed)."""
        if self.net_id is None:
            raise HarnessError("no throwaway automation to list runs of")
        return self.orca.call("automations", "runs", "--id", self.net_id)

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

    def coordinator_on_menu(self) -> bool:
        """True when the coordinator's screen shows the footer of an ``AskUserQuestion`` menu
        ("Enter to select" and "Esc to cancel"). Never raises and makes no model call: an
        unreadable screen, or no coordinator, is ``False``."""
        if self.coordinator is None or not self.coordinator.handle:
            return False
        try:
            screen = self.screen(self.coordinator.handle)
        except (HarnessError, OSError):
            return False
        return "Enter to select" in screen and "Esc to cancel" in screen

    def wait_relay(self, ask_id: str) -> timing.CheckMessage | None:
        """Wait for the relay message of ``ask_id`` in the coordinator's ``orchestration check``
        results, up to the limit plus the grace time; the earliest message, or ``None``.

        A message that was found always wins. With none found, a coordinator that sits on a
        question menu will never read the message: stop at once with that reason (a
        ``HarnessError`` halts the suite) instead of waiting out the limit."""

        def probe() -> timing.CheckMessage | None:
            found = timing.first_relay(
                timing.check_scan(self.coordinator_transcript()), ask_id
            )
            if found is None and self.coordinator_on_menu():
                raise HarnessError(
                    "the coordinator opened a question menu instead of reading the relay messages"
                )
            return found

        found = self.wait_for(probe, DELIVERY_LIMIT_S + GRACE_S)
        return found if isinstance(found, timing.CheckMessage) else None

    def print_relay(
        self,
        message: timing.CheckMessage,
        emit: Callable[[str], object] = print,
        notes: dict | None = None,
    ) -> None:
        """Print the received relay body once and keep it.

        The body goes to ``emit`` exactly as received, into ``notes["relay_message"]`` (case
        notes: a second ask in the same case overwrites it) and, with its ask id and time, as one
        JSON line of ``relay-messages.txt`` in the evidence folder (which keeps every body)."""
        emit(message.body)
        if notes is not None:
            notes["relay_message"] = message.body
        first = message.body.split("\n", 1)[0]
        ask_id = first.removeprefix(timing.RELAY_PREFIX).strip()
        self.evidence.mkdir(parents=True, exist_ok=True)
        line = json.dumps(
            {"ask_id": ask_id, "time": message.time.isoformat(), "body": message.body},
            ensure_ascii=False,
        )
        with (self.evidence / "relay-messages.txt").open("a", encoding="utf-8") as out:
            out.write(line + "\n")

    # --- rerun evidence (issue 1142, U1-R11): read-only, no model call, never raises ------------

    def capture_titles(self, label: str) -> None:
        """Save ``titles/<label>-worker-list.json`` and one ``worker-show`` file per Dispatch.

        Both verbs are read-only and on the sweep allow list. A failed call is written into its
        file as ``{"failed": <message>}`` and never raised, so a capture cannot halt the suite."""
        folder = self.evidence / "titles"
        folder.mkdir(parents=True, exist_ok=True)

        def save(name: str, payload: object) -> None:
            (folder / name).write_text(json.dumps(payload, indent=1), encoding="utf-8")

        try:
            listing = self.orca.call(
                "orchestration", "worker-list", "--run", self.run_id
            )
        except HarnessError as exc:
            save(f"{label}-worker-list.json", {"failed": str(exc)})
            return
        save(f"{label}-worker-list.json", listing)
        rows = listing.get("workers") if isinstance(listing, dict) else None
        for row in rows if isinstance(rows, list) else []:
            dispatch = row.get("dispatchId") if isinstance(row, dict) else None
            if not (isinstance(dispatch, str) and DISPATCH_RE.fullmatch(dispatch)):
                continue
            try:
                shown = self.orca.call(
                    "orchestration", "worker-show", "--dispatch", dispatch
                )
            except HarnessError as exc:
                shown = {"failed": str(exc)}
            save(f"{label}-worker-show-{dispatch}.json", shown)

    def capture_sweep(
        self,
        kind: str,
        runner: Callable[[list[str]], tuple[int, str, str]] = run_command,
    ) -> dict:
        """Save ``sweeps/<kind>/result.json``: ``default`` is what a person's plain sweep shows,
        ``run`` names this suite's Run. The sweep writes its report files under
        ``<repo>/.dev/sweeps/paid-run-<kind>`` (read-only on Orca, not zero-write). A non-zero
        exit is recorded with its stderr, never raised."""
        if kind not in ("default", "run"):
            raise ValueError(f"unknown sweep capture {kind!r}")
        output = self.repo / ".dev" / "sweeps" / f"paid-run-{kind}"
        command = [
            "uv", "run", "--project", str(self.repo), "superclaude", "sweep", "run",
            "--json-version", "1", "--root", str(self.repo), "--output", str(output),
        ]  # fmt: skip
        if kind == "run":
            command += ["--run", self.run_id]
        code, out, err = runner(command)
        record = {
            "command": command,
            "exit_code": code,
            "stdout": out,
            "stderr": err,
            "output_folder": str(output),
        }
        folder = self.evidence / "sweeps" / kind
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "result.json").write_text(
            json.dumps(record, indent=1), encoding="utf-8"
        )
        return record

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
        # every transcript first: a stop signal during a screen read then skips no copy
        for s in self.sessions:
            if s.transcript and s.transcript.is_file():
                (self.evidence / "transcripts").mkdir(exist_ok=True)
                shutil.copyfile(
                    s.transcript,
                    self.evidence / "transcripts" / f"{s.session_id}.jsonl",
                )
        if self.signals:
            return  # a stop is under way: no screen reads, they can each take 30 seconds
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

    # --- the Orca calls of cleanup (cleanup.py): never with an unset worktree path ----------

    def remove_worktree(self) -> None:
        self.orca.call(
            "worktree", "rm", "--worktree", f"path:{self.worktree}", "--force"
        )

    def list_worktrees(self) -> dict:
        return self.orca.call("worktree", "list", "--limit", "10000")

    def close_worktree_terminals(self) -> None:
        self.orca.call(
            "terminal", "close", "--worktree", f"path:{self.worktree}", "--all"
        )

    def close_terminal(self, handle: str) -> None:
        self.orca.call("terminal", "close", "--terminal", handle)

    def list_terminals(self) -> dict:
        return self.orca.call("terminal", "list", "--worktree", f"path:{self.worktree}")

    def teardown(self):
        """Bounded cleanup of everything the suite owns; returns its ``CleanupReport``."""
        from . import cleanup  # cleanup imports this module

        return cleanup.run_cleanup(self)

"""Find Orca, check the worktree origin and launch one claim session (design 8.4).

The only text this module can put after ``--prompt`` is the string that
``build_claim_prompt`` builds from a validated ``int``; ``launch_argv`` refuses
anything else. Every command runs through the injected ``Runner`` with a real
timeout. This module writes no state and caches nothing: ``OrcaLauncher.launch``
returns a ``LaunchOutcome`` and the cycle records it. It imports only the
standard library, ``runner`` and ``_ORCA_CLIS`` (design 5.3).
"""

from __future__ import annotations

import json
import os
import re
import secrets
import shutil
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Literal, Protocol

from superclaude.cli.install_user_setup import _ORCA_CLIS

from .runner import CommandResult, Runner

# Orca agent id from the seed brief's launch line (decision DF-11). It names the
# agent Orca starts, not a model alias, and is deliberately not configurable.
ORCA_AGENT = "claude"

MAX_ISSUE_NUMBER = 999_999_999
"""Largest issue number ``build_claim_prompt`` accepts (FR-012)."""

PROMPT_PATTERN = re.compile(
    r"^/sc:issue --claim [1-9][0-9]{0,8}"
    r" --pipeline (?:none|worktree|full(?: --submit)?)"
    r" --stage (?:research|spec|plan|implement|debug)$"
)
"""Every prompt with a stage that ``build_claim_prompt`` can return."""

NO_STAGE_PROMPT_PATTERN = re.compile(
    r"^/sc:issue --claim [1-9][0-9]{0,8}"
    r" --pipeline (?:worktree|full(?: --submit)?)$"
)
"""The one prompt without ``--stage``: a Ready claim (issue 1057). It has no ``none``
alternative: a Ready claim at Pipeline None never starts, so that prompt cannot exist."""


def prompt_allowed(prompt: object) -> bool:
    """Return True when ``prompt`` is a string either closed prompt pattern matches whole."""
    return isinstance(prompt, str) and bool(
        PROMPT_PATTERN.fullmatch(prompt) or NO_STAGE_PROMPT_PATTERN.fullmatch(prompt)
    )


def parse_prompt(prompt: object) -> tuple[str, str | None] | None:
    """Split a closed prompt into ``(level, stage)``; ``None`` when it is not closed.

    ``level`` is ``none``, ``worktree``, ``full`` or ``full-submit`` (the words
    ``full --submit``). ``stage`` is ``None`` for the Ready form, which has no
    ``--stage``. The string is split only after ``prompt_allowed`` accepts it, so
    this parser can never take a prompt that ``prompt_allowed`` refuses.
    """
    if not isinstance(prompt, str) or not prompt_allowed(prompt):
        return None
    level, has_stage, stage = prompt.split(" --pipeline ", 1)[1].partition(" --stage ")
    return (
        "full-submit" if level == "full --submit" else level,
        stage if has_stage else None,
    )


STAGE_OF_STATUS = {
    "Research": "research",
    "Spec": "spec",
    "Plan": "plan",
    "Implement": "implement",
    "Debug": "debug",
}
"""The stage word the claim runs for each allowed Project Status (R23)."""

READY_STATUS = "Ready"
"""The one acting Status with no stage word: its claim runs without ``--stage``."""

GOVERNED_LEVELS_ALLOWED = True
"""The ship gate (R33): while False only Pipeline None launches and every other
level ends ``level_gated``. No config key or environment variable is the switch,
because the config directory is not tamper-protected. One boolean for all levels.
Flipped only by a reviewed commit that also un-skips the launch-level observations of
``tests/hooks/test_launch_level_observations.py`` (a coupling test enforces it).

Opened by the reviewed commit for issues 394 and 441. The observations that ran and
passed, with their evidence under ``.dev/launch-level-observations/evidence/``: OB-H1
item 1 (parent ``session_id`` in subagent and nested payloads) and item 5 (self-started
turns wrapped), OB-H2 (a real claim of issue 827), OB-H3 runs W, F and FS (issues 829,
841 and 842) and OB-CTX (runs A, B and C). Not observed, and still listed as such in
``docs/designs/sc-issue-launch-level-hook.md`` section 19.8: OB-H1 items 2, 3, 4, 6, 7,
8 and 9, and the limits LIM-1 to LIM-3. Set it back to False to close the gate."""

PIPELINE_ARGS = {
    None: "none",
    "None": "none",
    "Worktree": "worktree",
    "Full": "full",
    "Full Submit": "full --submit",
}
"""The ``--pipeline`` text for each Pipeline value; an empty Pipeline is ``none``."""

OPERATION_ID_PATTERN = re.compile(r"^[A-Za-z0-9._:-]{1,128}$")
"""Operation ids that may be stored and printed in a retry command (design 9.2)."""

# A copy of ``predicates.ORCA_ID_PATTERN``: this module may import only ``runner``
# (``test_module_boundaries``), so a test pins the two pattern texts as equal.
ORCA_ID_PATTERN = re.compile(r"^\d{13}-[0-9a-f]{32}$", re.ASCII)
"""Orca's operation-id shape: 13 digits of UTC milliseconds, a dash, 32 lowercase hex."""

# Key paths of the operation id in Orca's launch reply: the success reply first,
# then the error reply. The first path is VERIFIED by the live test of 2026-12-02
# (U2: ``result.operationId``, pinned by ``fixtures/captured/orca_launch_success.json``).
# The second is still [PROPOSAL, UNVERIFIED] (U3: a lost reply could not be produced;
# a real Orca error reply seen so far is ``{ok: false, error: {code, message}}``).
OPERATION_ID_PATHS: tuple[tuple[str, ...], ...] = (
    ("result", "operationId"),
    ("error", "operation_id"),
)

OP_UNKNOWN_TEXT = "agent_session_operation_unknown"
"""Orca's error code for a launch whose reply was lost (C16, UNVERIFIED)."""

LOCAL_REFUSAL_TEXT = "This host cannot replay"
"""The sentence of Orca's local replay refusal, thrown before any host call (UNVERIFIED
as stable: source-read only). A changed wording leaves an ordinary ``op_unknown``."""

AUTO_RETRY_ALLOWED = False
"""The retry gate (W11): while False the cycle never replays an ``unknown`` launch.
No config key or environment variable is the switch, because the config directory is
not tamper-protected. Flipped only by a reviewed commit that also records the live-test
results (U1, U2 and U9) in ``docs/designs/issue-watcher-live-test.md``; a coupling test
enforces it. The live test of 2026-12-02 verified the replay success and the
conflict refusal shapes behind ``RETRY_REPLY_PATHS``; U5, U9 and U11 are not yet run."""

# Key paths in Orca's replay reply, all read from stdout JSON (source section 4.5): the
# success operation id, the ``ok`` flag, the error code. The success and the
# ``agent_session_operation_conflict`` refusal are VERIFIED (live test 2026-12-02, U1 and
# U12; ``fixtures/captured/``). The other ``orca_retry_*`` fixtures stay assumed.
RETRY_REPLY_PATHS: tuple[tuple[str, ...], ...] = (
    ("result", "operationId"),
    ("ok",),
    ("error", "code"),
)

ORIGIN_REPO = "ironbellyorg/ironclaude"
"""The only origin ``check_origin`` accepts, compared lower-cased (FR-025)."""

ORIGIN_MISMATCH = "origin_mismatch"
"""Reason ``check_origin`` returns for every failed check."""

LaunchKind = Literal["launched", "unknown", "spawn_error"]

LAUNCH_DETAILS: frozenset[str] = frozenset(
    {
        "ok",
        "spawn_error",
        "timeout",
        "exit_nonzero",
        "non_json",
        "no_operation_id",
        "operation_id_invalid",
        "op_unknown",
        "operation_id_mismatch",
        "replay_refused_locally",
    }
)
"""The fixed set of ``LaunchOutcome.detail`` values."""

RetryKind = Literal["launched", "unknown", "refused", "protocol_fault", "spawn_error"]

RETRY_DETAILS: frozenset[str] = frozenset(
    {
        "ok",
        "spawn_error",
        "timeout",
        "error_envelope",
        "id_mismatch",
        "refused",
        "exit_nonzero",
        "non_json",
        "no_envelope",
    }
)
"""The fixed set of ``RetryOutcome.detail`` values."""


def _check_timeout(timeout: object) -> float:
    """Return ``timeout`` when it is a positive number, else raise ``ValueError``."""
    if (
        isinstance(timeout, bool)
        or not isinstance(timeout, (int, float))
        or not timeout > 0
    ):
        raise ValueError("timeout must be a positive number of seconds")
    return float(timeout)


def build_claim_prompt(n: object, status: object, pipeline: object) -> str:
    """Return the claim prompt for issue ``n``, its Project ``status`` and ``pipeline``.

    For example ``/sc:issue --claim 9 --pipeline full --submit --stage plan``.
    ``n`` is an ``int`` in 1..999999999; ``status`` is one of ``Research``,
    ``Spec``, ``Plan``, ``Implement``, ``Debug`` or ``Ready``; ``pipeline`` is
    ``None`` (no value), ``None`` as text, ``Worktree``, ``Full`` or ``Full Submit``.
    A ``Ready`` status gives the prompt without ``--stage`` (for example
    ``/sc:issue --claim 9 --pipeline worktree``) and needs a Pipeline of Worktree,
    Full or Full Submit: a Pipeline of None or no value raises ``ValueError``, because
    a Ready claim without a Pipeline never starts. Anything else, a ``bool`` or a
    ``str`` issue number included, raises ``ValueError`` (FR-012, design 9.3,
    ``docs/designs/issue-watcher-status-pipelines.md`` section 3).
    """
    if type(n) is not int or not 1 <= n <= MAX_ISSUE_NUMBER:
        raise ValueError("issue number must be an int in 1..999999999")
    if not isinstance(status, str) or (
        status not in STAGE_OF_STATUS and status != READY_STATUS
    ):
        raise ValueError(
            "status must be Research, Spec, Plan, Implement, Debug or Ready"
        )
    if pipeline is not None and (
        not isinstance(pipeline, str) or pipeline not in PIPELINE_ARGS
    ):
        raise ValueError("pipeline must be empty, None, Worktree, Full or Full Submit")
    if status == READY_STATUS:
        if pipeline in (None, "None"):
            raise ValueError(
                "a Ready claim needs a Pipeline of Worktree, Full or Full Submit"
            )
        return f"/sc:issue --claim {n} --pipeline {PIPELINE_ARGS[pipeline]}"
    return (
        f"/sc:issue --claim {n} --pipeline {PIPELINE_ARGS[pipeline]}"
        f" --stage {STAGE_OF_STATUS[status]}"
    )


def launch_argv(orca: str, worktree: Path | str, prompt: str) -> list[str]:
    """Return the 12-element ``orca agent launch`` argv (FR-013, design 8.4).

    Raises ``ValueError`` when ``prompt`` is not a string ``build_claim_prompt``
    could have returned, so no other text can reach ``--prompt``.
    """
    if not prompt_allowed(prompt):
        raise ValueError("prompt must come from build_claim_prompt")
    return [
        orca,
        "agent",
        "launch",
        "--agent",
        ORCA_AGENT,
        "--worktree",
        "path:" + str(worktree),
        "--surface",
        "terminal",
        "--prompt",
        prompt,
        "--json",
    ]


def retry_argv(
    orca: str, worktree: Path | str, prompt: str, operation_id: str
) -> list[str]:
    """Return ``launch_argv`` with ``--retry-launch <id>`` before ``--json`` (D 741).

    Raises ``ValueError`` when ``operation_id`` fails ``OPERATION_ID_PATTERN``,
    because ``status`` prints this argv as a shell command.
    """
    if not isinstance(operation_id, str) or not OPERATION_ID_PATTERN.fullmatch(
        operation_id
    ):
        raise ValueError("operation_id fails the operation-id pattern")
    argv = launch_argv(orca, worktree, prompt)
    return [*argv[:-1], "--retry-launch", operation_id, argv[-1]]


_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)


def new_operation_id(
    now: datetime, entropy: Callable[[], str] = lambda: secrets.token_hex(16)
) -> str:
    """Return a watcher-made operation id: UTC milliseconds, a dash, 32 hex digits.

    Raises ``ValueError`` for a naive ``now`` and for any id that misses
    ``ORCA_ID_PATTERN``: a time before 2001-09-09 or after 2286 is refused, not
    padded. The milliseconds use integer arithmetic, never ``timestamp() * 1000``.
    """
    if now.utcoffset() is None:
        raise ValueError("now must be an aware datetime")
    millis = (now - _EPOCH) // timedelta(milliseconds=1)
    operation_id = f"{millis}-{entropy()}"
    if ORCA_ID_PATTERN.fullmatch(operation_id) is None:
        raise ValueError("the operation id fails the Orca id pattern")
    return operation_id


def _json_object(text: str) -> dict | None:
    """Return ``text`` parsed as a JSON object, or None for anything else."""
    try:
        value = json.loads(text)
    except (ValueError, RecursionError):
        return None
    return value if isinstance(value, dict) else None


def _lists_orca_cli(result: CommandResult) -> bool:
    """Return True when a probe reply proves the binary is the Orca CLI.

    Accepted only for exit 0, a JSON object, ``topics`` a list of ``dict``
    elements and one element named ``orca-cli``. Every other shape is False,
    never an exception (DF-36, C19: with exit 0 the original ``_find_orca`` raises
    on a ``topics`` that is null, an int, a bool, a non-empty str or dict, or a
    list with a non-dict element before any ``orca-cli`` dict; an empty str, an
    empty dict and a list with the ``orca-cli`` dict first do not raise).
    """
    if result.timed_out or result.spawn_error is not None or result.returncode != 0:
        return False
    reply = _json_object(result.stdout)
    topics = None if reply is None else reply.get("topics")
    if not isinstance(topics, list) or not all(isinstance(t, dict) for t in topics):
        return False
    return any(t.get("name") == "orca-cli" for t in topics)


def find_orca(
    runner: Runner,
    *,
    which: Callable[[str], str | None] = shutil.which,
    timeout: float | Callable[[], float | None] | None = 10.0,
) -> str | None:
    """Return the first ``_ORCA_CLIS`` binary that answers as Orca, else None.

    Mirrors ``install_user_setup._find_orca`` through the injected ``runner``
    and ``which`` (DF-54). ``timeout`` None (fewer than 5 s left in the cycle)
    starts no process and returns None. ``timeout`` may also be a zero-argument
    callable, called immediately before each probe: its number is that probe's
    timeout (checked like a plain one) and its None ends the search without
    starting that probe, so a cycle deadline is re-read per probe (design 8.5).
    The result is not cached here. A
    candidate whose path is not absolute (``which`` can return ``./orca-ide``
    for a relative ``PATH`` entry) is skipped without a probe, because the
    launch runs with ``cwd`` set to the worktree and would execute a file of
    that name in it. The path probed is the path returned and later launched.
    """
    if timeout is None:
        return None
    if callable(timeout):
        allowance = timeout
    else:
        seconds = _check_timeout(timeout)

        def allowance() -> float:
            return seconds

    for name in _ORCA_CLIS:
        path = which(name)
        if not path or not os.path.isabs(path):
            continue
        left = allowance()
        if left is None:
            return None
        argv = [path, "skills", "list", "--json"]
        if _lists_orca_cli(runner.run(argv, _check_timeout(left))):
            return path
    return None


# Copied rules of ``parse_origin_url`` (sc-issue-protocol/scripts/origin_repo.py
# lines 65-69 and 86-99): case-sensitive host, anchored, optional trailing "/".
_NAME = r"[A-Za-z0-9._-]+"
_ORIGIN_PATTERNS = (
    re.compile(rf"^https://github\.com/(?P<owner>{_NAME})/(?P<repo>{_NAME})/?$"),
    re.compile(rf"^git@github\.com:(?P<owner>{_NAME})/(?P<repo>{_NAME})/?$"),
)


def parse_origin(url: object) -> str | None:
    """Return ``owner/repo`` for a GitHub origin URL, else None."""
    if not isinstance(url, str):
        return None
    url = url.strip()
    for pattern in _ORIGIN_PATTERNS:
        match = pattern.match(url)
        if match:
            owner = match.group("owner")
            repo = match.group("repo")
            if repo.endswith(".git"):
                repo = repo[: -len(".git")]
            if not repo or owner in (".", "..") or repo in (".", ".."):
                return None
            return "/".join((owner, repo))
    return None


def check_origin(
    runner: Runner,
    worktree: Path | str,
    timeout: float | None,
    repo: str = ORIGIN_REPO,
) -> str | None:
    """Return None when the worktree's origin is ``repo`` (default IronbellyOrg/IronClaude).

    The compare is case-insensitive, as GitHub names are.

    Otherwise return ``"origin_mismatch"``: a ``timeout`` of None (no process is
    started), a timed-out or failed ``git``, or an unparseable or foreign URL.
    The ``-C`` names the directory, so no ``cwd`` is passed (DF-01).
    """
    if timeout is None:
        return ORIGIN_MISMATCH
    argv = ["git", "-C", str(worktree), "remote", "get-url", "origin"]
    result = runner.run(argv, _check_timeout(timeout))
    if result.timed_out or result.spawn_error is not None or result.returncode != 0:
        return ORIGIN_MISMATCH
    found = parse_origin(result.stdout)
    if found is None or found.lower() != repo.lower():
        return ORIGIN_MISMATCH
    return None


@dataclass(frozen=True)
class LaunchOutcome:
    """What one Orca launch gave (design 8.4 outcome table).

    ``operation_id`` is None or a string matching ``OPERATION_ID_PATTERN``;
    ``detail`` is one of ``LAUNCH_DETAILS``.
    """

    kind: LaunchKind
    operation_id: str | None
    detail: str

    def __post_init__(self) -> None:
        if self.kind not in ("launched", "unknown", "spawn_error"):
            raise ValueError("invalid launch kind")
        if self.detail not in LAUNCH_DETAILS:
            raise ValueError("invalid launch detail")
        if self.operation_id is not None and not _valid_id(self.operation_id):
            raise ValueError("operation_id fails the operation-id pattern")
        if self.kind == "launched" and self.operation_id is None:
            raise ValueError("a launched outcome needs an operation_id")


@dataclass(frozen=True)
class RetryOutcome:
    """What one ``--retry-launch`` replay gave (source section 4.5).

    ``detail`` is one of ``RETRY_DETAILS``. No operation id is carried: the
    replay is for the id the entry already stores.
    """

    kind: RetryKind
    detail: str

    def __post_init__(self) -> None:
        if self.kind not in (
            "launched",
            "unknown",
            "refused",
            "protocol_fault",
            "spawn_error",
        ):
            raise ValueError("invalid retry kind")
        if self.detail not in RETRY_DETAILS:
            raise ValueError("invalid retry detail")


class Launcher(Protocol):
    """Starts one claim session and reports the outcome; writes no state."""

    def launch(
        self,
        orca: str,
        worktree: Path,
        prompt: str,
        timeout: float,
        *,
        operation_id: str | None = None,
    ) -> LaunchOutcome:
        """Launch ``prompt`` in ``worktree`` with ``orca`` within ``timeout``.

        A given ``operation_id`` is sent as ``--retry-launch <id>``.
        """
        ...

    def retry(
        self,
        orca: str,
        worktree: Path,
        prompt: str,
        operation_id: str,
        timeout: float,
    ) -> RetryOutcome:
        """Replay the launch of ``operation_id`` once, within ``timeout``."""
        ...


def _valid_id(value: object) -> bool:
    """Return True for a ``str`` matching ``OPERATION_ID_PATTERN``."""
    return isinstance(value, str) and bool(OPERATION_ID_PATTERN.fullmatch(value))


def _first_hit(reply: dict) -> tuple[bool, object]:
    """Return ``(True, value)`` for the first ``OPERATION_ID_PATHS`` path present.

    A path is present when every key exists and the value is not None.
    """
    for path in OPERATION_ID_PATHS:
        node: object = reply
        for key in path:
            node = node.get(key) if isinstance(node, dict) else None
        if node is not None:
            return True, node
    return False, None


def _unknown_id(result: CommandResult) -> str | None:
    """Return a valid operation id from the stdout object, then the stderr object.

    Plain text that is not a JSON object never yields an id (OQ-47).
    """
    for text in (result.stdout, result.stderr):
        reply = _json_object(text)
        if reply is None:
            continue
        hit, value = _first_hit(reply)
        if hit and isinstance(value, str) and _valid_id(value):
            return value
    return None


def _unknown(result: CommandResult, detail: str) -> LaunchOutcome:
    """Return an ``unknown`` outcome keeping a valid id when one was parsed."""
    return LaunchOutcome("unknown", _unknown_id(result), detail)


def outcome_of(result: CommandResult, *, sent_id: str | None = None) -> LaunchOutcome:
    """Map one launch ``CommandResult`` to a ``LaunchOutcome`` (design 629-634).

    Anything short of exit 0 with a JSON object carrying a valid operation id is
    ``unknown``; the ``agent_session_operation_unknown`` text anywhere in stdout
    or stderr is ``unknown`` even when an id is present (OQ-40).

    With ``sent_id`` set (the watcher sent ``--retry-launch <id>``): that code
    together with ``LOCAL_REFUSAL_TEXT`` and a non-zero exit is the host's local
    refusal, ``unknown``/``replay_refused_locally`` with no id; and an exit-0 reply
    whose id differs from ``sent_id`` is ``unknown``/``operation_id_mismatch`` with
    no id (the saved id is the one worth keeping).
    """
    if result.spawn_error is not None:
        return LaunchOutcome("spawn_error", None, "spawn_error")
    if result.timed_out:
        return _unknown(result, "timeout")
    if sent_id is not None and result.returncode != 0:
        text = result.stdout + result.stderr
        if OP_UNKNOWN_TEXT in text and LOCAL_REFUSAL_TEXT in text:
            return LaunchOutcome("unknown", None, "replay_refused_locally")
    if OP_UNKNOWN_TEXT in result.stdout or OP_UNKNOWN_TEXT in result.stderr:
        return _unknown(result, "op_unknown")
    if result.returncode != 0:
        return _unknown(result, "exit_nonzero")
    reply = _json_object(result.stdout)
    if reply is None:
        return _unknown(result, "non_json")
    hit, value = _first_hit(reply)
    if not hit:
        return _unknown(result, "no_operation_id")
    if not isinstance(value, str) or not _valid_id(value):
        return _unknown(result, "operation_id_invalid")
    if sent_id is not None and value != sent_id:
        return LaunchOutcome("unknown", None, "operation_id_mismatch")
    return LaunchOutcome("launched", value, "ok")


def _walk(reply: dict, path: tuple[str, ...]) -> object:
    """Return the value at ``path`` in ``reply``, or None when a key is missing."""
    node: object = reply
    for key in path:
        node = node.get(key) if isinstance(node, dict) else None
    return node


def retry_outcome_of(result: CommandResult, expected_id: str) -> RetryOutcome:
    """Map one replay ``CommandResult`` to a ``RetryOutcome`` (source section 4.5).

    Seven ordered rules; only stdout JSON is read. No reply text (a
    ``recoveryCommand``, ``nextSteps`` or ``launchRequest`` included) is ever
    executed, split or stored: only the ``RETRY_REPLY_PATHS`` values are looked at.
    """
    if result.spawn_error is not None:
        return RetryOutcome("spawn_error", "spawn_error")
    if result.timed_out:
        return RetryOutcome("unknown", "timeout")
    reply = _json_object(result.stdout)
    id_path, ok_path, code_path = RETRY_REPLY_PATHS
    error = None if reply is None else _walk(reply, code_path[:-1])
    if result.returncode != 0:
        if isinstance(error, dict) and isinstance(error.get(code_path[-1]), str):
            return RetryOutcome("refused", "refused")
        return RetryOutcome("unknown", "non_json" if reply is None else "exit_nonzero")
    if reply is None:
        return RetryOutcome("unknown", "non_json")
    if _walk(reply, ok_path) is False or isinstance(error, dict):
        return RetryOutcome("protocol_fault", "error_envelope")
    found = _walk(reply, id_path)
    if found is None:
        return RetryOutcome("unknown", "no_envelope")
    if found != expected_id:
        return RetryOutcome("protocol_fault", "id_mismatch")
    return RetryOutcome("launched", "ok")


class OrcaLauncher:
    """The real ``Launcher``: runs ``launch_argv`` through the runner in the worktree."""

    def __init__(self, runner: Runner) -> None:
        self._runner = runner

    def launch(
        self,
        orca: str,
        worktree: Path,
        prompt: str,
        timeout: float,
        *,
        operation_id: str | None = None,
    ) -> LaunchOutcome:
        """Run the launch argv with ``cwd=worktree`` and map the reply.

        The only call in the package that passes ``cwd`` (DF-01, design 625), so
        an operator retry from ``launch_cwd`` matches Orca's rule. With an
        ``operation_id`` the argv is ``retry_argv`` (14 elements), else
        ``launch_argv`` (12). Raises ``ValueError`` for a prompt
        ``build_claim_prompt`` could not have built, an id that fails
        ``OPERATION_ID_PATTERN`` or a timeout that is not a positive number.
        """
        if operation_id is None:
            argv = launch_argv(orca, worktree, prompt)
        else:
            argv = retry_argv(orca, worktree, prompt, operation_id)
        seconds = _check_timeout(timeout)
        result = self._runner.run(argv, seconds, cwd=str(worktree))
        return outcome_of(result, sent_id=operation_id)

    def retry(
        self,
        orca: str,
        worktree: Path,
        prompt: str,
        operation_id: str,
        timeout: float,
    ) -> RetryOutcome:
        """Run the ``--retry-launch`` argv with ``cwd=worktree`` and map the reply.

        The argv comes only from ``retry_argv``. Raises ``ValueError`` for a prompt
        or operation id it refuses or a timeout that is not a positive number.
        """
        argv = retry_argv(orca, worktree, prompt, operation_id)
        seconds = _check_timeout(timeout)
        result = self._runner.run(argv, seconds, cwd=str(worktree))
        return retry_outcome_of(result, operation_id)

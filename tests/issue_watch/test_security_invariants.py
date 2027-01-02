"""Security invariants of the issue watcher (plan step 8.3).

These tests pin the controls of design section 9.1 that cut across modules:

- T1, NFR-001, AC-7: the only text after ``--prompt`` is
  ``/sc:issue --claim <n> --pipeline <level> --stage <stage>`` for an ``int`` in
  1..999999999, a level of none, worktree, full or full --submit and a stage of
  research, spec, plan, implement or debug, or, for a Ready claim (issue 1057), the
  one form without a stage ``/sc:issue --claim <n> --pipeline <level>`` with a level
  of worktree, full or full --submit, whatever GitHub, the config or the login holds.
- T5, T9, NFR-002, NFR-003, AC-20: every argv the runner sees is one of the
  allowed forms, never names the upstream repository, ``{owner}``, a title or a
  body, and every REST path call carries ``--method GET`` (DF-28).
- NG-2: ``github.py`` and the cycle write nothing to GitHub (no ``mutation``, no POST
  to a REST path). ``issue_pipeline/complete.py`` (the coordinator's result comment and
  Status move) and ``issue_watch/repo_init.py`` (labels) are the only modules allowed to
  write; a scan of both packages below keeps it that way.
- T10: the launch argv is the 12-element list of FR-013 with no extra flag; the
  cycle's first launch is the same list plus exactly ``--retry-launch <id>`` before
  ``--json`` (issue 1062).

No test sleeps, and none touches a real ``gh``, ``git`` or Orca: every cycle runs
over a ``GhWorld`` (a scripted ``FakeRunner``) and a ``FakeClock``. The property
test uses a seeded ``random.Random(331)`` and no ``hypothesis`` (decision DF-12).
"""

from __future__ import annotations

import json
import os
import random
import re
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field, replace
from datetime import timedelta
from pathlib import Path

import pytest

from superclaude.cli.issue_watch import cycle, github, launch, record
from superclaude.cli.issue_watch.launch import (
    OrcaLauncher,
    build_claim_prompt,
    launch_argv,
)
from superclaude.cli.issue_watch.predicates import ORCA_ID_PATTERN

from .conftest import (
    APPROVER_ID,
    CYCLE_NOW,
    FIXED_NOW,
    ORCA_PATH,
    OWN_ID,
    OWN_LOGIN,
    T_APPROVED,
    T_TRIGGER,
    FakeClock,
    FakeLauncher,
    FakeRunner,
    GhWorld,
    default_which,
    label_event,
    load_fixture,
    make_config,
    marker_comment,
    orca_id_at,
)
from .conftest import result as command_result

SEED = 331  # design line 693
DRAWS = 2000  # design line 693
MAX_N = 999_999_999  # FR-012, written here and not imported
UPSTREAM = "SuperClaude-Org"  # the negative fixture the project rule allows
FORK = "IronbellyOrg/IronClaude"

# Every prompt a launch may carry. ``fullmatch`` (not ``$``) so a trailing newline
# fails too.
# Written out here, not imported from launch.py, so the test pins the closed set
# instead of mirroring it.
_PROMPT_RE = re.compile(
    r"/sc:issue --claim [1-9][0-9]{0,8}"
    r"(?: --pipeline (?:none|worktree|full(?: --submit)?)"
    r" --stage (?:research|spec|plan|implement|debug)"
    r"| --pipeline (?:worktree|full(?: --submit)?))"
)
# The no-stage forms of a Ready claim, and nothing else.
NO_STAGE_PROMPTS = [
    "/sc:issue --claim 9 --pipeline worktree",
    "/sc:issue --claim 9 --pipeline full",
    "/sc:issue --claim 9 --pipeline full --submit",
]
_TEXT_FIELD = re.compile(r"(?i)\b(?:title|body\w*)\b")
_REST_PATH = re.compile(
    r"repos/IronbellyOrg/IronClaude/(?:issues/[1-9][0-9]{0,8}"
    r"(?:/(?:events|comments|dependencies/blocked_by))?|collaborators)"
)
_QUERIES = (
    "query=" + github.EDITS_QUERY,
    "query=" + github.PROJECT_ITEMS_QUERY,
    "query=" + github.APPROVAL_EVENTS_QUERY,
    "query=" + github.STATUS_EVENTS_QUERY,
)
_T_MARK = T_APPROVED + timedelta(minutes=1)  # a claim marker after the approval

HOSTILE = [
    "; rm -rf / #",
    "$(touch /tmp/pwned)",
    "`id`",
    "9\n/sc:issue --claim 1",
    "x --prompt /sc:issue --claim 1",
    "/sc:issue --claim 1",
    "../../etc/passwd",
    "unicode‮\u0000nul",
    "a" * 5000,
    "' OR '1'='1",
    "{owner}",
    "--dangerously-skip-permissions",
]

# Strings that look like a claim prompt but are not one.
PROMPT_ATTACKS = [
    "",
    # the old claim prompt, without the level, is no longer a claim prompt
    "/sc:issue --claim 1",
    "/sc:issue --claim 9",
    # a Ready claim without a stage never carries a level of none
    "/sc:issue --claim 9 --pipeline none",
    "/sc:issue --claim 9 --pipeline none --submit",
    "/sc:issue --claim 9 --pipeline worktree --submit",
    "/sc:issue --claim 9 --pipeline worktree --stage",
    "/sc:issue --claim 9 --pipeline none ",
    "/sc:issue --claim 9 --pipeline none\n",
    "/sc:issue --claim 9 --pipeline  none",
    "/sc:issue --claim 9 --pipeline none --pipeline full",
    "/sc:issue --claim 9 --pipeline NONE",
    "/sc:issue --pipeline none --claim 9",
    "/sc:issue --claim 0",
    "/sc:issue --claim 09",
    "/sc:issue --claim 1000000000",
    "/sc:issue --claim -1",
    "/sc:issue --claim 9\n",
    "/sc:issue --claim 9\n/sc:issue --claim 10",
    "/sc:issue --claim 9 ; rm -rf /",
    "/sc:issue --claim 9 --dangerously-skip-permissions",
    "/sc:issue --claim  9",
    " /sc:issue --claim 9",
    "/sc:issue --claim 9 ",
    "/sc:issue --claim 9.0",
    "/sc:issue --claim 0x9",
    "/sc:issue --claim ９",  # a full-width digit
    "/sc:issue --claim True",
    "/sc:issue --claim",
    "/sc:issue --claim abc",
    "/SC:ISSUE --CLAIM 9",
    "sc:issue --claim 9",
    "9",
]


class _EvilInt(int):
    """An ``int`` subclass whose text is hostile; ``type(n) is int`` must reject it."""

    def __str__(self) -> str:
        return "1; rm -rf /"

    __repr__ = __str__


EDGE_VALUES: list[object] = [
    9,  # the FR-012 GWT: only 9 returns a string
    "9",
    True,
    False,
    0,
    -1,
    10**9,
    9.0,
    1,
    MAX_N,
    MAX_N + 1,
    -MAX_N,
    10**100,
    -(10**100),
    9.5,
    float("nan"),
    float("inf"),
    float("-inf"),
    None,
    "",
    "09",
    " 9",
    "9 ",
    "9\n",
    b"9",
    bytearray(b"9"),
    [9],
    (9,),
    {"n": 9},
    {9},
    _EvilInt(5),
    object(),
]


def is_claim_number(value: object) -> bool:
    """The FR-012 rule, written independently of the source."""
    return type(value) is int and 1 <= value <= MAX_N


def is_claim_prompt(value: object) -> bool:
    return isinstance(value, str) and _PROMPT_RE.fullmatch(value) is not None


def _draw(rng: random.Random) -> object:
    """One value from the families of design line 693."""
    kind = rng.randrange(9)
    if kind == 0:
        return rng.randint(1, MAX_N)
    if kind == 1:
        return rng.choice([1, 9, 10, 99, 100, 99_999_999, MAX_N])
    if kind == 2:
        base = rng.choice([0, -1, MAX_N + 1, 10**9, 2**31, 2**63, -(2**63), MAX_N])
        return base + rng.randint(-2, 2)
    if kind == 3:
        return rng.randint(-(10**12), 10**12)
    if kind == 4:
        number = str(rng.randint(-5, MAX_N + 5))
        return rng.choice(
            [*HOSTILE, number, " " + number, number + "\n", "0" + number, "+" + number]
        )
    if kind == 5:
        return rng.choice(
            [9.0, float(rng.randint(1, MAX_N)), rng.random() * 1e9, float("nan")]
        )
    if kind == 6:
        return rng.choice([True, False])
    if kind == 7:
        return None
    return rng.choice([[], [9], ["9"], (9,), {"n": 9}, b"9", bytearray(b"9"), {9}])


# ==============================================================================
# The cycle harness: a GhWorld over a real store and a real OrcaLauncher, so the
# launch argv goes through the runner like every other argv.
# ==============================================================================


def _literal_launch(
    orca: str,
    worktree: object,
    n: int,
    tail: str = "--pipeline none --stage research",
    op_id: str | None = None,
) -> tuple[str, ...]:
    """The FR-013 launch argv written out in full (T10), not built by the source.

    Without ``op_id`` it is the 12-element list. With one it is the 14-element list
    of the cycle's first launch: the one extra pair ``--retry-launch <id>`` sits
    before ``--json`` (issue 1062).
    """
    extra = () if op_id is None else ("--retry-launch", op_id)
    return (
        orca,
        "agent",
        "launch",
        "--agent",
        "claude",
        "--worktree",
        f"path:{worktree}",
        "--surface",
        "terminal",
        "--prompt",
        f"/sc:issue --claim {n} {tail}",
        *extra,
        "--json",
    )


def classify_argv(argv: object, worktree: object) -> str:
    """Return the NFR-002 form name of ``argv`` or fail with the offending argv.

    The names are ``user``, ``discover``, ``rest``, ``graphql``, ``origin``,
    ``probe`` and ``launch``.
    """
    argv = list(argv)  # type: ignore[call-overload]
    shown = f"offending argv: {argv!r:.600}"
    assert argv and all(isinstance(a, str) for a in argv), shown
    # NFR-003, T5: the upstream repository and the placeholder never appear.
    for needle in (UPSTREAM, "{owner}"):
        assert not any(needle.lower() in a.lower() for a in argv), f"{needle}: {shown}"
    # NG-2: nothing writes.
    assert not any("mutation" in a.lower() for a in argv), f"mutation: {shown}"
    assert not any(a.upper() in ("POST", "PUT", "PATCH", "DELETE") for a in argv), (
        f"write method: {shown}"
    )
    for i, arg in enumerate(argv):
        if arg in ("--method", "-X", "--request"):
            assert argv[i + 1 : i + 2] == ["GET"], f"method is not GET: {shown}"
    # NFR-002: no title, body or comment body field. The one body access is the
    # jq boolean ``contains(<marker>)`` of the G4 projection.
    for arg in argv:
        probe = (
            arg.replace(".body | contains(", "", 1)
            if arg in (github.MARKER_JQ, github.ADVANCE_MARKER_JQ)
            else arg
        )
        assert not _TEXT_FIELD.search(probe), f"title or body field: {shown}"

    if argv == ["gh", "api", "user", "--include"]:
        return "user"
    if argv[:3] == ["gh", "issue", "list"]:
        assert len(argv) == 15, shown
        assert argv[3:8] == ["--repo", FORK, "--state", "open", "--label"], shown
        assert argv[9] == "--assignee", shown
        assert argv[11:] == [
            "--json",
            "number,labels,assignees,state",
            "-L",
            "100",
        ], shown
        return "discover"
    if argv[:2] == ["gh", "api"] and argv[2:4] == ["--method", "GET"]:
        assert _REST_PATH.fullmatch(argv[4]), shown
        assert argv[-2] == "--jq", shown
        if argv[4].endswith("/collaborators"):
            # The role read: ``--include`` sits directly before ``--jq`` (it keeps
            # ``Retry-After``); the filters are fixed and the projection is fixed.
            assert argv[-3] == "--include" and argv.count("--include") == 1, shown
            assert argv[-1] == github.ROLE_HOLDERS_JQ, shown
            assert len(argv) == 16, shown
            assert argv[5:12] == [
                "-F",
                argv[6],
                "-F",
                "affiliation=all",
                "-F",
                "per_page=100",
                "-F",
            ], shown
            assert argv[6] in ("permission=maintain", "permission=admin"), shown
            assert re.fullmatch(r"page=[1-5]", argv[12]), shown
            return "rest"
        assert "--include" not in argv, shown
        if argv[4].endswith("/comments"):
            assert argv[-1] in (github.MARKER_JQ, github.ADVANCE_MARKER_JQ), shown
        elif argv[4].endswith("/events"):
            assert argv[-1] == github.EVENTS_JQ, shown
        elif argv[4].endswith("/dependencies/blocked_by"):
            assert argv[-1] == github.BLOCKERS_JQ, shown
        else:
            assert argv[-1] == github.REREAD_JQ and len(argv) == 7, shown
        return "rest"
    if argv[:4] == ["gh", "api", "graphql", "-f"]:
        assert argv[4] in _QUERIES, shown
        # The repository travels as two string variables (plan Task 15), never in the query.
        assert argv[5] == "-f" and re.fullmatch(r"owner=[A-Za-z0-9-]{1,39}", argv[6]), (
            shown
        )
        assert argv[7] == "-f" and re.fullmatch(
            r"name=[A-Za-z0-9._-]{1,100}", argv[8]
        ), shown
        assert argv[9] == "-F" and re.fullmatch(r"number=[1-9][0-9]{0,8}", argv[10]), (
            shown
        )
        assert len(argv) in (11, 13), shown
        if len(argv) == 13:
            assert argv[11] == "-f" and argv[12].startswith("after="), shown
        return "graphql"
    if argv[0] == "git":
        assert len(argv) == 6 and argv[1] == "-C", shown
        assert os.path.isabs(argv[2]), shown
        assert argv[3:] == ["remote", "get-url", "origin"], shown
        return "origin"
    assert os.path.isabs(argv[0]), shown
    if argv[1:] == ["skills", "list", "--json"]:
        return "probe"
    # 12 elements (the legacy form), or 14 with exactly ``--retry-launch <id>``.
    assert len(argv) in (12, 14) and argv[1:3] == ["agent", "launch"], shown
    prompt = argv[10]
    assert is_claim_prompt(prompt), shown
    n, tail = prompt.split(" ", 3)[2], prompt.split(" ", 3)[3]
    op_id = None
    if len(argv) == 14:
        assert argv[11] == "--retry-launch", shown
        assert ORCA_ID_PATTERN.fullmatch(argv[12]), shown
        op_id = argv[12]
    assert tuple(argv) == _literal_launch(argv[0], worktree, int(n), tail, op_id), shown
    return "launch"


@dataclass
class Ran:
    """What one scripted cycle did."""

    result: cycle.CycleResult
    world: GhWorld
    store: record.FileStore
    forms: list[str]
    argvs: list[tuple[str, ...]]
    launches: list[tuple[str, ...]]
    op_ids: list[str] = field(default_factory=list)  # the ids the cycle made, in order

    @property
    def lines(self) -> list[dict]:
        path = self.store.state_dir / "audit.jsonl"
        return [json.loads(t) for t in path.read_text(encoding="utf-8").splitlines()]

    @property
    def decisions(self) -> list[tuple[int, str]]:
        return [
            (ln["issue"], ln["reason"]) for ln in self.lines if ln["kind"] == "decision"
        ]

    @property
    def prompts(self) -> list[str]:
        return [argv[argv.index("--prompt") + 1] for argv in self.launches]


def run_world(
    root: Path,
    build: Callable[[GhWorld], None],
    *,
    dry_run: bool = False,
    config_over: dict | None = None,
    **world_kwargs: object,
) -> Ran:
    """Run one cycle in ``root`` over a ``GhWorld`` and classify every argv.

    ``build`` adds the issues. A launch reply is scripted for each issue under
    the literal argv, so a launch argv that differs from FR-013 is an unscripted
    argv (exit 99, a failed run). The cycle's first launch is the 14-element list
    with ``--retry-launch <id>``; the id maker is wrapped so the scripted success
    reply echoes the id the cycle just made (a reply with another id would end
    ``unknown/operation_id_mismatch``). The captured fixture stays as it is: the
    reply is derived from it here.
    """
    root.mkdir(parents=True, exist_ok=True)
    store = record.init_state(root / "state", FIXED_NOW)
    config = make_config(root, **(config_over or {}))
    world = GhWorld(FakeClock(CYCLE_NOW), config, **world_kwargs)
    build(world)
    op_ids: list[str] = []

    def make_id(when):
        op_id = orca_id_at(when, len(op_ids) + 1)
        op_ids.append(op_id)
        reply = load_fixture("orca_launch_success.json")["payload"]
        reply["result"]["operationId"] = op_id
        for n in world.issues:
            if not is_claim_number(n):
                continue
            key = _literal_launch(ORCA_PATH, config.worktree, n, op_id=op_id)
            world.runner.script[key] = command_result(
                stdout=json.dumps(reply), argv=key
            )
        return op_id

    deps = replace(
        world.deps(root, store, launcher=OrcaLauncher(world.runner)),
        new_operation_id=make_id,
    )
    res = cycle.run_cycle(deps, dry_run)

    assert not world.runner.unexpected, f"unscripted argv: {world.runner.unexpected}"
    argvs = [argv for argv, _ in world.runner.calls]
    forms = [classify_argv(argv, config.worktree) for argv in argvs]
    # FR-029 (design 8.5): gh, git and probe calls get 5..20 s; a launch is never
    # shortened from 120 s and is the only call that passes a cwd.
    for form, (argv, cwd), seconds in zip(
        forms, world.runner.calls, world.runner.timeouts
    ):
        if form == "launch":
            assert (seconds, cwd) == (120.0, str(config.worktree)), argv
        else:
            assert 5.0 <= seconds <= 20.0 and cwd is None, (argv, seconds, cwd)
    launches = [a for a, f in zip(argvs, forms) if f == "launch"]
    return Ran(res, world, store, forms, argvs, launches, op_ids)


# -- the five scenarios of the argv scan --------------------------------------


@dataclass(frozen=True)
class Scenario:
    build: Callable[[GhWorld], None]
    dry_run: bool
    exit_code: int
    reason: str
    forms: tuple[str, ...]
    decisions: tuple[tuple[int, str], ...]


def _idle(world: GhWorld) -> None:
    pass


def _eligible(world: GhWorld) -> None:
    world.issue(9)


def _claimed(world: GhWorld) -> None:
    world.issue(9, markers=[marker_comment(1, _T_MARK)])


def _rate_limited(world: GhWorld) -> None:
    world.issue(9)
    world.fail("events", "rate", n=9)


_START = ("user", "origin", "discover")
SCENARIOS = {
    "idle": Scenario(_idle, False, 0, "cycle_complete", _START, ()),
    "eligible": Scenario(
        _eligible,
        False,
        0,
        "cycle_complete",
        (
            *_START,
            "rest",  # comments (the claim marker)
            "rest",  # events (the label events)
            "graphql",  # the Approved field events (the approval, R35)
            "graphql",  # edits
            "graphql",  # project items
            "rest",  # the blocked-by list (issue 999)
            "probe",
            "rest",  # re-read of the issue
            "rest",  # re-read of the events
            "graphql",  # re-read of the Approved field events
            "graphql",  # re-read of the project items
            "rest",  # re-read of the blocked-by list
            "origin",
            "launch",
        ),
        ((9, "launched"),),
    ),
    "claimed": Scenario(
        _claimed,
        False,
        0,
        "cycle_complete",
        (*_START, "rest", "rest", "graphql"),
        ((9, "claimed"),),
    ),
    "rate_limited": Scenario(
        _rate_limited, False, 5, "rate_limit_clamped", (*_START, "rest", "rest"), ()
    ),
    "dry_run": Scenario(
        _eligible,
        True,
        0,
        "cycle_complete",
        (*_START, "rest", "rest", "graphql", "graphql", "graphql", "rest"),
        ((9, "launched"),),
    ),
}
ALL_FORMS = {"user", "discover", "rest", "graphql", "origin", "probe", "launch"}


# ==============================================================================
# NFR-001, AC-7, FR-012: the prompt boundary
# ==============================================================================


def test_prompt_regex_property(tmp_path):
    """AC-7, FR-012, NFR-001: every prompt matches the claim regex over the corpus."""
    rng = random.Random(SEED)
    draws = list(EDGE_VALUES) + [_draw(rng) for _ in range(DRAWS)]
    assert len(draws) == DRAWS + len(EDGE_VALUES)

    worktree = tmp_path / "worktree"
    runner = FakeRunner()
    real_launcher = OrcaLauncher(runner)
    fake_launcher = FakeLauncher()
    valid = Counter()
    kinds = Counter()
    for index, value in enumerate(draws):
        where = f"draw {index}: {value!r:.200} ({type(value).__name__})"
        kinds[type(value).__name__] += 1
        if is_claim_number(value):
            valid["valid"] += 1
            prompt = build_claim_prompt(value, "Research", None)
            assert (
                prompt == f"/sc:issue --claim {value} --pipeline none --stage research"
            ), where
            assert is_claim_prompt(prompt), where
            argv = launch_argv(ORCA_PATH, worktree, prompt)
            assert len(argv) == 12 and argv[10] == prompt, where
            assert argv[9] == "--prompt", where
        else:
            valid["invalid"] += 1
            with pytest.raises(ValueError):
                build_claim_prompt(value, "Research", None)
        # The launch layer takes only a string that is itself a claim prompt, so a
        # raw drawn value can never become the --prompt argument.
        if not is_claim_prompt(value):
            with pytest.raises(ValueError):
                launch_argv(ORCA_PATH, worktree, value)  # type: ignore[arg-type]
            with pytest.raises(ValueError):
                real_launcher.launch(ORCA_PATH, worktree, value, 120.0)  # type: ignore[arg-type]
            with pytest.raises(ValueError):
                fake_launcher.launch(ORCA_PATH, worktree, value, 120.0)  # type: ignore[arg-type]
            assert runner.calls == [] and fake_launcher.calls == [], where

    # The generator is not degenerate: both outcomes and every family occur.
    assert valid["valid"] >= 400 and valid["invalid"] >= 1200, valid
    assert {"int", "str", "float", "bool", "NoneType", "list", "tuple", "dict"} <= set(
        kinds
    ), kinds

    # The three no-stage prompts of a Ready claim are the only extra accepted forms.
    for ok in NO_STAGE_PROMPTS:
        assert is_claim_prompt(ok), ok
        assert launch_argv(ORCA_PATH, worktree, ok)[9:] == ["--prompt", ok, "--json"]

    for attack in PROMPT_ATTACKS:
        with pytest.raises(ValueError):
            launch_argv(ORCA_PATH, worktree, attack)
        with pytest.raises(ValueError):
            real_launcher.launch(ORCA_PATH, worktree, attack, 120.0)
        with pytest.raises(ValueError):
            fake_launcher.launch(ORCA_PATH, worktree, attack, 120.0)
    assert runner.calls == [] and fake_launcher.calls == []

    # Full cycles over the same generator: the numbers GitHub can hand over
    # (the two bounds and drawn valid ones) each give one launch whose --prompt
    # matches the pattern.
    numbers = [1, 9, MAX_N] + [rng.randint(1, MAX_N) for _ in range(9)]
    for k, n in enumerate(numbers):
        ran = run_world(tmp_path / f"cycle-{k}", lambda w, n=n: w.issue(n))
        assert (ran.result.exit_code, ran.result.launched_issue) == (0, n), n
        assert ran.prompts == [
            f"/sc:issue --claim {n} --pipeline none --stage research"
        ], f"cycle {k}: issue {n}"
        assert all(is_claim_prompt(p) for p in ran.prompts), n
        assert ran.store.load().entries[n].launches == 1, n


# ==============================================================================
# NFR-001, T1: hostile GitHub, config and login text never reaches the prompt
# ==============================================================================


@pytest.mark.parametrize("hostile", HOSTILE, ids=[f"h{i}" for i in range(len(HOSTILE))])
def test_hostile_labels_logins_and_commenters_never_reach_the_prompt(tmp_path, hostile):
    """NFR-001, AC-7: hostile GitHub text never reaches the prompt or any argv."""

    def build(world: GhWorld) -> None:
        cfg = world.config
        events = [
            label_event(
                1,
                "labeled",
                cfg.trigger_label,
                T_TRIGGER,
                actor_id=2001,
                actor_login=hostile,
            ),
            label_event(
                2,
                "labeled",
                cfg.approval_label,
                T_APPROVED,
                actor_id=APPROVER_ID,
                actor_login=hostile + "-approver",
            ),
        ]
        world.issue(
            9,
            labels=[cfg.trigger_label, cfg.approval_label, hostile],
            events=events,
            markers=[
                marker_comment(1, _T_MARK, login=hostile, marker=True),
                marker_comment(2, _T_MARK, login=hostile + "2", marker=False),
            ],
        )

    ran = run_world(tmp_path, build)
    assert ran.result.exit_code == 0 and ran.result.reason == "cycle_complete"
    assert ran.result.launched_issue == 9
    assert ran.prompts == ["/sc:issue --claim 9 --pipeline none --stage research"], (
        f"hostile: {hostile!r:.100}"
    )
    assert ran.forms == list(SCENARIOS["eligible"].forms)
    for argv in ran.argvs:
        assert not any(hostile in arg for arg in argv), (
            f"{hostile!r:.100} in {argv!r:.300}"
        )


@pytest.mark.parametrize("hostile", HOSTILE[:6], ids=[f"h{i}" for i in range(6)])
def test_a_hostile_assignee_blocks_the_launch(tmp_path, hostile):
    ran = run_world(tmp_path, lambda w: w.issue(9, assignees=[OWN_LOGIN, hostile]))
    assert (ran.result.exit_code, ran.result.reason) == (0, "cycle_complete")
    assert ran.decisions == [(9, "assigned_other")], f"hostile: {hostile!r:.100}"
    assert ran.launches == [] and ran.result.launched_issue is None
    assert ran.forms == list(_START)
    assert ran.store.load().entries == {}


@pytest.mark.parametrize(
    ("trigger", "approval"),
    [
        ("$(touch /tmp/pwned) `id`; rm -rf /", "approved' OR '1'='1"),
        ("x --prompt /sc:issue --claim 1", "{owner} ../../etc"),
        ("trigger‮label", "approved --json"),
    ],
)
def test_hostile_config_labels_stay_one_argv_element_and_never_reach_the_prompt(
    tmp_path, trigger, approval
):
    ran = run_world(
        tmp_path,
        lambda w: w.issue(9),
        config_over={"trigger_label": trigger, "approval_label": approval},
    )
    assert (ran.result.exit_code, ran.result.launched_issue) == (0, 9)
    assert ran.prompts == ["/sc:issue --claim 9 --pipeline none --stage research"]
    holders = [argv for argv in ran.argvs if any(trigger in arg for arg in argv)]
    assert len(holders) == 1 and holders[0][:3] == ("gh", "issue", "list"), holders
    assert holders[0][holders[0].index("--label") + 1] == trigger  # one element
    assert not any(approval in arg for argv in ran.argvs for arg in argv)


@pytest.mark.parametrize(
    "login",
    [*HOSTILE, "owner-login\n", "", "bad_login!", "a" * 40, "-lead", "x y"],
    ids=lambda v: repr(v)[:20],
)
def test_a_hostile_own_login_stops_before_any_argv_uses_it(tmp_path, login):
    ran = run_world(tmp_path, lambda w: w.issue(9), login=login)
    assert (ran.result.exit_code, ran.result.reason) == (3, "login_invalid")
    assert ran.argvs == [("gh", "api", "user", "--include")], f"login: {login!r:.100}"
    assert ran.launches == [] and ran.result.launched_issue is None
    assert ran.store.load().entries == {}
    (line,) = ran.lines
    assert (line["kind"], line["exit"], line["reason"]) == ("cycle", 3, "login_invalid")
    assert line["login"] is None  # a rejected login is never written


@pytest.mark.parametrize(
    "number",
    ["9", "9; rm -rf /", True, False, 0, -1, 10**9, 9.0, 9.5, None, [9], {"n": 9}, ""],
    ids=lambda v: repr(v)[:20],
)
def test_a_discovery_number_that_is_not_a_claim_number_launches_nothing(
    tmp_path, number
):
    ran = run_world(tmp_path, lambda w: w.issue(9, discovered={"number": number}))
    assert (ran.result.exit_code, ran.result.reason) == (3, "gh_non_json")
    assert ran.forms == list(_START), f"number: {number!r}"
    assert ran.launches == [] and ran.result.launched_issue is None
    assert ran.store.load().entries == {}


# ==============================================================================
# NFR-002, NFR-003, AC-20, T5, T9, DF-28: the argv scan
# ==============================================================================


@pytest.mark.parametrize("name", list(SCENARIOS))
def test_every_argv_of_the_cycle_is_an_allowed_form(tmp_path, name):
    """AC-20, NFR-002, NFR-003: every argv of a cycle is one allowed read form."""
    sc = SCENARIOS[name]
    ran = run_world(tmp_path, sc.build, dry_run=sc.dry_run)
    assert (ran.result.exit_code, ran.result.reason) == (sc.exit_code, sc.reason), name
    assert ran.forms == list(sc.forms), name  # the scan saw every call, in order
    assert ran.decisions == list(sc.decisions), name
    cycle_lines = [ln for ln in ran.lines if ln["kind"] == "cycle"]
    assert [(ln["exit"], ln["reason"], ln["dry_run"]) for ln in cycle_lines] == [
        (sc.exit_code, sc.reason, sc.dry_run)
    ]
    assert cycle_lines[0]["gh_calls"] == sum(
        f in ("user", "discover", "rest", "graphql") for f in ran.forms
    )
    launches = ran.forms.count("launch")
    if name == "eligible":
        assert launches == 1 and ran.result.launched_issue == 9
        entry = ran.store.load().entries[9]
        assert (entry.state, entry.launches) == ("launched", 1)
    else:
        assert launches == 0 and ran.result.launched_issue is None
    if name == "dry_run":
        assert ran.result.would_launch == 9 and "probe" not in ran.forms
        assert ran.store.load().entries == {}
    if name == "claimed":
        assert ran.store.load().entries[9].state == "claimed"
    if name == "rate_limited":
        wait = ran.store.load().next_permitted_at
        assert wait == CYCLE_NOW + timedelta(seconds=3600)


def test_the_five_cycles_together_use_every_allowed_form_and_nothing_else(tmp_path):
    """AC-20, NFR-002, NFR-003: GET only on REST and no upstream name in any argv."""
    seen: Counter[str] = Counter()
    every: list[tuple[str, ...]] = []
    for name, sc in SCENARIOS.items():
        ran = run_world(tmp_path / name, sc.build, dry_run=sc.dry_run)
        seen.update(ran.forms)
        every += ran.argvs
    assert set(seen) == ALL_FORMS, seen
    assert seen["launch"] == 1  # only the eligible, non-dry-run cycle launches
    # NG-2 over all of them at once: nothing but GET on REST, no write verb.
    for argv in every:
        assert not any(UPSTREAM.lower() in a.lower() for a in argv), argv
        assert not any("{owner}" in a for a in argv), argv
        if argv[:2] == ("gh", "api") and argv[2] not in ("user", "graphql"):
            assert argv[2:4] == ("--method", "GET"), argv


class _Recorder:
    """A runner that records each argv and fails it (the argv is what matters)."""

    def __init__(self) -> None:
        self.argvs: list[tuple[str, ...]] = []

    def run(self, argv, timeout, *, cwd=None):
        self.argvs.append(tuple(argv))
        return command_result(returncode=1, argv=tuple(argv))


def test_every_argv_builder_of_the_package_gives_an_allowed_form(tmp_path):
    """AC-20, NFR-002, NFR-003: every argv builder of the package is in the scan."""
    worktree = tmp_path / "worktree"
    trigger = cycle.DEFAULT_TRIGGER_LABEL
    expected: list[tuple[list[str], str]] = [
        (github.argv_user(), "user"),
        (github.argv_discover(trigger, OWN_LOGIN, repo=github.REPO), "discover"),
    ]
    for n in (1, 9, 100, MAX_N):
        for page in range(1, github.PAGE_CAP + 1):
            expected.append((github.argv_events(n, page, repo=github.REPO), "rest"))
            expected.append((github.argv_comments(n, page, repo=github.REPO), "rest"))
            expected.append((github.argv_blockers(n, page, repo=github.REPO), "rest"))
        expected.append((github.argv_reread(n, repo=github.REPO), "rest"))
        if n == 1:
            for permission in github.ROLE_PERMISSIONS:
                for page in range(1, github.PAGE_CAP + 1):
                    expected.append(
                        (github.argv_role_holders(FORK, permission, page), "rest")
                    )
        for cursor in (None, "Y3Vyc29yOnYyOpHOAAAB", "a.b:c-d_e=="):
            expected.append((github.argv_edits(n, cursor, repo=github.REPO), "graphql"))
            expected.append(
                (github.argv_project_items(n, cursor, repo=github.REPO), "graphql")
            )
            expected.append(
                (github.argv_approval_events(n, cursor, repo=github.REPO), "graphql")
            )
            expected.append(
                (github.argv_status_events(n, cursor, repo=github.REPO), "graphql")
            )
        expected.append(
            (
                launch_argv(ORCA_PATH, worktree, build_claim_prompt(n, "Plan", "Full")),
                "launch",
            )
        )
    recorder = _Recorder()
    assert launch.check_origin(recorder, worktree, 5.0) == "origin_mismatch"
    assert launch.find_orca(recorder, which=default_which, timeout=5.0) is None
    expected += [
        (list(argv), form) for argv, form in zip(recorder.argvs, ("origin", "probe"))
    ]
    assert len(recorder.argvs) == 2
    for argv, form in expected:
        assert classify_argv(argv, worktree) == form, argv


BAD_ARGVS = {
    "post_to_rest": [
        "gh",
        "api",
        "--method",
        "POST",
        "repos/IronbellyOrg/IronClaude/issues/9/comments",
    ],
    "rest_without_method": [
        "gh",
        "api",
        "repos/IronbellyOrg/IronClaude/issues/9/events",
        "-F",
        "per_page=100",
        "-F",
        "page=1",
        "--jq",
        github.EVENTS_JQ,
    ],
    "rest_method_delete_after_get": [
        "gh",
        "api",
        "--method",
        "GET",
        "repos/IronbellyOrg/IronClaude/issues/9",
        "--method",
        "DELETE",
        "--jq",
        github.REREAD_JQ,
    ],
    "upstream_repository": [
        "gh",
        "api",
        "--method",
        "GET",
        f"repos/{UPSTREAM}/SuperClaude_Framework/issues/9",
        "--jq",
        github.REREAD_JQ,
    ],
    "collaborators_write_verb": [
        "gh",
        "api",
        "--method",
        "PUT",
        "repos/IronbellyOrg/IronClaude/collaborators",
        "--include",
        "--jq",
        github.ROLE_HOLDERS_JQ,
    ],
    "collaborators_of_the_upstream": [
        *github.argv_role_holders("IronbellyOrg/IronClaude", "admin", 1)[:4],
        f"repos/{UPSTREAM}/SuperClaude_Framework/collaborators",
        *github.argv_role_holders("IronbellyOrg/IronClaude", "admin", 1)[5:],
    ],
    "owner_placeholder": [
        "gh",
        "api",
        "--method",
        "GET",
        "repos/{owner}/{repo}/issues/9",
        "--jq",
        github.REREAD_JQ,
    ],
    "body_field_in_jq": [
        "gh",
        "api",
        "--method",
        "GET",
        "repos/IronbellyOrg/IronClaude/issues/9/events",
        "-F",
        "per_page=100",
        "-F",
        "page=1",
        "--jq",
        "[.[] | {id, body}]",
    ],
    "title_field_in_list": [
        "gh",
        "issue",
        "list",
        "--repo",
        FORK,
        "--state",
        "open",
        "--label",
        "t",
        "--assignee",
        "me",
        "--json",
        "number,title",
        "-L",
        "100",
    ],
    "list_of_the_upstream": [
        "gh",
        "issue",
        "list",
        "--repo",
        f"{UPSTREAM}/SuperClaude_Framework",
        "--state",
        "open",
        "--label",
        "t",
        "--assignee",
        "me",
        "--json",
        "number,labels,assignees,state",
        "-L",
        "100",
    ],
    "graphql_mutation": [
        "gh",
        "api",
        "graphql",
        "-f",
        "query=mutation { addComment }",
        "-F",
        "number=9",
    ],
    "graphql_other_query": [
        "gh",
        "api",
        "graphql",
        "-f",
        "query={ viewer { login } }",
        "-F",
        "number=9",
    ],
    "issue_comment": ["gh", "issue", "comment", "9", "--body", "x"],
    "shell": ["bash", "-c", "gh api user"],
    "git_push": ["git", "push", "origin", "master"],
    "git_relative_directory": ["git", "-C", "rel", "remote", "get-url", "origin"],
    "launch_with_a_permission_flag": [
        *_literal_launch(ORCA_PATH, "/wt", 9)[:-1],
        "--dangerously-skip-permissions",
        "--json",
    ],
    "launch_with_a_free_prompt": [
        *_literal_launch(ORCA_PATH, "/wt", 9)[:10],
        "do something else",
        "--json",
    ],
    "launch_with_another_agent": [
        *_literal_launch(ORCA_PATH, "/wt", 9)[:4],
        "codex",
        *_literal_launch(ORCA_PATH, "/wt", 9)[5:],
    ],
    "launch_with_a_relative_orca": list(_literal_launch("orca", "/wt", 9)),
}


@pytest.mark.parametrize("name", list(BAD_ARGVS))
def test_the_argv_scan_rejects_a_forbidden_argv(name):
    """AC-20, NFR-002, NFR-003: the scan rejects a write, a body field, an upstream."""
    with pytest.raises(AssertionError):
        classify_argv(BAD_ARGVS[name], "/wt")


def test_the_scan_accepts_the_reference_launch_argv():
    assert classify_argv(_literal_launch(ORCA_PATH, "/wt", 9), "/wt") == "launch"


# ==============================================================================
# NG-2, NFR-003: the module constants of github.py
# ==============================================================================


def test_no_string_constant_of_github_py_contains_mutation():
    constants = {
        name: value
        for name, value in vars(github).items()
        if isinstance(value, str) and not name.startswith("__")
    }
    # The scan is not vacuous: it sees the constants it exists to guard.
    assert {"REPO", "EVENTS_JQ", "MARKER_JQ", "REREAD_JQ", "EDITS_QUERY"} <= set(
        constants
    )
    assert "PROJECT_ITEMS_QUERY" in constants
    for name, value in constants.items():
        assert "mutation" not in value.lower(), f"github.{name} contains mutation"
        assert UPSTREAM.lower() not in value.lower(), f"github.{name} names upstream"
        assert "{owner}" not in value, f"github.{name} holds the {{owner}} placeholder"


@pytest.mark.parametrize(
    "name",
    [
        "EDITS_QUERY",
        "PROJECT_ITEMS_QUERY",
        "APPROVAL_EVENTS_QUERY",
        "STATUS_EVENTS_QUERY",
    ],
)
def test_the_graphql_constants_take_the_repository_as_variables_and_only_read(name):
    query = getattr(github, name)
    assert github.REPO == FORK  # the default of the github.py functions
    # the repository is two non-null string variables (plan Task 15), never a literal
    assert re.findall(r"\$(\w+): String!", query) == ["owner", "name"], name
    assert query.count("String!") == 2, name
    assert "repository(owner: $owner, name: $name)" in query, name
    assert 'repository(owner: "' not in query and "IronClaude" not in query
    assert query.startswith("query("), name  # an operation that reads
    assert "mutation" not in query.lower() and "subscription" not in query.lower()
    assert "{owner}" not in query
    assert "$after: String)" in query  # DF-14: the cursor stays nullable
    assert not _TEXT_FIELD.search(query), f"{name} asks for a title or body"


# ==============================================================================
# T10: the launch argv is the 12-element list of FR-013; the cycle's first launch
# adds exactly one flag pair, ``--retry-launch <id>`` before ``--json`` (14 elements)
# ==============================================================================


@pytest.mark.parametrize(
    ("orca", "worktree"),
    [
        (ORCA_PATH, "/tmp/x"),
        ("/usr/local/bin/orca", "/home/coder/workspaces/my wt"),
        ("/o", "/w; rm -rf /"),
    ],
)
def test_launch_argv_is_the_twelve_element_list_with_no_extra_flag(orca, worktree):
    argv = launch_argv(
        orca, worktree, "/sc:issue --claim 9 --pipeline none --stage research"
    )
    assert argv == [
        orca,
        "agent",
        "launch",
        "--agent",
        "claude",
        "--worktree",
        f"path:{worktree}",
        "--surface",
        "terminal",
        "--prompt",
        "/sc:issue --claim 9 --pipeline none --stage research",
        "--json",
    ]
    assert len(argv) == 12
    flags = [a for a in argv[1:] if a.startswith("--")]
    assert flags == ["--agent", "--worktree", "--surface", "--prompt", "--json"]
    assert not any("permission" in a or "dangerous" in a or "skip" in a for a in argv)
    assert launch.ORCA_AGENT == "claude"


def test_the_launch_the_cycle_makes_is_the_literal_argv_in_the_worktree(tmp_path):
    ran = run_world(tmp_path, lambda w: w.issue(9))
    worktree = ran.world.config.worktree
    assert len(ran.op_ids) == 1
    op_id = ran.op_ids[0]
    assert ORCA_ID_PATTERN.fullmatch(op_id)
    assert re.fullmatch(r"\d{13}-[0-9a-f]{32}", op_id)
    assert ran.launches == [
        (
            ORCA_PATH,
            "agent",
            "launch",
            "--agent",
            "claude",
            "--worktree",
            f"path:{worktree}",
            "--surface",
            "terminal",
            "--prompt",
            "/sc:issue --claim 9 --pipeline none --stage research",
            "--retry-launch",
            op_id,
            "--json",
        )
    ]
    assert len(ran.launches[0]) == 14
    # the id the cycle sent is the id it saved, and the reply echoed it
    entry = ran.store.load().entries[9]
    assert (entry.state, entry.operation_id) == ("launched", op_id)
    assert [cwd for argv, cwd in ran.world.runner.calls if "launch" in argv] == [
        str(worktree)
    ]
    # Only the launch carries the prompt flag; no gh or git argv has one.
    assert [a for a in ran.argvs if "--prompt" in a] == ran.launches


# The keys of a dispatch.json entry are unchanged by the longer claim prompt
# (Plan B Task 11); this list is written out here, not imported.
_DISPATCH_ENTRY_KEYS = {
    "issue",
    "state",
    "attempts",
    "launches",
    "operation_id",
    "approver_id",
    "approval_event_id",
    "approved_at",
    "launch_cwd",
    "launch_login",
    "launch_account_id",
    "consumed_at",
    "pending_at",
    "created_at",
    "updated_at",
    "lease_expires_at",
    "last_reason",
    "retry_at",
    "launch_prompt",
}


def test_dispatch_json_entries_keep_their_keys_with_the_pipeline_none_prompt(tmp_path):
    ran = run_world(tmp_path, lambda w: w.issue(9))
    assert ran.prompts == ["/sc:issue --claim 9 --pipeline none --stage research"]
    raw = json.loads((ran.store.state_dir / "dispatch.json").read_text("utf-8"))
    assert set(raw["entries"]["9"]) == _DISPATCH_ENTRY_KEYS


# ==============================================================================
# NG-2 widened (plan Task 12): the only writers are complete.py, repo_init.py and,
# since issue 775, notice.py (the test below keeps its older name)
# ==============================================================================

_WRITER_MODULES = {"complete.py", "repo_init.py", "notice.py"}
_SRC = Path(__file__).resolve().parents[2] / "src/superclaude/cli"
_WRITE_SIGN = re.compile(
    r'"POST"|"PUT"|"PATCH"|"DELETE"|\bmutation\s*[({]|"label",\s*"create"'
)


def test_only_complete_and_repo_init_may_write_to_github():
    scanned = sorted(
        [*(_SRC / "issue_watch").glob("*.py"), *(_SRC / "issue_pipeline").glob("*.py")]
    )
    assert {p.name for p in scanned} >= {"github.py", "cycle.py", "complete.py"}
    writers = {p.name for p in scanned if _WRITE_SIGN.search(p.read_text("utf-8"))}
    assert writers <= _WRITER_MODULES, writers
    assert _WRITER_MODULES <= writers  # the scan is not vacuous
    # github.py, the cycle and the command module stay read-only
    for name in ("github.py", "cycle.py", "cli.py"):
        assert name not in writers
    # the notice module holds exactly one write: the notice comment (issue 775)
    notice_text = (_SRC / "issue_watch" / "notice.py").read_text("utf-8")
    assert len(_WRITE_SIGN.findall(notice_text)) == 1


# issue 1089: the setup command's github.py is its only writer
_SETUP_SIGN = re.compile(_WRITE_SIGN.pattern + r'|"--input"|\bmutation\s+\w+\s*\(')


def test_only_github_py_may_write_in_project_setup():
    from superclaude.cli.project_setup import github

    scanned = sorted((_SRC / "project_setup").rglob("*.py"))
    writers = {p.name for p in scanned if _SETUP_SIGN.search(p.read_text("utf-8"))}
    assert writers == {"github.py"}, writers
    # the pattern sees every command write() can build
    built = [
        github.label_create_argv("o/r", "bug", "D73A4A", "text"),
        ["gh", "api", "graphql", "--input", "/tmp/body.json"],
    ]
    for argv in built:
        assert _SETUP_SIGN.search(json.dumps(argv)), argv
    for query in github.MUTATIONS:
        assert _SETUP_SIGN.search(query), query


def test_the_read_calls_of_complete_py_are_get_or_read_only_graphql():
    from tests.issue_pipeline.test_complete import World, call

    world = World()
    assert call(world) == "completed"
    reads = [
        a
        for a in world.argvs
        if "POST" not in a and not any(x.startswith("query=mutation") for x in a)
    ]
    assert len(reads) == 3  # own login, the Project items, the comments
    for argv in reads:
        assert not any(UPSTREAM.lower() in a.lower() for a in argv), argv
        assert not any("{owner}" in a for a in argv), argv
        if argv[:3] == ["gh", "api", "graphql"]:
            query = next(a for a in argv if a.startswith("query="))
            assert query.startswith("query=query(") and "mutation" not in query.lower()
        elif argv[:3] != ["gh", "api", "user"]:
            assert argv[2:4] == ["--method", "GET"], argv
        assert not _TEXT_FIELD.search(
            " ".join(a for a in argv if a.startswith("query="))
        ), argv


def test_the_argv_builders_of_the_generator_are_reads_with_no_text_field():
    """Plan Task 19: generate.py only reads; the scan covers its argv builders too."""
    from superclaude.cli.issue_watch import generate

    argvs = [
        generate.argv_account(),
        generate.argv_projects("IronbellyOrg/IronClaude"),
    ]
    for argv in argvs:
        assert argv[:2] == ["gh", "api"], argv
        assert not any(UPSTREAM.lower() in a.lower() for a in argv), argv
        assert not any(a.upper() in ("POST", "PUT", "PATCH", "DELETE") for a in argv)
        assert not any("mutation" in a.lower() for a in argv), argv
        if argv[2] == "graphql":
            query = next(a for a in argv if a.startswith("query="))
            assert query.startswith("query=query(") and not _TEXT_FIELD.search(query)
        else:
            assert argv[2:4] == ["--method", "GET"], argv
        assert not any(_TEXT_FIELD.search(a) for a in argv if a.startswith("query="))
    for bad in ("a/b/c", "", "a b/c", "-a/b"):
        with pytest.raises(ValueError):
            generate.argv_projects(bad)


# ==============================================================================
# Issue 819, Task 14: the W11 replay (FR-12, source 4.5 and section 7)
#
# ``launch.AUTO_RETRY_ALLOWED`` is False in the source; each case opens the gate with
# ``monkeypatch`` (the ``gate_open`` fixture). No case starts a session: the launcher
# is ``FakeLauncher`` or a real ``OrcaLauncher`` over a scripted ``FakeRunner``.
# ==============================================================================

_OP = orca_id_at(CYCLE_NOW - timedelta(minutes=10))  # the (unverified) id format
_REPLAY_PROMPT = "/sc:issue --claim 9 --pipeline none --stage research"
_PENDING_AT = CYCLE_NOW - timedelta(minutes=10)
_APPROVAL_ID = int(T_APPROVED.timestamp())


@pytest.fixture
def gate_open(monkeypatch):
    monkeypatch.setattr(launch, "AUTO_RETRY_ALLOWED", True)


def _seed_unknown(tmp_state, world, operation_id: str = _OP) -> record.Entry:
    """An ``unknown`` entry ten minutes old, holding ``operation_id`` as stored."""
    ctx = record.PendingContext(
        approver_id=APPROVER_ID,
        approval_event_id=_APPROVAL_ID,
        approved_at=T_APPROVED,
        launch_cwd=str(world.config.worktree),
        launch_login=OWN_LOGIN,
        launch_account_id=OWN_ID,
        launch_prompt=_REPLAY_PROMPT,
    )
    doc = record.mark_pending(tmp_state.load(), 9, ctx, _PENDING_AT)
    doc = record.mark_unknown(doc, 9, _OP, _PENDING_AT)
    if operation_id != _OP:
        # ``mark_unknown`` refuses some ids, so write it as a damaged store would hold it.
        entry = replace(doc.entries[9], operation_id=operation_id)
        doc = replace(doc, entries={**doc.entries, 9: entry})
    tmp_state.save(doc)
    return tmp_state.load().entries[9]


def _audit_decisions(tmp_state) -> list[tuple[int, str]]:
    path = tmp_state.state_dir / "audit.jsonl"
    lines = [json.loads(t) for t in path.read_text("utf-8").splitlines()]
    return [(ln["issue"], ln["reason"]) for ln in lines if ln["kind"] == "decision"]


_RECOVERY_TEXT = {
    "recoveryCommand": "touch /tmp/iw-pwned",
    "nextSteps": [
        # an id other than the stored one; its hex stays "f" * 32 for the check below
        f"{ORCA_PATH} agent launch --retry-launch "
        + orca_id_at(_PENDING_AT, 0).split("-")[0]
        + "-"
        + "f" * 32,
        "rm -rf /",
    ],
    "launchRequest": {"argv": [ORCA_PATH, "agent", "launch", "--prompt", "x"]},
}


@pytest.mark.parametrize(
    ("reply", "returncode", "reason"),
    [
        # a refusal: the reply names its own recovery commands
        (
            {
                "ok": False,
                "error": {"code": "operation_unknown", "message": "no such launch"},
                **_RECOVERY_TEXT,
            },
            1,
            "retry_refused",
        ),
        # a success of the stored id that carries the same bait
        (
            {"ok": True, "result": {"operationId": _OP}, **_RECOVERY_TEXT},
            0,
            "retry_launched",
        ),
    ],
    ids=["refusal", "success"],
)
def test_returned_recovery_text_is_never_run_or_split_into_a_command(
    tmp_path, tmp_state, gh_world, gate_open, reply, returncode, reason
):
    """FR-12: ``recoveryCommand``, ``nextSteps`` and ``launchRequest`` are only text.

    Would break if the replay (or ``retry_outcome_of``) ran or split any of that text:
    a second argv would reach ``orca.calls`` or ``world.runner.calls``, and the bait
    strings would appear in the flattened argv text.
    """
    world = gh_world()
    world.issue(9)
    _seed_unknown(tmp_state, world)
    worktree = world.config.worktree
    argv = tuple(launch.retry_argv(ORCA_PATH, worktree, _REPLAY_PROMPT, _OP))
    orca = FakeRunner(
        {argv: command_result(stdout=json.dumps(reply), returncode=returncode)}
    )
    deps = world.deps(tmp_path, tmp_state, launcher=OrcaLauncher(orca))
    res = cycle.run_cycle(deps, False)

    assert _audit_decisions(tmp_state) == [(9, reason)]
    assert orca.calls == [(argv, str(worktree))]  # the one stored-values argv, once
    assert orca.unexpected == [] and world.runner.unexpected == []
    flat = " ".join(" ".join(a) for a, _ in [*world.runner.calls, *orca.calls])
    assert "pwned" not in flat and "rm -rf" not in flat
    assert "f" * 32 not in flat and "echo" not in flat
    assert res.exit_code in (0, 7)


def test_the_replay_argv_holds_only_stored_values(
    tmp_path, tmp_state, gh_world, gate_open
):
    """The replay argv is the Orca path, the stored worktree, prompt and id, nothing else.

    Would break if the argv took the prompt from a rebuilt claim or from GitHub, the
    id from a reply, or added a flag: the exact list compared below would differ.
    """
    world = gh_world()
    world.issue(9)
    stored = _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[launch.RetryOutcome("launched", "ok")])
    cycle.run_cycle(world.deps(tmp_path, tmp_state, launcher=launcher), False)

    worktree = str(world.config.worktree)
    assert launcher.calls == []  # a replay, never a fresh launch
    assert launcher.retry_calls == [
        (ORCA_PATH, worktree, stored.launch_prompt, stored.operation_id, 120.0)
    ]
    assert launcher.retry_argvs == [
        [
            ORCA_PATH,
            "agent",
            "launch",
            "--agent",
            "claude",
            "--worktree",
            f"path:{worktree}",
            "--surface",
            "terminal",
            "--prompt",
            _REPLAY_PROMPT,
            "--retry-launch",
            _OP,
            "--json",
        ]
    ]
    assert stored.launch_prompt == _REPLAY_PROMPT and stored.operation_id == _OP


_METACHAR_IDS = [
    "; rm -rf / #",
    "$(touch /tmp/pwned)",
    "`id`",
    "1764662400009-" + "a" * 32 + "\n--json",
    "x --prompt /sc:issue --claim 1",
]


@pytest.mark.parametrize("hostile", _METACHAR_IDS, ids=lambda v: repr(v)[:24])
def test_a_shell_metacharacter_id_is_stopped_by_retry_due_and_by_the_store(
    tmp_path, tmp_state, gh_world, hostile
):
    """Two layers: ``retry_due`` refuses the id, and a saved store holding it will not load.

    Would break if ``retry_due`` stopped checking the id format (the first assertion)
    or the store stopped validating ``operation_id`` on load (the ``StoreError``).
    """
    world = gh_world()
    entry = replace(_seed_unknown(tmp_state, world), operation_id=hostile)
    assert record.retry_due(entry, world.clock.now()) == "retry_id_unusable"
    doc = tmp_state.load()
    tmp_state.save(replace(doc, entries={**doc.entries, 9: entry}))
    with pytest.raises(record.StoreError):
        tmp_state.load()


@pytest.mark.parametrize(
    "hostile",
    [
        # valid for the generic id pattern, so only ``retry_due`` stops these
        "x" * 128,
        "1764662400009-" + "a" * 31,  # one hex digit short
        "1764662400009-" + "a" * 33,  # one hex digit too many
        "176466240000-" + "a" * 32,  # twelve digits
        "1764662400009-" + "A" * 32,  # upper case
    ],
    ids=lambda v: repr(v)[:24],
)
def test_a_hostile_operation_id_never_reaches_a_command(
    tmp_path, tmp_state, gh_world, gate_open, hostile
):
    """``retry_due`` stops an id of the wrong format or length before any replay.

    Would break if ``retry_due`` stopped checking the id format: the entry would reach
    ``launcher.retry`` and ``retry_calls`` would not be empty.
    """
    world = gh_world()
    world.issue(9)
    stored = _seed_unknown(tmp_state, world, hostile)
    assert stored.operation_id == hostile
    assert record.retry_due(stored, world.clock.now()) == "retry_id_unusable"
    launcher = FakeLauncher(retry_outcomes=[launch.RetryOutcome("launched", "ok")])
    res = cycle.run_cycle(world.deps(tmp_path, tmp_state, launcher=launcher), False)

    assert launcher.retry_calls == [] and launcher.calls == []
    assert _audit_decisions(tmp_state) == [(9, "already_dispatched")]
    assert tmp_state.load().entries[9] == stored  # nothing spent, nothing written
    assert res.exit_code == 0
    for argv, _ in world.runner.calls:
        assert not any(hostile in a for a in argv), argv

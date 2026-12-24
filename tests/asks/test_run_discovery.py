"""Project Run discovery for ``superclaude asks relay`` (issue 1263).

A fresh, unbound session (a manual ``asks relay`` run; the ``ironclaude-ask-net`` automation that used
to be one is retired, issue 1399) passes no ``--run``. These tests
drive the real command with fakes for Orca, git, the terminal binding and the sweep, so no process
starts and no real Orca is touched.
"""

from __future__ import annotations

import json
import subprocess
from types import SimpleNamespace

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import relay
from superclaude.cli.sweep import ledger as run_ledger
from superclaude.cli.sweep import probes
from tests.asks.test_asks import an_ask, payload_of

PROJECT_RUN = "run_aaaaaaaaaaaa"
OTHER_RUN = "run_bbbbbbbbbbbb"
LOOKALIKE_RUN = "run_cccccccccccc"
SECOND_RUN = "run_eeeeeeeeeeee"
BOUND_RUN = "run_dddddddddddd"
ASK_ID = "ask1:S1:rec:u-1#0"  # the id `an_ask()` gives by default
ORIGIN_URL = "https://github.com/IronbellyOrg/IronClaude.git\n"  # the repository name is IronClaude
MATCH = {"id": PROJECT_RUN, "objective": "COORD-IronClaude: relay"}
UNAVAILABLE = (
    "Orca unavailable (boom); no Run binding could be established: pass --run <id>"
)
NO_RUN_BOUND = (
    "No Run is bound to this terminal.\n"  # what `run-current` prints when unbound
)


@pytest.fixture(autouse=True)
def isolated_run_ledger(tmp_path, monkeypatch):
    """Keep the Run ledger inside ``tmp_path`` for every test, the red run included (B1).

    ``--ledger`` moves only the ask ledger. A complete scan also calls ``record_scan`` on
    ``run_ledger.ledger_path(None)``, which reads this variable first and the state folder second.
    """
    monkeypatch.setenv(
        "SUPERCLAUDE_RUN_LEDGER", str(tmp_path / "run-state" / "run-ledger.json")
    )
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg-state"))


class Fakes:
    """Fakes for the terminal binding, Orca, git and the sweep; each records its calls.

    ``binding`` is "unbound" (the stand-in says no Run is bound), "bound" (it returns BOUND_RUN),
    "unreadable" (it says Orca could not answer) or "real" (the real ``probes.bind_run`` runs and
    ``run_current`` is what its ``run-current`` call gets back).
    """

    def __init__(
        self,
        tmp_path,
        monkeypatch,
        *,
        runs=(),
        binding="unbound",
        origin=ORIGIN_URL,
        git_returncode=0,
        git_error=None,
        list_reply=None,
        list_error=None,
        run_current=(0, NO_RUN_BOUND),
    ):
        self.tmp_path = tmp_path
        self.runs = list(runs)
        self.binding = binding
        self.origin = origin
        self.git_returncode = git_returncode
        self.git_error = git_error
        self.list_reply = list_reply
        self.list_error = list_error
        self.run_current = run_current
        self.orca_calls: list[list[str]] = []  # argv lists given to relay.orca_runner
        self.sweep_calls: list[
            str | None
        ] = []  # the Run id the sweep got, None when absent
        self.sweep_timeouts: list[float | None] = []  # the `timeout_s` the sweep got
        self.sent_to: list[str] = []  # the `--to` value of every accepted send
        self.bind_calls = 0
        if binding != "real":
            monkeypatch.setattr(probes, "bind_run", self.bind)
        monkeypatch.setattr(relay, "orca_runner", self.orca)
        monkeypatch.setattr(relay, "run_sweep", self.sweep)
        monkeypatch.setattr(subprocess, "run", self.process)

    @property
    def run_list_calls(self):
        return [c for c in self.orca_calls if c[:2] == ["orchestration", "run-list"]]

    def bind(self, budget):
        self.bind_calls += 1
        if self.binding == "bound":
            return BOUND_RUN
        if self.binding == "unreadable":
            raise probes.BindingError(UNAVAILABLE)
        raise probes.BindingError("no Run bound: pass --run <id>")

    def orca(self, args):
        self.orca_calls.append(list(args))
        if args[:2] == ["orchestration", "run-list"]:
            if self.list_error is not None:
                raise self.list_error
            if self.list_reply is not None:
                return self.list_reply
            return 0, json.dumps({"ok": True, "result": {"runs": self.runs}})
        if args[:2] == ["orchestration", "send"]:
            self.sent_to.append(args[args.index("--to") + 1])
            return 0, json.dumps({"ok": True, "result": {"id": "msg_1"}})
        pytest.fail(f"unexpected Orca call (the relay only reads): {args}")

    def process(self, argv, **kwargs):
        if argv[0] == "git":
            assert list(argv[-3:]) == ["remote", "get-url", "origin"], argv
            if self.git_error is not None:
                raise self.git_error
            return SimpleNamespace(
                returncode=self.git_returncode, stdout=self.origin, stderr=""
            )
        if self.binding == "real" and list(argv[-2:]) == [
            "orchestration",
            "run-current",
        ]:
            code, text = self.run_current
            return SimpleNamespace(returncode=code, stdout=text.encode(), stderr=b"")
        pytest.fail(f"unexpected process: {argv}")

    def sweep(self, run_id=None, timeout_s=None):
        """Echo the Run id it was given in the payload scope; the sweep binds the terminal itself."""
        self.sweep_calls.append(run_id)
        self.sweep_timeouts.append(timeout_s)
        payload = payload_of(self.tmp_path, [an_ask()])
        if run_id:
            payload["scope"]["runs"] = [run_id]
        elif self.binding == "bound":
            payload["scope"]["runs"] = [BOUND_RUN]
        else:
            payload["scope"]["runs"] = [PROJECT_RUN, OTHER_RUN]
        return payload, ""

    def assert_nothing_scanned_or_sent(self):
        assert self.sweep_calls == [] and self.sent_to == []


def invoke(tmp_path, mode, *extra):
    from superclaude.cli.main import main

    ask_ledger = tmp_path / "asks" / "ask-ledger.json"
    ask_ledger.parent.mkdir(parents=True, exist_ok=True)
    return CliRunner().invoke(
        main, ["asks", "relay", mode, "--ledger", str(ask_ledger), *extra]
    )


def failed_summary(result):
    """The JSON a failed `--send` prints; it is exit 1 with `scan` `failed` and nothing relayed."""
    summary = json.loads(result.output)
    assert result.exit_code == 1 and summary["scan"] == "failed"
    assert summary["relayed"] == [] and summary["failed"] == []
    assert summary["skipped"] == []
    return summary


# --- precedence: explicit --run, then the bound Run, then the project objective ----------------


def test_a_fresh_unbound_session_relays_to_the_one_project_run(tmp_path, monkeypatch):
    fakes = Fakes(
        tmp_path,
        monkeypatch,
        runs=[
            {"id": OTHER_RUN, "objective": "COORD-Other: relay"},
            MATCH,
            {"id": LOOKALIKE_RUN, "objective": "COORD-IronClaude-tools: relay"},
        ],
    )
    result = invoke(tmp_path, "--send")
    summary = json.loads(result.output)
    assert fakes.sweep_calls == [PROJECT_RUN]  # the matching id reaches the sweep
    assert fakes.sent_to == [f"run:{PROJECT_RUN}"]  # and the send goes to that same Run
    assert summary["relayed"] == [ASK_ID] and summary["failed"] == []
    assert result.exit_code == 0
    assert (
        fakes.bind_calls == 1
    )  # the binding was asked first, then the project lookup ran
    # The relay only reads: the one Orca call besides the send is `run-list`.
    assert [c[:2] for c in fakes.orca_calls] == [
        ["orchestration", "run-list"],
        ["orchestration", "send"],
    ]
    # The scan's Run-ledger lock landed under tmp_path, so nothing reached the real state folder.
    assert (tmp_path / "run-state").is_dir()


@pytest.mark.parametrize("binding", ["bound", "unbound", "unreadable"])
def test_an_explicit_run_makes_no_binding_or_run_list_call(
    tmp_path, monkeypatch, binding
):
    fakes = Fakes(
        tmp_path,
        monkeypatch,
        binding=binding,
        runs=[{"id": OTHER_RUN, "objective": "COORD-IronClaude: relay"}],
    )
    result = invoke(tmp_path, "--send", "--run", PROJECT_RUN)
    assert fakes.sweep_calls == [
        PROJECT_RUN
    ]  # the explicit id, not the matching objective
    assert fakes.bind_calls == 0
    assert fakes.run_list_calls == []
    assert fakes.sent_to == [f"run:{PROJECT_RUN}"]
    assert result.exit_code == 0


def test_a_bound_run_wins_over_a_matching_objective(tmp_path, monkeypatch):
    fakes = Fakes(tmp_path, monkeypatch, binding="bound", runs=[MATCH])
    result = invoke(tmp_path, "--send")
    assert fakes.sweep_calls == [None]  # the sweep binds the terminal's Run, as before
    assert fakes.bind_calls == 1
    assert fakes.run_list_calls == []
    assert fakes.sent_to == [f"run:{BOUND_RUN}"]
    assert result.exit_code == 0


# --- zero, several or foreign matches: nothing is scanned or sent -----------------------------


NO_MATCH = "no Run has an objective starting with COORD-IronClaude"


@pytest.mark.parametrize(
    ("runs", "expected"),
    [
        (
            [{"id": OTHER_RUN, "objective": "COORD-Other: x"}],
            NO_MATCH,
        ),  # another project
        (
            [{"id": LOOKALIKE_RUN, "objective": "COORD-IronClaude-tools: x"}],
            NO_MATCH,
        ),  # a longer name
        ([{"id": OTHER_RUN}, {"id": LOOKALIKE_RUN, "objective": None}], NO_MATCH),
        ([], NO_MATCH),
        (
            [MATCH, {"id": SECOND_RUN, "objective": "COORD-IronClaude (second)"}],
            f"2 Runs have an objective starting with COORD-IronClaude ({PROJECT_RUN}, {SECOND_RUN})",
        ),
    ],
    ids=["other-project", "lookalike", "no-objective", "empty-list", "two-matches"],
)
def test_a_missing_or_ambiguous_project_run_sends_nothing(
    tmp_path, monkeypatch, runs, expected
):
    fakes = Fakes(tmp_path, monkeypatch, runs=runs)
    result = invoke(tmp_path, "--send")
    reason = failed_summary(result)["reason"]
    assert expected in reason and "--run" in reason
    assert "no single Run to send to" not in reason
    fakes.assert_nothing_scanned_or_sent()


# --- unreadable answers and origins: nothing is scanned or sent -------------------------------


@pytest.mark.parametrize(
    "setup",
    [
        {"runs": [{"id": "run_x", "objective": "COORD-IronClaude: x"}]},  # a bad id
        {"runs": [{"id": OTHER_RUN, "objective": 5}]},  # a bad objective
        {"runs": ["not a row", MATCH]},  # a row that is not an object
        {"list_reply": (0, "nope")},  # not JSON
        {"list_reply": (0, json.dumps({"ok": False}))},
        {"list_reply": (1, "")},  # a non-zero exit
        {"list_error": subprocess.TimeoutExpired("orca", 30)},
        {"list_error": FileNotFoundError("orca")},  # no Orca program
        {"git_returncode": 128, "origin": ""},  # an unreadable origin
        {"origin": "ssh://example.org/x/y\n"},  # not a GitHub URL
        {"git_error": subprocess.TimeoutExpired("git", 10)},
    ],
    ids=[
        "bad-id",
        "bad-objective",
        "not-a-row",
        "not-json",
        "ok-false",
        "exit-1",
        "timeout",
        "no-orca-program",
        "origin-unreadable",
        "origin-not-github",
        "git-timeout",
    ],
)
def test_an_unreadable_answer_sends_nothing_and_check_fails_open(
    tmp_path, monkeypatch, setup
):
    fakes = Fakes(tmp_path, monkeypatch, **setup)
    sent = invoke(tmp_path, "--send")
    reason = failed_summary(sent)["reason"]
    assert "--run" in reason
    fakes.assert_nothing_scanned_or_sent()
    checked = invoke(tmp_path, "--check")
    assert checked.exit_code == 0  # fail open: an error is never "nothing to relay"
    assert reason in checked.output
    fakes.assert_nothing_scanned_or_sent()  # and the sweep was not taken for an empty scan


# --- the host list holds Orca's legacy row, whose id is not a Run id --------------------------


def orca_row(run_id, objective, *, legacy=0):
    """One row as a real `orca orchestration run-list --json` prints it (keys seen on the host)."""
    return {
        "id": run_id,
        "objective": objective,
        "coordinator_handle": None
        if legacy
        else "term_00000000-0000-0000-0000-000000000000",
        "consumer_generation": 0 if legacy else 5,
        "legacy": legacy,
        "created_at": "2026-11-30T18:52:08Z",
        "updated_at": "2026-12-10T00:03:06Z",
    }


LEGACY_ROW = orca_row(
    run_ledger.LEGACY_RUN_ID, "Legacy orchestration state (inspect only)", legacy=1
)


@pytest.mark.parametrize(
    ("runs", "kind", "run_id"),
    [
        (
            [LEGACY_ROW, orca_row(PROJECT_RUN, "COORD-IronClaude: relay")],
            "found",
            PROJECT_RUN,
        ),
        ([LEGACY_ROW, orca_row(OTHER_RUN, "COORD-Other: relay")], "missing", None),
        (
            [
                LEGACY_ROW,
                orca_row(PROJECT_RUN, "COORD-IronClaude: relay"),
                orca_row(SECOND_RUN, "COORD-IronClaude: second"),
            ],
            "ambiguous",
            None,
        ),
        (
            [orca_row(run_ledger.LEGACY_RUN_ID, "COORD-IronClaude: relay", legacy=1)],
            "unreadable",
            None,
        ),
    ],
    ids=[
        "legacy-and-one-match",
        "legacy-and-no-match",
        "legacy-and-two-matches",
        "matching-bad-id",
    ],
)
def test_the_legacy_row_is_skipped_unless_it_names_the_project(
    tmp_path, monkeypatch, runs, kind, run_id
):
    fakes = Fakes(tmp_path, monkeypatch, runs=runs)
    found = relay.discover_project_run()
    assert (found.kind, found.run_id) == (kind, run_id)
    assert kind == "found" or "--run" in found.message
    assert [c[:2] for c in fakes.orca_calls] == [["orchestration", "run-list"]]


def test_a_fresh_session_relays_past_the_legacy_row(tmp_path, monkeypatch):
    fakes = Fakes(
        tmp_path,
        monkeypatch,
        runs=[LEGACY_ROW, orca_row(PROJECT_RUN, "COORD-IronClaude: relay")],
    )
    result = invoke(tmp_path, "--send")
    assert result.exit_code == 0
    assert fakes.sweep_calls == [PROJECT_RUN] and fakes.sent_to == [
        f"run:{PROJECT_RUN}"
    ]


# --- --check keeps its fail-open exit code ----------------------------------------------------


@pytest.mark.parametrize(
    "runs",
    [[], [MATCH, {"id": SECOND_RUN, "objective": "COORD-IronClaude: second"}]],
    ids=["missing", "ambiguous"],
)
def test_check_exits_0_when_the_project_run_is_missing_or_ambiguous(
    tmp_path, monkeypatch, runs
):
    fakes = Fakes(tmp_path, monkeypatch, runs=runs)
    result = invoke(tmp_path, "--check")
    assert result.exit_code == 0 and "--run" in result.output
    fakes.assert_nothing_scanned_or_sent()


def test_check_scans_the_one_project_run(tmp_path, monkeypatch):
    fakes = Fakes(tmp_path, monkeypatch, runs=[MATCH])
    result = invoke(tmp_path, "--check")
    assert result.exit_code == 0  # an ask is pending: run the relay agent
    assert fakes.sweep_calls == [PROJECT_RUN] and fakes.sent_to == []


# --- a binding that cannot be read never falls into the project lookup (B2) -------------------


def test_an_unreadable_binding_sends_nothing_and_skips_the_lookup(
    tmp_path, monkeypatch
):
    fakes = Fakes(tmp_path, monkeypatch, binding="unreadable", runs=[MATCH])
    sent = invoke(tmp_path, "--send")
    assert "Orca unavailable" in failed_summary(sent)["reason"]
    checked = invoke(tmp_path, "--check")
    assert checked.exit_code == 0 and "Orca unavailable" in checked.output
    assert fakes.run_list_calls == []  # the project Run was never looked up
    fakes.assert_nothing_scanned_or_sent()


def test_the_real_no_binding_answer_reaches_the_project_lookup(tmp_path, monkeypatch):
    """Pins the wording: the real `bind_run` message must still start `no Run bound`."""
    fakes = Fakes(tmp_path, monkeypatch, binding="real", runs=[MATCH])
    result = invoke(tmp_path, "--send")
    assert result.exit_code == 0
    assert fakes.sweep_calls == [PROJECT_RUN] and len(fakes.run_list_calls) == 1


def test_a_failed_real_binding_call_stops_before_the_project_lookup(
    tmp_path, monkeypatch
):
    fakes = Fakes(
        tmp_path, monkeypatch, binding="real", runs=[MATCH], run_current=(1, "")
    )
    result = invoke(tmp_path, "--send")
    assert "Orca unavailable" in failed_summary(result)["reason"]
    assert fakes.run_list_calls == []
    fakes.assert_nothing_scanned_or_sent()


def test_a_refused_run_current_argv_fails_open_in_check_and_fails_the_send(
    tmp_path, monkeypatch
):
    """Issue 1324 item (b): a ValueError from the probe allowlist is not an exit-1 crash."""
    monkeypatch.setattr(
        probes,
        "ALLOWED_ORCA",
        tuple(
            t
            for t in probes.ALLOWED_ORCA
            if tuple(t) != ("orchestration", "run-current")
        ),
    )
    fakes = Fakes(tmp_path, monkeypatch, binding="real", runs=[MATCH])
    checked = invoke(tmp_path, "--check")
    assert checked.exit_code == 0 and "Orca unavailable" in checked.output
    sent = invoke(tmp_path, "--send")
    assert "Orca unavailable" in failed_summary(sent)["reason"]
    assert fakes.run_list_calls == []  # the project Run was never looked up
    fakes.assert_nothing_scanned_or_sent()


# --- the whole `--check` must fit the automation's precheck limit (review finding, PR 1274) ----


def test_check_gives_the_sweep_only_what_is_left_of_the_precheck_budget(
    tmp_path, monkeypatch
):
    from superclaude.cli.asks import commands, net

    ticks = iter([1000.0, 1050.0])  # the Run lookup took 50 s of the precheck
    monkeypatch.setattr(commands, "_monotonic", lambda: next(ticks))
    fakes = Fakes(tmp_path, monkeypatch, runs=[MATCH])
    assert invoke(tmp_path, "--check").exit_code == 0
    (timeout,) = fakes.sweep_timeouts
    assert timeout == commands.CHECK_BUDGET_S - 50
    # what is left after the lookup and the sweep covers the two ledger lock waits after the sweep
    # and the start-up the automation counts before the command's own clock starts (item e)
    assert (
        commands.STARTUP_ALLOWANCE_S + 50 + timeout
        <= net.PRECHECK_TIMEOUT_S - 2 * run_ledger.LOCK_TIMEOUT_SECONDS
    )


def test_check_never_gives_the_sweep_more_than_its_own_cap(tmp_path, monkeypatch):
    from superclaude.cli.asks import commands

    ticks = iter([1000.0, 1000.0])  # an explicit --run resolves at once
    monkeypatch.setattr(commands, "_monotonic", lambda: next(ticks))
    fakes = Fakes(tmp_path, monkeypatch, runs=[MATCH])
    assert invoke(tmp_path, "--check", "--run", PROJECT_RUN).exit_code == 0
    assert fakes.sweep_timeouts == [min(relay.SWEEP_TIMEOUT_S, commands.CHECK_BUDGET_S)]


def test_send_keeps_the_default_sweep_limit(tmp_path, monkeypatch):
    fakes = Fakes(tmp_path, monkeypatch, runs=[MATCH])
    assert invoke(tmp_path, "--send").exit_code == 0
    assert fakes.sweep_timeouts == [
        None
    ]  # no limit is passed: run_sweep's default applies


def test_the_worst_case_lookup_leaves_the_sweep_a_usable_budget():
    """Guards the constants: slower steps or a smaller limit must show up here, not in production."""
    from superclaude.cli.asks import commands, net

    per_call = probes.Budget().per_call_s  # `bind_run`'s one `run-current` call
    worst_lookup = per_call + relay.ORIGIN_TIMEOUT_S + run_ledger.ORCA_TIMEOUT_SECONDS
    # further pages of the Run list start only inside this window (issue 1735)
    worst_lookup += relay.RUN_PAGES_WINDOW_S
    # After the sweep `check` can wait on the ask-ledger lock and then on the run-ledger lock.
    post_sweep = 2 * run_ledger.LOCK_TIMEOUT_SECONDS
    assert (
        commands.STARTUP_ALLOWANCE_S + commands.CHECK_BUDGET_S
        <= net.PRECHECK_TIMEOUT_S - post_sweep
    )
    assert commands.CHECK_BUDGET_S - worst_lookup >= commands.MIN_SWEEP_S


# --- the two pure parts the change watcher shares (issue 1347) ---------------------------------


def reply(runs, ok=True):
    return json.dumps({"ok": ok, "result": {"runs": runs}})


@pytest.mark.parametrize(
    ("stdout", "name"),
    [
        ("https://github.com/IronbellyOrg/IronClaude.git\n", "IronClaude"),
        ("git@github.com:IronbellyOrg/IronClaude.git\n", "IronClaude"),
        ("https://github.com/IronbellyOrg/IronClaude\n", "IronClaude"),
    ],
)
def test_repo_name_from_origin_reads_the_name_of_a_github_url(stdout, name):
    assert relay.repo_name_from_origin(stdout) == (name, "")


@pytest.mark.parametrize(
    "stdout", ["", "\n", "/srv/git/IronClaude.git\n", "https://example.com/a/b.git\n"]
)
def test_repo_name_from_origin_refuses_a_url_that_is_not_github(stdout):
    assert relay.repo_name_from_origin(stdout) == (
        None,
        "the origin remote is not a GitHub URL",
    )


def test_project_run_from_rows_finds_the_one_match():
    out = [{"id": OTHER_RUN, "objective": "COORD-Other: x"}, MATCH]
    found = relay.project_run_from_rows(out, "IronClaude")
    assert (found.kind, found.run_id, found.message) == ("found", PROJECT_RUN, "")


def test_project_run_from_rows_with_no_match_is_missing_and_names_run():
    found = relay.project_run_from_rows(
        ([{"id": OTHER_RUN, "objective": "COORD-Other"}]), "IronClaude"
    )
    assert found.kind == "missing" and "--run" in found.message
    assert "COORD-IronClaude" in found.message


def test_project_run_from_rows_with_two_matches_is_ambiguous():
    second = {"id": SECOND_RUN, "objective": "COORD-IronClaude"}
    found = relay.project_run_from_rows(([MATCH, second]), "IronClaude")
    assert found.kind == "ambiguous" and "--run" in found.message
    assert PROJECT_RUN in found.message and SECOND_RUN in found.message


def test_project_run_from_rows_does_not_match_a_longer_project_name():
    lookalike = {"id": LOOKALIKE_RUN, "objective": "COORD-IronClaude-tools: relay"}
    assert relay.project_run_from_rows(([lookalike]), "IronClaude").kind == "missing"
    assert (
        relay.project_run_from_rows(([MATCH, lookalike]), "IronClaude").run_id
        == PROJECT_RUN
    )


def test_project_run_from_rows_ignores_another_projects_coordinator_run():
    other = {"id": OTHER_RUN, "objective": "COORD-IronOrca: relay"}
    assert relay.project_run_from_rows(([other]), "IronClaude").kind == "missing"


def test_project_run_from_rows_skips_the_legacy_row_and_a_row_without_objective():
    rows = [
        {"id": "run_legacy_local", "objective": "legacy"},
        {"id": OTHER_RUN},
        {"id": SECOND_RUN, "objective": None},
        MATCH,
    ]
    assert relay.project_run_from_rows((rows), "IronClaude").run_id == PROJECT_RUN


@pytest.mark.parametrize(
    ("rows", "text"),
    [
        (["not a dict"], "malformed Run row"),
        ([{"id": PROJECT_RUN, "objective": 5}], "malformed Run row"),
        ([{"id": "bad", "objective": "COORD-IronClaude"}], "malformed id"),
    ],
)
def test_project_run_from_rows_failures_are_unreadable_and_name_run(rows, text):
    found = relay.project_run_from_rows(rows, "IronClaude")
    assert found.kind == "unreadable" and found.run_id is None
    assert text in found.message and "--run" in found.message


# --- the Run list comes in pages (issue 1735) -------------------------------------------------

OTHERS = [{"id": OTHER_RUN, "objective": "COORD-Other: relay"}]


def paged(fakes, monkeypatch, second):
    """Page one holds only another project's Run and a cursor; ``second`` answers page two."""

    def orca(args):
        if args[:2] != ["orchestration", "run-list"]:
            return fakes.orca(args)
        fakes.orca_calls.append(list(args))
        if "--cursor" in args:
            return second
        body = {"ok": True, "result": {"runs": OTHERS, "nextCursor": "c1"}}
        return 0, json.dumps(body)

    monkeypatch.setattr(relay, "orca_runner", orca)


def page_two(*runs):
    return 0, json.dumps({"ok": True, "result": {"runs": list(runs)}})


def test_a_project_run_on_the_second_page_gets_the_ask(tmp_path, monkeypatch):
    fakes = Fakes(tmp_path, monkeypatch)
    paged(fakes, monkeypatch, page_two(MATCH))
    result = invoke(tmp_path, "--send")
    assert result.exit_code == 0 and fakes.sent_to == [f"run:{PROJECT_RUN}"]
    assert fakes.run_list_calls[1][-2:] == ["--cursor", "c1"]


@pytest.mark.parametrize("second", [(1, ""), (0, "not json")])
def test_a_second_page_that_cannot_be_read_is_unreadable_never_missing(
    tmp_path, monkeypatch, second
):
    fakes = Fakes(tmp_path, monkeypatch)
    paged(fakes, monkeypatch, second)
    assert relay.discover_project_run().kind == "unreadable"


def test_two_project_runs_on_different_pages_are_ambiguous(tmp_path, monkeypatch):
    fakes = Fakes(tmp_path, monkeypatch)
    other = {"id": SECOND_RUN, "objective": "COORD-IronClaude: second"}

    def orca(args):
        fakes.orca_calls.append(list(args))
        if "--cursor" in args:
            return page_two(other)
        return 0, json.dumps(
            {"ok": True, "result": {"runs": [MATCH], "nextCursor": "c1"}}
        )

    monkeypatch.setattr(relay, "orca_runner", orca)
    found = relay.discover_project_run()
    assert found.kind == "ambiguous" and SECOND_RUN in found.message


def test_a_slow_first_page_starts_no_second_call(tmp_path, monkeypatch):
    fakes = Fakes(tmp_path, monkeypatch)
    paged(fakes, monkeypatch, page_two(MATCH))
    ticks = iter([1000.0, 1000.0 + relay.RUN_PAGES_WINDOW_S])
    monkeypatch.setattr(relay, "time", SimpleNamespace(monotonic=lambda: next(ticks)))
    found = relay.discover_project_run()
    assert found.kind == "unreadable" and "--run" in found.message
    assert len(fakes.run_list_calls) == 1

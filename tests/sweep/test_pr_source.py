"""The open pull request source of the sweep (issue 1347, stage 2, Task 11).

No test starts a real gh process against GitHub. The unit tests replace ``subprocess.run`` and
``probes._git`` with recording fakes; the two ``integration`` tests at the end run a fake ``gh``
shell script that they put first on ``PATH`` and a real ``git`` in a temporary folder.
"""

from __future__ import annotations

import json
import stat
import subprocess
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

from superclaude.cli.coord_watch import observation
from superclaude.cli.coord_watch.changes import DetectorState, detect
from superclaude.cli.engine.allowlist import PR_LIST_LIMIT, ArgvRejected
from superclaude.cli.engine.contract import ModuleContext
from superclaude.cli.sweep import module as sweep_module
from superclaude.cli.sweep import pr_source, probes, report
from superclaude.cli.sweep.models import (
    PR_ROW_CLASS,
    PullRequest,
    SourceCoverage,
    SweepInput,
)

FORK = "https://github.com/IronbellyOrg/IronClaude"
T0 = datetime(2026, 12, 22, 10, 0, 0, tzinfo=timezone.utc)
RUN = "run_aaaaaaaaaaaa"


def stamp(seconds: int) -> str:
    return (T0 + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")


def config(url: str) -> bytes:
    """The ``git config --show-origin --list -z`` bytes of a checkout whose origin is ``url``."""
    return f"file:.git/config\0remote.origin.url\n{url}\0".encode()


def listing(*numbers: int) -> str:
    return json.dumps(
        [
            {
                "number": n,
                "title": f"title {n}",
                "headRefName": f"branch-{n}",
                "isDraft": False,
            }
            for n in numbers
        ]
    )


class FakeGh:
    """A recording stand-in for ``subprocess.run`` (the one process start of the gh read)."""

    def __init__(self) -> None:
        self.runs: list[dict] = []
        self.stdout = "[]"
        self.stderr = ""
        self.code = 0
        self.sleep = 0.0  # how long the fake gh "takes"; longer than the timeout raises

    def __call__(self, argv, **kw):
        self.runs.append({"argv": list(argv), **kw})
        if self.sleep > kw["timeout"]:
            raise subprocess.TimeoutExpired(argv, kw["timeout"])
        return subprocess.CompletedProcess(
            argv, self.code, self.stdout.encode(), self.stderr.encode()
        )


@pytest.fixture
def gh(monkeypatch, patch_git) -> FakeGh:
    fake = FakeGh()
    monkeypatch.setattr(probes.subprocess, "run", fake)
    return fake


@pytest.fixture
def root(tmp_path, patch_git) -> Path:
    folder = tmp_path / "checkout"
    folder.mkdir()
    patch_git.respond_inspect(folder, "config", config(FORK))
    return folder


def read(folder: Path, budget: probes.Budget | None = None):
    return pr_source.read(folder, budget or probes.Budget())


# --- the command and its guard -----------------------------------------------------------------


@pytest.mark.parametrize(
    "repo", ["x", "a/b/c", "-x/y", "https://github.com/a/b", "a/b c", ""]
)
def test_a_rejected_command_starts_no_process(gh, repo):
    with pytest.raises(ArgvRejected):
        probes.gh_pr_list(repo, 5.0)

    assert gh.runs == []


def test_a_command_outside_the_template_starts_no_process_through_the_source(
    gh, root, monkeypatch
):
    monkeypatch.setattr(
        probes, "gh_pr_list_argv", lambda repo: ["gh", "pr", "merge", "1"]
    )

    pulls, source = read(root)

    assert pulls == () and gh.runs == []
    assert source.unscanned is not None and "not allowed" in source.unscanned


def test_the_one_allowed_command_is_started_with_the_limit_and_a_deadline(gh, root):
    gh.stdout = listing(1)

    read(root)

    assert len(gh.runs) == 1
    run = gh.runs[0]
    assert run["argv"] == [
        *("gh", "pr", "list", "--repo", "ironbellyorg/ironclaude", "--state", "open"),
        *("--json", "number,title,headRefName,isDraft", "--limit", str(PR_LIST_LIMIT)),
    ]
    assert run["timeout"] == 10.0 and run["check"] is False


# --- what the source reports --------------------------------------------------------------------


def test_a_complete_read_gives_sorted_rows_and_a_read_source(gh, root):
    gh.stdout = listing(7, 2, 5)

    pulls, source = read(root)

    assert [p.number for p in pulls] == [2, 5, 7]
    assert pulls[0] == PullRequest(2, "title 2", "branch-2", False)
    assert source == SourceCoverage(pr_source.SOURCE_NAME, "read", None, None)


def test_the_source_name_is_the_one_the_watcher_looks_for():
    assert pr_source.SOURCE_NAME == observation.PR_SOURCE


def test_an_exact_limit_result_is_unscanned(gh, root):
    gh.stdout = listing(*range(1, PR_LIST_LIMIT + 1))

    pulls, source = read(root)

    assert pulls == ()
    assert source.coverage == "unscanned" and "limit" in source.unscanned


def test_one_row_under_the_limit_is_a_complete_read(gh, root):
    gh.stdout = listing(*range(1, PR_LIST_LIMIT))

    pulls, source = read(root)

    assert len(pulls) == PR_LIST_LIMIT - 1 and source.unscanned is None


@pytest.mark.parametrize(
    "stdout, code, stderr, expected",
    [
        ("", 1, "HTTP 401: Bad credentials", "gh exited 1: HTTP 401"),
        ("", 1, "API rate limit exceeded", "gh exited 1: API rate limit"),
        ("not json", 0, "", "malformed"),
        ('{"number": 1}', 0, "", "malformed"),
        ('[{"number": 1}]', 0, "", "malformed"),
        (
            '[{"number": true, "title": "t", "headRefName": "b", "isDraft": false}]',
            0,
            "",
            "malformed",
        ),
        (
            listing(1)[:-1] + "," + listing(1)[1:],
            0,
            "",
            "malformed",
        ),  # a repeated number
    ],
)
def test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason(
    gh, root, stdout, code, stderr, expected
):
    gh.stdout, gh.code, gh.stderr = stdout, code, stderr

    pulls, source = read(root)

    assert pulls == () and source.coverage == "unscanned"
    assert expected in source.unscanned


def test_gh_missing_from_the_machine_is_an_unscanned_source(gh, root, monkeypatch):
    def missing(argv, **kw):
        raise FileNotFoundError("gh")

    monkeypatch.setattr(probes.subprocess, "run", missing)

    pulls, source = read(root)

    assert pulls == () and "could not start gh" in source.unscanned


# --- the repository -----------------------------------------------------------------------------


def test_a_fork_origin_gives_a_scanned_source_for_the_lower_cased_name(gh, root):
    gh.stdout = listing(1)

    _, source = read(root)

    assert source.unscanned is None
    assert gh.runs[0]["argv"][4] == "ironbellyorg/ironclaude"


@pytest.mark.parametrize(
    "url",
    [
        "https://github.com/IronbellyOrg/IronClaude.git",
        "git@github.com:IronbellyOrg/IronClaude.git",
        "https://user@github.com/ironbellyorg/ironclaude/",
    ],
)
def test_the_other_github_forms_of_the_same_repository_are_scanned(
    gh, root, patch_git, url
):
    patch_git.respond_inspect(root, "config", config(url))

    _, source = read(root)

    assert source.unscanned is None and len(gh.runs) == 1


@pytest.mark.parametrize(
    "url",
    [
        "https://github.com/SuperClaude-Org/SuperClaude_Framework",
        "https://github.com/IronbellyOrg/IronClaude-other",
        "https://example.com/IronbellyOrg/IronClaude",
        "/srv/git/ironclaude.git",
        "",
    ],
)
def test_any_other_origin_is_unscanned_and_queries_nothing(gh, root, patch_git, url):
    patch_git.respond_inspect(root, "config", config(url))

    pulls, source = read(root)

    assert pulls == () and source.coverage == "unscanned" and source.unscanned
    assert gh.runs == []


def test_an_origin_that_cannot_be_read_is_unscanned_and_queries_nothing(
    gh, root, patch_git
):
    patch_git.respond_inspect(root, "config", probes.GitCallFailed("git exited 128"))

    pulls, source = read(root)

    assert pulls == () and "origin" in source.unscanned and gh.runs == []


def test_the_origin_is_read_through_the_allowed_config_read_only(gh, root, patch_git):
    gh.stdout = listing(1)

    read(root)

    assert [c["args"] for c in patch_git.precheck_calls] == [
        ("config", "--show-origin", "--list", "-z")
    ]
    assert patch_git.calls == []
    assert len(probes.ALLOWED_GIT) == 4


# --- the budget ---------------------------------------------------------------------------------


class Clock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


def test_a_slow_gh_ends_at_its_own_deadline_and_the_sweep_budget_survives(gh, root):
    gh.sleep = 3600.0
    clock = Clock()
    budget = probes.Budget(total_s=90.0, per_call_s=2.0, clock=clock)

    pulls, source = read(root, budget)

    assert gh.runs[0]["timeout"] == 2.0  # taken from the sweep budget, not a gh default
    assert pulls == () and source.unscanned == "timeout after 2 s"
    assert not budget.spent()  # the rest of the sweep still has its time


def test_a_spent_budget_starts_no_process(gh, root, patch_git):
    clock = Clock()
    budget = probes.Budget(total_s=10.0, clock=clock)
    clock.now = 9.5

    pulls, source = read(root, budget)

    assert pulls == ()
    assert "time budget reached" in source.unscanned
    assert gh.runs == [] and patch_git.precheck_calls == []


def test_a_timeout_that_the_budget_cut_is_reported_as_the_budget(gh, root):
    gh.sleep = 3600.0
    clock = Clock()
    budget = probes.Budget(total_s=10.0, per_call_s=10.0, clock=clock)
    clock.now = 5.0  # 5 s left: less than the 10 s per call, so the deadline is cut

    _, source = read(root, budget)

    assert gh.runs[0]["timeout"] == 5.0
    assert "time budget reached" in source.unscanned


# --- rows in the JSON and the watcher ------------------------------------------------------------


def test_a_pull_request_row_keeps_the_fixed_class_and_never_carries_a_decision():
    row = report.pull_request_row(PullRequest(12, "A | title", "a/b", True))

    assert row["row_id"] == "pr:12" and row["class"] == PR_ROW_CLASS
    assert row["waiting_kind"] is None and row["policy"] is None
    assert row["person_started"] is None and row["notes"] == []
    assert "\\|" in row["evidence"]  # the title is untrusted text and is sanitized


def payload(folder: Path, seconds: int, pulls, source: SourceCoverage) -> dict:
    return {
        "schema_version": 1,
        "observed_at": stamp(seconds),
        "window": "6h",
        "scope": {"root": str(folder), "runs": []},
        "rows": [report.pull_request_row(p) for p in pulls],
        "sources": [
            {
                "name": source.name,
                "coverage": source.coverage,
                "age_seconds": None,
                "unscanned": source.unscanned,
            }
        ],
    }


def tick(state: DetectorState, folder: Path, seconds: int, pulls, source):
    seen = observation.observe(payload(folder, seconds, pulls, source), folder)
    assert isinstance(seen, observation.Observation)
    return detect(seen, state, stamp(seconds))


def read_numbers(gh, folder, *numbers: int):
    gh.stdout = listing(*numbers)
    return read(folder)


def kinds(result):
    return [(c["kind"], c["row_id"]) for c in result.changes]


def test_reordered_rows_are_not_a_change(gh, root):
    first = read_numbers(gh, root, 11, 4, 9)
    state = tick(DetectorState(), root, 0, *first).state()
    second = read_numbers(gh, root, 9, 11, 4)

    again = tick(state, root, 300, *second)

    assert second == first  # the source hands the rows on in one order
    assert again.changes == () and again.candidates == {}


def test_a_new_pull_request_after_the_seed_is_pr_new(gh, root):
    state = tick(DetectorState(), root, 0, *read_numbers(gh, root, 1)).state()

    result = tick(state, root, 300, *read_numbers(gh, root, 1, 2))

    assert kinds(result) == [("pr_new", "pr:2")]


def test_a_row_missing_after_a_complete_read_is_dropped_without_a_change(gh, root):
    # owner ruling of 2026-12-22: the merged pull request check moved to issue 1593, so a pull request that
    # leaves the open list (closed or merged) is not announced; its record is just dropped
    state = tick(DetectorState(), root, 0, *read_numbers(gh, root, 1, 2)).state()
    first = tick(state, root, 300, *read_numbers(gh, root, 1))
    assert first.changes == () and "gone:pr:2" not in first.candidates
    assert "pr:2" not in first.snapshot

    second = tick(first.state(), root, 600, *read_numbers(gh, root, 1))

    assert second.changes == ()


def test_a_partial_or_failed_read_never_makes_a_pull_request_gone(gh, root):
    state = tick(DetectorState(), root, 0, *read_numbers(gh, root, 1, 2)).state()
    gh.stdout = listing(*range(100, 100 + PR_LIST_LIMIT))  # exactly the limit
    at_limit = read(root)
    gh.code, gh.stdout, gh.stderr = 1, "", "boom"
    failed = read(root)

    for seconds, (pulls, source) in ((300, at_limit), (600, failed), (900, failed)):
        assert source.coverage == "unscanned"
        step = tick(state, root, seconds, pulls, source)
        assert step.changes == () and "gone:pr:1" not in step.candidates
        assert (
            "pr:1" in step.snapshot
        )  # a source that is not scanned complete removes no row
        state = step.state()
    assert "pr:1" in state.baseline and "pr:2" in state.baseline


def test_a_wrong_repository_adds_no_rows_and_never_makes_a_row_gone(
    gh, root, patch_git
):
    state = tick(DetectorState(), root, 0, *read_numbers(gh, root, 1)).state()
    patch_git.respond_inspect(root, "config", config("https://github.com/other/repo"))
    pulls, source = read(root)

    result = tick(state, root, 300, pulls, source)
    result = tick(result.state(), root, 600, pulls, source)

    assert result.changes == () and "pr:1" in result.baseline


def test_a_first_seed_is_not_blocked_by_a_failing_pull_request_source(gh, root):
    gh.code, gh.stderr = 1, "HTTP 502"
    pulls, source = read(root)

    result = tick(DetectorState(), root, 0, pulls, source)

    assert result.seeded is True and result.sources == {"workers": stamp(0)}


# --- the module ---------------------------------------------------------------------------------


def collected(now: datetime) -> SweepInput:
    return SweepInput(
        orca_rows=(),
        contracts=(),
        transcripts=(),
        tab_map=(),
        worktrees=(),
        sources=(SourceCoverage("ccsession orca-tabs", "read", None, None),),
        orca_available=True,
        orca_binary="orca-ide",
        orca_version=None,
        truncated=False,
        collected_start=now,
        collected_end=now,
    )


@pytest.fixture
def module_world(gh, sweep_root, patch_git, monkeypatch, fixed_now):
    patch_git.respond_inspect(sweep_root.root, "config", config(FORK))
    monkeypatch.setattr(
        probes, "collect", lambda ctx, runs, folder, budget: collected(ctx.now)
    )
    mod = sweep_module.SweepModule()
    ctx = ModuleContext(
        now=fixed_now,
        deadline=0.0,
        root=sweep_root.root.resolve(),
        state_dir=sweep_root.root / ".dev" / "state-unused",
        params={"runs": (RUN,)},
    )
    return SimpleNamespace(mod=mod, ctx=ctx)


def run_module(world):
    gathered = world.mod.gather(world.ctx)
    return gathered, world.mod.output(
        world.mod.process(world.mod.ingest(gathered, world.ctx), world.ctx),
        world.ctx,
    )


def test_the_sweep_module_adds_the_source_and_the_rows_to_its_payload(module_world, gh):
    gh.stdout = listing(4, 9)

    gathered, out = run_module(module_world)

    assert [p.number for p in gathered.collected.pull_requests] == [4, 9]
    sweep = out.payload["sweep"]
    names = {s["name"]: s["unscanned"] for s in sweep["sources"]}
    assert names[pr_source.SOURCE_NAME] is None
    assert [r["row_id"] for r in sweep["rows"]] == ["pr:4", "pr:9"]
    assert sweep["summary"]["total"] == 0  # a pull request is not a session


def test_the_sweep_module_publishes_an_unscanned_source_when_the_read_fails(
    module_world, gh
):
    gh.code, gh.stderr = 1, "HTTP 502"

    _, out = run_module(module_world)

    sweep = out.payload["sweep"]
    names = {s["name"]: s["unscanned"] for s in sweep["sources"]}
    assert "gh exited 1" in names[pr_source.SOURCE_NAME]
    assert sweep["rows"] == [] and out.ok is True


def test_the_spec_allowlist_carries_the_gh_template_and_its_check():
    from superclaude.cli.engine.allowlist import GH_PR_LIST, check_gh

    allow = sweep_module.SPEC.allowlist
    assert allow.gh == GH_PR_LIST.templates and allow.check_gh is check_gh
    assert allow.git is probes.ALLOWED_GIT


# --- real processes: a fake gh script and a real git --------------------------------------------


def write_fake_gh(folder: Path, body: str) -> Path:
    folder.mkdir()
    script = folder / "gh"
    script.write_text("#!/bin/sh\n" + body, encoding="utf-8")
    script.chmod(script.stat().st_mode | stat.S_IXUSR)
    return folder


def git_checkout(folder: Path, url: str) -> Path:
    folder.mkdir()
    for argv in (
        ["git", "init", "-q", str(folder)],
        ["git", "-C", str(folder), "config", "remote.origin.url", url],
    ):
        subprocess.run(argv, check=True, capture_output=True)
    return folder


@pytest.mark.integration
def test_a_fake_gh_executable_runs_end_to_end(tmp_path, monkeypatch):
    log = tmp_path / "calls.log"
    bin_dir = write_fake_gh(
        tmp_path / "bin", f"echo \"$@\" >> \"{log}\"\nprintf '%s' '{listing(3, 1)}'\n"
    )
    monkeypatch.setenv("PATH", f"{bin_dir}:/usr/bin:/bin")
    checkout = git_checkout(tmp_path / "checkout", FORK)

    pulls, source = read(checkout)

    assert [p.number for p in pulls] == [1, 3] and source.unscanned is None
    assert log.read_text(encoding="utf-8").split() == [
        *("pr", "list", "--repo", "ironbellyorg/ironclaude", "--state", "open"),
        *("--json", "number,title,headRefName,isDraft", "--limit", str(PR_LIST_LIMIT)),
    ]


@pytest.mark.integration
def test_a_hung_gh_executable_is_stopped_inside_the_budget(tmp_path, monkeypatch):
    bin_dir = write_fake_gh(tmp_path / "bin", "exec sleep 30\n")
    monkeypatch.setenv("PATH", f"{bin_dir}:/usr/bin:/bin")
    checkout = git_checkout(tmp_path / "checkout", FORK)
    budget = probes.Budget(total_s=20.0, per_call_s=1.0)

    started = time.monotonic()
    pulls, source = read(checkout, budget)

    assert time.monotonic() - started < 10.0
    assert pulls == () and source.unscanned == "timeout after 1 s"
    assert not budget.spent()


OTHER = "https://github.com/Other/Repo"


@pytest.mark.parametrize(
    ("named", "scanned"),
    [(" Other/Repo , a/b", True), ("a/b", False), ("", False)],
)
def test_the_variable_names_the_scanned_repositories(
    gh, root, patch_git, monkeypatch, named, scanned
):
    monkeypatch.setenv("SUPERCLAUDE_SWEEP_REPOS", named)
    patch_git.respond_inspect(root, "config", config(OTHER))
    gh.stdout = listing(1)

    pulls, source = read(root)

    assert (source.unscanned is None) is scanned
    assert [p.repo for p in pulls] == (["other/repo"] if scanned else [])


@pytest.mark.parametrize(
    ("origin", "linked"), [("other/repo", True), ("ironbellyorg/ironclaude", False)]
)
def test_a_pull_request_links_only_to_a_row_of_its_own_repository(
    monkeypatch, origin, linked
):
    monkeypatch.setenv("SUPERCLAUDE_SWEEP_REPOS", "Other/Repo,IronbellyOrg/IronClaude")
    pulls = (PullRequest(7, "t", "a/issue-9", False, "other/repo"),)

    link = report.pull_request_link("a/issue-9", origin, pulls)

    assert (link is not None) is linked
    assert report.issue_link("a/issue-9", "other/repo")["url"] is not None

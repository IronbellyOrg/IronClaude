"""Task 17: ``superclaude estimate collect`` copies the shadow records of claims.

No test touches the network, the real orca or the real ``.dev/estimation/shadow/``:
git, orca and gh are injected fakes, and every folder is under ``tmp_path``.
"""

from __future__ import annotations

import importlib.util
import json
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.estimate import collect, survey
from superclaude.cli.main import main
from tests.estimate.conftest import GhHarness

REPO_ROOT = Path(__file__).resolve().parents[2]
ORIGIN_SCRIPT = (
    REPO_ROOT
    / "src"
    / "superclaude"
    / "skills"
    / "sc-issue-protocol"
    / "scripts"
    / "origin_repo.py"
)
REPO = "IronbellyOrg/IronClaude"
URL = f"https://github.com/{REPO}.git"
NOW = datetime(2026, 12, 1, 12, 0, 0, tzinfo=timezone.utc)


def clock():
    return NOW


def noop_sleep(_):
    return None


def make_record(checkout, number, run, **extra):
    folder = Path(checkout) / ".dev" / "issues" / str(number) / "estimate" / run
    folder.mkdir(parents=True)
    record = {"run": run, "phase": 1, "predicted_paths": ["a.py"], **extra}
    text = json.dumps(record, sort_keys=True, indent=2) + "\n"
    (folder / "result.json").write_text(text, encoding="utf-8")
    return text


class FakeGit:
    """Answers the two read-only git calls of the collector."""

    def __init__(self, top, origins):
        self.top, self.origins, self.calls = str(top), origins, []

    def __call__(self, args):
        self.calls.append(list(args))
        if args[:3] == ["git", "rev-parse", "--show-toplevel"]:
            return 0, self.top + "\n"
        if args[1] == "-C" and args[3:] == ["remote", "get-url", "origin"]:
            url = self.origins.get(args[2])
            return (0, url + "\n") if url else (1, "")
        raise AssertionError(f"unexpected git call: {args}")


def unavailable(reason="orca is not installed"):
    def fake():
        raise collect.OrcaUnavailable(reason)

    return fake


def no_gh(args):
    raise AssertionError(f"no gh call expected: {args}")


def gather(tmp_path, origins, top, orca, runner=no_gh, extra=(), root=None):
    root = root or tmp_path / "estimation"
    result = collect.run(
        root,
        extra,
        orca=orca,
        git=FakeGit(top, {str(k): v for k, v in origins.items()}),
        runner=runner,
        sleeper=noop_sleep,
        clock=clock,
        bound=1,
    )
    return root / "shadow", result


def closed_issue_gh(files=None, changed_files=2):
    """A harness for issue 5 closed by pull request 7 (pull request 8 is unmerged)."""
    base = f"repos/{REPO}"
    timeline = [
        {
            "event": "cross-referenced",
            "source": {"issue": {"number": 7, "pull_request": {}}},
        },
        {
            "event": "cross-referenced",
            "source": {"issue": {"number": 8, "pull_request": {}}},
        },
        {"event": "cross-referenced", "source": {"issue": {"number": 9}}},
        {"event": "labeled"},
    ]
    files = (
        [{"filename": "src/b.py"}, {"filename": "src/a.py"}] if files is None else files
    )

    def page_of(items):
        def payload(args):
            page = next(int(a[5:]) for a in args if a.startswith("page="))
            return items[(page - 1) * 100 : page * 100]

        return payload

    def is_path(path):
        return lambda args: args[2] == path

    gh = GhHarness()
    gh.add(
        is_path(f"{base}/issues/5"),
        payload={"state": "closed", "closed_at": "2026-12-01T10:00:30Z"},
    )
    gh.add(is_path(f"{base}/issues/5/timeline"), payload=timeline)
    gh.add(
        is_path(f"{base}/pulls"),  # the list of closed pull requests
        payload=[
            {
                "number": 7,
                "merged_at": "2026-12-01T10:00:00Z",
                "body": "Closes #5",
                "head": {"ref": "x"},
            },
            {"number": 8, "merged_at": None, "body": "#5", "head": {"ref": "y"}},
        ],
    )
    gh.add(
        is_path(f"{base}/pulls/7"),
        payload={
            "merged_at": "2026-12-01T10:00:00Z",
            "body": "Closes #5",
            "head": {"ref": "x"},
            "changed_files": changed_files,
        },
    )
    gh.add(is_path(f"{base}/pulls/8"), payload={"merged_at": None, "body": "#5"})
    gh.add(is_path(f"{base}/pulls/7/files"), payload=page_of(files))
    return gh


def drive_collect(_=None):
    """Used by test_gh_calls.py: run the collector over a closed issue."""
    gh = closed_issue_gh()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        make_record(tmp / "main", 5, "run-1")
        gather(tmp, {tmp / "main": URL}, tmp / "main", unavailable(), gh)
    return gh


def test_copies_the_records_of_this_checkout_and_two_worktrees(tmp_path):
    main_co, wt1, wt2 = (tmp_path / n for n in ("main", "wt1", "wt2"))
    texts = {
        "main": make_record(main_co, 5, "run-a"),
        "wt1": make_record(wt1, 6, "run-b"),
        "wt2": make_record(wt2, 7, "run-c"),
    }
    open_issue = GhHarness().add(
        lambda a: a[2].endswith(("/issues/5", "/issues/6", "/issues/7")),
        payload={"state": "open"},
    )
    shadow, result = gather(
        tmp_path,
        {main_co: URL, wt1: f"git@github.com:{REPO}", wt2: URL},
        main_co,
        lambda: [str(wt1), str(wt2), str(main_co)],  # main_co listed twice
        open_issue,
    )
    base = "ironbellyorg-ironclaude"
    assert sorted(p.name for p in shadow.iterdir()) == [
        f"{base}-5-run-a.json",
        f"{base}-6-run-b.json",
        f"{base}-7-run-c.json",
    ]
    assert (shadow / f"{base}-5-run-a.json").read_text() == texts["main"]
    assert (shadow / f"{base}-6-run-b.json").read_text() == texts["wt1"]
    assert (shadow / f"{base}-7-run-c.json").read_text() == texts["wt2"]
    assert result["lines"] == [
        f"copied {base}-5-run-a.json",
        f"copied {base}-6-run-b.json",
        f"copied {base}-7-run-c.json",
        "collected 3 new, 0 unchanged, 0 kept, 0 skipped",
    ]


def test_a_missing_orca_is_reported_and_this_checkout_is_still_collected(tmp_path):
    main_co = tmp_path / "main"
    make_record(main_co, 5, "run-a")
    shadow, result = gather(
        tmp_path,
        {main_co: URL},
        main_co,
        unavailable("orca is not installed"),
        GhHarness().add("issues/5", payload={"state": "open"}),
    )
    assert result["lines"][0] == "orca unavailable: orca is not installed"
    assert (shadow / "ironbellyorg-ironclaude-5-run-a.json").is_file()
    assert result["lines"][-1].startswith("collected 1 new")


def test_the_default_orca_call_reports_when_orca_is_not_installed(monkeypatch):
    monkeypatch.setenv("PATH", "")
    monkeypatch.delenv("ORCA_CLI_COMMAND", raising=False)
    with pytest.raises(collect.OrcaUnavailable, match="not installed"):
        collect._orca_paths()


def test_orca_output_is_parsed_defensively():
    rows = {"result": {"worktrees": [{"path": "/a"}, {"git": {"path": "/b"}}, {}, 3]}}
    assert collect.parse_orca_paths(json.dumps(rows)) == ["/a", "/b"]
    assert collect.parse_orca_paths(json.dumps([{"path": "/c"}])) == ["/c"]
    for bad in ("not json", "{}", '{"result": {"worktrees": 5}}'):
        with pytest.raises(collect.OrcaUnavailable):
            collect.parse_orca_paths(bad)


def test_an_existing_record_is_never_overwritten(tmp_path):
    main_co = tmp_path / "main"
    text = make_record(main_co, 5, "run-a")
    root = tmp_path / "estimation"
    kept = root / "shadow" / "ironbellyorg-ironclaude-5-run-a.json"
    kept.parent.mkdir(parents=True)
    kept.write_text('{"edited": true}\n', encoding="utf-8")
    shadow, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), root=root)
    assert kept.read_text() == '{"edited": true}\n'
    assert result["lines"][-2:] == [
        "kept existing ironbellyorg-ironclaude-5-run-a.json (different content)",
        "collected 0 new, 0 unchanged, 1 kept, 0 skipped",
    ]
    kept.write_text(text, encoding="utf-8")
    _, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), root=root)
    assert result["lines"][-2:] == [
        "unchanged ironbellyorg-ironclaude-5-run-a.json",
        "collected 0 new, 1 unchanged, 0 kept, 0 skipped",
    ]


def test_the_file_name_is_owner_repo_number_run_id_in_lower_case(tmp_path):
    main_co = tmp_path / "main"
    make_record(main_co, "0012", "20261201-ab.c_d")
    origin = "https://github.com/IronbellyOrg/Iron.Claude_X-y/"
    gh = GhHarness().add("issues/12", payload={"state": "open"})
    shadow, _ = gather(tmp_path, {main_co: origin}, main_co, unavailable(), gh)
    assert [p.name for p in shadow.iterdir()] == [
        "ironbellyorg-iron.claude_x-y-12-20261201-ab.c_d.json"
    ]


def test_a_checkout_without_a_parseable_origin_is_skipped(tmp_path):
    main_co, wt = tmp_path / "main", tmp_path / "wt"
    make_record(main_co, 5, "run-a")
    make_record(wt, 6, "run-b")
    gh = GhHarness().add("issues/6", payload={"state": "open"})
    shadow, result = gather(
        tmp_path,
        {main_co: "https://example.com/x/y.git"},  # not GitHub; wt has no origin
        wt,
        lambda: [str(main_co)],
        gh,
    )
    assert list(shadow.parent.glob("shadow/*")) == []
    assert result["lines"] == [
        f"skipped {wt}: no parseable origin remote",
        f"skipped {main_co}: no parseable origin remote",
        "collected 0 new, 0 unchanged, 0 kept, 2 skipped",
    ]
    assert gh.calls == []


def test_a_checkout_without_records_is_not_asked_for_its_origin(tmp_path):
    main_co = tmp_path / "main"
    main_co.mkdir()
    git = FakeGit(main_co, {})
    result = collect.run(
        tmp_path / "e", orca=unavailable(), git=git, runner=no_gh, bound=1
    )
    assert all("get-url" not in call for call in git.calls)
    assert result["lines"][-1] == "collected 0 new, 0 unchanged, 0 kept, 0 skipped"


def test_the_merged_paths_are_added_for_a_closed_issue(tmp_path):
    main_co = tmp_path / "main"
    text = make_record(main_co, 5, "run-a")
    gh = closed_issue_gh()
    shadow, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
    name = "ironbellyorg-ironclaude-5-run-a.json"
    saved = json.loads((shadow / name).read_text())
    assert saved["merged_paths"] == ["src/a.py", "src/b.py"]
    assert saved["merged_prs"] == [7]
    assert saved["merged_paths_read_at"] == "2026-12-01T12:00:00Z"
    assert {k: v for k, v in saved.items() if not k.startswith("merged_")} == (
        json.loads(text)
    )
    assert result["lines"][-2] == (
        f"copied {name} (merged paths added: 1 pull requests, 2 paths)"
    )
    # every read names the repository and uses GET (the harness checked it too)
    assert all(c[1] == "api" and "GET" in c for c in gh.calls)
    assert not any("pulls/8/files" in " ".join(c) for c in gh.calls)


def test_a_second_run_changes_nothing_and_reports_unchanged(tmp_path):
    main_co = tmp_path / "main"
    make_record(main_co, 5, "run-a")
    shadow, _ = gather(
        tmp_path, {main_co: URL}, main_co, unavailable(), closed_issue_gh()
    )
    before = {p.name: p.read_bytes() for p in shadow.iterdir()}
    calls = []

    def counting(args):
        calls.append(args)
        return no_gh(args)

    _, second = gather(tmp_path, {main_co: URL}, main_co, unavailable(), counting)
    assert {p.name: p.read_bytes() for p in shadow.iterdir()} == before
    assert calls == []  # an existing record is never read from GitHub again
    assert second["lines"][-2:] == [
        "unchanged ironbellyorg-ironclaude-5-run-a.json",
        "collected 0 new, 1 unchanged, 0 kept, 0 skipped",
    ]


def test_the_merged_paths_of_an_open_issue_are_not_added(tmp_path):
    main_co = tmp_path / "main"
    text = make_record(main_co, 5, "run-a")
    gh = GhHarness().add("issues/5", payload={"state": "open"})
    shadow, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
    name = "ironbellyorg-ironclaude-5-run-a.json"
    assert (shadow / name).read_text() == text
    assert result["lines"][-2] == f"copied {name}"
    assert len(gh.calls) == 1


def test_a_failed_gh_read_leaves_the_record_plain_and_is_reported(tmp_path):
    main_co = tmp_path / "main"
    text = make_record(main_co, 5, "run-a")
    gh = GhHarness().add("issues/5", rc=1, payload="HTTP 502")
    shadow, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
    name = "ironbellyorg-ironclaude-5-run-a.json"
    assert (shadow / name).read_text() == text
    assert result["lines"][-2] == f"copied {name} (merged paths not read: HTTP 502)"


def test_an_incomplete_file_list_leaves_the_record_plain(tmp_path):
    main_co = tmp_path / "main"
    text = make_record(main_co, 5, "run-a")
    gh = closed_issue_gh(files=[{"filename": "a.py"}], changed_files=2)
    shadow, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
    name = "ironbellyorg-ironclaude-5-run-a.json"
    assert (shadow / name).read_text() == text
    assert "1 of 2 files listed" in result["lines"][-2]


def test_the_file_list_is_read_page_by_page(tmp_path):
    main_co = tmp_path / "main"
    make_record(main_co, 5, "run-a")
    files = [{"filename": f"f{i:03d}.py"} for i in range(101)]
    gh = closed_issue_gh(files=files, changed_files=101)
    shadow, _ = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
    saved = json.loads((shadow / "ironbellyorg-ironclaude-5-run-a.json").read_text())
    assert saved["merged_paths"] == sorted(f["filename"] for f in files)


def test_a_closed_issue_without_a_linked_merged_pull_request_stays_plain(tmp_path):
    main_co = tmp_path / "main"
    text = make_record(main_co, 5, "run-a")
    gh = GhHarness()
    gh.add(lambda a: a[2].endswith("/issues/5"), payload={"state": "closed"})
    gh.add(lambda a: a[2].endswith("/timeline"), payload=[])
    gh.add(lambda a: a[2].endswith("/pulls"), payload=[])
    shadow, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
    name = "ironbellyorg-ironclaude-5-run-a.json"
    assert (shadow / name).read_text() == text
    assert "no linked merged pull request" in result["lines"][-2]


def test_a_pull_request_linked_only_by_its_branch_is_found(tmp_path):
    """Issue 5 has no timeline cross reference; pull request 9 is on branch issue-5."""
    base = f"repos/{REPO}"
    listed = [
        {
            "number": 9,
            "merged_at": "2026-12-01T09:00:00Z",
            "head": {"ref": "clayphi/issue-5-x"},
            "body": "",
        },
        {  # another issue (50), only mentioned
            "number": 10,
            "merged_at": "2026-12-01T09:30:00Z",
            "head": {"ref": "clayphi/issue-50-x"},
            "body": "mentions #5",
        },
        {  # right branch but never merged
            "number": 11,
            "merged_at": None,
            "head": {"ref": "clayphi/issue-5-y"},
            "body": "",
        },
    ]
    gh = GhHarness()
    gh.add(
        lambda a: a[2] == f"{base}/issues/5",
        payload={"state": "closed", "closed_at": "2026-12-01T10:00:30Z"},
    )
    gh.add(lambda a: a[2] == f"{base}/issues/5/timeline", payload=[])
    gh.add(lambda a: a[2] == f"{base}/pulls", payload=listed)
    gh.add(
        lambda a: a[2] == f"{base}/pulls/9",
        payload={**listed[0], "changed_files": 1},
    )
    gh.add(
        lambda a: a[2] == f"{base}/pulls/9/files", payload=[{"filename": "src/c.py"}]
    )
    main_co = tmp_path / "main"
    make_record(main_co, 5, "run-a")
    shadow, _ = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
    saved = json.loads((shadow / "ironbellyorg-ironclaude-5-run-a.json").read_text())
    assert saved["merged_prs"] == [9]
    assert saved["merged_paths"] == ["src/c.py"]
    # the closed list is asked for as a GET naming the repository and state=closed
    listing = next(c for c in gh.calls if c[2] == f"{base}/pulls")
    assert "GET" in listing and "state=closed" in listing
    assert not any(c[2] in (f"{base}/pulls/10", f"{base}/pulls/11") for c in gh.calls)


def test_the_closed_pull_request_list_is_read_once_per_run_and_repository(tmp_path):
    base = f"repos/{REPO}"
    gh = GhHarness()
    gh.add(
        lambda a: a[2] in (f"{base}/issues/5", f"{base}/issues/6"),
        payload={"state": "closed", "closed_at": "2026-12-01T10:00:30Z"},
    )
    gh.add(lambda a: a[2].endswith("/timeline"), payload=[])
    gh.add(lambda a: a[2] == f"{base}/pulls", payload=[])
    main_co = tmp_path / "main"
    make_record(main_co, 5, "run-a")
    make_record(main_co, 6, "run-b")
    _, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
    assert result["new"] == 2
    assert sum(1 for c in gh.calls if c[2] == f"{base}/pulls") == 1


def test_a_failed_closed_pull_request_list_is_read_again_by_the_next_record(tmp_path):
    base = f"repos/{REPO}"
    gh = GhHarness()
    gh.add(
        lambda a: a[2] in (f"{base}/issues/5", f"{base}/issues/6"),
        payload={"state": "closed", "closed_at": "2026-12-01T10:00:30Z"},
    )
    gh.add(lambda a: a[2].endswith("/timeline"), payload=[])
    gh.add(lambda a: a[2] == f"{base}/pulls", rc=1, payload="HTTP 502")
    main_co = tmp_path / "main"
    make_record(main_co, 5, "run-a")
    make_record(main_co, 6, "run-b")
    _, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
    assert sum("merged paths not read" in line for line in result["lines"]) == 2
    # nothing was cached: each record asked again
    assert sum(1 for c in gh.calls if c[2] == f"{base}/pulls") >= 2


def test_a_cross_reference_from_another_repository_is_not_a_candidate():
    events = [
        {  # same number, another repository (full_name)
            "event": "cross-referenced",
            "source": {
                "issue": {
                    "number": 7,
                    "pull_request": {},
                    "repository": {"full_name": "Other/repo"},
                }
            },
        },
        {  # another repository, named by its URL only
            "event": "cross-referenced",
            "source": {
                "issue": {
                    "number": 8,
                    "pull_request": {},
                    "repository_url": "https://api.github.com/repos/Other/repo",
                }
            },
        },
        {  # this repository, in another letter case
            "event": "cross-referenced",
            "source": {
                "issue": {
                    "number": 9,
                    "pull_request": {},
                    "repository": {"full_name": REPO.lower()},
                }
            },
        },
    ]
    assert collect._cross_referenced_pulls(REPO, events) == {9}


def test_a_repository_of_another_owner_is_copied_without_any_gh_read(tmp_path):
    main_co = tmp_path / "main"
    text = make_record(main_co, 5, "run-a")
    other = "https://github.com/SuperClaude-Org/SuperClaude_Framework"
    shadow, result = gather(tmp_path, {main_co: other}, main_co, unavailable())
    name = "superclaude-org-superclaude_framework-5-run-a.json"
    assert (shadow / name).read_text() == text
    assert "merged paths not read" in result["lines"][-2]


def test_a_record_that_is_not_json_is_copied_as_it_is(tmp_path):
    main_co = tmp_path / "main"
    folder = main_co / ".dev" / "issues" / "5" / "estimate" / "run-a"
    folder.mkdir(parents=True)
    (folder / "result.json").write_bytes(b"not json\n")
    shadow, _ = gather(tmp_path, {main_co: URL}, main_co, unavailable())
    assert (
        shadow / "ironbellyorg-ironclaude-5-run-a.json"
    ).read_bytes() == b"not json\n"


def test_origin_parsing_matches_the_claim_script():
    spec = importlib.util.spec_from_file_location("origin_repo", ORIGIN_SCRIPT)
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)
    for url in (
        "https://github.com/Own/Repo",
        "https://github.com/Own/Repo.git/",
        "git@github.com:Own/Repo.git",
        "git@github.com:Own/Repo",
        "https://example.com/Own/Repo",
        "ssh://git@github.com/Own/Repo",
        "https://github.com/Own/..",
        "https://github.com/Own",
        "",
    ):
        assert collect.parse_origin_url(url) == script.parse_origin_url(url), url


def test_the_command_reads_the_given_root_and_checkout(tmp_path, monkeypatch):
    extra = tmp_path / "extra"
    make_record(extra, 5, "run-a")
    monkeypatch.setattr(collect, "_orca_paths", unavailable())
    monkeypatch.setattr(
        collect, "_run_git", FakeGit(tmp_path / "none", {str(extra): URL})
    )
    monkeypatch.setattr(survey, "_run_gh", GhHarness().add("issues/5", payload={}))
    root = tmp_path / "estimation"
    result = CliRunner().invoke(
        main, ["estimate", "collect", "--root", str(root), "--checkout", str(extra)]
    )
    assert result.exit_code == 0, result.output
    assert result.output.splitlines()[-1] == (
        "collected 1 new, 0 unchanged, 0 kept, 0 skipped"
    )
    assert (root / "shadow" / "ironbellyorg-ironclaude-5-run-a.json").is_file()


def test_the_orca_call_runs_the_resolved_program(monkeypatch):
    seen = []

    def fake_run(argv, **kwargs):
        seen.append(argv[0])
        return subprocess.CompletedProcess(argv, 0, '{"result": []}', "")

    monkeypatch.setattr(collect, "orca_binary_path", lambda: "/opt/bin/orca-ide")
    monkeypatch.setattr(collect.subprocess, "run", fake_run)
    assert collect._orca_paths() == []
    assert seen == ["/opt/bin/orca-ide"]


def test_an_interrupted_copy_leaves_no_cut_file_and_a_rerun_completes(
    tmp_path, monkeypatch
):
    dest = tmp_path / "shadow" / "record.json"
    dest.parent.mkdir()

    def cut(fd):
        raise KeyboardInterrupt

    monkeypatch.setattr(collect.os, "fsync", cut)
    with pytest.raises(KeyboardInterrupt):
        collect._publish_new(dest, b"whole")
    assert list(dest.parent.iterdir()) == []
    monkeypatch.undo()
    assert collect._publish_new(dest, b"whole") is True
    assert dest.read_bytes() == b"whole"
    assert collect._publish_new(dest, b"other") is False
    assert dest.read_bytes() == b"whole" and len(list(dest.parent.iterdir())) == 1

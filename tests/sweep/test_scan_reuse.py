"""The sweep reuses readings of unchanged session logs and finished worker records."""

from __future__ import annotations

import json
import os
import stat
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.sweep import cache as cache_mod
from superclaude.cli.sweep import probes
from superclaude.cli.sweep.models import SweepContext
from superclaude.cli.sweep.scope import ProjectScope

FIXTURES = Path(__file__).parent / "fixtures"
NOW = datetime.now(timezone.utc).replace(microsecond=0)
SINCE = NOW - timedelta(hours=24)


def _ts(ago_s: float) -> str:
    return (NOW - timedelta(seconds=ago_s)).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def _reply(text: str, ago_s: float = 7200, uuid: str = "u1") -> dict:
    return {
        "type": "assistant",
        "uuid": uuid,
        "sessionId": "s1",
        "timestamp": _ts(ago_s),
        "message": {
            "role": "assistant",
            "model": "m",
            "stop_reason": "end_turn",
            "content": [{"type": "text", "text": text}],
        },
    }


def _write(path: Path, *records: dict) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
    return path


class Project:
    def __init__(self, home: Path, tmp: Path) -> None:
        self.work = tmp / "checkout"
        self.work.mkdir()
        self.folder = home / ".claude" / "projects" / probes._project_key(self.work)
        self.folder.mkdir(parents=True)
        self.scope = ProjectScope(self.work, self.work, tmp / "worktrees" / "checkout")

    def log(self, name: str = "s1", *records: dict) -> Path:
        records = records or (_reply("DECISION NEEDED: ship it?"),)
        return _write(self.folder / f"{name}.jsonl", *records)

    def cache(self):
        return cache_mod.open_cache(self.scope)

    def read(self, cache=True, budget=None, since=SINCE):
        sources: list = []
        tails = probes._read_transcripts(
            (self.work,),
            sources,
            budget,
            since=since,
            cache=self.cache() if cache else None,
        )
        return tails, sources


@pytest.fixture
def project(sweep_home, tmp_path) -> Project:
    return Project(sweep_home.home, tmp_path)


@pytest.fixture
def reads(monkeypatch) -> list[str]:
    """The names of the session logs that were really read."""
    seen: list[str] = []
    real = probes._transcript

    def spy(path, *args, **kwargs):
        seen.append(path.name)
        return real(path, *args, **kwargs)

    monkeypatch.setattr(probes, "_transcript", spy)
    return seen


def _entries(state: Path) -> list[Path]:
    return sorted((state / "superclaude" / "sweep-cache").rglob("*.json"))


# --- session logs ------------------------------------------------------------------------


def test_question_in_an_unchanged_log_is_reported_without_reading_it(project, reads):
    project.log()
    first, _ = project.read()
    second, _ = project.read()
    assert reads == ["s1.jsonl"]
    assert [a.question for a in second[0].asks] == [a.question for a in first[0].asks]
    assert second[0].asks


def test_reused_results_equal_fresh_ones_with_helpers_and_warnings(project):
    log = project.log()
    helpers = log.parent / "s1" / "subagents"
    for i in range(probes.HELPER_RUN_LOGS + 2):  # over the count limit: a warning row
        _write(
            helpers / f"agent-{i}.jsonl",
            {"type": "api-request", "timestamp": _ts(1000 - i)},
        )
    fresh = project.read(cache=False)
    project.read()
    assert project.read() == fresh
    assert any(s.name == probes.HELPER_RUN_SOURCE for s in fresh[1])


def test_scan_cap_warning_is_the_same_on_reuse(project, reads, monkeypatch):
    monkeypatch.setattr(probes, "TRANSCRIPT_TAIL", 100)
    monkeypatch.setattr(probes, "TRANSCRIPT_CHUNK", 100)
    monkeypatch.setattr(probes, "TRANSCRIPT_SCAN_CAP", 200)
    project.log("s1", _reply("x" * 2000))
    first = project.read()
    second = project.read()
    assert reads == ["s1.jsonl"]
    assert second == first
    assert any(probes.SCAN_CAP_REASON in (s.unscanned or "") for s in second[1])


@pytest.mark.parametrize("change", ["size", "mtime", "helper", "workflow", "code"])
def test_a_change_causes_a_new_read(project, reads, monkeypatch, change):
    log = project.log()
    subagents = log.parent / "s1" / "subagents"
    helper = _write(subagents / "agent-a.jsonl", _reply("h", uuid="h1"))
    deep = _write(subagents / "workflows" / "w" / "agent-b.jsonl", _reply("h"))
    project.read()
    if change == "size":
        log.write_text(log.read_text() + "\n")
    elif change == "mtime":
        os.utime(log, (1, 1))
    elif change == "helper":
        os.utime(helper, (NOW.timestamp(), NOW.timestamp() - 5))
    elif change == "workflow":
        deep.write_text(deep.read_text() + "\n")
    else:
        monkeypatch.setattr(cache_mod, "code_version", lambda: "other")
    project.read()
    assert reads == ["s1.jsonl", "s1.jsonl"]


def test_code_version_covers_the_clock(monkeypatch):
    seen: list[str] = []
    real = Path.read_bytes
    monkeypatch.setattr(Path, "read_bytes", lambda p: seen.append(p.name) or real(p))
    cache_mod.code_version()
    assert {"clock.py", "digest.py", "probes.py", "asks.py", "cache.py"} <= set(seen)


@pytest.mark.parametrize("failure", ["listing", "helper_read", "turn_check", "race"])
def test_a_doubtful_read_is_not_saved(project, sweep_home, monkeypatch, failure):
    log = project.log("s1", _reply("done", ago_s=60))
    helper = _write(
        log.parent / "s1" / "subagents" / "agent-a.jsonl", _reply("h", ago_s=90)
    )
    if failure == "listing":
        monkeypatch.setattr(probes, "_helper_logs", lambda *a: None)
    elif failure == "helper_read":
        helper.chmod(0)
    elif failure == "turn_check":
        monkeypatch.setattr(
            probes, "_turn_end_confirmed", lambda *a: probes._TURN_UNKNOWN
        )
    else:
        real = probes._transcript

        def racing(path, *args, **kwargs):
            result = real(path, *args, **kwargs)
            helper.write_text(helper.read_text() + "\n")
            return result

        monkeypatch.setattr(probes, "_transcript", racing)
    project.read()
    assert _entries(sweep_home.state) == []


def test_a_moved_window_reads_the_helper_logs_not_saved_yet(project):
    log = project.log()
    subagents = log.parent / "s1" / "subagents"
    old = _write(
        subagents / "agent-old.jsonl",
        {"type": "api-request", "timestamp": _ts(1000)},
    )
    os.utime(old, (NOW.timestamp() - 5000,) * 2)
    project.read(since=NOW - timedelta(seconds=10))  # outside the window: not read
    wide = project.read(since=SINCE)
    assert wide == project.read(cache=False, since=SINCE)
    assert [r.log for r in wide[0][0].helper_request_runs] == ["agent-old.jsonl"]


def test_the_age_rule_is_applied_again_to_a_checked_turn(project, monkeypatch):
    log = project.log("s1", _reply("done", ago_s=60))
    _write(log.parent / "s1" / "subagents" / "agent-a.jsonl", _reply("h", ago_s=90))
    # the whole-log check says the turn ended (its own rules are tested elsewhere)
    monkeypatch.setattr(probes, "_turn_end_confirmed", lambda *a: a[2])
    first, _ = project.read()
    assert first[0].turn_ended_ts is not None
    later = NOW + timedelta(seconds=probes.QUIET_AFTER_S + 60)
    monkeypatch.setattr(probes, "_utcnow", lambda: later)
    second, _ = project.read()
    assert second[0].turn_ended_ts is None


@pytest.mark.parametrize("damage", ["garbage", "mode", "link"])
def test_a_damaged_or_loose_entry_is_ignored(
    project, sweep_home, reads, tmp_path, damage
):
    project.log()
    project.read()
    (entry,) = _entries(sweep_home.state)
    if damage == "garbage":
        entry.write_text("{")
    elif damage == "mode":
        entry.chmod(0o644)
    else:
        target = tmp_path / "elsewhere.json"
        entry.rename(target)
        entry.symlink_to(target)
    tails, _ = project.read()
    assert reads == ["s1.jsonl", "s1.jsonl"]
    assert tails[0].asks


def test_folders_and_files_are_owner_only(project, sweep_home):
    project.log()
    project.read()
    base = sweep_home.state / "superclaude" / "sweep-cache"
    for path in (base, *base.rglob("*")):
        expected = 0o700 if path.is_dir() else 0o600
        assert stat.S_IMODE(path.stat().st_mode) == expected, path


def test_a_loose_folder_or_one_inside_the_project_is_refused(
    project, sweep_home, monkeypatch
):
    base = sweep_home.state / "superclaude" / "sweep-cache"
    base.mkdir(parents=True)
    base.chmod(0o755)
    assert project.cache() is None
    monkeypatch.setenv("XDG_STATE_HOME", str(project.work / "state"))
    assert project.cache() is None


def test_old_code_versions_and_entries_of_removed_logs_are_deleted(
    project, sweep_home, monkeypatch
):
    log = project.log()
    project.read()
    monkeypatch.setattr(cache_mod, "code_version", lambda: "0" * 16)
    project.read()
    versions = [
        p
        for p in (sweep_home.state / "superclaude" / "sweep-cache").glob("*/*")
        if p.is_dir()
    ]
    assert [p.name for p in versions] == ["0" * 16]
    log.unlink()
    store = project.cache()
    store.prune()
    assert _entries(sweep_home.state) == []


def test_a_cold_run_is_incomplete_keeps_its_work_and_finishes(project, reads):
    for i in range(3):
        project.log(f"s{i}")

    def budget():
        b = probes.Budget()
        before = len(reads)
        b.spent = lambda: len(reads) > before  # time for one read per run
        return b

    runs = []
    for _ in range(3):
        runs.append(project.read(budget=budget()))
    assert any(s.unscanned for s in runs[0][1])
    assert sorted(reads) == ["s0.jsonl", "s1.jsonl", "s2.jsonl"]
    assert runs[-1] == project.read(cache=False)


# --- worker records ----------------------------------------------------------------------

RUN = "run_000000000001"
DISPATCH = "ctx_000000000001"
HANDLE = "term_a"
PANE = "tab:leaf"
ROW = {
    "dispatchId": DISPATCH,
    "taskId": "task_000000000001",
    "state": "succeeded",
    "terminal": HANDLE,
    "host": "local",
}
SHOW = {
    "dispatch": {
        "id": DISPATCH,
        "status": "completed",
        "completedAt": "2026-11-11T19:52:10.258Z",
        "assigneeHandle": HANDLE,
        "assigneePaneKey": PANE,
    },
    "observation": {"agentWait": None},
    "taskSpec": "secret text that is not needed",
}


def _terminals(*pairs: tuple[str, str], **override) -> dict:
    rows = [
        {"handle": h, "tabId": p.split(":")[0], "leafId": p.split(":")[1]}
        for h, p in pairs
    ]
    data = {
        "terminals": rows,
        "totalCount": len(rows),
        "truncated": False,
        "hostScope": {"hostIds": ["local"]},
    }
    return {**data, **override}


class Workers:
    def __init__(self, project: Project, orca) -> None:
        self.project, self.orca = project, orca
        self.list = ("terminal", "list", "--json", "--limit", "10000")
        self.show = (
            "orchestration",
            "worker-show",
            "--dispatch",
            DISPATCH,
            "--json",
            "--full",
        )
        orca.respond(self.list, _terminals(("term_other", "x:y")))
        orca.respond(self.show, SHOW)

    def read(self, row=ROW, budget=None) -> tuple[object, int]:
        before = sum(c["args"] == self.show for c in self.orca.calls)
        shows = probes._read_shows(
            [(RUN, [row], [], {})],
            budget or probes.Budget(),
            probes._OrcaState(),
            cache=self.project.cache(),
        )
        obs = probes.parse_worker_show(RUN, row, shows[(RUN, DISPATCH)][0])
        return obs, sum(c["args"] == self.show for c in self.orca.calls) - before


@pytest.fixture
def workers(project, patch_orca) -> Workers:
    return Workers(project, patch_orca)


def test_an_unchanged_finished_worker_is_not_asked_again(workers, sweep_home):
    first, calls = workers.read()
    second, again = workers.read()
    assert (calls, again) == (1, 0)
    assert second == first
    (entry,) = _entries(sweep_home.state)
    assert "secret" not in entry.read_text()


def test_saved_workers_are_used_when_only_the_reserve_is_left(workers):
    workers.read()
    budget = probes.Budget(total_s=10.0, reserve_s=25.0)
    assert budget.reserved()
    assert workers.read(budget=budget)[1] == 0


@pytest.mark.parametrize(
    "listing",
    [
        _terminals((HANDLE, "x:y")),  # the handle is live
        _terminals(("term_new", PANE)),  # a new handle for the saved pane
        _terminals(truncated=True),
        _terminals(totalCount=1),
        _terminals(hostScope={"hostIds": []}),
        {},
    ],
)
def test_a_live_or_unproven_terminal_is_asked_again(workers, listing):
    workers.read()
    workers.orca.respond(workers.list, listing)
    assert workers.read()[1] == 1


def test_a_failed_terminal_list_is_asked_again(workers):
    workers.read()
    workers.orca.respond(workers.list, kind="call_failed", reason="x")
    assert workers.read()[1] == 1


@pytest.mark.parametrize(
    "change", [{"state": "failed"}, {"host": "other"}, {"terminal": None}]
)
def test_a_changed_row_is_asked_again(workers, change):
    workers.read()
    assert workers.read({**ROW, **change})[1] == 1


@pytest.mark.parametrize(
    "show",
    [
        {**SHOW, "dispatch": {**SHOW["dispatch"], "completedAt": None}},
        {**SHOW, "dispatch": {**SHOW["dispatch"], "status": "dispatched"}},
        {**SHOW, "dispatch": {**SHOW["dispatch"], "assigneePaneKey": None}},
    ],
)
def test_an_unfinished_or_unprovable_record_is_not_saved(workers, show):
    workers.orca.respond(workers.show, show)
    workers.read()
    assert workers.read()[1] == 1


def test_a_failed_show_or_new_code_is_asked_again(workers, monkeypatch):
    workers.orca.respond(workers.show, kind="call_failed", reason="x")
    workers.read()
    workers.orca.respond(workers.show, SHOW)
    assert workers.read()[1] == 1
    monkeypatch.setattr(cache_mod, "code_version", lambda: "1" * 16)
    assert workers.read()[1] == 1


@pytest.mark.parametrize(
    "name", sorted(p.name for p in FIXTURES.glob("*worker-show*.json"))
)
def test_the_saved_fields_give_the_same_observation(name):
    data = json.loads((FIXTURES / name).read_text())
    show = data.get("result", data)
    small = probes._saved_show(show)
    assert probes.parse_worker_show(RUN, {}, small) == probes.parse_worker_show(
        RUN, {}, show
    )


def test_a_code_change_changes_the_version(monkeypatch):
    before = cache_mod.code_version()
    real = Path.read_bytes
    monkeypatch.setattr(
        Path, "read_bytes", lambda p: real(p) + b"#" * (p.name == "clock.py")
    )
    assert cache_mod.code_version() != before


def test_slow_worktree_status_does_not_keep_the_logs_from_being_read(
    project, patch_orca, patch_git, monkeypatch
):
    project.log()
    elapsed = [0.0]
    budget = probes.Budget(clock=lambda: elapsed[0])
    real = probes._read_worktree

    def slow(path, budget):
        elapsed[0] += 1000.0  # git status takes the whole time budget
        return real(path, budget)

    monkeypatch.setattr(probes, "_read_worktree", slow)
    ctx = SweepContext(
        now=NOW,
        window=timedelta(hours=24),
        window_start=SINCE,
        root=project.work,
        runs=(),
        scope=project.scope,
    )
    collected = probes.collect(ctx, (), project.work, budget)
    assert [a.question for t in collected.transcripts for a in t.asks] == ["ship it?"]


@pytest.mark.parametrize(
    "damage",
    [{"checked_end": "not a time"}, {"helpers": {"d": []}}, {"signature": None}],
)
def test_a_valid_json_entry_with_altered_content_is_ignored(
    project, sweep_home, reads, damage
):
    project.log()
    project.read()
    (entry,) = _entries(sweep_home.state)
    entry.write_text(json.dumps({**json.loads(entry.read_text()), **damage}))
    tails, _ = project.read()
    assert reads == ["s1.jsonl", "s1.jsonl"]
    assert tails[0].asks


@pytest.mark.parametrize("handle", [["term_a"], {"a": 1}, 5])
def test_an_assignee_handle_of_the_wrong_type_is_not_trusted(workers, handle):
    workers.orca.respond(
        workers.show,
        {**SHOW, "dispatch": {**SHOW["dispatch"], "assigneeHandle": handle}},
    )
    workers.read()
    assert workers.read()[1] == 1

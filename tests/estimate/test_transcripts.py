import json
from pathlib import Path

import pytest

from superclaude.cli.estimate import adapters, transcripts

REPOS = [
    "IronbellyOrg/IronClaude",
    "IronbellyOrg/PrivateOne",
    "IronbellyOrg/PrivateTwo",
]
MARKER = "SECRET-MESSAGE-SENTENCE-XYZ"
WT = "/home/coder/workspaces/worktrees"


def line(ts, typ="user", cwd=None, branch=None, session="s1", **extra):
    row = {
        "timestamp": ts,
        "type": typ,
        "sessionId": session,
        "message": {"content": MARKER},
    }
    if cwd:
        row["cwd"] = cwd
    if branch:
        row["gitBranch"] = branch
    row.update(extra)
    return json.dumps(row)


def write(projects, folder, name, lines, sub=None):
    base = Path(projects) / folder
    if sub:
        base = base / sub / "subagents"
    base.mkdir(parents=True, exist_ok=True)
    path = base / name
    path.write_text("\n".join(lines) + "\n")
    return path


def two_events(
    cwd,
    branch=None,
    folder="-home-coder-workspaces-worktrees-IronClaude-issue-721",
    **kw,
):
    return [
        line("2026-01-01T10:00:00Z", "user", cwd, branch, **kw),
        line("2026-01-01T10:05:00Z", "assistant", None, None, **kw),
    ]


def keys(projects, repos=REPOS):
    intervals, coverage = transcripts.scan(projects, repos)
    return sorted({i["issue_key"] for i in intervals}), intervals, coverage


def test_attribution_by_a_cwd_component(tmp_path):
    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
    assert keys(tmp_path)[0] == ["ironbellyorg/ironclaude#721"]


def test_attribution_by_branch_with_the_repository_from_the_folder_name(tmp_path):
    write(
        tmp_path,
        "-home-coder-workspaces-IronClaude",
        "a.jsonl",
        two_events(
            "/home/coder/workspaces/IronClaude", branch="clayphi/issue-721-estimate"
        ),
    )
    assert keys(tmp_path)[0] == ["ironbellyorg/ironclaude#721"]


def test_an_unrelated_session_is_not_attributed(tmp_path):
    write(
        tmp_path,
        "-p",
        "a.jsonl",
        two_events(f"{WT}/IronClaude/other-folder", branch="main"),
    )
    found, intervals, coverage = keys(tmp_path)
    assert (
        found == []
        and intervals == []
        and coverage["issues_with_attributed_sessions"] == 0
    )


def test_a_session_started_in_a_subfolder_of_the_worktree_is_attributed(tmp_path):
    write(
        tmp_path,
        "-p",
        "a.jsonl",
        two_events(f"{WT}/IronClaude/issue-721/.dev/estimation/tools"),
    )
    assert keys(tmp_path)[0] == ["ironbellyorg/ironclaude#721"]


def test_a_worded_worktree_folder_is_attributed_to_its_issue(tmp_path):
    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/PrivateOne/issue-834-clean"))
    assert keys(tmp_path)[0] == ["ironbellyorg/privateone#834"]


def test_issue_72_is_not_issue_721(tmp_path):
    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-72"))
    found = keys(tmp_path)[0]
    assert (
        found == ["ironbellyorg/ironclaude#72"]
        and "ironbellyorg/ironclaude#721" not in found
    )
    write(
        tmp_path, "-q", "b.jsonl", two_events(f"{WT}/IronClaude/issue-721x")
    )  # no separator after the number: not issue-721-
    assert "ironbellyorg/ironclaude#721" not in keys(tmp_path)[0]


def test_two_repositories_that_share_an_issue_number_are_kept_apart(tmp_path):
    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-5"))
    write(tmp_path, "-q", "b.jsonl", two_events(f"{WT}/PrivateOne/issue-5"))
    assert keys(tmp_path)[0] == [
        "ironbellyorg/ironclaude#5",
        "ironbellyorg/privateone#5",
    ]


def test_an_ambiguous_repository_name_is_not_attributed_and_is_recorded(tmp_path):
    write(
        tmp_path, "-p", "a.jsonl", two_events(f"{WT}/GFxAI/issue-9")
    )  # in no in-scope repository
    found, _, coverage = keys(tmp_path)
    assert found == [] and coverage["ambiguous_repository_names"] == ["GFxAI"]
    twin = REPOS + [
        "Other/IronClaude"
    ]  # the same repository name in two owners: two matches
    found, _, coverage = keys(tmp_path, repos=twin)
    write(tmp_path, "-q", "b.jsonl", two_events(f"{WT}/IronClaude/issue-9"))
    found, _, coverage = keys(tmp_path, repos=twin)
    assert found == [] and "IronClaude" in coverage["ambiguous_repository_names"]


def test_a_subagent_transcript_is_read_and_marked(tmp_path):
    write(
        tmp_path,
        "-p",
        "agent-1.jsonl",
        two_events(f"{WT}/IronClaude/issue-721", session="s9"),
        sub="s9",
    )
    _, intervals, coverage = keys(tmp_path)
    assert [i["agent_kind"] for i in intervals] == ["subagent"] and coverage[
        "subagent_files"
    ] == 1
    assert coverage["transcript_files"] == 0


def test_dot_files_are_not_transcripts_and_are_not_counted(
    tmp_path,
):  # macOS AppleDouble files: ._x.jsonl
    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
    write(tmp_path, "-p", "._a.jsonl", ["\x00\x05\x16\x07 not a transcript"])
    write(tmp_path, "-p", "._agent-1.jsonl", ["junk"], sub="s1")
    _, intervals, coverage = keys(tmp_path)
    assert (
        coverage["transcript_files"] == 1
        and coverage["subagent_files"] == 0
        and len(intervals) == 1
    )


def test_a_line_without_a_timestamp_or_not_json_is_skipped(tmp_path):
    rows = [
        json.dumps({"type": "user", "cwd": f"{WT}/IronClaude/issue-721"}),
        "not json",
        "[1, 2]",
        *two_events(f"{WT}/IronClaude/issue-721"),
    ]
    write(tmp_path, "-p", "a.jsonl", rows)
    _, intervals, _ = keys(tmp_path)
    assert len(intervals) == 1


def test_a_twenty_minute_wait_keeps_the_types_and_sessions_of_its_two_ends(tmp_path):
    rows = [
        line("2026-01-01T10:00:00Z", "assistant", f"{WT}/IronClaude/issue-721"),
        line("2026-01-01T10:00:01Z", "system"),  # bookkeeping line: not an event
        line("2026-01-01T10:20:00Z", "user"),
    ]
    write(tmp_path, "-p", "a.jsonl", rows)
    (i,) = keys(tmp_path)[1]
    assert (i["prev_type"], i["next_type"]) == ("assistant", "user")
    assert (i["start"], i["end"]) == ("2026-01-01T10:00:00Z", "2026-01-01T10:20:00Z")
    assert i["prev_session_id"] == i["next_session_id"] == i["session_id"] == "s1"
    assert set(i) == set(adapters.FIELDS) and i["source"] == "transcript"


def test_a_line_without_cwd_keeps_the_attribution_of_the_line_before(tmp_path):
    rows = [
        line("2026-01-01T10:00:00Z", "user", f"{WT}/IronClaude/issue-721"),
        line("2026-01-01T10:01:00Z", "assistant"),
        line("2026-01-01T10:02:00Z", "user"),
    ]
    write(tmp_path, "-p", "a.jsonl", rows)
    assert len(keys(tmp_path)[1]) == 2


def test_an_interval_across_a_change_of_issue_is_dropped(tmp_path):
    rows = [
        line("2026-01-01T10:00:00Z", "user", f"{WT}/IronClaude/issue-721"),
        line("2026-01-01T10:10:00Z", "assistant", f"{WT}/IronClaude/issue-5"),
        line("2026-01-01T10:11:00Z", "user"),
    ]
    write(tmp_path, "-p", "a.jsonl", rows)
    _, intervals, _ = keys(tmp_path)
    assert [(i["issue_key"], i["start"]) for i in intervals] == [
        ("ironbellyorg/ironclaude#5", "2026-01-01T10:10:00Z")
    ]


def test_a_stub_adapter_is_aggregated_without_changing_the_aggregation(tmp_path):
    def stub(context):
        return [
            adapters.make_interval(
                "stub",
                "ironbellyorg/ironclaude#1",
                "2026-01-01T00:00:00Z",
                "2026-01-01T00:10:00Z",
                "w1",
                "worker",
                "dispatch",
                "worker_done",
            )
        ]

    adapters.register("stub", stub)
    try:
        write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
        out = adapters.collect({"projects": tmp_path, "repos": REPOS})
        assert {i["source"] for i in out} == {"transcript", "stub"}
        assert out[0]["issue_key"] == "ironbellyorg/ironclaude#1"
        assert adapters.collect({}, names=["stub"])[0]["agent_kind"] == "worker"
    finally:
        adapters.unregister("stub")
    assert "stub" not in adapters.ADAPTERS


def test_a_malformed_interval_is_refused():
    with pytest.raises(adapters.AdapterError):
        adapters.check({"source": "x"})
    with pytest.raises(adapters.AdapterError):
        adapters.check(
            adapters.make_interval(
                "x",
                "k",
                "2026-01-01T01:00:00Z",
                "2026-01-01T00:00:00Z",
                "s",
                "main",
                "a",
                "b",
            )
        )


def test_no_message_text_reaches_any_output_file(tmp_path):
    projects = tmp_path / "projects"
    write(projects, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
    root = tmp_path / "estimation"
    (root / "dataset" / "pending").mkdir(parents=True)
    (root / "dataset" / "pending" / "survey.json").write_text(
        json.dumps({"in_scope": REPOS})
    )
    coverage = transcripts.run(root=root, projects=projects)
    outputs = [p for p in root.rglob("*") if p.is_file()]
    assert {p.name for p in outputs} == {
        "survey.json",
        "transcript-intervals.jsonl",
        "transcript-coverage.json",
    }
    assert all(MARKER not in p.read_text() for p in outputs)
    assert all("local" in p.parts for p in outputs if p.name.startswith("transcript"))
    assert coverage["intervals"] == 1


def test_the_first_run_prints_the_coverage_figures_and_writes_them_under_local(
    tmp_path,
):
    projects = tmp_path / "projects"
    write(
        projects,
        "-p",
        "a.jsonl",
        [
            line("2025-12-01T09:00:00Z", "user", f"{WT}/IronClaude/issue-721"),
            line("2025-12-01T09:10:00Z", "assistant"),
        ],
        sub=None,
    )
    write(
        projects, "-p", "b.jsonl", two_events(f"{WT}/PrivateOne/issue-5", session="s2")
    )
    write(
        projects,
        "-p",
        "agent-1.jsonl",
        two_events(f"{WT}/PrivateOne/issue-5", session="s2"),
        sub="s2",
    )
    root = tmp_path / "estimation"
    (root / "dataset" / "pending").mkdir(parents=True)
    (root / "dataset" / "pending" / "survey.json").write_text(
        json.dumps({"in_scope": REPOS})
    )
    transcripts.run(root=root, projects=projects)
    stored = json.loads(
        (root / "local" / "pending" / "transcript-coverage.json").read_text()
    )
    assert stored["oldest_transcript_timestamp"] == "2025-12-01T09:00:00Z"
    assert (stored["transcript_files"], stored["subagent_files"]) == (2, 1)
    assert stored["issues_with_attributed_sessions"] == 2
    assert stored["attributed_sessions_per_repository"] == {
        "ironbellyorg/privateone": 1,
        "ironbellyorg/ironclaude": 1,
    }
    data = (root / "local" / "pending" / "transcript-intervals.jsonl").read_bytes()
    assert data.endswith(b"\n") and not data.endswith(b"\n\n")
    assert all(not ln.endswith((b" ", b"\t")) for ln in data.split(b"\n"))


def test_the_scan_is_deterministic(tmp_path):
    projects = tmp_path / "projects"
    for i in range(3):
        write(
            projects,
            f"-p{i}",
            "a.jsonl",
            two_events(f"{WT}/IronClaude/issue-{700 + i}", session=f"s{i}"),
        )
    root = tmp_path / "estimation"
    (root / "dataset" / "pending").mkdir(parents=True)
    (root / "dataset" / "pending" / "survey.json").write_text(
        json.dumps({"in_scope": REPOS})
    )
    transcripts.run(root=root, projects=projects)
    first = (root / "local/pending/transcript-intervals.jsonl").read_bytes()
    transcripts.run(root=root, projects=projects)
    assert (root / "local/pending/transcript-intervals.jsonl").read_bytes() == first

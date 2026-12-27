"""The real-package check on made-up folders, and the README against the code (Task 10)."""

import re
import signal
import time
from pathlib import Path

import builders as b
import packages as p
from expcost import realcheck, record, sessions, survey

ROOT = Path(__file__).resolve().parents[1]
REJECTED = "TASK-WF-rejected-20260101-000003"
NO_SESSION = "TASK-WF-nosession-20260101-000002"
GOOD = "TASK-WF-good-20260101-000001"


def rec(name):
    return "/x/.dev/tasks/to-do/" + name + "/progress.md"


def folders(tmp_path, concurrent):
    """A done folder with three packages and a projects folder with their sessions; returns both paths."""
    done, projects = tmp_path / "done", tmp_path / "projects"
    for name, lines in ((REJECTED, [p.start(1), p.done(1)]), (NO_SESSION, [p.start(1), p.done(1)]), (GOOD, [p.start(1), p.done(1)])):
        b.write_record(done / name, lines)
    b.write_record(done / "notes-without-a-timestamp", [p.start(1)])
    mine = projects / "-home-x-IronClaude"
    b.write_session(mine, "good", [
        *p.turn("g1", 0, 1, p.bash("c1", p.start(1), rec=rec(GOOD))),
        *p.turn("g2", 10, 5, b.agent("a1"), helpers={"a1": "h"}),
        *p.turn("g3", 20, 2, p.bash("c2", p.done(1), rec=rec(GOOD))),
    ])
    b.write_helper(mine, "good", "h", p.turn("x", 15, 40))
    b.write_session(mine, "rejected", [*p.turn("r1", 0, 1, p.bash("c1", p.start(1), rec=rec(REJECTED)))])
    b.write_session(projects / "-home-x-Other", "elsewhere", [
        *p.turn("e1", 5, 1000, p.bash("c1", p.start(1), rec=rec(GOOD))),
    ])
    if concurrent:
        mention = b.call("c1", "Bash", {"command": "ls /x/.dev/tasks/to-do/" + GOOD})
        b.write_session(mine, "mention", [*p.turn("n1", 5, 100, mention), {"type": "strange", "text": b.MARKER}])
        b.write_session(mine, "mention2", [*p.turn("n2", 6, 200, mention)])
    return done, projects


def run(tmp_path, capsys, concurrent=True, extra=()):
    done, projects = folders(tmp_path, concurrent)
    code = realcheck.main([str(done), str(projects), *extra])
    return code, capsys.readouterr().out.splitlines()


def test_one_ok_one_rejected_one_without_session_files_and_the_counts(tmp_path, capsys):
    code, lines = run(tmp_path, capsys)
    assert code == 0
    assert lines == [
        REJECTED + ": sessions=1 helpers=0 UnmatchedRecord task=1 kind=complete",
        "left out mention.jsonl: UsageError",
        GOOD + ": sessions=1 helpers=1 rows: ok kinds=task:1,round:1,review:0,outside:1,other:1,totals_check:0,client_starts:0"
        " package=47,0,0,47 other=1,0,0,1 merged=48,0,0,48 match= incomplete=False",
        "tried=3 ok=1 rejected=UnmatchedRecord:1 no_session_files=1 left_out=2 left_out_read_errors=1",
    ]
    assert b.MARKER not in "\n".join(lines)


def test_concurrent_sessions_that_only_mention_the_package_change_no_total(tmp_path, capsys):
    _, with_them = run(tmp_path / "a", capsys, concurrent=True)
    _, without = run(tmp_path / "b", capsys, concurrent=False)
    assert [line for line in with_them if line.startswith(GOOD)] == [line for line in without if line.startswith(GOOD)]
    assert without[-1] == "tried=3 ok=1 rejected=UnmatchedRecord:1 no_session_files=1 left_out=0 left_out_read_errors=0"


def test_max_stops_before_the_good_package(tmp_path, capsys):
    code, lines = run(tmp_path, capsys, extra=("--max", "2"))
    assert code == 1
    assert lines[-1] == "tried=2 ok=0 rejected=UnmatchedRecord:1 no_session_files=1 left_out=0 left_out_read_errors=0"


def test_no_session_file_at_all_ends_with_a_plain_line(tmp_path, capsys):
    done = tmp_path / "done"
    b.write_record(done / GOOD, [p.start(1), p.done(1)])
    (tmp_path / "projects").mkdir()
    assert realcheck.main([str(done), str(tmp_path / "projects")]) == 1
    assert capsys.readouterr().out.splitlines() == [
        "tried=1 ok=0 rejected= no_session_files=1 left_out=0 left_out_read_errors=0",
    ]


def test_the_check_stops_at_its_own_limit_with_one_line_and_its_own_exit_code(tmp_path, capsys, monkeypatch):
    """Issue 1947: a check that cannot finish in time ends with a line that names the limit, never with a crash."""
    done, projects = folders(tmp_path, False)
    monkeypatch.setattr(realcheck, "candidates", lambda *args: time.sleep(5))
    code = realcheck.main([str(done), str(projects), "--limit-seconds", "0.05"])
    assert capsys.readouterr().out.splitlines() == ["stopped: limit-seconds=0.05 reached before the check ended"]
    assert code == realcheck.LIMIT_EXIT and code not in (0, 1)
    assert signal.getitimer(signal.ITIMER_REAL)[0] == 0


def test_a_check_that_ends_in_time_leaves_no_timer_running(tmp_path, capsys):
    code, lines = run(tmp_path, capsys, extra=("--limit-seconds", "60"))
    assert code == 0 and lines[-1].startswith("tried=3 ok=1 ")
    assert signal.getitimer(signal.ITIMER_REAL)[0] == 0


def readme():
    return (ROOT / "README.md").read_text()


def test_readme_lists_exactly_the_known_record_types():
    section = readme().split("## Known record types", 1)[1].split("\n## ", 1)[0]
    listed = re.findall(r"`([a-z-]+)`", section.split("\n\n")[1])
    assert tuple(listed) == sessions.KNOWN_TYPES


def test_readme_names_only_functions_the_code_has():
    names = set(re.findall(r"`(\w+)\(", readme()))
    assert len(names) >= 20
    modules = (sessions, record, survey, realcheck)
    assert not sorted(name for name in names if not any(hasattr(module, name) for module in modules))


def test_readme_has_the_named_sections():
    text = readme()
    for heading in ("## What this folder is for", "## Functions", "## Known record types", "## Rules", "## Test command",
                    "## What the survey found", "## Known limits"):
        assert heading in text
    assert "uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q" in text


def test_a_package_named_only_in_a_helper_file_gives_its_session(tmp_path):
    """Review of pull request 1942: a helper alone wrote the task record, so only the helper file holds the package name."""
    mine = tmp_path / "projects" / "-home-x-IronClaude"
    session = b.write_session(mine, "main", [*p.turn("m1", 0, 1, b.agent("a1"), helpers={"a1": "h"})])
    b.write_helper(mine, "main", "h", p.turn("x1", 5, 1, p.bash("c1", p.start(1), rec=rec(GOOD))))
    b.write_session(mine, "unrelated", p.turn("u1", 0, 1))
    assert realcheck.candidates(tmp_path / "projects", [GOOD], "IronClaude") == {GOOD: [session]}

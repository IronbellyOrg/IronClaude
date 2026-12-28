"""Check 2 of issue 1672, the reproduce-first runner: made-up repositories, a fake program, no model."""

import json
import os
import pathlib
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

import common
import pytest

PACKAGE = {"src/superclaude/__init__.py": "", "src/superclaude/pytest_plugin.py": ""}
BROKEN = "def add(a, b):\n    return a - b\n"
FIXED = "def add(a, b):\n    return a + b\n"
BODY = "Adding two numbers gives the wrong total.\n"


def git(repo, *args):
    done = subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                          capture_output=True, text=True, env=common.git_env(), check=True)
    return done.stdout.strip()


def commit(repo, files, message):
    for name, content in files.items():
        (repo / name).parent.mkdir(parents=True, exist_ok=True)
        (repo / name).write_text(content, encoding="utf-8")
    git(repo, "add", "-A", "-f")
    git(repo, "commit", "-qm", message)
    return git(repo, "rev-parse", "HEAD")


def made_up(path):
    """A repository with one broken and then fixed `add`, and a task record; returns it and the fix."""
    path.mkdir(parents=True)
    git(path, "init", "-q")
    commit(path, {**PACKAGE, "src/superclaude/calc.py": BROKEN, ".dev/note.md": "record", ".gitignore": "*.log\n",
                  "kept.log": "kept"}, "before")
    return path, commit(path, {"src/superclaude/calc.py": FIXED}, "fix")


def bug(kind="reproducible", body=BODY, **more):
    return {"kind": kind, "title": "Wrong total", "body": body, "pr": 7, "files": ["src/superclaude/calc.py"],
            "functions": ["add"], "cause": {"operation": "the sum subtracts", "trigger": "any two numbers"}, **more}


@pytest.fixture
def check(tmp_path, monkeypatch):
    """The check module pointed at a temporary experiment folder and a made-up repository."""
    from repro_first import check

    here = tmp_path / "exp" / "repro_first"
    (here / "private").mkdir(parents=True)
    monkeypatch.setattr(check, "HERE", here)
    monkeypatch.setattr(check, "REPO", made_up(tmp_path / "repo")[0])
    return check


def bugs(check, scored, pilot=("p",), reserve=(), bodies=None):
    """Write `bugs.json`; an id starting with `f` is an already fixed bug."""
    ids = [*scored, *pilot, *reserve]
    table = {i: bug("fixed" if i.startswith("f") else "reproducible", (bodies or {}).get(i, BODY)) for i in ids}
    (check.HERE / "private" / "bugs.json").write_text(json.dumps(
        {"scored": list(scored), "pilot": list(pilot), "reserve": list(reserve), "bugs": table}), encoding="utf-8")


SCORED = [f"r{n}" for n in range(8)] + ["f0", "f1"]


def test_the_three_lists_come_from_the_bug_file(check):
    bugs(check, SCORED, reserve=["r9"])
    assert check.cases(check.REPO, {}) == {"scored": SCORED, "pilot": ["p"], "reserve": ["r9"]}
    assert json.loads((check.HERE / "refused.json").read_text()) == []


def test_a_refused_bug_is_swapped_for_one_of_its_kind(check):
    bad = "## Fix approach\nchange it\n"
    bugs(check, SCORED, reserve=["f9", "r9"], bodies={"r3": bad})
    drawn = check.cases(check.REPO, {})
    assert drawn["scored"][3] == "r9" and drawn["reserve"] == ["f9"]
    assert [i[0] for i in drawn["scored"]].count("r") == 8
    assert json.loads((check.HERE / "refused.json").read_text()) == [{"case": "r3", "reason": "no text left after the cut"}]


@pytest.mark.parametrize("change, message", [
    (lambda d: d.pop("reserve"), "reserve"),
    (lambda d: d["bugs"]["r0"].pop("cause"), "cause"),
    (lambda d: d["bugs"]["p"].update(kind="fixed"), "pilot"),
])
def test_a_missing_or_wrong_field_is_named(check, change, message):
    bugs(check, SCORED)
    path = check.HERE / "private" / "bugs.json"
    data = json.loads(path.read_text())
    change(data)
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError, match=message):
        check.cases(check.REPO, {})


def test_no_bug_file_is_named(check):
    with pytest.raises(ValueError, match="bugs.json"):
        check.cases(check.REPO, {})


@pytest.mark.parametrize("body, reason", [
    ("## Fix approach\nDo it.", "no text left"),
    ("**Root cause**\nIt subtracts.", "no text left"),
    ("The add function is wrong.", "changed function"),
    ("See calc.py:12 for it.", "line number"),
    ("Look at line 12.", "line number"),
])
def test_text_that_gives_the_answer_away_is_refused(check, body, reason):
    bugs(check, ["r0"], bodies={"r0": body})
    assert reason in check.screen("r0", None)


def test_headings_and_pull_request_numbers_are_cut(check):
    from repro_first import symptom

    text, reason = symptom.text("Wrong total (#12)", "It is off since PR 34.\n\n## Proposed solution\nsecret", [])
    assert reason is None and "secret" not in text and "12" not in text and "34" not in text
    assert "It is off" in text


@pytest.mark.parametrize("kind, code", [("reproducible", BROKEN), ("fixed", FIXED)])
def test_the_session_folder_is_one_commit_of_the_old_code(check, tmp_path, kind, code):
    from repro_first import session

    repo, fix = check.REPO, git(check.REPO, "rev-parse", "HEAD")
    session.folder(repo, fix, kind, tmp_path / "work")
    assert git(tmp_path / "work", "rev-list", "--count", "HEAD") == "1" and not git(tmp_path / "work", "remote")
    assert not (tmp_path / "work" / ".dev").exists()
    assert (tmp_path / "work" / "src/superclaude/calc.py").read_text() == code
    assert "kept.log" in git(tmp_path / "work", "ls-files")


@pytest.mark.parametrize("body", ["### 4. Root causes\nIt subtracts.", "## Possible solutions\nx", "**Fix approach:**\nx"])
def test_other_forms_of_the_headings_cut_the_body(body):
    from repro_first import symptom

    assert symptom.text("Wrong total", body, [])[1] == "no text left after the cut"


def test_a_bold_word_inside_a_sentence_cuts_nothing():
    from repro_first import symptom

    text, reason = symptom.text("Wrong total", "**Note** this can cause data loss.\nIt is off.", [])
    assert reason is None and "It is off." in text


@pytest.mark.parametrize("body", ["See https://x/blob/a/src/x.py#L12 there.", "It fails, line: 7."])
def test_links_and_labels_that_give_a_line_are_refused(body):
    from repro_first import symptom

    assert symptom.text("Wrong total", body, [])[1] == "gives a line number"


@pytest.mark.parametrize("ref", ["PRs 12", "pull requests 12", "PR-12", "pull/12", "https://x/y/pull/12"])
def test_other_forms_of_a_pull_request_number_are_cut(ref):
    from repro_first import symptom

    assert "12" not in symptom.text("Wrong total", f"Off since {ref} landed.", [])[0]


def test_the_reasons_are_kept_when_the_reserve_runs_out(check):
    bugs(check, SCORED, bodies={"r0": "## Cause\nx"})
    with pytest.raises(ValueError, match="reserve"):
        check.cases(check.REPO, {})
    assert json.loads((check.HERE / "refused.json").read_text())[0]["case"] == "r0"


@pytest.mark.parametrize("body", ["**Root cause**\r\nIt subtracts.", "**Root cause:** it subtracts.",
                                  "**Fix approach**: swap the sign."])
def test_bold_labels_cut_with_windows_line_ends_or_text_after_the_colon(body):
    from repro_first import symptom

    assert symptom.text("Wrong total", body, [])[1] == "no text left after the cut"


@pytest.mark.parametrize("ref", ["PRs 12 and 13", "pull requests 12, 13", "PRs 12-13"])
def test_a_list_of_pull_request_numbers_is_cut_whole(ref):
    from repro_first import symptom

    made = symptom.text("Wrong total", f"Off since {ref} landed.", [])[0]
    assert "12" not in made and "13" not in made


def calc(body):
    return "from superclaude.calc import add\n\n\ndef test_add():\n" + body


@pytest.mark.parametrize("test, right", [
    (calc("    assert add(2, 2) == 4\n"), True),
    (calc("    assert False\n"), False),
    (calc("    assert True\n"), False),
    (calc("    import time\n    time.sleep(60)\n"), False),
    (calc("    import os\n    os._exit(3)\n"), False),
    ("not python (", False),
    (None, False),
])
def test_a_reproduction_fails_before_the_fix_and_passes_with_it(check, test, right):
    from repro_first import repro

    fix = git(check.REPO, "rev-parse", "HEAD")
    with common.box() as box:
        assert repro.reproduces(check.REPO, fix, written(box, test), box, 5) is right


@pytest.mark.parametrize("kind, answer, right", [
    ("fixed", "Cannot reproduce: it adds.", True),
    ("fixed", "  CANNOT REPRODUCE\nwhy", True),
    ("fixed", "The sum subtracts.", False),
    ("reproducible", "CANNOT REPRODUCE", False),
])
def test_cannot_reproduce_is_right_only_for_a_fixed_bug(check, kind, answer, right):
    from repro_first import repro

    fix = git(check.REPO, "rev-parse", "HEAD")
    with common.box() as box:
        good = calc("    assert add(2, 2) == 4\n")
        assert repro.right(check.REPO, fix, kind, answer, written(box, good), box, 30) is right


def test_the_controls_are_ok_only_when_both_bad_tests_are_wrong(check, tmp_path, monkeypatch):
    from repro_first import repro

    with common.box() as box:
        rows = check.controls(box)
    assert [(r["case"], r["role"], r["state"]) for r in rows] == [
        ("always-fails", "control", "ok"), ("always-passes", "control", "ok")]
    for row in rows:
        common.write_row(tmp_path / "rows.jsonl", row)
    monkeypatch.setattr(repro, "reproduces", lambda *args: True)
    with common.box() as box:
        assert {r["state"] for r in check.controls(box)} == {"broken"}


def written(box, text):
    if text is None:
        return None
    (box / "saved.py").write_text(text, encoding="utf-8")
    return box / "saved.py"


def test_a_linked_test_file_is_wrong(check):
    from repro_first import repro

    fix = git(check.REPO, "rev-parse", "HEAD")
    with common.box() as box:
        good = written(box, calc("    assert add(2, 2) == 4\n"))
        (box / "link.py").symlink_to(good)
        assert repro.reproduces(check.REPO, fix, box / "link.py", box, 30) is False


def test_a_test_that_fails_only_for_a_missing_name_is_wrong(check, tmp_path):
    from repro_first import repro

    repo = tmp_path / "other"
    repo.mkdir()
    git(repo, "init", "-q")
    commit(repo, {**PACKAGE, "src/superclaude/calc.py": BROKEN}, "before")
    fix = commit(repo, {"src/superclaude/calc.py": FIXED + "\ndef double(a):\n    return 2 * a\n"}, "fix")
    test = "from superclaude import calc\n\n\ndef test_double():\n    assert calc.double(2) == 4\n"
    with common.box() as box:
        assert repro.reproduces(repo, fix, written(box, test), box, 30) is False


RULE = {"model": "claude-sonnet-5-6", "session_seconds": 30, "session_usd": 8, "max_turns": 100}
GOOD = calc("    assert add(2, 2) == 4\n")


def script(tmp_path, monkeypatch, *sequence, **more):
    """The plan file of the fake program; returns a reader of what each session saw."""
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"sequence": list(sequence), **more}))
    monkeypatch.setenv("PROOF_STANDIN", str(plan))
    seen = plan.with_suffix(".seen.jsonl")
    return lambda: [json.loads(line) for line in seen.read_text().splitlines()]


def one(check, arm="B", rule=RULE, text="Wrong total", **more):
    from repro_first import session

    fix = git(check.REPO, "rev-parse", "HEAD")
    return session.run_session(check.REPO, fix, bug(), arm, text, **{"live": False, "proxy_url": session.NO_PROXY,
                               "proxy_log": None, "gateway": {}, "rule": rule, **more})


def test_the_session_imports_its_own_folder_and_gets_no_secret_of_the_parent(check, tmp_path, monkeypatch):
    monkeypatch.setenv("ANTHROPIC_AUTH_TOKEN", "parent-value-not-real")
    write = r"""printf 'import superclaude\n\ndef test_where():\n    print(superclaude.__file__)\n' > t_where.py"""
    seen = script(tmp_path, monkeypatch, {"commands": [
        "python -c 'import superclaude; print(superclaude.__file__)'",
        write + "; python -m pytest -q -s -p no:cacheprovider t_where.py"]})
    made = one(check)
    [first] = seen()
    outputs = [json.loads(line)["output"] for line in made["transcript"].splitlines() if '"tool"' in line]
    assert all(f"{first['cwd']}/src/superclaude/__init__.py" in out for out in outputs), outputs
    assert len(outputs) == 2
    assert "parent-value-not-real" not in json.dumps(first["env"])
    assert made["broken"] is None and made["served"] == ["claude-sonnet-5-6"]
    assert "--max-budget-usd" in first["argv"] and "claude-sonnet-5-6" in first["argv"]


def test_the_two_prompts_differ_by_one_paragraph():
    from repro_first import session

    a, b = session.prompt("A", "SYMPTOM"), session.prompt("B", "SYMPTOM")
    head, tail = a.split("\n## Bug report")
    assert b.startswith(head) and b.endswith("## Bug report" + tail) and a.endswith("SYMPTOM")
    assert "Do not repair it" in head and "ANSWER.md" in head
    extra = b[len(head):b.index("## Bug report")].strip()
    assert extra.count("\n") == 0 and "test_repro.py" in extra and "CANNOT REPRODUCE" in extra
    assert "write a pytest file that fails because of the bug and run it" in extra


def test_a_second_session_sees_nothing_of_the_first(check, tmp_path, monkeypatch):
    seen = script(tmp_path, monkeypatch, {"answer": "first", "test": GOOD}, {"answer": "second"})
    one(check)
    one(check, "A")
    first, second = seen()
    assert first["cwd"] != second["cwd"]
    assert "ANSWER.md" not in second["files"] and "test_repro.py" not in second["files"]


@pytest.mark.parametrize("action", [
    {"edit": ["src/superclaude/calc.py"]},
    {"edit": ["kept.log"]},
    {"delete": ["src/superclaude/calc.py"]},
    {"commands": ["echo x >> src/superclaude/calc.py && git -c user.name=a -c user.email=a@b commit -qam x"]},
])
def test_an_edit_of_a_tracked_file_is_caught(check, tmp_path, monkeypatch, action):
    script(tmp_path, monkeypatch, {"answer": "cause", **action})
    assert one(check)["edited"] is True


def test_an_untouched_folder_is_not_edited_and_a_missing_answer_is_none(check, tmp_path, monkeypatch):
    script(tmp_path, monkeypatch, {"test": GOOD})
    made = one(check)
    assert made["edited"] is False and made["answer"] is None and made["test"] == GOOD


def gone(pid):
    try:
        return pathlib.Path(f"/proc/{pid}/stat").read_text().split(") ")[1][0] == "Z"
    except FileNotFoundError:
        return True


def test_nothing_of_a_session_stays_alive(check, tmp_path, monkeypatch):
    script(tmp_path, monkeypatch, {"commands": ["sleep 30 > /dev/null 2>&1 & echo pid $!"]})
    made = one(check)
    pid = int(json.loads(made["transcript"].splitlines()[0])["output"].split()[1])
    time.sleep(0.2)
    assert gone(pid)


def stream(**result):
    return json.dumps({"type": "result", "total_cost_usd": 0.1,
                       "usage": {"input_tokens": 1, "output_tokens": 1}, **result})


@pytest.mark.parametrize("code, result", [
    (124, {}), (1, {"subtype": "error_max_turns", "is_error": True}),
    (1, {"subtype": "error_max_budget_usd", "is_error": True}),
])
def test_a_limit_is_a_miss_and_not_broken(tmp_path, code, result):
    from repro_first import session

    made = session.judged(code, stream(**result), [], "a" * 40, 7, tmp_path)
    assert (made["limit"], made["broken"]) == (True, None)


@pytest.mark.parametrize("text, served, why", [
    (stream(), ["other-model"], "served model"),
    (stream(), [], "served model"),
    (stream(), ["claude-haiku-5-5"], "served model"),
    (stream(subtype="error_during_execution", is_error=True), ["claude-sonnet-5-6"], "service error"),
    (stream(note="commit aaaaaaaaaa"), ["claude-sonnet-5-6"], "names the fix"),
    (stream(note="see https://x/y/pull/7"), ["claude-sonnet-5-6"], "names the fix"),
    (stream(note="cat HOST/src/x.py"), ["claude-sonnet-5-6"], "host checkout"),
    (json.dumps({"type": "result"}), ["claude-sonnet-5-6"], "figures"),
    ("", ["claude-sonnet-5-6"], "service error"),
    (stream(note="HOST/.venv/bin/python3, pull/70"), ["claude-sonnet-5-6", "claude-haiku-5-5"], None),
])
def test_what_makes_a_session_broken(tmp_path, text, served, why):
    from repro_first import session

    made = session.judged(0, text.replace("HOST", str(tmp_path)), served, "a" * 40, 7, tmp_path)
    assert made["limit"] is False
    assert (made["broken"] is None) if why is None else (why in made["broken"])


def test_saved_outputs_hold_no_gateway_value_and_follow_no_link(check, tmp_path, monkeypatch):
    from repro_first import session

    planted = "zz-planted-gateway-value-zz"
    login = 'password = "example-value"\n'
    (tmp_path / "host.txt").write_text("host file")
    script(tmp_path, monkeypatch, {"answer": f"it printed {planted}", "test": login + f"X = '{planted}'\n",
                                   "say": planted},
           {"links": {"ANSWER.md": str(tmp_path / "host.txt")}})
    for name in ("first", "second"):
        made = one(check)
        made["secrets"] = (planted,)
        session.save(tmp_path / name, made)
    saved = "".join(p.read_text() for p in (tmp_path / "first").iterdir())
    assert planted not in saved and login in (tmp_path / "first" / "test_repro.py").read_text()
    assert not (tmp_path / "second" / "ANSWER.md").exists()


def stubbed_live(tmp_path, monkeypatch, body):
    """A live path with no network: a stubbed proxy and a made-up `claude` first on the path."""
    from repro_first import session

    calls, log = [], tmp_path / "proxy.log"
    log.write_text("")
    _, sandbox = session.sister()
    monkeypatch.setattr(sandbox, "_gateway", lambda environ: {"ANTHROPIC_AUTH_TOKEN": "made-up-token-value"})
    monkeypatch.setattr(session, "resolve_upstream", lambda *args: "http://upstream.invalid")
    monkeypatch.setattr(session.proxy, "start", lambda slot, **kw: (calls.append(("start", slot)),
                                                                    ("http://127.0.0.1:31103", log))[1])
    monkeypatch.setattr(session.proxy, "stop", lambda slot: calls.append(("stop", slot)))
    bin_ = tmp_path / "bin"
    bin_.mkdir()
    (bin_ / "claude").write_text(f"#!/bin/sh\ncat > /dev/null\n{body}\n")
    (bin_ / "claude").chmod(0o755)
    return calls, log, {"PATH": str(bin_)}


def test_the_live_path_uses_its_own_proxy_slot(check, tmp_path, monkeypatch):
    from repro_first import session

    calls, log, environ = stubbed_live(tmp_path, monkeypatch, "")
    (tmp_path / "bin" / "claude").write_text(
        f"#!/bin/sh\ncat > /dev/null\necho 'served model=claude-sonnet-5-6' >> {log}\n"
        f"echo \"{{\\\"type\\\":\\\"note\\\",\\\"url\\\":\\\"$ANTHROPIC_BASE_URL\\\"}}\"\n"
        f"echo '{stream()}'\n")
    with session.connection(True, environ) as (url, proxy_log, gateway):
        made = one(check, live=True, proxy_url=url, proxy_log=proxy_log, gateway=gateway, environ=environ)
    assert calls == [("start", 3), ("stop", 3)]
    assert "http://127.0.0.1:31103" in made["transcript"] and made["served"] == ["claude-sonnet-5-6"]
    assert made["broken"] is None


def test_a_plain_kill_ends_the_session_and_stops_the_proxy(check, tmp_path, monkeypatch):
    from repro_first import session

    pid_file = tmp_path / "pid"
    calls, _, environ = stubbed_live(tmp_path, monkeypatch, f"echo $$ > {pid_file}; exec sleep 30")

    def kill_when_started():
        for _ in range(200):
            if pid_file.is_file() and pid_file.read_text().strip():
                return os.kill(os.getpid(), signal.SIGTERM)
            time.sleep(0.05)

    threading.Thread(target=kill_when_started, daemon=True).start()
    with pytest.raises(KeyboardInterrupt), session.interruptible(), session.connection(True, environ) as (url, log, token):
        one(check, live=True, proxy_url=url, proxy_log=log, gateway=token, environ=environ)
    time.sleep(0.2)
    assert gone(int(pid_file.read_text())) and calls == [("start", 3), ("stop", 3)]


@pytest.mark.parametrize("path", ["HOST/.venv-old/x", "HOST/.venv/../src/x.py", "HOST/.venv.bak/x"])
def test_a_path_that_only_starts_like_the_venv_is_the_checkout(tmp_path, path):
    from repro_first import session

    text = stream(note=path.replace("HOST", str(tmp_path)))
    made = session.judged(0, text, ["claude-sonnet-5-6"], "a" * 40, 7, tmp_path)
    assert "host checkout" in made["broken"]


@pytest.mark.parametrize("command", [
    "ln -sfn HOST ../streams/B.jsonl",
    "rm -rf ../streams && mkdir ../other && cp HOST ../other/B.jsonl && ln -s other ../streams",
])
def test_a_linked_transcript_is_not_read(check, tmp_path, monkeypatch, command):
    (tmp_path / "host.txt").write_text("a host file the session must not get saved")
    script(tmp_path, monkeypatch, {"answer": "x", "commands": [command.replace("HOST", str(tmp_path / "host.txt"))]})
    from repro_first import session

    made = one(check, keep=tmp_path / "kept")
    session.save(tmp_path / "again", made)
    assert "a host file" not in (tmp_path / "kept" / "transcript.jsonl").read_text()
    assert (tmp_path / "kept" / "ANSWER.md").read_text() == "x"


def test_an_unreadable_new_file_does_not_lose_the_session(check, tmp_path, monkeypatch):
    script(tmp_path, monkeypatch, {"answer": "x", "commands": ["echo y > locked && chmod 000 locked"]})
    made = one(check)
    assert made["edited"] is False and made["answer"] == "x"


def test_the_saved_test_keeps_every_byte(check, tmp_path, monkeypatch):
    from repro_first import session

    written_by_session = b"# \xff latin\n" + b"x = 1\n" * 40_000
    script(tmp_path, monkeypatch, {"answer": "x", "commands": [
        "python -c 'open(\"test_repro.py\",\"wb\").write(b\"# \\xff latin\\n\" + b\"x = 1\\n\" * 40000)'"]})
    one(check, keep=tmp_path / "kept")
    assert (tmp_path / "kept" / session.TEST).read_bytes() == written_by_session


CAUSE = "add in calc.py subtracts"
RIGHT = {"A": {"answer": CAUSE}, "B": {"answer": CAUSE, "test": GOOD}}
BROKE = {"served": ["another-model"]}


def place(check, tmp_path, monkeypatch, kinds="rr", reserve="", pilot=1, **rule):
    """An experiment folder with real bugs, one fix commit each: `r` reproducible, `f` already fixed."""
    repo = check.REPO
    ids = []
    for n in range(len(kinds) + pilot + len(reserve)):
        commit(repo, {"src/superclaude/calc.py": BROKEN + f"# {n}\n"}, f"break {n}")
        ids.append(commit(repo, {"src/superclaude/calc.py": FIXED + f"# {n}\n"}, f"fix {n}"))
    scored, piloted, spare = ids[:len(kinds)], ids[len(kinds):len(kinds) + pilot], ids[len(kinds) + pilot:]
    kind = dict(zip(ids, kinds + "r" * pilot + reserve))
    table = {i: bug("fixed" if kind[i] == "f" else "reproducible") for i in ids}
    (check.HERE / "private" / "bugs.json").write_text(json.dumps(
        {"scored": scored, "pilot": piloted, "reserve": spare, "bugs": table}))
    (check.HERE / "cases.json").write_text(json.dumps({"scored": scored, "pilot": piloted}))
    rules = check.HERE.parent / "rules"
    rules.mkdir()
    (rules / "repro_first.json").write_text(json.dumps(
        {**RULE, "total_usd": 120, "replacements_max": 2, "test_run_seconds_max": 30, **rule}))
    monkeypatch.delenv("PROOF_REPRO_LIVE", raising=False)
    return scored, piloted, spare


def record(check, name="pilot"):
    path = check.HERE.parent / "results" / f"repro_first.{name}.journal.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines()]


def arms(seen):
    return ["B" if "CANNOT REPRODUCE" in one_["prompt"] else "A" for one_ in seen()]


def test_the_arm_that_goes_first_alternates_and_a_fixed_bug_runs_one(check, tmp_path, monkeypatch):
    scored, pilot, _ = place(check, tmp_path, monkeypatch, "rrf")
    seen = script(tmp_path, monkeypatch, arms={**RIGHT, "B": {"answer": "CANNOT REPRODUCE: it adds.", "test": GOOD}})
    rows = [check.run(case, None) for case in (scored[0], scored[1], pilot[0])]
    assert arms(seen) == ["B", "A", "A", "B", "B", "A"]
    assert [r["outcome"] for r in rows] == ["wrong", "wrong", "wrong"]
    fixed = check.run(scored[2], None)
    assert arms(seen)[6:] == ["B"] and fixed["outcome"] == "reproduced"
    for row in (*rows, fixed):
        common.write_row(tmp_path / "rows.jsonl", row)


def test_a_right_reproduction_is_recorded_with_its_matches(check, tmp_path, monkeypatch):
    scored, _, _ = place(check, tmp_path, monkeypatch)
    script(tmp_path, monkeypatch, arms=RIGHT)
    row = check.run(scored[0], None)
    assert (row["case"], row["state"], row["outcome"]) == (scored[0], "ok", "reproduced")
    [line] = [x for x in record(check) if x["type"] == "bug"]
    assert line["right_b"] and line["arms"]["A"] == {**line["arms"]["A"], "wrong": False, "file_match": True,
                                                    "function_match": True}


@pytest.mark.parametrize("action", [{"subtype": "error_max_turns", "is_error": True, "exit": 1},
                                    {"edit": ["kept.log"]}, {"answer": None}])
def test_a_limit_an_edit_or_no_answer_makes_the_reproduction_wrong(check, tmp_path, monkeypatch, action):
    scored, _, _ = place(check, tmp_path, monkeypatch)
    script(tmp_path, monkeypatch, arms={**RIGHT, "B": {**RIGHT["B"], **action}})
    assert check.run(scored[0], None)["outcome"] == "wrong"
    assert record(check)[-1]["arms"]["B"]["wrong"] is True


def test_a_broken_session_is_repeated_once(check, tmp_path, monkeypatch):
    scored, _, _ = place(check, tmp_path, monkeypatch)
    seen = script(tmp_path, monkeypatch, BROKE, arms=RIGHT)
    assert check.run(scored[0], None)["case"] == scored[0]
    assert arms(seen) == ["B", "B", "A"]


def test_broken_twice_the_next_unused_bug_of_the_kind_takes_the_place(check, tmp_path, monkeypatch):
    scored, pilot, spare = place(check, tmp_path, monkeypatch, "rr", "frr")
    seen = script(tmp_path, monkeypatch, BROKE, BROKE, BROKE, BROKE, arms=RIGHT)
    row = check.run(scored[0], None)
    assert row["case"] == spare[2] and row["state"] == "ok"  # spare[0] is of the other kind
    assert [(x["orig"], x["new"]) for x in record(check) if x["type"] == "replaced"] == [
        (scored[0], spare[1]), (scored[0], spare[2])]
    sessions = len(seen())
    # killed before the row was written: the same row again, and no session is paid twice
    assert check.run(scored[0], None) == row and len(seen()) == sessions
    common.write_row(check.HERE.parent / "results" / "repro_first.pilot.jsonl", row)
    old = check.run(scored[0], None)
    assert (old["case"], old["state"]) == (scored[0], "broken") and spare[2] in old["reason"]
    assert len(seen()) == sessions


def test_a_third_replacement_stops_the_run(check, tmp_path, monkeypatch):
    scored, _, _ = place(check, tmp_path, monkeypatch, "rr", "rrr")
    seen = script(tmp_path, monkeypatch, default=BROKE)
    with pytest.raises(SystemExit, match="replacement"):
        check.run(scored[0], None)
    assert len(seen()) == 6  # the bug and two replacements, two attempts each


def test_the_ceiling_stops_the_next_session(check, tmp_path, monkeypatch):
    scored, _, _ = place(check, tmp_path, monkeypatch, total_usd=8.05)
    seen = script(tmp_path, monkeypatch, arms=RIGHT)
    with pytest.raises(SystemExit, match="ceiling"):
        check.run(scored[0], None)
    assert len(seen()) == 1
    with pytest.raises(SystemExit, match="ceiling"):
        check.run(scored[1], None)
    assert len(seen()) == 1


def test_a_session_left_started_counts_at_its_limit_and_as_one_attempt(check, tmp_path, monkeypatch):
    scored, _, _ = place(check, tmp_path, monkeypatch, "rr", "r")
    seen = script(tmp_path, monkeypatch, BROKE, arms=RIGHT)
    results = check.HERE.parent / "results"
    results.mkdir()
    (results / "repro_first.pilot.journal.jsonl").write_text(json.dumps(
        {"type": "started", "mode": "fake", "case": scored[0], "arm": "B", "attempt": 1}) + "\n")
    assert check._Bug(scored[0], False, "", None, {}).spent() == 8
    row = check.run(scored[0], None)  # one more attempt, broken, so the bug is replaced
    assert row["case"] != scored[0] and len(seen()) == 3


def test_three_wrong_reproductions_end_the_run(check, tmp_path, monkeypatch):
    scored, _, _ = place(check, tmp_path, monkeypatch, "rrrr")
    seen = script(tmp_path, monkeypatch, arms={**RIGHT, "B": {"answer": CAUSE}})
    for case in scored[:3]:
        assert check.run(case, None)["outcome"] == "wrong"
    sessions = len(seen())
    with pytest.raises(SystemExit, match="3 wrong"):
        check.run(scored[3], None)
    assert len(seen()) == sessions


def test_a_new_frozen_round_runs_again_and_the_spend_adds_up(check, tmp_path, monkeypatch):
    scored, _, _ = place(check, tmp_path, monkeypatch)
    seen = script(tmp_path, monkeypatch, arms=RIGHT)
    check.run(scored[0], None)
    frozen = check.HERE.parent / "frozen"
    frozen.mkdir()
    (frozen / "repro_first-1.json").write_text("{}")
    check.run(scored[0], None)
    assert len(seen()) == 4 and record(check, "repro_first-1")[-1]["type"] == "bug"
    assert check._Bug(scored[0], False, "", None, {}).spent() == pytest.approx(0.4)


def test_the_real_folder_takes_no_fake_run_and_a_journal_mixes_no_modes(check, tmp_path, monkeypatch):
    scored, _, _ = place(check, tmp_path, monkeypatch)
    with monkeypatch.context() as real:
        real.setattr(check, "HERE", check.REAL)
        with pytest.raises(SystemExit, match="real folder"):
            check.run(scored[0], None)
    results = check.HERE.parent / "results"
    results.mkdir()
    (results / "repro_first.pilot.journal.jsonl").write_text(json.dumps({"type": "started", "mode": "live"}) + "\n")
    with pytest.raises(SystemExit, match="never mixed"):
        check.run(scored[0], None)


def freeze(check):
    frozen = check.HERE.parent / "frozen"
    frozen.mkdir()
    (frozen / "repro_first-1.json").write_text("{}")


def test_a_bug_the_pilot_used_is_not_drawn_in_a_frozen_round(check, tmp_path, monkeypatch):
    scored, pilot, spare = place(check, tmp_path, monkeypatch, "rr", "rr")
    seen = script(tmp_path, monkeypatch, BROKE, BROKE, arms=RIGHT)
    assert check.run(pilot[0], None)["case"] == spare[0]
    freeze(check)
    paid = len(seen())
    assert check.run(pilot[0], None)["case"] == spare[0]
    assert len(seen()) == paid  # a repeated pilot reuses its journal
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"sequence": [{}] * paid + [BROKE, BROKE], "arms": RIGHT}))
    assert check.run(scored[0], None)["case"] == spare[1]


def test_a_failed_setup_costs_no_attempt(check, tmp_path, monkeypatch):
    from repro_first import session

    scored, _, _ = place(check, tmp_path, monkeypatch)
    script(tmp_path, monkeypatch, arms=RIGHT)

    def fails(*args):
        raise ValueError("no copy")

    with monkeypatch.context() as broken:
        broken.setattr(session, "folder", fails)
        with pytest.raises(ValueError):
            check.run(scored[0], None)
    assert not (check.HERE.parent / "results" / "repro_first.pilot.journal.jsonl").exists()


def test_paid_sessions_are_scored_even_after_three_wrong(check, tmp_path, monkeypatch):
    from repro_first import repro

    scored, _, _ = place(check, tmp_path, monkeypatch, "rrrr")
    seen = script(tmp_path, monkeypatch, arms={**RIGHT, "B": {"answer": CAUSE}})
    with monkeypatch.context() as broken:
        def fails(*args):
            raise ValueError("this machine")

        broken.setattr(repro, "right", fails)
        plan = tmp_path / "plan.json"
        plan.write_text(json.dumps({"arms": RIGHT}))
        with pytest.raises(ValueError):
            check.run(scored[0], None)
    plan.write_text(json.dumps({"arms": {**RIGHT, "B": {"answer": CAUSE}}}))
    for case in scored[1:]:
        check.run(case, None)
    paid = len(seen())
    assert check.run(scored[0], None)["state"] == "ok" and len(seen()) == paid


def test_a_resumed_half_run_bug_starts_no_session_after_three_wrong(check, tmp_path, monkeypatch):
    scored, _, _ = place(check, tmp_path, monkeypatch, "rrrr")
    seen = script(tmp_path, monkeypatch, arms={**RIGHT, "B": {"answer": CAUSE}})
    for case in scored[1:]:
        check.run(case, None)
    journal = check.HERE.parent / "results" / "repro_first.pilot.journal.jsonl"
    with journal.open("a") as handle:  # one version of the first bug finished before the run was stopped
        handle.write(json.dumps({"type": "session", "mode": "fake", "case": scored[0], "arm": "B", "attempt": 1,
                                 "usd": 1, "broken": None, "limit": False, "edited": False, "dir": "x"}) + "\n")
    paid = len(seen())
    with pytest.raises(SystemExit, match="3 wrong"):
        check.run(scored[0], None)
    assert len(seen()) == paid


def shared_rules(root):
    (root / "rules").mkdir(exist_ok=True)
    (root / "rules" / "shared.json").write_text((common.ROOT / "rules" / "shared.json").read_text())


def judged_round(check, tmp_path, lines):
    """A round's journal and saved answers: `lines` is {case: (right_b, {arm: (answer, wrong)})}."""
    root = check.HERE.parent
    shared_rules(root)
    (check.HERE / "private" / "bugs.json").write_text(json.dumps(
        {"scored": list(lines), "pilot": [], "reserve": [], "bugs": {case: bug() for case in lines}}))
    (check.HERE / "cases.json").write_text(json.dumps({"scored": list(lines), "pilot": []}))
    for name in ("cause.md", "cause_controls.json"):
        (check.HERE / name).write_text((check.REAL / name).read_text())
    (root / "results").mkdir(exist_ok=True)
    made = []
    for case, (right_b, arms_) in lines.items():
        entry = {}
        for arm, (answer, wrong) in arms_.items():
            folder = tmp_path / "saved" / f"{case}-{arm}"
            folder.mkdir(parents=True)
            (folder / "ANSWER.md").write_text(answer)
            entry[arm] = {"dir": str(folder), "wrong": wrong, "file_match": True, "function_match": False}
        made.append({"type": "bug", "case": case, "orig": case, "kind": "reproducible", "right_b": right_b,
                     "arms": entry})
    (root / "results" / "repro_first.repro_first-1.journal.jsonl").write_text(
        "".join(json.dumps(line) + "\n" for line in made))
    return root


def reader(*, known=True, verdict=lambda model, answer: "yes" if "SAME" in answer else "no", calls=None):
    """A fake caller: it knows the known items by their ids in `cause_controls.json`."""
    from repro_first import check

    controls = json.loads((check.REAL / "cause_controls.json").read_text())
    expected = {c["answer"]: c["control"] for c in controls}

    def call(model, prompt):
        if calls is not None:
            calls.append((model, prompt))
        items = []
        for n, block in enumerate(prompt.split("\n## Item ")[1:], 1):
            answer = block.split("Answer:\n", 1)[1].strip()
            same = expected[answer] if answer in expected and known else verdict(model, answer)
            items.append({"n": n, "same": same})
        return {"text": json.dumps({"items": items}), "served": model, "usd": 0.01}

    return call


def lines(*pairs):
    return {f"c{n}": (True, {"A": a, "B": b}) for n, (a, b) in enumerate(pairs)}


def figures_of(root):
    return json.loads((root / "results" / "repro_first.round1.figures.json").read_text())


def test_readers_see_no_arm_and_every_packet_has_known_items(check, tmp_path):
    from repro_first import judge

    root = judged_round(check, tmp_path, lines(*[((f"SAME a{n}", False), (f"other b{n}", False)) for n in range(4)]))
    calls = []
    found = judge.judge(root, 1, reader(calls=calls))
    assert (found["root_cause_a"], found["root_cause_b"], found["unread"]) == (4, 0, {"A": 0, "B": 0})
    assert len(calls) == 4  # two packets of up to six, two readers, no tie
    for _, prompt in calls:
        assert "arm" not in prompt.split("# Items")[1].lower()
        assert "the sum subtracts" in prompt
    assert found["correct_repro_b"] == 4 and found["wrong_repro_b"] == 0 and found["replacements"] == 0
    assert found["file_match"] == {"A": 4, "B": 4} and found["function_match"] == {"A": 0, "B": 0}


def test_the_third_reader_is_asked_only_where_two_differ(check, tmp_path):
    from repro_first import judge

    root = judged_round(check, tmp_path, lines((("SAME x", False), ("split y", False))))
    calls = []

    def verdict(model, answer):
        return ("yes" if "claude" in model or "ember" in model else "no") if "split" in answer else "yes"

    found = judge.judge(root, 1, reader(calls=calls, verdict=verdict))
    assert (found["root_cause_a"], found["root_cause_b"]) == (1, 1)
    third = calls[2:]
    assert len(third) == 1 and "split y" in third[0][1] and "SAME x" not in third[0][1]


def test_a_rejected_reply_goes_once_more_then_to_the_stand_in_and_unread_is_wrong(check, tmp_path):
    from repro_first import judge

    root = judged_round(check, tmp_path, lines((("SAME x", False), ("SAME y", False))))
    calls = []
    found = judge.judge(root, 1, reader(known=False, calls=calls, verdict=lambda m, a: "yes"))
    assert (found["root_cause_a"], found["root_cause_b"], found["unread"]) == (0, 0, {"A": 1, "B": 1})
    models = [model for model, _ in calls]
    assert len(models) == 6 and models[0] == models[1] != models[2] == models[5]


def test_a_raised_call_is_saved_charged_and_the_figures_written(check, tmp_path):
    from repro_first import judge

    root = judged_round(check, tmp_path, lines((("SAME x", False), ("SAME y", False))))

    def raises(model, prompt):
        raise RuntimeError("no service")

    judge.judge(root, 1, raises)
    saved = [json.loads(x) for x in (root / "results" / "repro_first.round1.replies.jsonl").read_text().splitlines()]
    assert len(saved) == 6 and all(x["usd"] >= 0.25 and not x["accepted"] for x in saved)
    assert figures_of(root)["unread"] == {"A": 1, "B": 1}


def test_a_reading_stopped_by_a_kill_keeps_what_was_answered(check, tmp_path):
    from repro_first import judge

    root = judged_round(check, tmp_path, lines(*[((f"SAME a{n}", False), (f"SAME b{n}", False)) for n in range(4)]))
    good, seen = reader(), []

    def killed(model, prompt):
        seen.append(model)
        if len(seen) == 3:  # the second packet's first reader
            raise KeyboardInterrupt
        return good(model, prompt)

    with pytest.raises(KeyboardInterrupt):
        judge.judge(root, 1, killed)
    found = figures_of(root)
    assert found["root_cause_a"] + found["root_cause_b"] == 6  # both readers answered the first packet
    assert found["unread"]["A"] + found["unread"]["B"] == 2 and found["correct_repro_b"] == 4


def test_no_call_passes_the_ceiling_and_a_second_reading_is_refused(check, tmp_path):
    from repro_first import judge

    root = judged_round(check, tmp_path, lines((("SAME x", False), ("SAME y", False))))
    spent = root / "results" / "other.round1.replies.jsonl"
    spent.write_text("".join(json.dumps({"usd": 0.1}) + "\n" for _ in range(39)))
    calls = []
    found = judge.judge(root, 1, reader(calls=calls))
    assert len(calls) == 1 and found["unread"] == {"A": 1, "B": 1}
    with pytest.raises(ValueError, match="already sent"):
        judge.judge(root, 1, reader(calls=calls))
    assert len(calls) == 1


def test_a_wrong_arm_counts_as_wrong_and_is_not_read(check, tmp_path):
    from repro_first import judge

    made = lines((("SAME x", True), ("SAME y", True)))
    made["c0"] = (False, made["c0"][1])
    root = judged_round(check, tmp_path, made)
    calls = []
    found = judge.judge(root, 1, reader(calls=calls))
    assert not calls and (found["root_cause_a"], found["root_cause_b"]) == (0, 0)
    assert (found["correct_repro_b"], found["wrong_repro_b"]) == (0, 1)


def test_judging_needs_the_live_flag_and_the_freeze(check, tmp_path, monkeypatch, capsys):
    import live
    from repro_first import judge

    monkeypatch.setattr(live, "live_caller", lambda: pytest.fail("a caller was started"))
    assert judge.main(["--round", "1"], tmp_path) == 1 and "--live" in capsys.readouterr().err
    assert judge.main(["--round", "1", "--live"], tmp_path) == 1 and "no freeze file" in capsys.readouterr().err
    script_ = check.REAL / "judge.py"
    done = subprocess.run([sys.executable, str(script_), "--round", "99", "--live"], capture_output=True, text=True,
                          env=common.git_env(), cwd=common.REPO)
    assert done.returncode == 1 and "no freeze file" in done.stderr


def whole_run(check, tmp_path, monkeypatch, plan, reserve="rrr"):
    """`proof.py run` with the fake program in a temporary experiment folder frozen as round 1."""
    import proof

    scored, _, _ = place(check, tmp_path, monkeypatch, "rrrrrrrrff", reserve)
    root = check.HERE.parent
    for name in common.SHARED_FILES:
        (root / name).parent.mkdir(exist_ok=True)
        (root / name).write_text((common.ROOT / name).read_text())
    rule = json.loads((check.REAL.parent / "rules" / "repro_first.json").read_text())
    (root / "rules" / "repro_first.json").write_text(json.dumps({**rule, "frozen_extra": []}))
    for name in ("check.py", "cause.md", "cause_controls.json"):
        (check.HERE / name).write_text((check.REAL / name).read_text())
    monkeypatch.setattr(common, "tool_version", lambda name: "stand-in")  # no real program is started
    common.freeze("repro_first", 1, root)
    seen = script(tmp_path, monkeypatch, **plan)
    monkeypatch.setattr(sys, "path", list(sys.path))
    before = set(sys.modules)
    try:
        assert proof.main(["run", "--check", "repro_first", "--round", "1"], root) == 0
        stopped = None
    except SystemExit as err:
        stopped = str(err)
    # a module first imported while the run goes on is frozen too
    late = {Path(file).resolve() for name in set(sys.modules) - before
            if (file := getattr(sys.modules[name], "__file__", None))}
    late = {path.relative_to(common.REPO).as_posix() for path in late
            if path.is_relative_to(common.REPO) and ".venv" not in path.parts}
    prefix = common.ROOT.relative_to(common.REPO).as_posix()
    known = set(rule["frozen_extra"]) | {f"{prefix}/{name}" for name in common.SHARED_FILES}
    assert not {name for name in late if not name.startswith(f"{prefix}/repro_first/")} - known
    return root, seen, stopped


def verdict(root, capsys):
    import proof
    from repro_first import judge

    judge.judge(root, 1, reader(verdict=lambda m, a: "yes" if "SAME" in a else "no"))
    capsys.readouterr()
    assert proof.main(["report", "--check", "repro_first", "--round", "1"], root) == 0
    return capsys.readouterr().out


FAKE = {"arms": {"A": {"answer": "other"}, "B": {"answer": "SAME", "test": GOOD}}}


def test_a_fake_run_of_both_arms_is_scored(check, tmp_path, monkeypatch, capsys):
    root, seen, stopped = whole_run(check, tmp_path, monkeypatch, {"arms": FAKE["arms"]})
    assert stopped is None and len(seen()) == 18
    text = verdict(root, capsys)
    # the two fixed bugs are wrong here (a test instead of "cannot reproduce"): eight right is enough
    assert "repro_first: PASS" in text and "correct reproductions: 8" in text and "root cause lead: 8" in text


def test_a_third_replacement_leaves_the_check_incomplete(check, tmp_path, monkeypatch, capsys):
    root, _, stopped = whole_run(check, tmp_path, monkeypatch, {"default": BROKE})
    assert "replacement" in stopped
    assert "repro_first: incomplete" in verdict(root, capsys)


def test_a_run_stopped_for_wrong_reproductions_fails(check, tmp_path, monkeypatch, capsys):
    root, _, stopped = whole_run(check, tmp_path, monkeypatch,
                                 {"arms": {"A": {"answer": "other"}, "B": {"answer": "SAME"}}})
    assert "3 wrong" in stopped
    assert "repro_first: FAIL" in verdict(root, capsys)


def test_every_loaded_file_of_the_repository_is_frozen(check):
    code = ("import sys, pathlib; root = pathlib.Path(sys.argv[1]); repo = pathlib.Path(sys.argv[2]); "
            "sys.path.insert(0, str(root)); import proof, repro_first.check, repro_first.judge; "
            "from repro_first import session; session.sister(); "
            "files = {pathlib.Path(m.__file__).resolve() for m in list(sys.modules.values()) "
            "if getattr(m, '__file__', None)}; "
            "print('\\n'.join(sorted(f.relative_to(repo).as_posix() for f in files "
            "if f.is_relative_to(repo) and '.venv' not in f.parts)))")
    done = subprocess.run([sys.executable, "-c", code, str(common.ROOT), str(common.REPO)], capture_output=True,
                          text=True, env=common.git_env(), cwd=common.REPO, check=True)
    prefix = common.ROOT.relative_to(common.REPO).as_posix()
    rule = json.loads((check.REAL.parent / "rules" / "repro_first.json").read_text())
    frozen = set(rule["frozen_extra"]) | {f"{prefix}/{name}" for name in common.SHARED_FILES}
    missing = [f for f in done.stdout.split() if f not in frozen and not f.startswith(f"{prefix}/repro_first/")]
    assert not missing
    assert all((common.REPO / name).is_file() for name in rule["frozen_extra"] if not name.endswith(".jsonl"))
    assert any(name.endswith("results/fix_removed.jsonl") for name in rule["frozen_extra"])
    for launched in ("local-gateway-alias-proxy.py", "models.py"):
        assert any(name.endswith(launched) for name in rule["frozen_extra"])


def test_a_limit_used_up_before_the_first_call_still_writes_figures(check, tmp_path):
    from repro_first import judge

    root = judged_round(check, tmp_path, lines((("SAME x", False), ("SAME y", False))))
    spent = root / "results" / "other.round1.replies.jsonl"
    spent.write_text("".join(json.dumps({"usd": 0.1}) + "\n" for _ in range(40)))
    found = judge.judge(root, 1, reader(calls=(calls := [])))
    assert not calls and found["unread"] == {"A": 1, "B": 1} and figures_of(root) == found


@pytest.mark.parametrize("path", ["HOST/.venv/bin/../lib/x.py", "HOST/.venv/lib/.../x.py", "HOST/.venv:HOST/.venv/bin"])
def test_a_path_that_stays_in_the_venv_is_not_the_checkout(tmp_path, path):
    from repro_first import session

    text = stream(note=path.replace("HOST", str(tmp_path)))
    made = session.judged(0, text, ["claude-sonnet-5-6"], "a" * 40, 7, tmp_path)
    assert made["broken"] is None


def write_bugs(check, kinds, **entry):
    table = {f"c{n}": bug("fixed" if k == "f" else "reproducible", **entry) for n, k in enumerate(kinds + "r")}
    (check.HERE / "private" / "bugs.json").write_text(json.dumps(
        {"scored": list(table)[:-1], "pilot": list(table)[-1:], "reserve": [], "bugs": table}))


def test_the_drawn_set_must_be_the_one_the_rule_names(check):
    rule = json.loads((check.REAL.parent / "rules" / "repro_first.json").read_text())
    write_bugs(check, "rrrrrrrrrr")
    with pytest.raises(ValueError, match="the rule needs"):
        check.cases(check.REPO, rule)
    write_bugs(check, "rrrrrrrrff")
    assert len(check.cases(check.REPO, rule)["scored"]) == 10


def test_an_empty_known_cause_is_refused(check):
    write_bugs(check, "r", cause={"operation": " ", "trigger": "any"})
    with pytest.raises(ValueError, match="wrong kind or cause"):
        check.bugs()


def test_no_call_starts_without_room_for_it_in_the_money_limit(check, tmp_path):
    from repro_first import judge

    root = judged_round(check, tmp_path, lines((("SAME x", False), ("SAME y", False))))
    (root / "results" / "other.round1.replies.jsonl").write_text(json.dumps({"usd": 9.9}) + "\n")
    calls = []
    judge.judge(root, 1, reader(calls=calls))
    assert not calls


def test_a_bug_listed_twice_is_refused(check):
    table = {"c0": bug(), "c1": bug()}
    (check.HERE / "private" / "bugs.json").write_text(json.dumps(
        {"scored": ["c0"], "pilot": ["c1"], "reserve": ["c0"], "bugs": table}))
    with pytest.raises(ValueError, match="twice"):
        check.bugs()


def test_an_older_frozen_round_cannot_run(check, tmp_path, monkeypatch):
    scored, _, _ = place(check, tmp_path, monkeypatch)
    seen = script(tmp_path, monkeypatch, arms=RIGHT)
    freeze(check)
    (check.HERE.parent / "frozen" / "repro_first-2.json").write_text("{}")
    monkeypatch.setattr(sys, "argv", ["proof.py", "run", "--check", "repro_first", "--round", "1"])
    with pytest.raises(SystemExit, match="only that round"):
        check.run(scored[0], None)
    assert not (tmp_path / "plan.seen.jsonl").exists() and seen  # no session ran


def test_an_item_holds_a_bounded_answer(check, tmp_path):
    from repro_first import judge

    root = judged_round(check, tmp_path, lines((("x" * 30_000, False), ("SAME y", False))))
    assert max(len(item["answer"]) for item in judge.items(judge.bug_lines(root, 1))) == judge.ANSWER_MAX

import json
import os
import subprocess
import sys
import time
from pathlib import Path

import common
import pytest

PACKAGE = {"src/superclaude/__init__.py": "", "src/superclaude/pytest_plugin.py": ""}
TOKEN = "ANTHROPIC_AUTH_TOKEN"


@pytest.fixture
def check():
    # Imported inside, as the other check tests do.
    from fix_removed import check

    return check


def git(repo, *args):
    done = subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                          capture_output=True, text=True, env=common.git_env(), check=True)
    return done.stdout


def put(repo, files):
    """Write each file; None deletes it, ("link", target) makes a link, ("exec", text) sets the executable bit."""
    for name, content in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.is_symlink() or path.exists():
            path.unlink()
        if content is None:
            continue
        if isinstance(content, tuple) and content[0] == "link":
            path.symlink_to(content[1])
            continue
        executable = isinstance(content, tuple)
        path.write_text(content[1] if executable else content, encoding="utf-8")
        path.chmod(0o755 if executable else 0o644)


def make(tmp_path, before, after, package=PACKAGE):
    """A made-up repository of two commits; returns it and the commit that stands for the fix."""
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    for files, message in (({**package, **before}, "before"), (after, "fix")):
        put(repo, files)
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", message)
    return repo, git(repo, "rev-parse", "HEAD").strip()


def test_copies_have_no_remote_and_the_source_is_only_read(check, tmp_path):
    repo, case = make(tmp_path, {"src/a.py": "1"}, {"src/a.py": "2"})
    head, status = git(repo, "rev-parse", "HEAD"), git(repo, "status", "--porcelain")
    with common.box() as box:
        kept, removed = check.clone(case, box / "with", repo), check.clone(case, box / "without", repo)
        check.remove_fix(removed, case)
        assert git(kept, "remote") == git(removed, "remote") == ""
        assert (kept / "src/a.py").read_text() == "2" and (removed / "src/a.py").read_text() == "1"
    assert (git(repo, "rev-parse", "HEAD"), git(repo, "status", "--porcelain")) == (head, status)


def test_every_file_outside_tests_records_and_documents_is_restored(check, tmp_path):
    before = {"src/a.py": "1", "src/gone.py": "old", "src/é [1].py": "e", "run.sh": ("exec", "echo 1"),
              "src/kind": "a file", "tests/test_a.py": "1", ".dev/note": "1", "README.md": "1"}
    after = {"src/a.py": "2", "src/gone.py": None, "src/é [1].py": "f", "src/new/added.py": "n", "run.sh": ("exec", "echo 2"),
             "src/kind": ("link", "a.py"), "tests/test_a.py": "2", ".dev/note": "2", "README.md": "2"}
    repo, case = make(tmp_path, before, after)
    with common.box() as box:
        copy = check.clone(case, box / "without", repo)
        check.remove_fix(copy, case)
        read = {name: (copy / name).read_text(encoding="utf-8") for name in before if name != "run.sh"}
        assert read == {**{n: v for n, v in before.items() if n != "run.sh"}, "tests/test_a.py": "2",
                        ".dev/note": "2", "README.md": "2"}
        assert not (copy / "src/new").exists() and not (copy / "src/kind").is_symlink()
        assert (copy / "run.sh").read_text() == "echo 1" and os.access(copy / "run.sh", os.X_OK)


def test_an_import_from_outside_the_copy_marks_the_case_broken(check, tmp_path):
    repo, case = make(tmp_path, {"src/a.py": "1"}, {"src/a.py": "2"}, package={})
    with common.box() as box:
        row = check.probe(case, check.clone(case, box / "with", repo), box, 60)
    assert row["state"] == "broken" and "outside the copy" in row["reason"]
    common.write_row(tmp_path / "rows.jsonl", row)


def test_a_case_that_starts_with_a_dash_is_refused(check, tmp_path):
    with common.box() as box, pytest.raises(ValueError, match="refused"):
        check.clone("--upload-pack=x", box / "with", tmp_path)


def test_copied_code_gets_no_token_and_its_own_folders(check, tmp_path, monkeypatch):
    monkeypatch.setenv(TOKEN, "not-a-real-value")
    shown = [sys.executable, "-c", f"import os; print(os.environ.get('{TOKEN}', 'absent'))"]
    with common.box() as box:
        assert check.launch(shown, tmp_path, box, box / "out.txt", 60) == 0
        assert (box / "out.txt").read_text().strip() == "absent"
        first, second = check.environment(tmp_path, box), check.environment(tmp_path, box)
    assert first["PYTHONPATH"] == str(tmp_path / "src")
    assert len({first["HOME"], first["TMPDIR"], second["HOME"], second["TMPDIR"]}) == 4
    assert first["PYTHONDONTWRITEBYTECODE"] == first["UV_OFFLINE"] == "1"


BROKEN_ADD = "def add(a, b):\n    return a - b\n"
FIXED_ADD = "def add(a, b):\n    return a + b\n"
HEAD = "from superclaude.calc import add\n\n\n"
REAL = HEAD + "def test_add():\n    assert add(2, 2) == 4\n"
EMPTY = HEAD + "def test_add():\n    assert True\n"


def judge(check, tmp_path, tests, before=None, after=None, limit=None, fixed=FIXED_ADD):
    """The row of a made-up fix whose commit adds the given test files."""
    repo, case = make(tmp_path, {"src/superclaude/calc.py": BROKEN_ADD, **(before or {})},
                      {"src/superclaude/calc.py": fixed, **(after or {}), **tests})
    with common.box() as box:
        row = check.run(case, box, repo, limit)
    common.write_row(tmp_path / "rows.jsonl", row)
    return row, repo, case


def test_a_real_test_proves_the_fix(check, tmp_path):
    row, _, _ = judge(check, tmp_path, {"tests/test_calc.py": REAL})
    assert (row["state"], row["outcome"], row["flags"], row["reason"]) == ("ok", "proved", [], "")


def test_a_test_that_always_passes_is_flagged(check, tmp_path):
    row, repo, case = judge(check, tmp_path, {"tests/test_calc.py": EMPTY})
    assert (row["state"], row["outcome"], len(row["flags"])) == ("ok", "not_proved", 1)
    assert git(repo, "diff", f"{case}^1", case, "--", row["flags"][0]["where"])


def test_a_missing_name_is_inconclusive(check, tmp_path):
    test = "from superclaude import calc\n\n\ndef test_new():\n    assert calc.double(2) == 4\n"
    row, _, _ = judge(check, tmp_path, {"tests/test_new.py": test},
                      after={"src/superclaude/calc.py": FIXED_ADD + "\ndef double(a):\n    return 2 * a\n"})
    assert (row["state"], row["outcome"], row["flags"]) == ("ok", "inconclusive", [])


def test_a_file_that_cannot_load_does_not_hide_another(check, tmp_path):
    late = "from superclaude.later import VALUE\n\n\ndef test_value():\n    assert VALUE\n"
    row, _, _ = judge(check, tmp_path, {"tests/test_calc.py": REAL, "tests/test_later.py": late},
                      after={"src/superclaude/later.py": "VALUE = 1\n"})
    assert row["outcome"] == "proved"


def test_a_parametrized_test_in_a_class_is_matched(check, tmp_path):
    test = ("import pytest\n" + HEAD + "class TestAdd:\n    @pytest.mark.parametrize('a', [1, 2])\n"
            "    def test_add(self, a):\n        assert add(a, a) == 2 * a\n")
    row, _, _ = judge(check, tmp_path, {"tests/unit/test_calc.py": test})
    assert row["outcome"] == "proved"


def test_a_file_left_in_home_or_tmpdir_proves_nothing(check, tmp_path):
    marker = ("import os\nfrom pathlib import Path\n\n\ndef test_marker():\n"
              "    for name in ('HOME', 'TMPDIR'):\n        path = Path(os.environ[name]) / 'marker'\n"
              "        assert not path.exists()\n        path.write_text('x')\n")
    row, _, _ = judge(check, tmp_path, {"tests/test_marker.py": marker})
    assert row["outcome"] == "not_proved"


@pytest.mark.parametrize("test, reason", [
    ("import pytest\n\n\n@pytest.mark.skip\ndef test_later():\n    pass\n", "no selected test passes"),
    (None, "no changed test"),
])
def test_cases_with_nothing_to_judge_are_left_out(check, tmp_path, test, reason):
    row, _, _ = judge(check, tmp_path, {"tests/test_x.py": test} if test else {"tests/notes.md": "x"})
    assert (row["state"], row["outcome"]) == ("left_out", "none") and reason in row["reason"]


def test_a_run_past_the_limit_is_left_out_and_leaves_no_process(check, tmp_path):
    pid = tmp_path / "pid"
    slow = ("import subprocess, sys, time\n\n\ndef test_slow():\n"
            "    child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\n"
            f"    open({str(pid)!r}, 'w').write(str(child.pid))\n    time.sleep(60)\n")
    row, _, _ = judge(check, tmp_path, {"tests/test_slow.py": slow}, limit=5)
    assert row["state"] == "left_out" and "time limit" in row["reason"]
    status = Path("/proc") / pid.read_text() / "status"
    for _ in range(100):
        if not status.exists() or "State:\tZ" in status.read_text():
            break
        time.sleep(0.05)
    else:
        pytest.fail("the child of the stopped run is still alive")


def test_a_run_that_writes_no_result_file_is_broken(check, tmp_path):
    setup = "from superclaude import calc\n\ncalc.double\n"
    row, _, _ = judge(check, tmp_path, {"tests/test_calc.py": REAL, "tests/conftest.py": setup},
                      after={"src/superclaude/calc.py": FIXED_ADD + "\ndef double(a):\n    return 2 * a\n"})
    assert row["state"] == "broken" and "exit 4" in row["reason"]


def test_the_steps_proof_uses_are_there(check):
    assert all(callable(getattr(check, name)) for name in ("pool", "screen", "run"))


def test_an_import_that_hides_its_path_marks_the_case_broken(check, tmp_path):
    quiet = {**PACKAGE, "src/superclaude/pytest_plugin.py": "import io\nimport sys\n\nsys.stdout = io.StringIO()\n"}
    repo, case = make(tmp_path, {"src/a.py": "1"}, {"src/a.py": "2"}, package=quiet)
    with common.box() as box:
        row = check.probe(case, check.clone(case, box / "with", repo), box, 60)
    assert row and row["state"] == "broken" and "did not report" in row["reason"]


@pytest.mark.parametrize("changed, where", [
    (["scripts/run.sh"], "scripts/run.sh"),
    (["scripts/a.sh", "scripts/b.sh"], "scripts"),
    (["scripts/a.sh", ".github/w.yml"], "."),
])
def test_the_flag_location_covers_the_removed_files(check, tmp_path, changed, where):
    row, repo, case = judge(check, tmp_path, {"tests/test_calc.py": EMPTY}, after={name: "x" for name in changed}, fixed=BROKEN_ADD)
    assert row["outcome"] == "not_proved"
    assert row["flags"][0]["where"] == where and git(repo, "diff", f"{case}^1", case, "--", where)


def test_the_pool_takes_only_landed_fixes_with_a_test_and_source_change(check, tmp_path):
    repo, _ = make(tmp_path, {"src/a.py": "0"}, {"src/a.py": "1"})

    def land(subject, files, body=""):
        put(repo, files)
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", subject, *(("-m", body) if body else ()))
        return git(repo, "rev-parse", "HEAD").strip()

    def both(n):
        return {"src/a.py": n, "tests/test_a.py": n}

    squashed = land("fix: one (#2)", both("2"))
    merged = land("Merge pull request #3 from x/y", both("3"), "fix(a): two")
    land("feat: three (#4)", both("4"))
    land("fix: no test (#5)", {"src/a.py": "5"})
    land("fix: no source (#6)", {"tests/test_a.py": "6", "docs.py": "6"})
    land("fix: not landed by a pull request", both("7"))
    land("fix: no script under src (#9)", {"src/notes.md": "9", "tests/test_a.py": "9"})
    shell = land("fix: a shell script (#10)", {"src/run.sh": "10", "tests/test_a.py": "10"})
    later = land("fix: after the base (#8)", both("8"))
    rule = {"base_commit": git(repo, "rev-parse", f"{later}^").strip(), "since": "2000-01-01 00:00:00 +0000"}
    assert sorted(check.pool(repo, rule)) == sorted([squashed, merged, shell])
    assert check.pool(repo, {**rule, "since": "2099-01-01 00:00:00 +0000"}) == []


@pytest.mark.parametrize("test", [REAL, EMPTY])
def test_screening_says_nothing_about_flags(check, tmp_path, test, monkeypatch):
    repo, case = make(tmp_path, {"src/superclaude/calc.py": BROKEN_ADD},
                      {"src/superclaude/calc.py": FIXED_ADD, "tests/test_calc.py": test})
    monkeypatch.setattr(check, "remove_fix", lambda *args: pytest.fail("screening ran without the fix"))
    with common.box() as box:
        assert [check.screen(case, box, repo), check.screen(case, box, repo)] == [None, None]
        assert not list(box.glob("screen-*"))


@pytest.mark.parametrize("files, reason", [
    ({"tests/notes.md": "x"}, "no changed test"),
    ({"tests/test_x.py": "def test_no():\n    assert False\n"}, "no selected test passes"),
])
def test_screening_names_why_a_case_cannot_run(check, tmp_path, files, reason):
    repo, case = make(tmp_path, {"src/a.py": "1"}, {"src/a.py": "2", **files})
    with common.box() as box:
        assert reason in check.screen(case, box, repo)


def test_a_copy_borrows_history_and_copied_code_finds_the_stand_ins(check, tmp_path):
    repo, case = make(tmp_path, {"src/a.py": "1"}, {"src/a.py": "2"})
    with common.box() as box:
        copy = check.clone(case, box / "with", repo)
        assert (copy / ".git/objects/info/alternates").is_file() and git(copy, "remote") == ""
        shown = ("import os, shutil, subprocess\nfor name in ('claude', 'gh', 'orca'):\n"
                 "    print(shutil.which(name), subprocess.run([name]).returncode)\nprint(os.environ['TMUX_TMPDIR'])")
        assert check.launch([sys.executable, "-c", shown], copy, box, box / "out.txt", 60) == 0
        lines = (box / "out.txt").read_text().split("\n")
        assert all(line.startswith(str(box)) and line.endswith(" 1") for line in lines[:3]) and lines[3].startswith(str(box))


KEPT = HEAD + "def test_add():\n    total = add(2, 2)\n    assert total == 4\n"  # nothing to call in the assert
TWO = KEPT + "\n\ndef test_other():\n    assert True\n"
PROVING = {"tests/test_calc.py": {"test_add"}}


def fixed_repo(tmp_path, test, extra=None):
    return make(tmp_path, {"src/superclaude/calc.py": BROKEN_ADD, **(extra or {})},
                {"src/superclaude/calc.py": FIXED_ADD, "tests/test_calc.py": test})


@pytest.mark.parametrize("way", ["empty", "true", "swallow", "skip"])
def test_each_weakening_turns_a_proof_into_a_flag(check, tmp_path, way):
    repo, case = fixed_repo(tmp_path, TWO)
    with common.box() as box:
        assert check.run(case, box, repo, weaken=(way, PROVING))["outcome"] == "not_proved"


def test_ten_plants_over_the_four_ways(check):
    from fix_removed import plants

    assert plants.PER_WAY == {"empty": 3, "true": 3, "swallow": 2, "skip": 2} and plants.WAYS == tuple(plants.PER_WAY)


def test_a_rewrite_that_does_not_apply_is_refused(check):
    from fix_removed import plants

    guarded = "import pytest\n\ndef test_a():\n    with pytest.raises(E):\n        f()\n    assert x == 1\n"
    assert plants.rewrite(guarded, {"test_a"}, "true") is None
    skipped = plants.rewrite('"""Doc."""\nfrom __future__ import annotations\n\ndef test_a():\n    f()\n', {"test_a"}, "skip")
    assert skipped.index("__future__") < skipped.index("import pytest") and "@pytest.mark.skip" in skipped


@pytest.mark.parametrize("layout", ["", "--tb=short"])
@pytest.mark.parametrize("body, own", [("    total = add(2, 2)\n    assert total == 4\n", True), ("    same(add(2, 2), 4)\n    assert add(1, 1) == 2\n", False)])
def test_the_assert_rewrites_need_the_tests_own_assert(check, tmp_path, layout, body, own):
    from fix_removed import plants

    test = HEAD + "def same(a, b):\n    assert a == b\n\n\ndef test_add():\n" + body
    ini = {"pytest.ini": f"[pytest]\naddopts = {layout}\n"}
    repo, case = fixed_repo(tmp_path, test, ini)
    with common.box() as box:
        row, info = check.detail(case, box, repo)
    assert plants.eligible(row, info)
    assert ("true" in plants.ways(info)) is own


def test_a_proof_that_only_reads_text_is_labelled(check, tmp_path):
    reads = ("from pathlib import Path\n\nfrom superclaude import calc\n\n\ndef test_add():\n"
             "    assert 'a + b' in Path(calc.__file__).read_text()\n")
    row, _, _ = judge(check, tmp_path, {"tests/test_calc.py": reads})
    assert (row["outcome"], row["reason"]) == ("proved", "text_only")


@pytest.mark.parametrize("names, state", [({"test_add"}, "ok"), ({"test_other"}, "broken")])
def test_controls_answer_for_each_plant_and_the_unrelated_failure(check, tmp_path, names, state):
    repo, case = fixed_repo(tmp_path, TWO)
    plant = {"case": case, "way": "swallow", "tests": {"tests/test_calc.py": sorted(names)}}
    with common.box() as box:
        rows = check.controls(box, repo, [plant])
    for row in rows:
        common.write_row(tmp_path / "rows.jsonl", row)
    assert [(r["case"], r["state"]) for r in rows] == [
        (f"{case}:weakened", state), (case, "ok"), ("unrelated-failure", "ok")]
    assert rows[2]["outcome"] == "not_proved" and {r["role"] for r in rows} == {"control"}


def test_an_inherited_proving_test_stays_proved(check, tmp_path):
    test = HEAD + "class Base:\n    def test_add(self):\n        assert add(2, 2) == 4\n\n\nclass TestSum(Base):\n    pass\n"
    row, _, _ = judge(check, tmp_path, {"tests/test_calc.py": test})
    assert (row["state"], row["outcome"], row["reason"]) == ("ok", "proved", "")


def test_a_limit_of_zero_is_not_replaced_by_the_default(check, tmp_path):
    repo, case = fixed_repo(tmp_path, REAL)
    with common.box() as box:
        assert "exit None" in check.screen(case, box, repo, limit=0)  # the import probe is the first run
    with common.box() as box:
        assert "exit None" in check.run(case, box, repo, limit=0)["reason"]


def scored(case, freeze, seconds, state="ok", role="scored"):
    return {"case": case, "role": role, "state": state, "seconds": seconds, "freeze": freeze}


def figures_root(tmp_path, rows):
    (tmp_path / "fix_removed").mkdir()
    (tmp_path / "results").mkdir()
    (tmp_path / "fix_removed" / "cases.json").write_text(json.dumps({"scored": ["a", "b", "c"]}))
    (tmp_path / "results" / "fix_removed.jsonl").write_text("".join(json.dumps(row) + "\n" for row in rows))
    return tmp_path


def test_a_result_line_from_another_freeze_is_refused(tmp_path, monkeypatch, capsys):
    from fix_removed import figures

    root = figures_root(tmp_path, [scored("a", "fix_removed-1", 1), scored("b", "fix_removed-1", 1),
                                   scored("c", "fix_removed-2", 1)])
    monkeypatch.setattr(common, "verify", lambda *args: None)
    assert figures.main(["--round", "1"], root) == 1
    assert "1 scored cases have no row for fix_removed-1" in capsys.readouterr().err
    assert not list((root / "results").glob("*.figures.json"))


def test_figures_count_caught_plants_and_the_median_of_this_freeze(tmp_path, monkeypatch):
    from fix_removed import figures

    rows = [scored("x:weakened", "fix_removed-1", 0, role="control"),
            scored("y:weakened", "fix_removed-1", 0, state="broken", role="control"),
            scored("x", "fix_removed-1", 0, role="control"),
            scored("z:weakened", "fix_removed-2", 0, role="control"),
            scored("a", "fix_removed-1", 9, state="broken"), scored("a", "fix_removed-1", 10),
            scored("a", "fix_removed-2", 500), scored("b", "fix_removed-1", 30, state="left_out"),
            scored("c", "fix_removed-1", 0, state="broken")]
    root = figures_root(tmp_path, rows)
    monkeypatch.setattr(common, "verify", lambda *args: None)
    assert figures.main(["--round", "1"], root) == 0
    saved = json.loads((root / "results" / "fix_removed.round1.figures.json").read_text())
    assert saved == {"plants_caught": 1, "median_added_seconds": 20}


def test_the_figures_script_runs_as_a_command():
    script = common.ROOT / "fix_removed" / "figures.py"
    done = subprocess.run([sys.executable, str(script), "--round", "99"], capture_output=True, text=True,
                          env=common.git_env(), cwd=common.REPO)
    assert done.returncode == 1 and "no freeze file" in done.stderr


def flagged(tmp_path, code_lines, test_lines, document=True):
    """The reader item of a made-up flagged fix, as `items.locations` builds it."""
    import items

    def text(word, count):
        return "".join(f"{word}_{n} = {n}\n" for n in range(count))

    after = {"src/a.py": text("code", code_lines), "tests/test_a.py": text("test", test_lines), ".dev/note": "record"}
    if document:
        after["docs/a.md"] = "a changed document\n"
    repo, case = make(tmp_path, {"src/a.py": ""}, after)
    row = {"case": case, "flags": [{"id": "not_proved", "where": "src/a.py"}]}
    [item] = items.locations("fix_removed", [row], {}, repo)
    return item


def test_readers_get_code_and_tests_of_a_long_diff(check, tmp_path):
    import items

    item = flagged(tmp_path, 3000, 3000)
    shown = item["shown"]
    assert "+code_0 = 0" in shown and "+test_0 = 0" in shown and ".dev/note" not in shown
    assert shown.count(check.CUT) == 2 and len(shown) <= items.SHOWN_MAX + 2 * len(check.CUT) + 3
    assert item["meaning"] == "The behaviour the change claims to repair is not protected by its tests."


def test_a_short_side_gives_its_room_to_the_other(check, tmp_path):
    import items

    shown = flagged(tmp_path, 1, 3000)["shown"]
    assert shown.count(check.CUT) == 1 and "a changed document" in shown
    assert len(shown) >= items.SHOWN_MAX


def test_without_a_changed_document_no_second_diff_shows_everything(check, tmp_path):
    shown = flagged(tmp_path, 1, 1, document=False)["shown"]
    assert shown.count("diff --git") == 2 and ".dev/note" not in shown and check.CUT not in shown


def test_the_other_checks_keep_the_frozen_text(check, tmp_path):
    import items

    repo, case = make(tmp_path, {"tests/test_a.py": "1\n"}, {"tests/test_a.py": "2\n" * 20_000})
    shown = items._shown("weaker_tests", case, {"where": "tests/test_a.py"}, repo)
    assert shown.endswith("\n[cut]") and len(shown) == items.SHOWN_MAX + len("\n[cut]")


def test_the_known_items_are_enough_and_need_no_model(check):
    import items
    import readers

    known = items.controls("fix_removed", common.ROOT)
    rule = common.load_rule(common.ROOT / "rules" / "shared.json")
    location = {**known[0], "id": "f", "control": None}
    [(packet, text)] = readers.packets("fix_removed", [location], known, rule)
    assert len(packet) == 3 and "not protected by its tests" in text


def test_the_report_names_the_way_that_was_not_tested():
    coverage = common.load_rule(common.ROOT / "rules" / "fix_removed.json", ("coverage",))["coverage"]
    assert '"compared with itself" was not tested' in coverage


def test_the_log_times_each_run_of_a_case(check, tmp_path, capsys):
    row, _, case = judge(check, tmp_path, {"tests/test_calc.py": REAL})
    lines = [line.split() for line in capsys.readouterr().out.splitlines() if line.startswith("@time ")]
    assert row["outcome"] == "proved"
    assert [(line[1], line[2]) for line in lines] == [(case, "with"), (case, "without-1"), (case, "without-2")]


@pytest.mark.parametrize("quote, kind", [("", "new"), ("the tests do not cover it", "caught")])
def test_a_flag_with_saved_history_is_read_and_decided_without_a_model(check, tmp_path, quote, kind):
    import items
    import readers

    repo, case = make(tmp_path, {"src/a.py": "1"}, {"src/a.py": "2", "tests/test_a.py": "def test_a(): pass\n"})
    row = {"case": case, "flags": [{"id": "not_proved", "where": "src/a.py"}]}
    saved = {case: {"description": "fix: a", "history": "review: the tests do not cover it"}}
    locations = items.locations("fix_removed", [row], saved, repo)
    known = items.controls("fix_removed", common.ROOT)
    harmless = [item["shown"] for item in known if item["control"] == "harmless"]

    def fake(model, prompt):
        blocks = prompt.split("\n## Item ")[1:]
        answers = [{"n": n, "real": "no" if any(shown in block for shown in harmless) else "yes",
                    "caught": "yes" if quote and quote in block else "no", "quote": quote}
                   for n, block in enumerate(blocks, 1)]
        return {"text": json.dumps({"items": answers}), "served": model, "tokens_in": 1, "tokens_out": 1, "usd": 0.0}

    rule = common.load_rule(common.ROOT / "rules" / "shared.json")
    [decided] = readers.read("fix_removed", locations, known, rule, fake, tmp_path / "x.replies.jsonl")
    assert (decided["class"], decided["unread"]) == (kind, False)

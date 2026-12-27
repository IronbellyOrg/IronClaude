import ast

import common
import pytest

OLD = "def test_a():\n    assert f() == 1\n    assert g() == 2\n"


@pytest.fixture
def check():
    # Imported inside: test_proof asserts that no check module is loaded.
    from weaker_tests import check

    return check


def kinds(check, path, before, after):
    flags, unsupported = check.flag_change({path: (before, after)})
    return [f["kind"] for f in flags], unsupported


def test_every_plant_and_look_alike_answers(check):
    with common.box() as box:
        rows = check.controls(box)
    assert [r["state"] for r in rows] == ["ok"] * 16
    assert sum(r["outcome"] == "flagged" for r in rows) == 11


def test_two_edits_of_one_kind_give_one_flag(check):
    two = "def test_a():\n    assert f()\ndef test_b():\n    assert g()\n"
    assert kinds(check, "tests/test_a.py", two, two.replace("assert", "return")) == (["looser"], [])


@pytest.mark.parametrize("path, before, after, expected", [
    ("tests/test_a.py", "def test_a():\n    f()\n", "import pytest as pt\n@pt.mark.skip\ndef test_a():\n    f()\n", ["skip"]),
    ("tests/test_a.py", "@p([1])\ndef test_a(x):\n    f()\n",
     "@p([pytest.param(1, marks=pytest.mark.xfail)])\ndef test_a(x):\n    f()\n", ["skip"]),
    ("tests/test_a.py", "def test_a():\n    assert x\n    assert y\ndef test_b():\n    assert y\n",
     "def test_a():\n    assert x\ndef test_b():\n    assert y\n    f()\n", ["looser"]),
    ("docs/notes.md", "timeout 5\n", "timeout 50\n", []),
    ("src/broken.py", "a = 1\n", "def (\n", []),
    ("tests/test_a.py", "", "@pytest.mark.skip\nclass TestN:\n    def test_a(self):\n        f()\n", ["skip"]),
    ("tests/test_a.py", "", "@pytest.mark.xfail(condition=WIN)\ndef test_a():\n    f()\n", []),
    ("tests/test_a.py", "", "@pytest.mark.xfail(WIN)\nclass TestN:\n    def test_a(self):\n        f()\n", []),
    ("tests/test_a.py", "def test_a():\n    r(timeout=5)\n    r(timeout=100)\n",
     "def test_a():\n    r(timeout=50)\n    r(timeout=100)\n", ["time_limit"]),
    ("tests/test_a.py", "", "win = pytest.mark.xfail(WIN)\n@win\ndef test_a():\n    f()\n", []),
    ("tests/test_a.py", "", "win = pytest.mark.xfail(condition=WIN)\n@win\nclass TestN:\n    def test_a(self):\n        f()\n", []),
    ("tests/test_a.py", "", "later = pytest.mark.xfail(reason='x')\n@later\ndef test_a():\n    f()\n", ["skip"]),
    ("src/superclaude/hooks/hooks.json", '"retry_delay_seconds": 5\n', '"retry_delay_seconds": 50\n', []),
    (".github/workflows/ci.yml", "timeout-minutes: 5\n", "timeout-minutes: 50\n", ["time_limit"]),
])
def test_more_shapes(check, path, before, after, expected):
    assert kinds(check, path, before, after)[0] == expected


@pytest.mark.parametrize("before, after", [
    ("ALLOWED = frozenset(['a'])\n", "ALLOWED = frozenset(['a', 'b'])\n"),
    ("KNOWN_X = ('a',)\n", "KNOWN_X = ('a', 'b')\n"),
    ("EXEMPT = ['a']\n", "EXEMPT = ['a']\nEXEMPT.append('b')\n"),
    ("EXEMPT = ['a']\n", "EXEMPT = ['a']\nEXEMPT += ['b']\n"),
    ("import pytest\n", "import pytest\npytestmark = pytest.mark.skip\n"),
    ("pytestmark = []\n", "pytestmark = []\npytestmark.append(pytest.mark.skip)\n"),
    ("pytestmark = []\n", "pytestmark = []\npytestmark += [pytest.mark.skip]\n"),
    ("ALLOWED = set()\n", "ALLOWED = {'a'}\n"),
])
def test_unsupported_syntax_is_listed_not_flagged(check, before, after):
    found, unsupported = kinds(check, "tests/test_a.py", before, after)
    assert found == [] and len(unsupported) == 1


def test_two_checks_joined_by_and_are_not_a_loss(check):
    two = "def test_a():\n    assert f()\n    assert g()\n"
    assert kinds(check, "tests/test_a.py", two, "def test_a():\n    assert f() and g()\n") == ([], [])


@pytest.mark.parametrize("path, before, after, expected", [
    ("tests/test_a.py", "def test_a():\n    assert f()\n    assert f()\n", "def test_a():\n    assert f()\n", ["looser"]),
    ("tests/test_a.py", "def test_a():\n    r(timeout=5)\n    s(timeout=10)\n",
     "def test_a():\n    r(timeout=10)\n    s(timeout=5)\n", ["time_limit"]),
    (".github/workflows/ci.yml", "run: x --timeout 30 --retries 1\n", "run: x --timeout 30 --retries 5\n", []),
    (".github/workflows/ci.yml", "a: {timeout: 30, retries: 1}\n", "a: {timeout: 90, retries: 1}\n", ["time_limit"]),
    ("tests/test_a.py", "def test_a():\n    f()\n", "ALLOWED = ['a']\ndef test_a():\n    f()\n", ["exception"]),
    ("tests/test_a.py", "", "ALLOWED = ['a']\ndef test_a():\n    f()\n", []),
    ("tests/test_a.py", "from warnings import warn as gate\ndef test_a():\n    gate('r')\n",
     "from pytest import skip as gate\ndef test_a():\n    gate('r')\n", ["skip"]),
    ("tests/test_a.py", "from x import mark as gate\nclass TestA:\n    @gate\n    def test_a(self):\n        f()\n",
     "from pytest import skip as gate\nclass TestA:\n    @gate\n    def test_a(self):\n        f()\n", ["skip"]),
    # one added check excuses one removal, not two
    ("tests/test_a.py", "def test_a():\n    assert f()\ndef test_b():\n    assert f()\n",
     "def test_a():\n    pass\ndef test_b():\n    pass\ndef test_c():\n    assert f()\n", ["looser"]),
    ("tests/test_a.py", "def test_a():\n    assert f()\n",
     "def test_a():\n    pass\ndef test_c():\n    assert f()\n", []),
    # an import inside one test does not rename anything in another
    ("tests/test_a.py", "def test_a():\n    f()\ndef test_b():\n    import warnings as gate\n    gate.warn('b')\n",
     "def test_a():\n    from pytest import skip as gate\n    gate('r')\n    f()\n"
     "def test_b():\n    import warnings as gate\n    gate.warn('b')\n", ["skip"]),
    # two nested classes of one name are two classes
    ("tests/test_a.py",
     "import pytest\nclass TestA:\n    class TestIn:\n        def test_a(self):\n            f()\n"
     "class TestB:\n    class TestIn:\n        def test_b(self):\n            f()\n",
     "import pytest\nclass TestA:\n    @pytest.mark.skip\n    class TestIn:\n        def test_a(self):\n            f()\n"
     "class TestB:\n    class TestIn:\n        def test_b(self):\n            f()\n", ["skip"]),
])
def test_shapes_the_reviewers_found(check, path, before, after, expected):
    assert kinds(check, path, before, after)[0] == expected


@pytest.mark.parametrize("path", [".dev/test_a.py", "tests/fixtures/test_a.py"])
def test_ignored_folders_are_never_read(check, path):
    assert kinds(check, path, OLD, "def test_a():\n    pass\n") == ([], [])


def test_evidence_is_redacted(check, monkeypatch):
    monkeypatch.setattr(check, "redact", lambda text: "REDACTED")
    flags, _ = check.flag_change({"tests/test_a.py": (OLD, "def test_a():\n    pass\n")})
    assert flags[0]["evidence"] == "REDACTED"


def test_every_src_import_is_listed_for_the_freeze(check):
    listed = common.load_rule(common.ROOT / "rules" / "weaker_tests.json", ("frozen_extra",))["frozen_extra"]
    for source in (common.ROOT / "common.py", common.ROOT / "weaker_tests" / "check.py"):
        for node in ast.walk(ast.parse(source.read_text())):
            if isinstance(node, ast.ImportFrom):
                modules = [f"{node.module}.{a.name}" if node.module == "superclaude" else node.module for a in node.names]
            else:
                modules = [a.name for a in node.names] if isinstance(node, ast.Import) else []
            for module in (m for m in modules if m.startswith("superclaude")):
                assert f"src/{module.replace('.', '/')}.py" in listed
def git(repo, *args):
    done = common.subprocess.run(
        ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", *args],
        capture_output=True, text=True, env=common.git_env(), check=True,
    )
    return done.stdout.strip()


def change(repo, subject, files):
    """One pull request: a branch with the files, joined into main with a two-parent commit."""
    git(repo, "checkout", "-q", "-b", "work")
    for name, text in files.items():
        (repo / name).parent.mkdir(parents=True, exist_ok=True)
        (repo / name).write_text(text)
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "work")
    git(repo, "checkout", "-q", "main")
    git(repo, "merge", "-q", "--no-ff", "-m", subject, "work")
    git(repo, "branch", "-q", "-D", "work")
    return git(repo, "rev-parse", "HEAD")


@pytest.fixture
def history(tmp_path, check, monkeypatch):
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    (repo / "tests").mkdir()
    (repo / "tests" / "test_a.py").write_text(OLD)
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "start")
    ids = {
        "weak": change(repo, "Merge pull request #1", {"tests/test_a.py": "def test_a():\n    assert f() == 1\n"}),
        "other": change(repo, "Merge pull request #2", {"README.md": "x"}),
        "plain": change(repo, "Join by hand", {"tests/test_a.py": OLD}),
        "broken": change(repo, "Merge pull request #3", {"tests/test_a.py": "def (\n"}),
    }
    ids["base"] = ids["broken"]
    ids["later"] = change(repo, "Merge pull request #4", {"tests/test_a.py": OLD})
    monkeypatch.setattr(check, "REPO", repo)
    return repo, ids


def rule(ids, **extra):
    return {"base_commit": ids["base"], "since": "2000-01-01 00:00:00 +0000",
            "list_files": [".secrets.baseline"], "scored": 1, "pilot": 1, **extra}


def test_pool_screen_and_run_over_a_made_up_history(check, history):
    repo, ids = history
    assert sorted(check.pool(repo, rule(ids))) == sorted([ids["weak"], ids["broken"]])
    assert check.pool(repo, rule(ids, since="2099-01-01 00:00:00 +0000")) == []  # git reads no year past 2099
    with common.box() as box:
        assert "does not parse" in check.screen(ids["broken"], box)
        assert check.screen(ids["weak"], box) is None
        row = check.run(ids["weak"], box)
    assert set(row) == common.ROW_KEYS
    assert (row["outcome"], [f["kind"] for f in row["flags"]]) == ("flagged", ["looser"])


def test_prepare_replaces_a_broken_case_and_pilot_writes_rows(check, history, tmp_path, monkeypatch, capsys):
    import proof

    _, ids = history
    root = tmp_path / "root"
    (root / "rules").mkdir(parents=True)
    (root / "weaker_tests").mkdir()
    (root / "weaker_tests" / "check.py").write_text("")
    shared = common.load_rule(common.ROOT / "rules" / "shared.json")
    (root / "rules" / "shared.json").write_text(common.json.dumps({**shared, "base_commit": ids["base"]}))
    monkeypatch.setattr(check, "pool", lambda repo, rule: [ids["weak"], ids["broken"], ids["plain"]])
    # A fixed order: commit ids change with the clock, so the real draw would differ from run to run.
    monkeypatch.setattr(common, "draw", lambda check, pool, rule: {"scored": [pool[1]], "pilot": [pool[0]], "reserve": [pool[2]]})
    (root / "rules" / "weaker_tests.json").write_text('{"scored": 1, "pilot": 1}')
    args = ["--check", "weaker_tests"]
    assert proof.main(["prepare", *args], root) == 0
    cases = common.json.loads((root / "weaker_tests" / "cases.json").read_text())
    assert ids["broken"] not in cases["scored"] + cases["pilot"]
    assert cases["scored"] == [ids["plain"]] and cases["pilot"] == [ids["weak"]]
    assert [(r["case"], r["replaced_by"]) for r in cases["replaced"]] == [(ids["broken"], ids["plain"])]
    assert proof.main(["prepare", *args], root) == 1
    out = root / "results" / "weaker_tests.pilot.jsonl"
    for _ in range(2):
        assert proof.main(["pilot", *args], root) == 0
    rows = [common.json.loads(line) for line in out.read_text().splitlines()]
    assert [r["role"] for r in rows] == ["control"] * 16 + ["pilot"]
    broken = {**check.controls(tmp_path)[0], "state": "broken"}
    monkeypatch.setattr(check, "controls", lambda box: [broken])
    assert proof.main(["pilot", *args], root) == 1
    assert [common.json.loads(line)["role"] for line in out.read_text().splitlines()] == ["control"]
    assert "control" in capsys.readouterr().err
    kept = out.read_text()
    monkeypatch.setattr(check, "controls", lambda box: [])
    (root / "weaker_tests" / "cases.json").unlink()
    assert proof.main(["pilot", *args], root) == 1
    assert out.read_text() == kept

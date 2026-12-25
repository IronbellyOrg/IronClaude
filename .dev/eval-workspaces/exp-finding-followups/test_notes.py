"""Tests for the notes reader of the finding follow-ups experiment."""

import hashlib
import inspect
import json
import os
import pathlib
import re
import subprocess

import notes
import pytest
import schema

PKG = "TASK-WF-x-20261214-150147"
NPATH = f".dev/tasks/done/{PKG}/artifacts/retries/T16/notes.md"
START = "0123456789abcdef0123456789abcdef01234567"

REAL_NOTE = (
    "A1 r1-1 F1.1 note src/superclaude/cli/asks/decision_commands.py:892 "
    "ac=scope n,n,n,n unlike answer, decided does not require ..."
)
REAL_MINOR = (
    "A1 r1-1 F1.4 minor src/superclaude/skills/sc-iteration-clickup-protocol/"
    "scripts/iterclick.py:1311 ac=scope n,n,n,n open design point ..."
)


def parse(*lines):
    """Parse a notes text made of the start-commit line plus the given lines."""
    return notes.parse_notes("\n".join((START,) + lines) + "\n", PKG, "T16", NPATH)


def one(line):
    findings, skipped, unparsed = parse(line)
    assert (len(findings), skipped, unparsed) == (1, [], [])
    return findings[0]


# --- Task 2: the lines of one notes file ---------------------------------


def test_documented_form_is_a_finding():
    row = one(REAL_NOTE)
    assert tuple(row) == schema.FINDING_FIELDS
    assert row["grade"] == "note"
    assert row["package"] == PKG
    assert row["task"] == "T16"
    assert row["line"] == 2
    assert row["text"].startswith("src/superclaude/cli/asks/decision_commands.py:892 ac=scope")
    assert row["path_raw"] == "src/superclaude/cli/asks/decision_commands.py"
    assert row["lines"] == "892"
    assert (row["path"], row["path_rule"], row["landing_commit"], row["owner"]) == ("", "", "", "")
    assert one(REAL_MINOR)["grade"] == "minor"


def test_other_finding_forms():
    row = one("F1.1 note: some text")
    assert (row["grade"], row["text"]) == ("note", "some text")
    row = one("F1.1 medium (follow-up): some text")
    assert (row["grade"], row["text"]) == ("medium", "(follow-up): some text")
    row = one("N1 note some text")
    assert (row["grade"], row["text"]) == ("note", "some text")
    assert one("A1 r1-1 F12: low some text")["grade"] == "low"
    assert one("F1.1 Medium (follow-up candidate, x): some text")["grade"] == "medium"
    assert one("Note: the plan cites a moved line")["grade"] == "note"


def test_one_plain_word_after_the_tag_and_a_grade_with_a_counter():
    """Real lines of drawn packages at the pool commit (second review of pull request 1898, M2)."""
    row = one("A1 r1-1 note1 tests/skills/iteration_clickup/test_inputs_contract.py:496-500 ac=scope n,n,n,n the check")
    assert (row["grade"], row["lines"]) == ("note", "496-500")
    assert row["text"].startswith("tests/skills/iteration_clickup/test_inputs_contract.py:496-500 ac=scope")
    row = one("A1 gate note tests/unit/test_ccsession_tiers.py:2545 ac=scope n,n,n,n the Task 4 whole-suite run")
    assert (row["grade"], row["path_raw"]) == ("note", "tests/unit/test_ccsession_tiers.py")
    row = one("A1 r1-1 impl-note note src/superclaude/cli/coord_standing/decide.py:288 ac=scope n,n,n,n the plan")
    assert (row["grade"], row["lines"]) == ("note", "288")
    for word in ("advisory", "caveat"):
        assert one(f"A1 r1-1 {word} note some text")["text"] == "some text"


def test_lines_that_stay_unparsed():
    for line in (
        "advisory note some text",  # a plain word counts only after a tag
        "A1 r1-1 gap advisory scripts/release_prep.py:564 A propose with no version",  # no grade word
        "A1 r1-1 gap extra note some text",  # two plain words
        "A1 r1-1 F1.1 blocking resolved: a tag still not local after the fetch",  # a fixed blocker
        "A3 r3-1 F3.1 blocking-fixed-after-cap refs/return-contract.md:7 ac=T14.AC2 n,y,n,n",
        "A3 r3-1 none: no new finding",
    ):
        assert parse(line) == ([], [], [(NPATH, 2)])


def test_superseded_line_is_skipped():
    findings, skipped, unparsed = parse("superseded A1 r1-1 F1.1 note some text")
    assert (findings, skipped, unparsed) == ([], [(NPATH, 2, "superseded")], [])


def test_dispute_line_is_skipped():
    findings, skipped, unparsed = parse("A2 dispute (advice-2-a.md): F1.2 minor some reason")
    assert (findings, skipped, unparsed) == ([], [(NPATH, 2, "dispute")], [])


def test_other_line_is_unparsed_with_file_and_line():
    findings, skipped, unparsed = parse(REAL_NOTE, "UNVERIFIED (as decided by the owner)")
    assert len(findings) == 1
    assert skipped == []
    assert unparsed == [(NPATH, 3)]


def test_empty_and_one_line_texts():
    for text in ("", START, START + "\n"):
        assert notes.parse_notes(text, PKG, "T16", NPATH) == ([], [], [])


def test_counts_add_up_for_a_mixed_file():
    lines = [
        START,
        REAL_NOTE,
        "",
        "F1.1 note: some text",
        "superseded A1 r1-1 F1.1 note some text",
        "A2 dispute (advice-2-a.md): F1.2 minor some reason",
        "",
        "   \t",
        "A1 r1-1 gap advisory some text",
        "UNVERIFIED (as decided by the owner)",
        "N1 low some text",
    ]
    text = "\n".join(lines) + "\n"
    expected = sum(1 for line in text.split("\n")[1:] if line.strip())
    findings, skipped, unparsed = notes.parse_notes(text, PKG, "T16", NPATH)
    assert expected == 7
    assert len(findings) + len(skipped) + len(unparsed) == expected
    assert [row["line"] for row in findings] == [2, 4, 11]
    assert skipped == [(NPATH, 5, "superseded"), (NPATH, 6, "dispute")]
    assert unparsed == [(NPATH, 9), (NPATH, 10)]


def test_cited_path_and_lines():
    def cite(text):
        row = one(f"F1.1 note {text}")
        return row["path_raw"], row["lines"]

    assert cite("see scripts/release_prep.py:64,306 for both") == ("scripts/release_prep.py", "64")
    assert cite("(src/a.py:10-12).") == ("src/a.py", "10-12")
    assert cite("`src/a.py:7`, then more") == ("src/a.py", "7")
    assert cite("src/a.py:3-5,9-11: two ranges") == ("src/a.py", "3-5")
    assert cite("no path in this text at all") == ("", "")
    assert cite("the ratio 3:4 is not a path") == ("", "")
    assert cite("./artifacts/t21-gate-run1.log:301 shows it") == ("./artifacts/t21-gate-run1.log", "301")
    assert cite("first a/b.py:1 and then c/d.py:2") == ("a/b.py", "1")


def test_finding_id():
    findings, _, _ = parse("A1 r1-1 F1.1 note one", "A1 r1-1 F1.2 note two")
    assert findings[1]["id"] == "TASK-WF-x-20261214-150147/T16:3"


# --- Task 3: git facts, on a made-up repository ---------------------------

DAY = 86400
T0 = 1_700_000_000
RULES = {"package-relative", "todo-to-done", "exact", "unique-ending", "landing-touched", "unresolved"}


def git(repo, *args, when=T0):
    """Run git in the made-up repository with fixed names and dates."""
    env = dict(
        os.environ,
        GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid",
        GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.invalid",
        GIT_AUTHOR_DATE=f"{when} +0000", GIT_COMMITTER_DATE=f"{when} +0000",
        GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull,
    )
    done = subprocess.run(
        ["git", "-C", str(repo), *args], check=True, capture_output=True, text=True, env=env
    )
    return done.stdout.strip()


def save(repo, files, when=T0):
    """Write the files and record them as one commit; return its id."""
    for path, text in files.items():
        full = repo / path
        full.parent.mkdir(parents=True, exist_ok=True)
        full.write_text(text, encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "c", when=when)
    return git(repo, "rev-parse", "HEAD")


def npath(package, task="T1"):
    return f".dev/tasks/done/{package}/artifacts/retries/{task}/notes.md"


def ntext(*lines):
    return "\n".join((START,) + lines) + "\n"


@pytest.fixture
def repo(tmp_path):
    git(tmp_path, "init", "-q", "-b", "main")
    return tmp_path


ROOT_FILES = {
    npath("pA"): ntext("A1 r1-1 F1.1 note src/exact.py:3 ac=scope n,n,n,n one", "F1.2 minor no path here"),
    ".dev/tasks/done/pA/artifacts/retries/T1/review-1.md": "not a notes file\n",
    ".dev/tasks/done/pA/artifacts/other/notes.md": "not in a retries folder\n",
    ".dev/tasks/done/pA/artifacts/t1.log": "log\n",
    ".dev/tasks/done/pA/moved.md": "moved\n",
    "src/exact.py": "x = 1\n",
    "lib/only/unique.py": "x = 1\n",
    "copy/.dev/tasks/done/pA/gone.md": "a copy of a package file that is gone\n",
    "m/dup.py": "x = 1\n",
    "n/dup.py": "x = 1\n",
}


@pytest.fixture
def merged(repo):
    """Root commit, a side branch merged after the main line moved on, then an edit."""
    ids = {"root": save(repo, ROOT_FILES)}
    git(repo, "checkout", "-q", "-b", "side")
    ids["side"] = save(repo, {npath("pB", "T2"): ntext("F1.1 note util.py:1 a helper"), "x/util.py": "x = 1\n"})
    git(repo, "checkout", "-q", "main")
    ids["direct"] = save(repo, {npath("pC"): ntext("N1 low ./artifacts/t1.log:1 gone"), "y/util.py": "y = 1\n"})
    git(repo, "merge", "-q", "--no-ff", "-m", "m", "side")
    ids["merge"] = git(repo, "rev-parse", "HEAD")
    ids["head"] = save(repo, {npath("pB", "T2"): ntext("F1.1 note util.py:1 a helper", "F1.2 note later")})
    return repo, ids


def test_list_notes_reads_the_tree_of_the_commit(merged):
    repo, ids = merged
    (repo / npath("pD")).parent.mkdir(parents=True)
    (repo / npath("pD")).write_text(ntext("F1.1 note not recorded"), encoding="utf-8")
    assert notes.list_notes(repo, ids["head"]) == [npath("pA"), npath("pB", "T2"), npath("pC")]
    assert notes.list_notes(repo, ids["root"]) == [npath("pA")]
    assert notes.package_and_task(npath("pB", "T2")) == ("pB", "T2")
    assert notes.read_notes(repo, ids["merge"], npath("pB", "T2")) == ntext("F1.1 note util.py:1 a helper")


def test_landing_commit(merged):
    repo, ids = merged
    assert notes.landing_commit(repo, ids["head"], npath("pB", "T2")) == ids["merge"]
    assert notes.landing_commit(repo, ids["head"], npath("pC")) == ids["direct"]
    assert notes.landing_commit(repo, ids["head"], npath("pA")) == ids["root"]
    assert notes.landing_commit(repo, ids["head"], npath("pZ")) == ""
    assert notes.commit_time(repo, ids["head"]) == T0


def test_landing_files_of_a_merge_and_of_the_first_commit(merged):
    repo, ids = merged
    files = notes.landing_files(repo, ids["merge"])
    assert "x/util.py" in files
    assert npath("pB", "T2") in files
    assert "y/util.py" not in files
    assert sorted(notes.landing_files(repo, ids["root"])) == sorted(ROOT_FILES)


@pytest.mark.parametrize(
    ("path_raw", "landing", "expected"),
    [
        ("./artifacts/t1.log", "root", (".dev/tasks/done/pA/artifacts/t1.log", "package-relative")),
        (".dev/tasks/to-do/pA/moved.md", "root", (".dev/tasks/done/pA/moved.md", "todo-to-done")),
        ("src/exact.py", "root", ("src/exact.py", "exact")),
        ("only/unique.py", "root", ("lib/only/unique.py", "unique-ending")),
        ("util.py", "merge", ("x/util.py", "landing-touched")),
        ("dup.py", "root", ("", "unresolved")),
        ("util.py", "root", ("", "unresolved")),
        ("missing/nothing.py", "root", ("", "unresolved")),
        ("./artifacts/none.log", "root", ("", "unresolved")),
        ("./only/unique.py", "root", ("", "unresolved")),
        # The rewritten path does not exist: the ending rule sees the whole rewritten path.
        ("./gone.md", "root", ("copy/.dev/tasks/done/pA/gone.md", "unique-ending")),
        (".dev/tasks/to-do/pA/gone.md", "root", ("copy/.dev/tasks/done/pA/gone.md", "unique-ending")),
        ("", "root", ("", "unresolved")),
        ("/src/exact.py", "root", ("", "unresolved")),
        ("src/../src/exact.py", "root", ("", "unresolved")),
    ],
)
def test_resolve_path_rules(merged, path_raw, landing, expected):
    repo, ids = merged
    assert notes.resolve_path(repo, ids["head"], "pA", path_raw, ids[landing]) == expected


def test_load_findings_fills_path_rule_and_landing(merged):
    repo, ids = merged
    rows = notes.load_findings(repo, ids["head"])
    assert [row["id"] for row in rows] == ["pA/T1:2", "pA/T1:3", "pB/T2:2", "pB/T2:3", "pC/T1:2"]
    assert all(len(row["landing_commit"]) == 40 for row in rows)
    assert all(row["path_rule"] in RULES for row in rows)
    assert all(row["owner"] == "" for row in rows)
    by_id = {row["id"]: row for row in rows}
    assert (by_id["pA/T1:2"]["path"], by_id["pA/T1:2"]["path_rule"]) == ("src/exact.py", "exact")
    assert (by_id["pA/T1:3"]["path"], by_id["pA/T1:3"]["path_rule"]) == ("", "unresolved")
    assert (by_id["pB/T2:2"]["path"], by_id["pB/T2:2"]["path_rule"]) == ("x/util.py", "landing-touched")
    assert by_id["pB/T2:2"]["landing_commit"] == ids["merge"]
    assert (by_id["pC/T1:2"]["path"], by_id["pC/T1:2"]["path_rule"]) == ("", "unresolved")


def test_git_is_never_called_through_a_shell():
    source = pathlib.Path(notes.__file__).read_text(encoding="utf-8")
    assert "shell=True" not in source
    assert "os.system" not in source
    assert source.count("subprocess.run(") == 1
    assert 'subprocess.run(\n        ["git",' in source


# --- Task 4: line check, pool, draw, cap and the cases file ----------------


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def findings_text(count):
    return ntext(*(f"A1 r1-1 F1.{i} note src/a.py:{i} ac=scope n,n,n,n text {i}" for i in range(1, count + 1)))


def drawn_files():
    """Notes files of the made-up pool, as {seconds before the pool commit: {path: text}}."""
    by_age = {8 * DAY: {npath(f"q{i:02d}"): findings_text(1) for i in range(29)}}
    by_age[7 * DAY] = {npath("c25"): findings_text(25)}
    by_age[13 * DAY] = {npath("c20"): findings_text(20)}
    by_age[14 * DAY] = {npath("a14"): ntext("F1.1 note one", "UNVERIFIED (as decided)", "N1 minor two")}
    by_age[21 * DAY] = {
        npath("a21"): ntext("F1.1 note one", "superseded F1.2 note old", "F1.3 low two", "F1.4 medium three")
    }
    by_age[10 * DAY] = {npath("pmix", "T1"): findings_text(1)}
    by_age[6 * DAY] = {npath("pmix", "T2"): findings_text(1), npath("pnone6"): ntext("no finding in this file")}
    by_age[7 * DAY - 1] = {npath("p6"): findings_text(1)}
    return by_age


@pytest.fixture(scope="module")
def drawn(tmp_path_factory):
    """A pool of exactly 33 packages, plus three packages the rules leave out."""
    repo = tmp_path_factory.mktemp("drawn")
    git(repo, "init", "-q", "-b", "main")
    for before, files in sorted(drawn_files().items(), reverse=True):
        save(repo, files, when=T0 - before)
    return repo, save(repo, {"README.md": "pool\n"}, when=T0)


POOL = sorted([f"q{i:02d}" for i in range(29)] + ["c25", "c20", "a14", "a21"])


def test_raw_line_count():
    assert notes.raw_line_count("") == 0
    assert notes.raw_line_count(START) == 0
    assert notes.raw_line_count(START + "\n") == 0
    assert notes.raw_line_count(START + "\none\n \n\t\t\n\ntwo\n") == 2
    assert "parse_notes" not in inspect.getsource(notes.raw_line_count)


def test_line_check_on_three_notes_files(merged):
    repo, ids = merged
    paths = notes.list_notes(repo, ids["head"])
    raw = sum(
        1
        for path in paths
        for line in notes.read_notes(repo, ids["head"], path).split("\n")[1:]
        if line.strip()
    )
    check = notes.line_check(repo, ids["head"])
    assert (len(paths), raw) == (3, 5)
    assert check == {
        "files": 3, "findings": 5, "skipped": 0, "unparsed": 0, "unparsed_all": [], "mismatches": [],
    }


def test_build_cases_stops_on_a_line_count_mismatch(merged, monkeypatch, tmp_path):
    repo, ids = merged
    real = notes.parse_notes

    def drops_one(text, package, task, notes_path):
        findings, skipped, unparsed = real(text, package, task, notes_path)
        return findings[1:], skipped, unparsed

    monkeypatch.setattr(notes, "parse_notes", drops_one)
    assert notes.line_check(repo, ids["head"])["mismatches"] == [npath("pA"), npath("pB", "T2"), npath("pC")]
    out = tmp_path / "cases.json"
    with pytest.raises(ValueError, match=re.escape(npath("pA"))):
        notes.build_cases(repo, ids["head"])
    with pytest.raises(ValueError, match=re.escape(npath("pA"))):
        notes.write_cases(repo, ids["head"], out)
    assert not out.exists()


def test_pool_and_age_floor(drawn):
    repo, commit = drawn
    pool, removed, no_landing = notes.build_pool(repo, commit)
    assert sorted(pool) == POOL
    assert pool["c25"]["age_days"] == 7
    assert removed == [["p6", 6], ["pmix", 6]]
    assert no_landing == []
    assert "pnone6" not in pool
    data = notes.build_cases(repo, commit)
    assert data["removed_by_floor"] == [["p6", 6], ["pmix", 6]]
    assert data["no_landing_commit"] == []
    assert data["pool_size"] == 33


def test_package_without_landing_commit_is_listed_apart(drawn, monkeypatch):
    repo, commit = drawn
    real = notes.landing_commit
    monkeypatch.setattr(
        notes, "landing_commit", lambda r, c, path: "" if "/pmix/" in path or "/q00/" in path else real(r, c, path)
    )
    pool, removed, no_landing = notes.build_pool(repo, commit)
    assert no_landing == ["pmix", "q00"]
    assert removed == [["p6", 6]]
    assert "pmix" not in pool
    assert "q00" not in pool


def test_shallow_clone_is_refused(drawn, tmp_path):
    repo, commit = drawn
    git(tmp_path, "clone", "-q", "--depth", "2", f"file://{repo}", "shallow")
    with pytest.raises(ValueError, match="shallow clone: fetch the full history first"):
        notes.build_cases(tmp_path / "shallow", commit)


def test_stage_grade_counts_leave_the_pilot_out(drawn):
    repo, commit = drawn
    data = notes.build_cases(repo, commit)
    grades = {"a14": ["note", "minor"], "a21": ["note", "low", "medium"]}
    kept = dict.fromkeys(notes.GRADES, 0)
    for entry in data["packages"][:30]:
        for grade in grades.get(entry["package"], ["note"] * len(entry["kept"])):
            kept[grade] += 1
    lost = 0 if "c25" in [entry["package"] for entry in data["packages"][30:]] else 5
    assert data["stage_grade_counts"] == {"kept": kept, "not_assessed": dict(dict.fromkeys(notes.GRADES, 0), note=lost)}
    assert list(data["stage_grade_counts"]["kept"]) == ["medium", "minor", "note", "low"]


def test_cap_keeps_the_same_twenty(drawn):
    repo, commit = drawn
    by_name = {entry["package"]: entry for entry in notes.build_cases(repo, commit)["packages"]}
    order = sorted(range(2, 27), key=lambda line: sha(f"1674:{npath('c25')}:{line}"))
    assert by_name["c25"]["kept"] == [f"c25/T1:{line}" for line in sorted(order[:20])]
    assert by_name["c25"]["not_assessed"] == [f"c25/T1:{line}" for line in sorted(order[20:])]
    assert len(by_name["c20"]["kept"]) == 20
    assert by_name["c20"]["not_assessed"] == []
    again = {entry["package"]: entry for entry in notes.build_cases(repo, commit)["packages"]}
    assert again["c25"] == by_name["c25"]


def test_age_groups_order_roles_and_entries(drawn):
    repo, commit = drawn
    data = notes.build_cases(repo, commit)
    assert data["age_groups"] == {"7-13": 29 + 20 + 20, "14-20": 2, "21+": 3}
    packages = data["packages"]
    assert [entry["package"] for entry in packages] == sorted(POOL, key=lambda name: sha("1674:" + name))
    assert [entry["order"] for entry in packages] == list(range(1, 34))
    assert [entry["role"] for entry in packages] == ["stage1"] * 15 + ["stage2"] * 15 + ["pilot"] * 3
    assert len({entry["package"] for entry in packages}) == 33
    by_name = {entry["package"]: entry for entry in packages}
    assert by_name["a14"] == {
        "package": "a14", "role": by_name["a14"]["role"], "order": by_name["a14"]["order"],
        "landing_commit": notes.landing_commit(repo, commit, npath("a14")), "age_days": 14,
        "kept": ["a14/T1:2", "a14/T1:4"], "not_assessed": [], "unparsed": [[npath("a14"), 3]],
        "skipped": {"superseded": 0, "dispute": 0},
    }
    assert by_name["a21"]["skipped"] == {"superseded": 1, "dispute": 0}
    assert by_name["a21"]["age_days"] == 21
    assert data["unparsed_all"] == [[npath("a14"), 3], [npath("pnone6"), 2]]
    assert data["line_check"] == {"files": 37, "findings": 82, "skipped": 1, "unparsed": 2, "mismatches": 0}
    assert (data["pool_commit"], data["seed"], data["cap"], data["age_floor_days"]) == (commit, "1674", 20, 7)
    assert sorted(data) == [
        "age_floor_days", "age_groups", "cap", "line_check", "no_landing_commit", "packages", "pool_commit",
        "pool_size", "removed_by_floor", "seed", "stage_grade_counts", "unparsed_all",
    ]


def test_constants():
    assert notes.POOL_COMMIT == "74166bceb2780e625b227a91e27f94e844af838e"
    assert (notes.SEED, notes.AGE_FLOOR_DAYS, notes.CAP, notes.STAGE_SIZE, notes.PILOT_SIZE) == ("1674", 7, 20, 15, 3)


def test_pool_of_thirty_two_is_refused(drawn, monkeypatch, tmp_path):
    repo, commit = drawn
    monkeypatch.setattr(notes, "AGE_FLOOR_DAYS", 8)
    out = tmp_path / "cases.json"
    with pytest.raises(ValueError, match="32"):
        notes.write_cases(repo, commit, out)
    assert not out.exists()


def test_write_cases_is_byte_identical_and_one_package_per_line(drawn, tmp_path):
    repo, commit = drawn
    first, second = tmp_path / "one.json", tmp_path / "two.json"
    notes.write_cases(repo, commit, first)
    notes.write_cases(repo, commit, second)
    assert first.read_bytes() == second.read_bytes()
    text = first.read_text(encoding="utf-8")
    assert json.loads(text) == notes.build_cases(repo, commit)
    lines = text.split("\n")
    assert (lines[0], lines[-2], lines[-1]) == ("{", "}", "")
    assert sum(1 for line in lines if line.startswith('{"age_days"')) == 33
    assert len(lines) == 12 + 33 + 1 + 3
    assert [line.split(":")[0] for line in lines if line.startswith('"')] == [
        f'"{key}"' for key in sorted(json.loads(text))
    ]

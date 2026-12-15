"""Agreement tests: the logic that release_prep.py repeats from its sibling copies.

The script repeats four things that exist elsewhere, and a change in one copy alone would
weaken the release backstop with no test failing:

* the release tag list and the newest tag (release.sh ``newest_remote_tag``),
* the template tokens of a notes page (release.sh ``notes_token_line``),
* the ``SOURCE_TAGS`` read (inline in the ``before`` subcommand of release.sh),
* the five prep paths (the skill's stage line, the script, FIVE_PATHS of the skill test),
* the branch-role name rules (src/superclaude/cli/branch_roles.py).

release.sh is read here and never edited; the shell copies run for real in bash on the same
fixtures as the script. Nothing is written outside tmp_path and no network is used.
"""

import re
import shutil
import subprocess

import pytest

from superclaude.cli import branch_roles
from tests.release_prep.conftest import REL, ROOT, SCRIPT, STG, rp
from tests.skills.test_release_prep_protocol import FIVE_PATHS

BASH = shutil.which("bash") or "/bin/bash"
RELEASE_SH = ROOT / "src/superclaude/skills/sc-release-protocol/scripts/release.sh"
SKILL_MD = ROOT / "src/superclaude/skills/sc-release-prep-protocol/SKILL.md"
TEMPLATE = ROOT / "src/superclaude/templates/workflow/changelog_template.md"
SCRIPT_TEXT = SCRIPT.read_text(encoding="utf-8")


def _bash(tmp_path, code: str, **env: str) -> subprocess.CompletedProcess:
    """Source release.sh (its BASH_SOURCE guard keeps main from running) and run ``code``.
    A fake git first on PATH prints the file LS_FIXTURE for any call, so no network is used."""
    fake = tmp_path / "bin"
    fake.mkdir(exist_ok=True)
    git = fake / "git"
    git.write_text('#!/bin/sh\ncat "$LS_FIXTURE"\n', encoding="utf-8")
    git.chmod(0o755)
    environment = {
        "PATH": f"{fake}:/usr/bin:/bin",
        "LC_ALL": "C",
        "HOME": str(tmp_path),
        **env,
    }
    return subprocess.run(
        [BASH, "-c", f'source "$1"\n{code}', "_", str(RELEASE_SH)],
        cwd=tmp_path,
        env=environment,
        text=True,
        capture_output=True,
        timeout=60,
        check=False,
    )


# --- the tag list ---------------------------------------------------------------------------


def _ls(*names: str) -> str:
    return "".join(f"{'a' * 40}\trefs/tags/{name}\n" for name in names)


TAG_LISTS = {
    "plain": _ls("v6.0.0", "v6.1.0", "v3.9"),
    "newest first in the listing": _ls("v6.1.0", "v6.0.0", "v5.0.0"),
    "number order and not text order": _ls("v6.9.0", "v6.10.0", "v6.2.0"),
    "major number of two digits": _ls("v9.0.0", "v10.0.0"),
    "peeled lines are dropped": _ls("v6.2.0", "v6.2.0^{}", "v6.1.0", "v6.1.0^{}"),
    "only a peeled line is no tag": _ls("v6.2.0^{}"),
    "pre-release names are not release tags": _ls("v7.0.0-rc1", "v6.1.0"),
    "four numbers are not a release tag": _ls("v1.2.3.4", "v1.2.0"),
    "an archive name is not a release tag": _ls("archive/v9.9.9", "v3.9", "v6.1.0"),
    "a nested name is not a release tag": _ls("foo/v9.9.9", "v6.1.0"),
    "an archive-only list holds none": _ls("archive/v1.0.0", "archive/v2.0.0", "v3.9"),
    "an empty list holds none": "",
}


def _script_newest(monkeypatch, listing: str) -> str:
    monkeypatch.setattr(rp, "_run", lambda argv: (0, listing))
    tags = rp._tags()
    return "v" + ".".join(map(str, tags[-1])) if tags else ""


@pytest.mark.parametrize("listing", TAG_LISTS.values(), ids=TAG_LISTS.keys())
def test_the_newest_tag_agrees_with_release_sh(listing, tmp_path, monkeypatch):
    (tmp_path / "ls.txt").write_text(listing, encoding="utf-8")
    done = _bash(tmp_path, "newest_remote_tag", LS_FIXTURE=str(tmp_path / "ls.txt"))
    assert done.returncode == 0, done.stderr
    assert _script_newest(monkeypatch, listing) == done.stdout.strip()


def test_the_tag_table_holds_real_answers(tmp_path, monkeypatch):
    """Guards the table: the shared answers are the ones the table's names say."""
    expect = {
        "plain": "v6.1.0",
        "number order and not text order": "v6.10.0",
        "peeled lines are dropped": "v6.2.0",
        "pre-release names are not release tags": "v6.1.0",
        "an archive-only list holds none": "",
        "an empty list holds none": "",
    }
    for name, newest in expect.items():
        assert _script_newest(monkeypatch, TAG_LISTS[name]) == newest, name


# --- the template tokens of a notes page -----------------------------------------------------

# (text, release.sh refuses it, the script refuses it): the shared rules.
NOTES = {
    "plain text": ("# Notes\n\nplain text\n", False, False),
    "an empty page": ("", False, False),
    "the version token": ("Release X.Y.Z\n", True, True),
    "the date token": ("Date YYYY-MM-DD\n", True, True),
    "a capital bracket": ("[Feature]\n", True, True),
    "a capital bracket of two words": ("see [Source Type] here\n", True, True),
    "a capital bracket on a later line": ("one\ntwo [Breaking Change]\n", True, True),
    "a capital bracket without a final newline": ("end [Feature]", True, True),
    "a link": ("[Feature](https://example.com)\n", False, False),
    "a reference link": ("[Feature][ref]\n", False, False),
    "a reference label": ("[Feature]: https://example.com\n", False, False),
    "a link then a capital bracket": ("[A1](u) [Real]\n", True, True),
    "a single capital in brackets": ("[X]\n", False, False),
    "a checkbox": ("- [ ] item\n- [x] done\n", False, False),
    "a non-ASCII capital": ("[Édition]\n", False, False),
}
# The script also refuses a lowercase template bracket; release.sh does not (it is unchanged,
# so the script is the stricter side and the comparison above is of a subset).
SCRIPT_ONLY = ("[feature-category]\n", "a [source_type] here\n")


def _bash_refuses_notes(tmp_path, text: str) -> bool:
    done = _bash(tmp_path, 'notes_token_line "$NOTES"', NOTES=text)
    assert done.returncode in (0, 1), done.stderr
    return done.returncode == 0


def _script_refuses_notes(text: str) -> bool:
    ok, _ = rp._leg_notes({"version": "1.2.3", "get": lambda path: text})
    return not ok


@pytest.mark.parametrize("name", NOTES)
def test_the_notes_tokens_agree_with_release_sh(name, tmp_path):
    text, bash_refuses, script_refuses = NOTES[name]
    assert _bash_refuses_notes(tmp_path, text) is bash_refuses
    assert _script_refuses_notes(text) is script_refuses


@pytest.mark.parametrize("text", SCRIPT_ONLY)
def test_the_script_alone_refuses_a_lowercase_template_bracket(text):
    assert _script_refuses_notes(text)


REAL_PAGES = sorted((ROOT / "docs" / "releases").glob("v*.md")) + [TEMPLATE]


@pytest.mark.parametrize("path", REAL_PAGES, ids=lambda p: p.name)
def test_every_notes_page_release_sh_refuses_the_script_refuses_too(path, tmp_path):
    text = path.read_text(encoding="utf-8")
    if _bash_refuses_notes(tmp_path, text):
        assert _script_refuses_notes(text), path.name


def test_the_repository_template_is_refused_by_both(tmp_path):
    text = TEMPLATE.read_text(encoding="utf-8")
    assert _bash_refuses_notes(tmp_path, text)
    assert _script_refuses_notes(text)


# --- the SOURCE_TAGS read ----------------------------------------------------------------------


def _source_tags_block() -> list[str]:
    """The lines of release.sh from the SOURCE_TAGS regex line to its closing ``fi``."""
    lines = RELEASE_SH.read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(lines) if "=~ SOURCE_TAGS" in line)
    end = next(i for i in range(start + 1, len(lines)) if lines[i].strip() == "fi")
    return lines[start : end + 1]


SOURCE_FILES = {
    "two names": 'SOURCE_TAGS = ("v6.0.0", "v6.1.0")\n',
    "one per line": 'SOURCE_TAGS = (\n    "v6.0.0",\n    "v6.1.0",\n)\n',
    "no spaces around the equals sign": 'SOURCE_TAGS=("v1.0.0",)\n',
    "one name": 'SOURCE_TAGS = ("v6.1.0",)\n',
    "text around the tuple": 'import re\n\nSOURCE_TAGS = ("v6.0.0", "v6.1.0")\n\nOTHER = ("x",)\n',
    "no tuple": "OTHER = 1\n",
    "an empty tuple": "SOURCE_TAGS = ()\n",
    "no name in quotes": "SOURCE_TAGS = (v6.1.0)\n",
}


def _bash_source_tags(tmp_path, text: str) -> list[str]:
    block = "\n".join(_source_tags_block())
    done = _bash(
        tmp_path,
        f'text=$TEXT\nnames=""\n{block}\nprintf "%s" "$names"',
        TEXT=text,
    )
    assert done.returncode == 0, done.stderr
    return done.stdout.split()


def _script_source_tags(monkeypatch, text: str) -> list[str]:
    """The names the real source_tags leg reads (its detail starts with them)."""
    monkeypatch.setattr(rp, "_run", lambda argv: (0, ""))
    ctx = {"tags": [(6, 1, 0)], "get": lambda path: text, "commit": None}
    _, detail = rp._leg_source_tags(ctx)
    held = detail.split("SOURCE_TAGS holds ", 1)[1].split(";", 1)[0]
    return [] if held == "nothing" else held.split(", ")


@pytest.mark.parametrize("text", SOURCE_FILES.values(), ids=SOURCE_FILES.keys())
def test_the_source_tags_read_agrees_with_release_sh(text, tmp_path, monkeypatch):
    assert _script_source_tags(monkeypatch, text) == _bash_source_tags(tmp_path, text)


def test_the_source_tags_table_holds_real_answers(tmp_path, monkeypatch):
    assert _bash_source_tags(tmp_path, SOURCE_FILES["one per line"]) == [
        "v6.0.0",
        "v6.1.0",
    ]
    assert _bash_source_tags(tmp_path, SOURCE_FILES["no tuple"]) == []
    assert _script_source_tags(monkeypatch, SOURCE_FILES["two names"]) == [
        "v6.0.0",
        "v6.1.0",
    ]


def _normalized(shell_pattern: str) -> str:
    """A POSIX bash pattern written the way the script writes it."""
    return (
        shell_pattern.replace("[[:space:]]", r"\s")
        .replace(r"[^\)]", "[^)]")
        .replace('\\"', '"')
    )


def _shell_pattern(line: str) -> str:
    found = re.search(r"=~ (\S+) \]\]", line)
    assert found, line
    return _normalized(found.group(1))


def test_the_source_tags_patterns_equal_those_of_release_sh():
    block = _source_tags_block()
    inner = next(line for line in block if '"$inner" =~' in line)
    script_outer = re.search(r'r"(SOURCE_TAGS[^"\n]*)"', SCRIPT_TEXT)
    script_inner = re.search(r"findall\(r'([^'\n]*)'", SCRIPT_TEXT)
    assert script_outer and script_inner
    assert _shell_pattern(block[0]) == script_outer.group(1)
    assert _shell_pattern(inner) == script_inner.group(1)


# --- the five prep paths ------------------------------------------------------------------------


def _stage_paths(skill_text: str) -> set[str]:
    """The paths the skill's stage line names (the line with the typed add command)."""
    line = next(ln for ln in skill_text.splitlines() if "`git add " in ln)
    found = re.search(r"`git add ([^`]+)`", line)
    assert found, line
    return set(found.group(1).split())


SCRIPT_PATHS = {*rp.PREP_PATHS, rp._notes_path("X.Y.Z")}


def test_the_skill_stage_line_and_the_script_name_the_same_five_paths():
    assert _stage_paths(SKILL_MD.read_text(encoding="utf-8")) == SCRIPT_PATHS


def test_the_skill_stage_line_and_the_skill_test_name_the_same_five_paths():
    assert _stage_paths(SKILL_MD.read_text(encoding="utf-8")) == set(FIVE_PATHS)


def test_the_script_and_the_skill_test_name_the_same_five_paths():
    assert SCRIPT_PATHS == set(FIVE_PATHS)
    assert len(FIVE_PATHS) == 5


@pytest.mark.parametrize("dropped", sorted(FIVE_PATHS))
def test_a_path_dropped_from_the_stage_line_makes_the_comparison_fail(dropped):
    text = SKILL_MD.read_text(encoding="utf-8").replace(f" {dropped}", "")
    assert dropped not in _stage_paths(text)
    assert _stage_paths(text) != SCRIPT_PATHS
    assert _stage_paths(text) != set(FIVE_PATHS)


# --- the branch-role names -------------------------------------------------------------------------

# (name, a plain branch name): the table both the script and branch_roles.py must agree on.
ROLE_NAMES = [
    ("integration-x", True),
    ("a", True),
    ("A_b-c.d", True),
    ("_lead", True),
    ("feature/x-1", True),
    ("release/6.x", True),
    ("x" * 255, True),
    ("x" * 256, False),
    ("", False),
    ("a b", False),
    ("-lead", False),
    ("--output=x", False),
    ("/lead", False),
    (".hidden", False),
    ("a..b", False),
    ("a//b", False),
    ("a/", False),
    ("a.", False),
    ("a/.b", False),
    ("x.lock", False),
    ("x.lock/y", False),
    ("a:b", False),
    ("a~b", False),
    ("a^b", False),
    ("a?b", False),
    ("a*b", False),
    ("a[b", False),
    ("a\\b", False),
    ("a@{b", False),
    ("ünï", False),
]


def _roles_file_accepts(tmp_path, name: str) -> bool:
    folder = tmp_path / ".github"
    folder.mkdir(exist_ok=True)
    (folder / "branch-roles.conf").write_text(
        f"[roles]\ndevelopment = {name}\nstaging = {STG}\nrelease = {REL}\n",
        encoding="utf-8",
    )
    try:
        branch_roles.roles(tmp_path, "development", "staging", "release")
    except ValueError:
        return False
    return True


def _script_accepts(world, call, name: str) -> bool:
    world.roles["development"] = name
    last = call("propose", "6.2.0")[1]
    return "token=no_role" not in last


@pytest.mark.parametrize(
    "name,plain",
    ROLE_NAMES,
    ids=[repr(name) if len(name) < 30 else f"x*{len(name)}" for name, _ in ROLE_NAMES],
)
def test_the_script_and_branch_roles_accept_and_reject_the_same_names(
    name, plain, world, call, tmp_path
):
    assert _roles_file_accepts(tmp_path, name) is plain
    assert _script_accepts(world, call, name) is plain


@pytest.mark.parametrize("role", ["development", "staging", "release"])
def test_a_bad_role_name_is_refused_and_the_next_text_names_the_role(role, world, call):
    world.roles[role] = "a b"
    code, last, _ = call("propose", "6.2.0")
    assert code == 1 and last.startswith("RELEASE_PREP REFUSED")
    assert "token=no_role" in last
    assert f"roles.{role}" in last.split("next:", 1)[1]
    assert not [c for c in world.calls if c[:2] == ["git", "fetch"]]


def test_a_bad_role_name_stops_check_too(world, call):
    world.roles["development"] = "-x"
    code, last, _ = call("check", "6.2.0")
    assert code == 1 and "token=no_role" in last
    assert "roles.development" in last.split("next:", 1)[1]


def test_the_two_role_rules_equal_those_of_branch_roles():
    assert rp._GIT_REJECTS.pattern == branch_roles._GIT_REJECTS.pattern
    anchored = branch_roles.BRANCH_NAME.pattern
    assert anchored == f"^{rp._PLAIN_NAME.pattern}$"

"""Tests for the text of the sc-release-testing-protocol skill (SKILL.md, refs/promote.md,
refs/run.md).

The text states no fact about what a script prints, reads or writes, except read-only
claims worded as the script headers word them (and the exit codes of ``build``, worded
as its header words them). Every script sentence is a command line, or "On <line form>:
<action>", or a rule of the design. So the tests take every fact from the scripts and
nothing is a hand-written phrase ledger:

* each command line of the text is run through the real script (a fake ``gh`` that fails
  every call, a scratch git repository): a wrong or missing flag is a usage exit (2),
  which the script's own ``parse_flags`` and ``need_set`` decide; the command line of the
  HANDOFF block of ``refs/run.md`` is run the same way;
* the set of ``(script, subcommand)`` pairs of the text is the set of arms of the three
  dispatchers;
* every refusal token the text names is a token the scripts refuse with, and every token
  the scripts refuse with is named in the text;
* every line word the text keys a reaction by is a word a script prints, read from the
  code lines of the scripts, and every ``key=`` word of a backticked line form is a key
  of the matching ``printf`` of the script;
* the style rules (no verb that describes a script, no stray number) are text checks.

The scripts themselves are tested in ``test_release_testing_promote.py``,
``test_release_testing_file_tests.py`` and ``test_release_testing_record.py``; the
templates in ``test_release_testing_templates.py``. The HANDOFF block of D9.2 is kept
word for word in ``refs/run.md``; its key words are pinned in the record test.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest

from tests.skills.release_testing_fakes import (
    BASH,
    GIT,
    JQ,
    REPO_SLUG,
    ScratchRepo,
    random_roles,
)

TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parents[1]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
SKILL_MD = SKILL_DIR / "SKILL.md"
PROMOTE_MD = SKILL_DIR / "refs" / "promote.md"
RUN_MD = SKILL_DIR / "refs" / "run.md"
CATALOGUE = SKILL_DIR / "templates" / "catalogue.md"
RESULT_TEMPLATE = SKILL_DIR / "templates" / "result.md"
SCRIPTS_DIR = SKILL_DIR / "scripts"
SCRIPTS = ("promote.sh", "file-tests.sh", "record.sh")
# A library is sourced, never run: it has no dispatcher and no subcommand, so the dispatcher
# checks read SCRIPTS only; the checks of what a file prints, refuses and writes read both.
LIBRARIES = ("common.sh",)
CODE_FILES = (*SCRIPTS, *LIBRARIES)

PR_SUBMIT_MODELS = REPO_ROOT / "src" / "superclaude" / "pr_submit" / "models.py"
STOP_CODES = {"E-NO-ROLE", "E-GH-AUTH", "E-NO-JQ"}
# The one place a script may name a src/superclaude path: the version file of the
# repository under test, which promote.sh reads at the commit it checks.
ALLOWED_SRC_PATH = "src/superclaude/__init__.py"
EM_DASH = chr(0x2014)
EN_DASH = chr(0x2013)

# The three read-only claims the text may make about a script, each worded as the
# header of that script words it (the test below finds the phrase in the header).
READ_ONLY = {
    "file-tests.sh": "propose is read-only",
    "promote.sh": "check changes no remote and no ref",
    "record.sh": "writes NOTHING on GitHub (reads only; it fetches origin into this checkout)",
}
# The exit codes of `record.sh build`, worded as its header words them.
EXIT_CODES = "Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE"
# The one step marker whose date is a digit run the number rule must not count.
NOT_RUN_MARKER = "[NOT RUN: 16 Nov ruling]"
# The verbs that would describe what a script does in the third person.
BANNED_VERBS = re.compile(
    r"\b(?:prints|printed|printing|writes|reads|outputs|emits)\b", re.I
)
# Backticked all-capital words that are not lines of a script: grades, statuses, the
# words of a result file and of a waiver comment, the role flags.
NOT_OUTPUT = {
    "PASS",
    "FAIL",
    "SKIP",
    "WAIVE",
    "WAIVED",
    "MISSING",
    "FINDING",
    "RESULT",
    "ROLES",
}
# What a command line of the text may hold between angle brackets.
PLACEHOLDERS = {
    "<C>",
    "<X>",
    "<P>",
    "<n>",
    "<file>",
    "<id>",
    "<sha>",
    "<url>",
    "<staging>",
    "<R>",
    "<40-hex>",
}
COMMAND = re.compile(r"scripts/(promote|file-tests|record)\.sh (\w+)")


# ---------------------------------------------------------------------------
# Reading the skill folder and the scripts
# ---------------------------------------------------------------------------


def skill_files() -> list[Path]:
    return sorted(
        p
        for p in SKILL_DIR.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"
    )


def rel(path: Path) -> str:
    return str(path.relative_to(SKILL_DIR))


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def text_files() -> list[Path]:
    """The Markdown files that carry the skill's instructions."""
    return [SKILL_MD, PROMOTE_MD, RUN_MD]


def without_fences(text: str) -> str:
    return re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)


def spans(text: str) -> list[str]:
    """Every backtick span of the text."""
    return re.findall(r"`([^`\n]+)`", text)


def frontmatter(text: str) -> dict[str, str]:
    assert text.startswith("---\n")
    head = text[4:].split("\n---\n", 1)[0]
    pairs = (line.partition(":") for line in head.splitlines())
    return {key.strip(): value.strip() for key, _, value in pairs}


def table_rows(text: str, heading: str) -> list[list[str]]:
    """The cells of each row of the first table under ``## heading`` (header rows out)."""
    start = text.index(f"## {heading}")
    end = text.find("\n## ", start + 1)
    block = text[start : end if end != -1 else len(text)]
    rows = [ln for ln in block.splitlines() if ln.startswith("|")][2:]
    return [[c.strip() for c in ln.strip("|").split("|")] for ln in rows]


def catalogue_ids() -> set[str]:
    return set(re.findall(r"^\| ([A-Z][0-9A-Za-z]*) \|", read(CATALOGUE), re.M))


def header_text(script: str) -> str:
    """The comment block at the top of a script, as one line of single spaces."""
    words = []
    for line in read(SCRIPTS_DIR / script).splitlines():
        if line.startswith("set -u"):
            break
        if line.startswith("#") and not line.startswith("#!"):
            words.append(line.lstrip("#").strip())
    return " ".join(" ".join(words).split())


def code_lines(script: str) -> list[str]:
    """The lines of a script that are not comments."""
    return [
        ln
        for ln in read(SCRIPTS_DIR / script).splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]


def refusal_tokens() -> dict[str, set[str]]:
    """Every token each script refuses with: ``refuse <token>`` and ``printf 'REFUSE <token>``."""
    pattern = re.compile(
        r"\brefuse ([a-z]+(?:_[a-z]+)+)\b|printf 'REFUSE ([a-z]+(?:_[a-z]+)+)"
    )
    found = {}
    for name in CODE_FILES:
        tokens = set()
        for line in code_lines(name):
            for m in pattern.finditer(line):
                tokens.add(m.group(1) or m.group(2))
        found[name] = tokens
    return found


def all_refusal_tokens() -> set[str]:
    return set().union(*refusal_tokens().values())


def check_why_tokens() -> list[str]:
    """The ``why=`` values of ``record.sh check``, read from its header."""
    found = re.search(r"RECORD refuse why=<([a-z_|]+)>", header_text("record.sh"))
    assert found
    return found.group(1).split("|")


def dispatcher_arms() -> set[tuple[str, str]]:
    arms = set()
    for name in SCRIPTS:
        text = read(SCRIPTS_DIR / name)
        body = text[text.index("\ndispatch() {") :]
        for sub in re.findall(r"^\s+([a-z]+)\) cmd_\1 ", body, re.M):
            arms.add((name.removesuffix(".sh"), sub))
    return arms


def commands_of_text() -> list[tuple[str, str, str]]:
    """``(file, script, span)`` for every command line of the text.

    A command line is a backtick span that starts ``scripts/<script>.sh <sub>``. Every
    mention of that form in the text must be the start of such a span, so a command
    line cannot hide inside a sentence. A fenced block is skipped: the HANDOFF block of
    ``refs/run.md`` is kept word for word and is run by its own test.
    """
    found = []
    for path in text_files():
        text = without_fences(read(path))
        loose = [m.start() for m in COMMAND.finditer(text)]
        starts = [
            m.start(1)
            for m in re.finditer(
                r"`(scripts/(?:promote|file-tests|record)\.sh \w+[^`\n]*)`", text
            )
        ]
        assert loose == starts, rel(path)
        for span in spans(text):
            if COMMAND.match(span):
                found.append((rel(path), COMMAND.match(span).group(1), span))
    return found


# ---------------------------------------------------------------------------
# Structure
# ---------------------------------------------------------------------------


def test_frontmatter_has_name_description_and_tools_and_no_model() -> None:
    text = read(SKILL_MD)
    front = frontmatter(text)
    # The colon form is the repo convention (24 of 26 protocol skills) and is exactly what the
    # command's activation line asks for; the folder name stays hyphenated.
    assert front["name"] == "sc:release-testing-protocol"
    assert front["name"].endswith("-protocol")
    assert front["description"].strip('"')
    assert front["allowed-tools"]
    assert "model" not in front
    assert not re.search(r"^model:", text, re.M)
    for heading in ("## Will Do", "## Will Not Do", "## Error handling", "## Waves"):
        assert re.search(rf"^{re.escape(heading)}$", text, re.M), heading


# The release-testing and release-prep tests must not hold a size or file-count ceiling
# on a skill, a command or a reference page: the developer guide gives typical sizes as
# guidance only, and no test checks them (issue 1379).
SIZE_CEILING_TEST_FILES = (
    "tests/skills/test_release_prep_protocol.py",
    "tests/skills/test_release_testing_protocol.py",
    "tests/skills/test_release_testing_templates.py",
    "tests/commands/test_release_prep_command.py",
    "tests/commands/test_release_testing_command.py",
)


def _calls_method(node: ast.AST, method: str) -> bool:
    return any(
        isinstance(n, ast.Call)
        and isinstance(n.func, ast.Attribute)
        and n.func.attr == method
        for n in ast.walk(node)
    )


def _is_call_of(node: ast.AST, name: str) -> bool:
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == name
    )


def size_ceiling_offenders(source: str, name: str) -> list[str]:
    """Where the source holds a line ceiling, a file-count check or a `*_CAP` number."""
    tree = ast.parse(source)
    found: list[str] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Compare):
            continue
        left, op, right = node.left, node.ops[0], node.comparators[0]
        if (
            _is_call_of(left, "len")
            and left.args
            and _calls_method(left.args[0], "splitlines")
            and isinstance(op, (ast.Lt, ast.LtE))
        ):
            found.append(f"{name}:{node.lineno} line ceiling")
        if (
            _is_call_of(left, "sorted")
            and _calls_method(left, "rglob")
            and isinstance(op, ast.Eq)
            and isinstance(right, ast.List)
        ):
            found.append(f"{name}:{node.lineno} file-count check")
    for node in tree.body:
        if isinstance(node, ast.Assign):
            targets = node.targets
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            targets = [node.target]
        else:
            continue
        if isinstance(node.value, ast.Constant) and isinstance(node.value.value, int):
            found += [
                f"{name}:{node.lineno} {target.id}"
                for target in targets
                if isinstance(target, ast.Name) and target.id.endswith("_CAP")
            ]
    return found


def test_release_and_prep_tests_assert_no_size_ceiling() -> None:
    offenders: list[str] = []
    for name in SIZE_CEILING_TEST_FILES:
        source = (REPO_ROOT / name).read_text(encoding="utf-8")
        offenders += size_ceiling_offenders(source, name)
    assert offenders == [], "size or file-count ceiling at: " + ", ".join(offenders)


def test_size_ceiling_detector_flags_each_shape_and_only_those() -> None:
    flagged = (
        "assert len(text.splitlines()) <= 80",
        "assert sorted(p.name for p in FOLDER.rglob('*')) == ['SKILL.md']",
        "SKILL_CAP = 110",
        "SKILL_CAP: int = 110",
    )
    for source in flagged:
        assert len(size_ceiling_offenders(source, "x")) == 1, source
    behavior = "\n".join(
        (
            "assert len(headings) == 11",
            "assert len(text.splitlines()) == 3",
            "assert len(medium[0]) < 430",
            "assert sorted(names) == []",
            "PASS_LIMIT = 3",
            "LABEL: str = 'x'",
            "SKILL_CAP: int",
        )
    )
    assert size_ceiling_offenders(behavior, "x") == []


def test_no_src_superclaude_path_in_any_file_of_the_skill() -> None:
    for path in skill_files():
        text = read(path)
        if path.parent.name == "scripts":
            text = text.replace(ALLOWED_SRC_PATH, "")
        assert "src/superclaude" not in text, rel(path)


# The helpers more than one script uses, which live in common.sh and nowhere else.
SHARED_HELPERS = (
    "usage_error",
    "refuse",
    "origin_repo",
    "need_set",
    "parse_flags",
    "clip",
    "make_work",
    "catalogue_rows",
    "find_candidates",
    "read_subs",
    "found_number",
    "expand_rows",
    "human_rows",
    "neutral",
    "load_steps",
    "step_entries",
    "criteria_text",
    "lookup_login",
    "append_row",
)
# A definition starts at column 0: the indented override of ``refuse`` inside ``cmd_check``
# of record.sh is a redefinition at run time, not a second copy of the helper.
FUNCTION_AT_COLUMN_0 = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\(\) \{", re.M)


def functions_at_column_0(text: str) -> list[str]:
    return FUNCTION_AT_COLUMN_0.findall(text)


def helpers_defined_twice(texts: dict[str, str]) -> dict[str, list[str]]:
    """``{function: [files]}`` for each function defined at column 0 in two files or more.

    ``dispatch`` and the ``cmd_*`` functions belong to their own script by design: two
    scripts may each have a ``cmd_check``, because each is the code of its own subcommand.
    """
    owners: dict[str, list[str]] = {}
    for name, text in texts.items():
        for func in functions_at_column_0(text):
            if name in SCRIPTS and (func == "dispatch" or func.startswith("cmd_")):
                continue
            owners.setdefault(func, []).append(name)
    return {f: sorted(n) for f, n in owners.items() if len(n) > 1}


def test_no_helper_is_defined_in_two_scripts() -> None:
    texts = {name: read(SCRIPTS_DIR / name) for name in CODE_FILES}
    shared = set(functions_at_column_0(texts["common.sh"]))
    assert set(SHARED_HELPERS) <= shared, sorted(set(SHARED_HELPERS) - shared)
    assert helpers_defined_twice(texts) == {}
    for script in SCRIPTS:
        assert shared.isdisjoint(functions_at_column_0(texts[script])), script
    # The detector is not empty: refuse pasted back into promote.sh is found.
    pasted = {**texts, "promote.sh": texts["promote.sh"] + "\nrefuse() {\n    :\n}\n"}
    assert helpers_defined_twice(pasted) == {"refuse": ["common.sh", "promote.sh"]}
    # The override inside cmd_check is indented, so it is not a definition at column 0.
    assert re.search(r"^ +refuse\(\) \{", texts["record.sh"], re.M)
    assert "refuse" not in functions_at_column_0(texts["record.sh"])


def test_each_script_sources_the_library_from_its_own_folder_and_sets_its_usage() -> (
    None
):
    for name in SCRIPTS:
        text = read(SCRIPTS_DIR / name)
        assert 'SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)' in text, name
        assert '. "$SELF_DIR/common.sh"' in text, name
        assert re.search(r"^USAGE_LINES=\(", text, re.M), name
    # record.sh needs no other script: it does not source file-tests.sh any more.
    assert "file-tests.sh" not in "\n".join(code_lines("record.sh"))
    assert "stay one file each" not in read(SCRIPTS_DIR / "file-tests.sh")


WRITE_CALL = re.compile(
    r"\bgh (?:issue (?:create|comment|close|edit|reopen)|pr (?:create|merge|close|edit|comment|review)"
    r"|label (?:create|edit|delete)|release|repo (?:create|edit|delete))\b"
    r"|\bgh api\b.*(?:-X|--method|--input|--field|--raw-field)\b"
    r"|\bgit (?:push|commit|add|merge|stash|update-ref|reset|checkout|worktree (?:add|remove)|branch -[dD])\b"
)


def test_a_library_is_sourced_has_no_dispatcher_and_writes_nothing() -> None:
    assert LIBRARIES == ("common.sh",)
    for name in LIBRARIES:
        text = read(SCRIPTS_DIR / name)
        assert "src/superclaude" not in text.replace(ALLOWED_SRC_PATH, ""), name
        assert EM_DASH not in text and EN_DASH not in text, name
        assert "branch-roles" not in text, name
        assert "\ndispatch() {" not in text, name
        code = "\n".join(code_lines(name))
        assert WRITE_CALL.findall(code) == [], name
    assert WRITE_CALL.search("gh issue create --repo x")  # the rule is not empty


def test_installed_path_is_named_before_the_project_copy() -> None:
    text = read(SKILL_MD)
    installed = text.index("~/.claude/skills/sc-release-testing-protocol/")
    project = re.search(r"(?<!~/)\.claude/skills/sc-release-testing-protocol/", text)
    assert project and installed < project.start()


def test_files_table_names_every_file_and_every_named_path_exists() -> None:
    rows = table_rows(read(SKILL_MD), "Files of this skill")
    named = {re.sub(r"^`|`$", "", row[0]) for row in rows}
    on_disk = {rel(p) for p in skill_files()} - {"SKILL.md"}
    assert sorted(named - on_disk) == []
    assert sorted(on_disk - named) == []
    assert "refs/run.md" in named


def test_every_path_named_in_running_text_is_a_file_of_the_skill() -> None:
    on_disk = {rel(p) for p in skill_files()}
    for path in text_files():
        running = set(
            re.findall(r"(?:refs|templates|scripts)/[A-Za-z0-9_.-]+\.\w+", read(path))
        )
        assert sorted(running - on_disk) == [], rel(path)


def expand_ids(cell: str) -> set[str]:
    """``G01 to G18, C1, U1 to U3`` as the set of ids it lists."""
    ids = set()
    for part in re.split(r",\s*", cell):
        m = re.fullmatch(r"([A-Z])(\d+) to \1(\d+)", part.strip())
        if m:
            width = len(m.group(2))
            letter = m.group(1)
            ids |= {
                f"{letter}{n:0{width}d}"
                for n in range(int(m.group(2)), int(m.group(3)) + 1)
            }
        else:
            ids.add(part.strip())
    return ids


def test_every_row_id_named_exists_in_the_catalogue() -> None:
    ids = catalogue_ids()
    assert {"G01", "C1", "R1", "A6"} <= ids
    pattern = re.compile(r"\b(?:G\d{2}C?|[CBUAPR]\d)\b")
    named = set()
    for path in text_files():
        named |= set(pattern.findall(read(path)))
    assert named, "the skill text names no row id"
    assert sorted(named - ids) == []
    # The files table lists the rows of the catalogue completely.
    row = next(
        r
        for r in table_rows(read(SKILL_MD), "Files of this skill")
        if "catalogue" in r[0]
    )
    listed = re.search(r"\(ids ([^)]*)\)", row[1])
    assert listed
    assert expand_ids(listed.group(1)) == ids


def test_no_file_of_the_skill_types_a_branch_name() -> None:
    # The names are joined from parts so that this file types none of them either.
    names = "|".join(("integr" + "ation", "mas" + "ter", "ma" + "in"))
    for path in skill_files():
        assert re.findall(rf"\b(?:{names})\b", read(path)) == [], rel(path)


def test_no_dash_characters_and_no_bypass_flag_in_the_text_or_this_test() -> None:
    flags = ["--" + word for word in ("admin", "squash", "rebase", "auto")]
    flags.append("--delete" + "-branch")
    for path in [*text_files(), Path(__file__)]:
        text = read(path)
        assert EM_DASH not in text and EN_DASH not in text, path.name
        for flag in flags:
            assert not re.search(rf"{re.escape(flag)}(?![\w-])", text), (
                path.name,
                flag,
            )


def test_stop_codes_are_exactly_the_three_of_wave_0() -> None:
    text = read(SKILL_MD)
    assert set(re.findall(r"E-[A-Z]+(?:-[A-Z]+)*", text)) == STOP_CODES
    for path in text_files():
        assert set(re.findall(r"E-[A-Z]+(?:-[A-Z]+)*", read(path))) <= STOP_CODES


def test_the_result_block_is_the_template_and_its_last_key_is_next() -> None:
    text = read(SKILL_MD)
    assert "`templates/result.md`" in text
    assert "`next` is the last" in text
    keys = re.findall(r"^([a-z_]+): \{\{", read(RESULT_TEMPLATE), re.M)
    assert keys[-1] == "next"
    # The keys the text names are keys of the template.
    for key in ("status", "record_check", "next", "stop"):
        assert key in keys
        assert f"`{key}`" in text
    assert "/sc:release X.Y.Z" in text and "`RECORD ok`" in text


# ---------------------------------------------------------------------------
# The identity file is read in Wave 0 of SKILL.md only
# ---------------------------------------------------------------------------


def test_only_skill_md_wave_0_reads_the_identity_file_and_no_script_does() -> None:
    text = read(SKILL_MD)
    line = "git config -f .github/branch-roles.conf --get roles.<role>"
    assert text.count(line) == 1
    assert text.count("branch-roles") == 1 and text.count("git config") == 1
    wave0 = text[text.index("**Wave 0") : text.index("**Wave 1")]
    assert line in wave0
    for role in ("development", "staging", "release"):
        assert f"`{role}`" in wave0
        assert f"--{role} <role value>" in text
    assert "`E-NO-ROLE`" in wave0
    for path in skill_files():
        if path == SKILL_MD:
            continue
        body = read(path)
        assert "branch-roles" not in body, rel(path)
        assert "git config" not in body, rel(path)


# ---------------------------------------------------------------------------
# The command lines of the text are run through the real scripts
# ---------------------------------------------------------------------------


needs_tools = pytest.mark.skipif(
    GIT is None or BASH is None or JQ is None,
    reason="git, bash and jq are all needed to run the scripts",
)


def command_forms(span: str) -> tuple[str, str, list[str], list[str]]:
    """``(script, sub, minimal, expanded)``: the words after the subcommand.

    ``[...]`` groups are removed in the minimal form and kept in the expanded one;
    ``A|B`` takes the first alternative; ``ROLES`` stays a word for the caller.
    """
    m = re.match(r"scripts/(promote|file-tests|record)\.sh (\w+)\s*(.*)$", span)
    assert m, span
    rest = m.group(3)
    minimal = re.sub(r"\[[^\]]*\]", " ", rest).split()
    expanded = rest.replace("[", " ").replace("]", " ").split()
    return m.group(1), m.group(2), minimal, expanded


def placeholder_values(repo: ScratchRepo, tmp_path: Path) -> dict[str, str]:
    fixture = tmp_path / "fixture.txt"
    fixture.write_text("RESULT G01 " + repo.x + " PASS\n", encoding="utf-8")
    return {
        "<C>": repo.x,
        "<X>": repo.x,
        "<sha>": repo.x,
        "<40-hex>": repo.x,
        "<P>": "7",
        "<n>": "7",
        "<file>": str(fixture),
        "<id>": "G01",
        "<url>": f"https://github.com/{REPO_SLUG}/issues/7",
        "<staging>": repo.roles.staging,
        "<R>": REPO_SLUG,
    }


def concrete(words: list[str], repo: ScratchRepo, values: dict[str, str]) -> list[str]:
    args: list[str] = []
    for word in words:
        if word == "ROLES":
            args += repo.roles.args()
            continue
        if "|" in word and "<" not in word:
            word = word.split("|")[0]
        for ph in re.findall(r"<[^>]*>", word):
            assert ph in PLACEHOLDERS, f"placeholder {ph} is not in the allowed list"
            word = word.replace(ph, values[ph])
        args.append(word)
    return args


def test_the_text_has_command_lines_and_uses_only_the_allowed_placeholders() -> None:
    commands = commands_of_text()
    assert len(commands) >= 10
    for name, _, span in commands:
        for ph in re.findall(r"<[^>]*>", span):
            assert ph in PLACEHOLDERS, (name, span, ph)
        _, sub, minimal, _ = command_forms(span)
        if span.startswith("scripts/record.sh check"):
            assert "--staging" in span and "--development" not in span
        else:
            assert "ROLES" in minimal, span


@needs_tools
def test_every_command_line_of_the_text_is_accepted_by_its_script(
    tmp_path: Path,
) -> None:
    """The script's own ``parse_flags`` and ``need_set`` are the oracle: a flag the
    script does not take, or one it needs and the line lacks, is a usage exit (2)."""
    repo = ScratchRepo(tmp_path, random_roles())
    repo.gh.fail_all()
    values = placeholder_values(repo, tmp_path)
    failures = []
    ran = 0
    for name, _, span in commands_of_text():
        script, sub, minimal, expanded = command_forms(span)
        for words in (minimal, expanded):
            args = concrete(words, repo, values)
            result = repo.run(SCRIPTS_DIR / f"{script}.sh", sub, *args)
            ran += 1
            if result.code == 2:
                failures.append(f"{name}: {span} -> {args}\n{result.stderr}")
    assert ran >= 20
    assert failures == [], "\n".join(failures)


@needs_tools
def test_the_oracle_does_reject_a_missing_flag_and_an_unknown_flag(
    tmp_path: Path,
) -> None:
    repo = ScratchRepo(tmp_path, random_roles())
    repo.gh.fail_all()
    rows = repo.run(
        SCRIPTS_DIR / "file-tests.sh", "rows", "--commit", repo.x, *repo.roles.args()
    )
    assert rows.code == 2 and "--parent" in rows.stderr
    unknown = repo.run(
        SCRIPTS_DIR / "promote.sh",
        "check",
        "--commit",
        repo.x,
        "--parent",
        "7",
        *repo.roles.args(),
    )
    assert unknown.code == 2


def test_the_subcommands_the_text_names_are_the_arms_of_the_three_dispatchers() -> None:
    named = {(script, span.split()[1]) for _, script, span in commands_of_text()}
    arms = dispatcher_arms()
    assert len(arms) == 10
    assert named == arms


# ---------------------------------------------------------------------------
# Tokens: read from the code of the scripts
# ---------------------------------------------------------------------------


def test_every_refusal_token_the_text_names_is_one_the_scripts_refuse_with() -> None:
    known = all_refusal_tokens() | set(check_why_tokens())
    result_keys = set(re.findall(r"^([a-z_]+): \{\{", read(RESULT_TEMPLATE), re.M))
    # `not_run` is a value of the `record_check` key of the result block, not a refusal.
    # The `terminal_*` words are the statuses of the pr-submit result block that row R1
    # reads: they come from its own model, not from this skill.
    statuses = set(re.findall(r'"(terminal_[a-z_]+)"', read(PR_SUBMIT_MODELS)))
    assert {"terminal_clean", "terminal_halted", "terminal_failed"} <= statuses
    allowed = known | result_keys | statuses | {"not_run"}
    for path in text_files():
        for span in spans(read(path)):
            if re.fullmatch(r"[a-z]+(?:_[a-z]+)+", span):
                assert span in allowed, (rel(path), span)


def test_every_refusal_token_of_the_scripts_is_named_in_the_text() -> None:
    exact = set()
    words = set()
    for path in text_files():
        for span in spans(read(path)):
            exact.add(span)
            words |= set(re.findall(r"[a-z]+(?:_[a-z]+)+", span))
    why = set(check_why_tokens())
    tokens = all_refusal_tokens()
    assert why == {"none", "head_moved", "not_go", "unreadable"}
    assert not tokens & why
    assert sorted(tokens - words) == []
    assert why <= exact
    for name, own in refusal_tokens().items():
        assert own, name


def test_the_six_refusals_of_check_are_in_promote_md_in_the_header_order() -> None:
    found = re.search(
        r"Tokens\s*:\s*(.*?)\s*\(the six lines of check, in that order\)",
        header_text("promote.sh"),
    )
    assert found
    order = found.group(1).split()
    assert len(order) == 6
    rows = table_rows(read(PROMOTE_MD), "The six refusals of `check`")
    assert [re.sub(r"`", "", r[0]) for r in rows] == order


def test_every_version_not_ready_refusal_names_the_prep_command() -> None:
    lines = [ln for ln in code_lines("promote.sh") if "refuse version_not_ready" in ln]
    assert len(lines) >= 4
    for line in lines:
        assert "/sc:release-prep" in line, line
    meaning = dict(
        (re.sub(r"`", "", r[0]), r[1])
        for r in table_rows(read(PROMOTE_MD), "The six refusals of `check`")
    )
    assert "/sc:release-prep" in meaning["version_not_ready"]


def test_the_run_reactions_name_tokens_the_run_code_refuses_with() -> None:
    run_code = "\n".join(code_lines("promote.sh"))
    for token in ("checks_not_green", "pr_head_moved", "tree_differs"):
        assert f"refuse {token}" in run_code
    rows = table_rows(read(PROMOTE_MD), "Reactions of `run` and `merge`")
    assert {r[0] for r in rows} == {
        "`REFUSE checks_not_green`",
        "`REFUSE pr_head_moved`",
        "`REFUSE tree_differs`",
    }
    tree = next(r for r in rows if "tree_differs" in r[0])
    assert "do not release; the owner decides" in tree[1].lower()
    assert "do not release it; the owner decides" in "\n".join(code_lines("promote.sh"))


# ---------------------------------------------------------------------------
# Output-line words: read from the code of the scripts
# ---------------------------------------------------------------------------


def printed_in_code(*words: str) -> bool:
    """True when a code line of a script starts a quoted string with these words."""
    phrase = re.escape(" ".join(words))
    pattern = re.compile(rf"""['"]{phrase}(?:[ '"\\]|$)""")
    return any(pattern.search(line) for name in CODE_FILES for line in code_lines(name))


def line_words(text: str) -> list[tuple[str, ...]]:
    """The leading words of every backticked line of the text that is a script line."""
    found = []
    for span in spans(text):
        words = span.split()
        if not words or not re.fullmatch(r"[A-Z][A-Z_]{3,}", words[0]):
            continue
        if words[0] in NOT_OUTPUT:
            continue
        if words[0] == "REFUSE":
            found.append(("REFUSE",))
            if len(words) > 1 and re.fullmatch(r"[a-z]+(?:_[a-z]+)+", words[1]):
                assert words[1] in all_refusal_tokens(), span
            continue
        if len(words) > 1 and re.fullmatch(r"[a-z_]+", words[1]):
            found.append((words[0], words[1]))
        else:
            found.append((words[0],))
    return found


def test_every_line_word_the_text_keys_a_reaction_by_is_a_word_a_script_prints() -> (
    None
):
    seen = set()
    for path in text_files():
        for words in line_words(read(path)):
            seen.add(words)
            assert printed_in_code(*words), (rel(path), words)
    # The reactions of the two files that exist now are all there (the gate is not empty).
    expected = {
        ("ASSIGNEES", "confirmed"),
        ("TEAM", "ok"),
        ("TEAM", "missing"),
        ("TEAM", "invalid"),
        ("COLLAB",),
        ("ASSIGN",),
        ("NEXT", "open_pr"),
        ("WAITING", "needs_approval"),
        ("UNSET",),
        ("PARENT",),
        ("PROMOTED",),
        ("ROWS",),
        ("ESCALATE",),
        ("VERDICT",),
        ("POSTED", "record"),
        ("RECORD", "ok"),
        ("RECORD", "refuse"),
        ("REFUSE",),
    }
    assert expected <= seen, sorted(expected - seen)


def test_the_bare_lower_case_lines_are_in_the_code_of_the_scripts() -> None:
    text = "\n".join(read(p) for p in text_files())
    assert "`orphan`" in text and "`already_final record`" in text
    assert printed_in_code("orphan")
    assert printed_in_code("already_final", "record")
    # refs/run.md keys reactions by these bare lines.
    run = read(RUN_MD)
    for words in (
        ("never_waived",),
        ("not_waived",),
        ("already_final", "merge"),
    ):
        assert f"`{' '.join(words)} " in run, words
        assert printed_in_code(*words), words


def test_the_few_line_forms_the_text_spells_out_match_the_scripts() -> None:
    tests_sh = "\n".join(code_lines("file-tests.sh"))
    promote_sh = read(SCRIPTS_DIR / "promote.sh")
    record_sh = "\n".join(code_lines("record.sh"))
    # PARENT <P> X=<X> state=new|open, and the refusal that names P and X.
    assert "printf 'PARENT %s X=%s state=open" in tests_sh
    assert "printf 'PARENT %s X=%s state=new" in tests_sh
    assert "printf 'REFUSE candidate_open P=%s X=%s" in tests_sh
    # ROWS keeps the two counts the reaction names.
    assert "printf 'ROWS filed=%s exists=%s orphan=%s unset=%s" in tests_sh
    # The sha ends the POSTED record line; the other line names it commit=.
    posted = next(ln for ln in record_sh.splitlines() if "printf 'POSTED record" in ln)
    assert posted.rstrip().endswith('"$HEAD_SHA"')
    already = next(
        ln for ln in record_sh.splitlines() if "printf 'already_final record" in ln
    )
    assert " commit=%s" in already
    # RECORD ok names version=, RECORD refuse names why=.
    assert any(
        "printf 'RECORD ok" in ln and "version=%s" in ln
        for ln in record_sh.splitlines()
    )
    assert any("printf 'RECORD refuse why=" in ln for ln in record_sh.splitlines())
    # NEXT open_pr is followed directly by the pr-submit line, which carries --worktree.
    assert re.search(
        r"printf 'NEXT open_pr\\n'\s*\n\s*printf '/sc:pr-submit[^\n]*--worktree %s",
        promote_sh,
    )
    assert "printf 'cd %s" not in promote_sh
    # An ASSIGN line for the parent can say none, and a human row says none too.
    assert "ASSIGN parent none" in tests_sh and "ASSIGN \\($r.id) none" in tests_sh
    # The TEAM lines.
    for word in ("ok", "missing", "invalid"):
        assert f"printf 'TEAM {word} " in tests_sh


def printing_lines(words: tuple[str, ...]) -> list[str]:
    """``script:line`` of every code line that starts a quoted string with these words.

    A string may carry the ``REFUSE `` prefix before the words (``REFUSE candidate_open P=...``).
    """
    phrase = re.escape(" ".join(words))
    pattern = re.compile(rf"""['"](?:REFUSE )?{phrase}(?:[ '"\\]|$)""")
    hits = []
    for name in CODE_FILES:
        for number, line in enumerate(read(SCRIPTS_DIR / name).splitlines(), 1):
            if not line.lstrip().startswith("#") and pattern.search(line):
                hits.append(f"{name}:{number}")
    return hits


def reaction_keys(key_cell: str, do_cell: str) -> list[tuple[str, ...]]:
    """The line words a reaction row is keyed by: its first cell and each "On <line>" of its second."""
    keys = []
    for span in [*spans(key_cell), *re.findall(r"\bOn `([^`]+)`", do_cell)]:
        words = []
        for word in span.split():
            if "<" in word or "=" in word:
                break
            words.append(word)
        if words:
            keys.append(tuple(words))
    return keys


def test_a_reaction_to_a_line_more_than_one_script_prints_is_true_for_each_printer() -> (
    None
):
    # The phrase "without `--commit`" is the wrong generic rule: `rows` needs `--commit`.
    for path in text_files():
        assert "without `--commit`" not in read(path), rel(path)
    tables = (
        (SKILL_MD, "Reactions to a script line"),
        (PROMOTE_MD, "Reactions of `run` and `merge`"),
        (RUN_MD, "Reactions of waves 2 to 4"),
    )
    shared = {}
    for path, heading in tables:
        for row in table_rows(read(path), heading):
            do_cell = " ".join(row[1:])
            for words in reaction_keys(row[0], do_cell):
                printers = printing_lines(words)
                if len(printers) > 1:
                    shared[words] = printers
                    assert "rerun without" not in do_cell.lower(), (
                        rel(path),
                        words,
                        printers,
                    )
    # The gate is not empty: the refusal of an open parent printed by `open` and by `rows`.
    assert len(shared[("candidate_open",)]) == 2, shared
    assert {p.split(":")[0] for p in shared[("candidate_open",)]} == {"file-tests.sh"}
    assert ("REFUSE",) in shared


def test_the_build_line_holds_the_two_numbers_of_the_text() -> None:
    build = next(
        ln for ln in code_lines("record.sh") if ln.startswith('"BUILD parent=')
    )
    found = re.search(r"passes=\\\(\.passes\) of (\d) fix_cycles=.* of (\d)\"", build)
    assert found, build
    passes, cycles = found.group(1), found.group(2)
    text = read(SKILL_MD)
    assert f"at most {cycles} fix cycles ({passes} passes)" in text
    assert f"(at most {cycles} cycles)" in text


# ---------------------------------------------------------------------------
# The three read-only claims, and the style of the text
# ---------------------------------------------------------------------------


def test_the_read_only_claims_are_worded_as_the_script_headers_word_them() -> None:
    text = " ".join(read(SKILL_MD).split())
    for script, phrase in READ_ONLY.items():
        assert phrase in header_text(script), (script, phrase)
        assert phrase in text, (script, phrase)


def test_the_exit_codes_of_build_are_worded_as_its_header_words_them() -> None:
    assert EXIT_CODES in header_text("record.sh")
    skill = " ".join(read(SKILL_MD).split())
    assert f"`scripts/record.sh build ROLES` ({EXIT_CODES}:" in skill
    # The three codes are the three the script exits with after the report.
    script = read(SCRIPTS_DIR / "record.sh")
    build = script[script.index("\ncmd_build() {") :].split("\n}\n", 1)[0]
    assert {"rc=10", "rc=0", "rc=11"} <= set(re.findall(r"rc=\d+", build))


def test_no_third_person_verb_describes_a_script_outside_the_read_only_claims() -> None:
    for path in text_files():
        text = without_fences(read(path))
        for phrase in READ_ONLY.values():
            text = text.replace(phrase, "")
        assert BANNED_VERBS.findall(text) == [], rel(path)


def test_no_number_but_a_wave_number_or_a_cap_and_no_minutes_figure() -> None:
    for path in text_files():
        text = without_fences(read(path))
        text = text.replace(EXIT_CODES, "").replace(NOT_RUN_MARKER, "")
        text = re.sub(r"<[^>]*>", "", text)  # <40-hex>, <sha7>
        text = re.sub(r"\b[A-Z]\d{1,2}C?\b", "", text)  # row ids
        assert re.findall(r"\d+", text) and all(
            len(n) == 1 and n in "01234" for n in re.findall(r"\d+", text)
        ), (rel(path), sorted(set(re.findall(r"\d+", text))))
        assert "minute" not in text.lower(), rel(path)


def test_every_gh_command_names_the_origin_repo_or_is_exempt() -> None:
    seen = 0
    for path in text_files():
        for cmd in (s for s in spans(read(path)) if s.startswith("gh ")):
            seen += 1
            # "gh api" alone names the tool in a sentence about the form of its path.
            if cmd == "gh api" or cmd.startswith(("gh auth status", "gh repo set-")):
                continue
            # The Coder pin line is shown to the owner and never run: it names the Coder
            # repository, which is not `origin`.
            if cmd.startswith("gh workflow run "):
                assert "--repo <coder-repo>" in cmd, (rel(path), cmd)
                continue
            ok = "--repo <R>" in cmd or re.match(r"gh api (user|repos/<R>/)", cmd)
            assert ok, (rel(path), cmd)
    assert seen >= 4


def test_the_drop_commands_list_only_open_sub_issues() -> None:
    text = read(PROMOTE_MD)
    assert 'select(.state == "open")' in text
    for command in (
        "gh pr close",
        "git push origin --delete promote-<sha7>",
        "gh api repos/<R>/issues/<P>/sub_issues",
        'gh issue close <n> --repo <R> --reason "not planned"',
        'gh issue close <P> --repo <R> --reason "not planned"',
    ):
        assert command in text, command


# ---------------------------------------------------------------------------
# The key words of every line form of the text are the key words of the script
# ---------------------------------------------------------------------------

SKIP_LEAD = ("gh ", "coder ", "/sc:", "git ", "scripts/", "WAIVE")


def printing_code(words: tuple[str, ...]) -> list[str]:
    """The code lines of the scripts that start a quoted string with these words."""
    phrase = re.escape(" ".join(words))
    pattern = re.compile(rf"""['"](?:REFUSE )?{phrase}(?:[ '"\\:]|$)""")
    return [
        line for name in CODE_FILES for line in code_lines(name) if pattern.search(line)
    ]


def line_form_spans() -> list[tuple[str, str, tuple[str, ...], list[str]]]:
    """``(file, span, lead words, keys)`` of every backticked line form that holds ``key=``.

    The lead words are the words before the first placeholder or ``key=`` word, so
    ``RECORD ok commit=<sha> version=X.Y.Z parent=<n>`` has the lead ``RECORD ok`` and
    the keys ``commit``, ``version`` and ``parent``.
    """
    found = []
    for path in text_files():
        for span in spans(read(path)):
            if span.startswith(SKIP_LEAD):
                continue
            lead = []
            for word in span.split():
                if "<" in word or "=" in word:
                    break
                lead.append(word)
            keys = re.findall(r"(?<![\w-])([A-Za-z_]+)=", span)
            if lead and keys:
                found.append((rel(path), span, tuple(lead), keys))
    return found


def test_every_key_word_of_a_line_form_in_the_text_is_a_key_of_the_script_line() -> (
    None
):
    forms = line_form_spans()
    leads = {lead for _, _, lead, _ in forms}
    # The gate is not empty: the forms of the three scripts are all in the text.
    assert {
        ("PARENT",),
        ("candidate_open",),
        ("RECORD", "refuse"),
        ("MERGED",),
        ("already_final", "merge"),
    } <= leads, sorted(leads)
    for name, span, lead, keys in forms:
        printed = "\n".join(printing_code(lead))
        assert printed, (name, span, "no script line starts with these words")
        for key in keys:
            assert f"{key}=" in printed, (name, span, key)


def test_a_bare_key_word_in_the_text_is_a_key_of_some_script_line() -> None:
    everything = "\n".join("\n".join(code_lines(name)) for name in CODE_FILES)
    seen = set()
    for path in text_files():
        for span in spans(read(path)):
            if re.fullmatch(r"[a-z_]+=", span):
                seen.add(span)
                assert span in everything, (rel(path), span)
    assert {"commit=", "version=", "why="} <= seen, sorted(seen)


def test_the_changed_key_word_would_fail_the_comparison() -> None:
    """The comparison is not vacuous: a key the script line lacks is found missing."""
    printed = "\n".join(printing_code(("RECORD", "ok")))
    assert "commit=" in printed and "version=" in printed and "parent=" in printed
    assert "sha=" not in printed and "ver=" not in printed


# ---------------------------------------------------------------------------
# refs/run.md: the evidence refusals, the HANDOFF block, the carried SKILL.md items
# ---------------------------------------------------------------------------


def test_the_evidence_refusals_of_run_md_are_the_refusals_of_record_result() -> None:
    own = {
        token
        for token in refusal_tokens()["record.sh"]
        if re.search(rf"\brefuse {token}\b", "\n".join(code_lines("record.sh")))
    }
    for token in ("bad_form", "safety_floor", "stale_head", "pass_cap"):
        assert token in own
        for other in ("promote.sh", "file-tests.sh"):
            assert token not in refusal_tokens()[other], (token, other)
        assert f"`REFUSE {token}`" in read(RUN_MD), token


def handoff_block() -> str:
    text = read(RUN_MD)
    start = text.index("## HANDOFF to release")
    block = re.search(r"^```\n(.*?)^```", text[start:], flags=re.M | re.S)
    assert block
    return block.group(1)


def test_the_handoff_block_is_kept_word_for_word_in_run_md() -> None:
    block = handoff_block()
    lines = block.splitlines()
    assert lines[0] == (
        "HANDOFF: release-testing -> release (the release design cites this block)"
    )
    assert [ln[:2] for ln in lines if re.match(r"\d\. ", ln)] == [
        "1.",
        "2.",
        "3.",
        "4.",
        "5.",
    ]
    assert re.search(
        r"Exit 0:\s+RECORD ok commit=<sha> version=X\.Y\.Z parent=<n>", block
    )
    assert re.search(
        r"Exit 1:\s+RECORD refuse why=<none\|head_moved\|not_go\|unreadable>", block
    )
    assert "Merge only the sha you passed as --head." in block
    # The block sits last in the file, so the file ends with its closing fence.
    assert read(RUN_MD).rstrip().endswith("```")


@needs_tools
def test_the_command_line_of_the_handoff_block_is_accepted_by_record_check(
    tmp_path: Path,
) -> None:
    found = re.search(
        r"~/\.claude/skills/sc-release-testing-protocol/scripts/record\.sh check \\\n\s+(--staging .*)",
        handoff_block(),
    )
    assert found
    repo = ScratchRepo(tmp_path, random_roles())
    repo.gh.fail_all()
    values = placeholder_values(repo, tmp_path)
    args = concrete(found.group(1).split(), repo, values)
    assert args[0] == "--staging" and "--repo" in args and "--head" in args
    result = repo.run(SCRIPTS_DIR / "record.sh", "check", *args)
    assert result.code == 1, (result.stdout, result.stderr)
    assert result.stdout.startswith("RECORD refuse why=")


def test_the_carried_items_of_the_task_16_reviews_are_in_the_skill_text() -> None:
    skill = read(SKILL_MD)
    flat = " ".join(skill.split())
    # (1) <sha> of `result --commit` is the live staging head; `check --head` takes the
    # commit that ends the POSTED record line.
    assert (
        "`<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`"
        in flat
    )
    assert "`<40-hex>` is the commit that ends that line" in flat
    # (2) no waiver without the owner's own quoted words.
    will_not = skill[skill.index("## Will Not Do") :]
    assert "waive any row without the owner's own quoted words" in will_not
    # (5) E-GH-AUTH comes before any other `gh` call.
    assert "it runs before any other `gh` call" in flat
    # (6) the follow-up question only on the QUESTION line, go or no-go on every VERDICT.
    rows = {r[0]: r[1] for r in table_rows(skill, "Reactions to a script line")}
    assert "`QUESTION follow_up:`" in rows
    verdict = rows["`VERDICT`"]
    assert "go or no-go" in verdict and "follow-up" not in verdict
    # (7) the parent line of the assignees file names a person.
    assert (
        "a `parent <login>` line that names a person (the parent line is never `-`)"
        in flat
    )
    # (8) the exit codes of build and the flow-back pull request before a drop.
    assert EXIT_CODES in flat
    assert "open the pull request from staging into development" in flat
    # The run and merge commands of refs/promote.md run in the background.
    promote = " ".join(read(PROMOTE_MD).split())
    assert "in the background" in promote and "a rerun is safe" in promote


def test_open_pr_reaction_runs_the_worktree_line_and_reruns_d() -> None:
    """The script prints one pr-submit line with --worktree and no `cd`, and the text matches."""
    script = read(SCRIPTS_DIR / "promote.sh")
    assert "NEXT open_pr" in script and "--worktree %s" in script
    row = next(
        line
        for line in read(SKILL_MD).splitlines()
        if line.startswith("| `NEXT open_pr` |")
    )
    flat = " ".join(row.split())
    assert "`--worktree`" in flat
    assert "as one call" not in flat
    assert "`cd`" not in flat and "cd line" not in flat
    # Under --worktree pr-submit skips graph context and the oversized-PR fallback review.
    assert "graph context" in flat and "fallback review" in flat and "R1" in flat
    # The rerun of (d) comes after the pr-submit line.
    assert flat.index("/sc:pr-submit") < flat.index("run (d) again")


def test_drop_procedure_reads_the_checkout_path_from_the_worktree_value() -> None:
    promote = " ".join(read(PROMOTE_MD).split())
    assert "git worktree remove <tmp-folder>" in promote
    assert "the `--worktree` value of the `NEXT open_pr` line" in promote
    assert "the `cd` line" not in promote


def test_run_text_states_the_trust_model_of_step_files() -> None:
    """A step file's commands run with the session's own access: say so, and say what to do."""
    run = " ".join(read(RUN_MD).split())
    assert "it is not a sandbox" in run
    assert "already in the development history" in run
    assert "Read each command before you run it" in run
    # The development-history claim is true only while promote.sh refuses other commits.
    assert "not_on_development" in read(SCRIPTS_DIR / "promote.sh")

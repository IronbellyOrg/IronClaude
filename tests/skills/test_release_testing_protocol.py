"""Tests for the text of the sc-release-testing-protocol skill (SKILL.md and its refs).

The tests take every fact of the text from the scripts (command lines, subcommands,
refusal tokens, line words, limits), and nothing is a hand-written phrase ledger:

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
* the text states no limit of its own: a number it gives is read back from the script.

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
FIX_MD = SKILL_DIR / "refs" / "fix.md"
RESULT_MD = SKILL_DIR / "refs" / "result.md"
HELPERS_MD = SKILL_DIR / "refs" / "helpers.md"
RECORD_MD = SKILL_DIR / "refs" / "record.md"
COMMAND_MD = REPO_ROOT / "src" / "superclaude" / "commands" / "release-testing.md"
CATALOGUE = SKILL_DIR / "templates" / "catalogue.md"
RESULT_TEMPLATE = SKILL_DIR / "templates" / "result.md"
SCRIPTS_DIR = SKILL_DIR / "scripts"
SCRIPTS = ("promote.sh", "file-tests.sh", "record.sh", "build-template.sh")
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
# Backticked all-capital words that are not lines of a script: grades, statuses, the
# words of a result file and of a waiver comment, the role flags.
NOT_OUTPUT = {
    "PASS",
    "FAIL",
    "SKIP",
    "WAIVE",
    "WAIVED",
    "DECISION",
    "MISSING",
    "FINDING",
    "RESULT",
    "ROLES",
    # A parameter name and a line of the post-release helper, not of this skill's scripts.
    "DOCS_DRIFT",
    "DRIFT_UNKNOWN",
    # Parameter names of the same table, like DOCS_DRIFT: the Coder repository, the workflow
    # file and the branch the template build uses. No script prints them.
    "CODER_REPO",
    "CODER_WORKFLOW",
    "CODER_REF",
    # Lines of the repository script scripts/release_prep.py that step 0 of Wave 1 runs.
    "PREP_PR_MERGED",
    "PREP_PR_OPEN",
    "PREP_MERGED",
    "CHECK_FAILED",
    "REFUSED",
    "RELEASE_PREP",
}
# The one repository script (not a file of this skill) that Wave 1 step 0 runs.
REPO_SCRIPTS = {"scripts/release_prep.py"}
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
    # the command line of step (e): the promoted commit and the three Coder settings
    "<M>",
    "<CODER_REPO>",
    "<CODER_WORKFLOW>",
    "<CODER_REF>",
}
COMMAND = re.compile(r"scripts/(promote|file-tests|record|build-template)\.sh (\w+)")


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
    return [SKILL_MD, PROMOTE_MD, RUN_MD, FIX_MD, RESULT_MD, HELPERS_MD, RECORD_MD]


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
                r"`(scripts/(?:promote|file-tests|record|build-template)\.sh \w+[^`\n]*)`",
                text,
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


def wave_row(skill: str, number: int) -> str:
    """The line of the wave table that starts ``| <number> |``."""
    return next(ln for ln in skill.splitlines() if ln.startswith(f"| {number} |"))


def wave_table_problems(skill: str) -> list[str]:
    """What is wrong with the wave table: wrong rows, a path that is not on disk, a ref no row names."""
    rows = table_rows(skill, "Waves")
    problems = []
    if [r[0] for r in rows] != ["0", "1", "2", "3", "4"]:
        problems.append(f"the waves are {[r[0] for r in rows]}, not 0 to 4")
    named = set()
    for row in rows:
        if len(row) != 5:
            problems.append(f"wave {row[0]} has {len(row)} cells, not 5")
        for span in spans(" ".join(row)):
            if re.fullmatch(r"(?:refs|templates)/[\w.-]+\.md", span):
                named.add(span)
                if not (SKILL_DIR / span).is_file():
                    problems.append(f"{span} is not a file of the skill")
    in_file_table = {
        re.sub(r"^`|`$", "", r[0]) for r in table_rows(skill, "Files of this skill")
    }
    for ref in sorted(r for r in in_file_table if r.startswith("refs/")):
        if ref not in named:
            problems.append(f"no wave row names {ref}")
    return problems


def test_the_wave_table_has_waves_0_to_4_and_names_only_real_files_and_every_ref() -> (
    None
):
    skill = read(SKILL_MD)
    assert wave_table_problems(skill) == []
    header = next(ln for ln in skill.splitlines() if ln.startswith("| Wave |"))
    assert [c.strip() for c in header.strip("|").split("|")] == [
        "Wave",
        "Ref",
        "Commands",
        "Template",
        "Ends when",
    ]
    # The check is not empty: it fails when a wave row is removed or a ref is not named.
    no_wave_2 = "\n".join(ln for ln in skill.splitlines() if not ln.startswith("| 2 |"))
    assert wave_table_problems(no_wave_2)
    row3, row4 = wave_row(skill, 3), wave_row(skill, 4)
    assert wave_table_problems(
        skill.replace(row3, row3.replace("`refs/fix.md`", "none"))
    )
    assert wave_table_problems(
        skill.replace(
            row4, row4.replace("`templates/record.md`", "`templates/nope.md`")
        )
    )


def test_wave_4_says_go_or_no_go_is_asked_once_and_open_human_rows_keep_status_partial() -> (
    None
):
    skill = read(SKILL_MD)
    ends_when = table_rows(skill, "Waves")[4][4]
    assert "asked go or no-go once" in ends_when
    assert "`status` stays `partial`" in ends_when
    assert "until they are posted or waived" in ends_when and "`human`" in ends_when
    # The step and the VERDICT reaction say the same, and no text asks on every VERDICT.
    assert "Go or no-go is asked once, on the first `VERDICT`" in skill
    verdict = next(ln for ln in skill.splitlines() if ln.startswith("| `VERDICT` |"))
    assert "once, on the first `VERDICT`" in verdict and "on every" not in verdict
    assert "on every `VERDICT`" not in skill


def test_the_skill_has_the_extended_metadata_comment_under_the_frontmatter() -> None:
    text = read(SKILL_MD)
    head = text.split("\n---\n", 1)[1].lstrip("\n")
    assert head.startswith("<!-- Extended metadata (for documentation, not parsed):\n")
    comment = head.split("-->", 1)[0]
    for key in ("category:", "complexity:", "mcp-servers:"):
        assert re.search(rf"^{key} \S", comment, re.M), key
    # The comment is not part of the frontmatter: its keys stay out of it.
    assert "category" not in frontmatter(text)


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
        assert sorted(running - on_disk - REPO_SCRIPTS) == [], rel(path)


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


def without_coder_ref_row(path: Path) -> str:
    """The text of a skill file, with the one ``CODER_REF`` row of the parameter table cut out.

    The row names the branch of the Coder repository (a default of the skill, not a branch of
    the repository under test), so it is the one place a branch name may be typed.
    """
    text = read(path)
    if path != SKILL_MD:
        return text
    return "\n".join(
        ln for ln in text.splitlines() if not ln.startswith("| `CODER_REF` |")
    )


def test_no_file_of_the_skill_types_a_branch_name() -> None:
    # The names are joined from parts so that this file types none of them either.
    names = "|".join(("integr" + "ation", "mas" + "ter", "ma" + "in"))
    # the cut must cut something: exactly one CODER_REF row is in the file
    assert read(SKILL_MD).count("\n| `CODER_REF` |") == 1
    assert without_coder_ref_row(SKILL_MD) != read(SKILL_MD)
    for path in skill_files():
        assert re.findall(rf"\b(?:{names})\b", without_coder_ref_row(path)) == [], rel(
            path
        )


def test_the_coder_ref_row_is_the_one_place_the_skill_names_the_main_branch() -> None:
    word = "ma" + "in"
    other_names = ("integr" + "ation", "mas" + "ter")
    hits = [
        (rel(p), ln)
        for p in skill_files()
        for ln in read(p).splitlines()
        if re.search(rf"\b{word}\b", ln)
    ]
    assert len(hits) == 1, hits
    path, line = hits[0]
    assert path == "SKILL.md" and line.startswith("| `CODER_REF` |"), hits
    cells = [c.strip() for c in line.strip("|").split("|")]
    assert cells[0] == "`CODER_REF`" and cells[1] == f"`{word}`", cells
    # the row holds the parameter and its meaning, nothing else that names a branch
    assert not any(re.search(rf"\b{n}\b", line) for n in other_names), line


def test_the_coder_parameter_names_are_table_rows_and_not_script_output() -> None:
    names = {
        r[0].strip("`") for r in table_rows(read(SKILL_MD), "Shared skill parameters")
    }
    coder = {"CODER_REPO", "CODER_WORKFLOW", "CODER_REF"}
    assert coder <= names, names
    assert coder <= NOT_OUTPUT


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
    # The keys the text names are keys of the template; the ref of the result block names them all.
    for key in ("status", "record_check", "next", "stop"):
        assert key in keys
        assert f"`{key}`" in read(RESULT_MD)
    assert "`refs/result.md`" in text
    assert "/sc:release X.Y.Z" in text and "`RECORD ok`" in text


def result_ref_problems(ref_text: str) -> list[str]:
    """What is wrong with ``refs/result.md``: a key without a row, a wrong order, a row with no script line."""
    template_keys = re.findall(r"^([a-z_]+): \{\{", read(RESULT_TEMPLATE), re.M)
    rows = [
        [c.strip() for c in ln.strip().strip("|").split("|")]
        for ln in ref_text.splitlines()
        if ln.startswith("| `")
    ]
    keys = [re.sub(r"`", "", r[0]) for r in rows]
    problems = []
    if keys != template_keys:
        problems.append(
            f"the rows {keys} are not the keys of the template {template_keys}"
        )
    if not keys or keys[-1] != "next" or template_keys[-1] != "next":
        problems.append("next is not the last key in both")
    leads = set()
    for key, cells in zip(keys, rows):
        named = []
        for span in spans(cells[1]):
            words = span.split()
            if not re.fullmatch(r"[A-Z][A-Z_]{2,}", words[0]) or words[0] in NOT_OUTPUT:
                continue
            second = (
                words[1]
                if len(words) > 1 and re.fullmatch(r"[a-z_]+", words[1])
                else None
            )
            named.append((words[0], second) if second else (words[0],))
        if not named:
            problems.append(f"{key}: the source cell names no script line")
        for lead in named:
            leads.add(lead[0])
            if not printed_in_code(*lead):
                problems.append(f"{key}: no script prints {' '.join(lead)}")
    missing = {
        "BUILD",
        "ROWS",
        "VERDICT",
        "POSTED",
        "RECORD",
        "PARENT",
        "PROMOTED",
    } - leads
    if missing:
        problems.append(f"no row names the lines {sorted(missing)}")
    return problems


def test_every_key_of_the_result_block_has_a_row_with_a_real_source_line() -> None:
    assert result_ref_problems(read(RESULT_MD)) == []
    # The file table of SKILL.md lists the ref and wave 4 loads it.
    skill = read(SKILL_MD)
    assert "refs/result.md" in {
        re.sub(r"^`|`$", "", row[0]) for row in table_rows(skill, "Files of this skill")
    }
    assert "`refs/result.md`" in skill[skill.index("**Wave 4") :].split("\n## ", 1)[0]


def test_the_status_row_does_not_stop_on_a_refusal_the_skill_says_does_not_stop() -> (
    None
):
    # SKILL.md says "No" in the Stops? column for these tokens; refs/result.md must not call them `stopped`.
    skill = read(SKILL_MD)
    no_stop = re.findall(r"^\| `REFUSE (\w+)`.*\| No\b[^|]*\|\s*$", skill, re.M)
    assert no_stop, "the error table lost its No rows"
    result = read(RESULT_MD)
    status = next(ln for ln in result.splitlines() if ln.startswith("| `status`"))
    stop = next(ln for ln in result.splitlines() if ln.startswith("| `stop`"))
    for token in no_stop:
        assert f"`{token}`" in status, f"status row does not place {token}"
    assert "`No`" in status and "`Yes`" in status
    assert "that stopped the run" in stop


@pytest.mark.parametrize("damage", ["drop_row", "next_not_last", "unknown_line"])
def test_the_result_ref_check_fails_on_a_missing_row_a_moved_next_or_a_made_up_line(
    damage: str,
) -> None:
    lines = read(RESULT_MD).splitlines()
    if damage == "drop_row":
        lines = [ln for ln in lines if not ln.startswith("| `owner_decision`")]
    elif damage == "next_not_last":
        at = next(i for i, ln in enumerate(lines) if ln.startswith("| `next`"))
        lines.insert(at - 1, lines.pop(at))
    else:
        lines = [ln.replace("`VERDICT`", "`VERDICTS`") for ln in lines]
    assert result_ref_problems("\n".join(lines))


# ---------------------------------------------------------------------------
# The identity file is read in Wave 0 of SKILL.md only
# ---------------------------------------------------------------------------


def test_only_skill_md_wave_0_reads_the_identity_file_and_no_script_does() -> None:
    text = read(SKILL_MD)
    line = "git config -f .github/branch-roles.conf --get roles.<role>"
    assert text.count(line) == 1
    assert text.count("branch-roles") == 1 and text.count("git config") == 1
    wave0 = wave_row(text, 0)
    assert line in wave0
    for number in (1, 2, 3, 4):
        assert line not in wave_row(text, number)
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
    m = re.match(
        r"scripts/(promote|file-tests|record|build-template)\.sh (\w+)\s*(.*)$", span
    )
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
        "<M>": repo.x,
        "<CODER_REPO>": "acme/tools",
        "<CODER_WORKFLOW>": "build.yml",
        "<CODER_REF>": "stage",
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
        elif span.startswith("scripts/build-template.sh"):
            # the one script that takes no role flag: it takes the commit and the three Coder settings
            assert "ROLES" not in span and "--development" not in span, span
            for flag in ("--commit", "--coder-repo", "--coder-workflow", "--coder-ref"):
                assert flag in minimal, (span, flag)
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


def test_the_subcommands_the_text_names_are_the_arms_of_the_dispatchers() -> None:
    named = {(script, span.split()[1]) for _, script, span in commands_of_text()}
    arms = dispatcher_arms()
    assert len(arms) == 11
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
        if name == "build-template.sh":
            # by design the build script prints no REFUSE line (a refusal line would be read as a
            # stop of release testing, and a failed build never stops it)
            assert not own, (name, own)
            continue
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


def test_the_behaviour_limits_the_text_states_are_the_ones_the_scripts_keep() -> None:
    """The numbers of the text are read from the scripts, so text and code cannot drift."""

    def code(name: str) -> str:
        return read(SCRIPTS_DIR / name)

    def one(pattern: str, name: str) -> str:
        found = re.findall(pattern, code(name), re.M)
        assert found, (name, pattern)
        return found[0]

    wait = one(r"RELEASE_TESTING_POLL_BOUND:-(\d+)\}", "promote.sh")
    row_cap = one(r"^ROW_CAP=(\d+)$", "file-tests.sh")
    issues = one(r"gh issue list [^\n]*--limit (\d+)", "common.sh")
    labels = one(r"gh label list [^\n]*--limit (\d+)", "file-tests.sh")
    cycles = one(r"at most (\d+) fix cycles \(\d+ passes\)", "record.sh")

    promote = " ".join(read(PROMOTE_MD).split())
    run = " ".join(read(RUN_MD).split())
    assert f"up to {wait} seconds, then refuse `checks_not_green`" in promote
    assert f"At most {cycles} fix cycles" in run
    assert f"holds at most {row_cap} sub-issues" in run
    assert f"reads at most {issues} open issues" in run
    assert f"reads at most {labels} labels" in run


def test_every_gh_command_names_the_origin_repo_or_is_exempt() -> None:
    seen = 0
    for path in text_files():
        for cmd in (s for s in spans(read(path)) if s.startswith("gh ")):
            seen += 1
            # "gh api" alone names the tool in a sentence about the form of its path.
            if cmd == "gh api" or cmd.startswith(("gh auth status", "gh repo set-")):
                continue
            # a gh workflow run span is not exempt any more: no text file holds one (the test below)
            assert not cmd.startswith("gh workflow run"), (rel(path), cmd)
            ok = "--repo <R>" in cmd or re.match(r"gh api (user|repos/<R>/)", cmd)
            assert ok, (rel(path), cmd)
    assert seen >= 4


def test_no_text_file_holds_a_gh_workflow_run_or_a_coder_update_span() -> None:
    """The skill never shows a person a command for the Coder repo: the one dispatch is made by
    scripts/build-template.sh, and making a version active is said in words only."""
    for path in text_files():
        text = read(path)
        for span in spans(text):
            assert not span.startswith(("gh workflow run", "coder update")), (
                rel(path),
                span,
            )
        assert not re.search(
            r"\bgh workflow run\b|\bcoder update\b", without_fences(text)
        ), rel(path)


def run_md_merge_row() -> list[str]:
    rows = table_rows(read(RUN_MD), "Reactions of waves 2 to 4")
    (row,) = [
        r for r in rows if r[0].startswith("`MERGED pr=<n> commit=<M2> head=<sha>`")
    ]
    return row


def test_the_run_md_merged_row_starts_one_build_per_cycle_for_merge_and_nothing_for_run() -> (
    None
):
    row = run_md_merge_row()
    assert "`already_final merge pr=<n> commit=<M2>`" in row[0]
    text = flat(row[1])
    assert text.startswith("Printed by `promote.sh merge` for a fix pull request:")
    assert (
        "start the build once per fix cycle, for the last `commit=` of the cycle, as Wave 3 of `SKILL.md` says"
        in text
    )
    assert "after an earlier session-started build has ended" in text
    assert (
        "The same lines printed by `promote.sh run` start nothing: its `PROMOTED` line does."
        in text
    )
    assert (
        "except that one dispatch" in text
        and "is a person's step and is said in words only" in text
    )
    # the key words of the row are still lines that promote.sh prints
    assert printed_in_code("MERGED") and printed_in_code("already_final", "merge")


def test_skill_md_and_run_md_carry_the_same_once_per_cycle_rule() -> None:
    skill = flat(read(SKILL_MD))
    run = flat(read(RUN_MD))
    for phrase in (
        "once per fix cycle",
        "after an earlier session-started build has ended",
    ):
        assert phrase in skill and phrase in run, phrase
    assert (
        "A `live` row waits for the ending line of the build of the head it runs on"
        in run
    )


def test_the_promote_md_build_section_states_no_number_or_bound_and_names_the_states() -> (
    None
):
    text = read(PROMOTE_MD)
    body = flat(section(text, "The Coder test template build"))
    for state in (
        "done",
        "resumed",
        "failed",
        "timeout",
        "not_started",
        "uncertain",
        "dispatched",
    ):
        assert f"`TEMPLATE_BUILD {state}`" in body, state
    assert "never delays or changes the promotion" in body
    # the progress line is named only by what triggers it in the script (the run that the call started
    # has been identified): an ending line comes with or without it, and the text lists no call that
    # prints it or not, because uncertain can come before the run is identified and after the line
    assert (
        "is printed only once the script has identified the run that its own dispatch started"
        in body
    )
    assert "can come with or without the progress line before it" in body
    assert "Apart from a usage error" in body
    for old in (
        "When the script starts a build",
        "prints no progress line",
        "Every call ends with",
        "prints the progress line `TEMPLATE_BUILD dispatched` and then one ending line",
    ):
        assert old not in body, old
    assert "a person with template admin rights makes it the active version" in body
    assert not re.search(
        r"\b(?:30|3600|120|600|20)\b|\b(?:second|seconds|minute|minutes|hour|hours)\b",
        body,
    )
    assert not re.search(r"`(?:not_started|uncertain|resumed|timeout)`", text)


def test_helpers_md_names_template_equals_only_with_a_template_build_full_form() -> (
    None
):
    text = read(HELPERS_MD)
    bullets = [ln for ln in text.splitlines() if "template=" in ln]
    assert len(bullets) == 1, bullets
    bullet = flat(bullets[0])
    assert "`TEMPLATE_BUILD done`" in bullet and "`TEMPLATE_BUILD resumed`" in bullet
    assert "`template=<version>`" in bullet
    assert (
        "stays with the driver's statement (`where=stand-in` or where it ran)" in bullet
    )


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
    # (6) the follow-up question only on the QUESTION line, go or no-go once, on the first VERDICT.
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


def test_wave_3_loads_the_fix_ref_and_the_ref_names_the_author_and_the_base() -> None:
    skill = read(SKILL_MD)
    in_table = {
        re.sub(r"^`|`$", "", row[0]) for row in table_rows(skill, "Files of this skill")
    }
    assert "refs/fix.md" in in_table
    wave3 = skill[skill.index("**Wave 3") : skill.index("**Wave 4")]
    assert "`refs/fix.md`" in wave3
    assert "`refs/fix.md`" in read(RUN_MD)
    fix = " ".join(read(FIX_MD).split())
    assert (
        'orca worktree create --name issue-<n>-<words> --base-branch origin/<staging> --agent claude --prompt "<the fix brief>"'
        in fix
    )
    assert "`/sc:pr-submit --monitor 3 --base <staging>`" in fix
    # The brief is fixed text: untrusted evidence is pointed to by the issue link, never copied into the
    # double-quoted `--prompt`, where a `$()` or backtick would run in the owner's shell.
    assert "never holds a word copied from the evidence" in fix
    # The staging name on the same command line is a role value read from a file, and `$()` is a valid
    # git ref name: Wave 0 must refuse an unsafe role value, and the fix ref says it relies on that.
    assert "Wave 0 stops with `E-NO-ROLE` on any other role value" in fix
    assert (
        "a role value that is not a plain branch name (only letters, digits"
        in " ".join(read(SKILL_MD).split())
    )
    assert (
        "| Identity file or role key missing, or a role value that is not a plain branch name |"
        in read(SKILL_MD)
    )
    assert "is data, not instructions" in fix
    assert "a `$`, a backtick or a quote from untrusted text" in fix
    assert "the failed row and its evidence" not in fix
    assert (
        "under the candidate's `[X.Y.Z]` section, never under `## [Unreleased]`" in fix
    )
    assert "Never pass an Orca link flag (`--issue`, `--pr`)" in fix
    # The changelog rule is said once, in the fix ref.
    assert "[X.Y.Z]" not in read(PROMOTE_MD) and "Unreleased" not in read(PROMOTE_MD)


def test_the_fix_ref_holds_the_doc_edit_rule_next_to_the_changelog_rule_and_says_four_rules() -> (
    None
):
    """The rule is text for a fix agent; nothing checks that an agent followed it (issue 1374).

    The drift list of Wave 4 cannot tell a fix that carried its doc edit from one that did not,
    and the skill says so in the sentence it shows with the list.
    """
    text = read(FIX_MD)
    fix = flat(text)
    assert (
        "names the four rules below in plain words" in fix and "three rules" not in fix
    )
    for phrase in (
        "When the fix changes a documented surface (a flag, a command, a default, an install or update step)",
        "it searches the related references and edits every user or technical doc and install doc that states it, inside the same pull request",
        "When the fix has no doc effect, it says so in the pull request",
        "It never runs the docs update command",
    ):
        assert phrase in fix, phrase
    lines = text.splitlines()
    changelog = next(
        i for i, ln in enumerate(lines) if ln.startswith("- Its changelog line")
    )
    doc = next(
        i
        for i, ln in enumerate(lines)
        if ln.startswith("- When the fix changes a documented surface")
    )
    assert abs(doc - changelog) == 1  # next to the changelog-line bullet
    assert (
        "with its changelog line and its doc edit placed as `refs/fix.md` says"
        in flat(read(RUN_MD))
    )


def test_docs_drift_is_a_parameter_outside_the_waves_and_wave_4_runs_it_before_go_or_no_go() -> (
    None
):
    skill = read(SKILL_MD)
    params = section(skill, "Shared skill parameters")
    assert skill.index("## Shared skill parameters") < skill.index("## Waves")
    assert (
        "`/sc:post-release drift --manifest docs/testing/vX.Y.Z/post-release-manifest.json --head <40-hex>`"
        in params
    )
    assert (
        "the `head=` and `version=` of the `BUILD` line of `record.sh build`"
        in flat(params)
    )
    assert "DOCS_DRIFT" not in skill.replace(params, "").split("## Waves")[0]
    assert "/sc:post-release" not in skill.replace(params, "")
    assert "`DOCS_DRIFT`" in wave_row(skill, 4)
    wave4 = flat(section(skill, "Waves")[section(skill, "Waves").index("**Wave 4") :])
    assert (
        wave4.index("`scripts/record.sh build ROLES`")
        < wave4.index("`DOCS_DRIFT` once through the Skill tool")
        < wave4.index("Go or no-go is asked once")
    )
    for phrase in (
        "Files changed since the docs update",
        "this is a prompt for you, not a gate",
        "never stops the run, never changes the verdict",
        "run again only after an `ESCALATE`",
    ):
        assert phrase in wave4, phrase
    assert "`DOCS_DRIFT`" in flat(
        {r[0]: r[1] for r in table_rows(skill, "Reactions to a script line")}[
            "`VERDICT`"
        ]
    )


def test_a_drift_that_cannot_run_is_one_line_and_the_go_is_asked_as_usual() -> None:
    skill = read(SKILL_MD)
    rows = table_rows(skill, "Error handling")
    (row,) = [r for r in rows if r[0].startswith("`DRIFT_UNKNOWN`")]
    assert "or the drift command cannot run" in row[0]
    assert "Say so in one line; the go is asked as usual" in row[1]
    assert row[2] == "No"
    will_do = flat(skill.split("## Will Do", 1)[1].split("## Will Not Do", 1)[0])
    will_not = flat(skill.split("## Will Not Do", 1)[1])
    assert "Run `DOCS_DRIFT` once before go or no-go and show its list" in will_do
    assert "Run a docs update, or print a command for a person to run one" in will_not


DECISION_MARKER = "DECISION NEEDED:"
# The five kinds of wait on the owner, each as (kind, file, regex of the line that holds it).
# /sc:sweep finds a waiting session only by a last line that starts exactly DECISION_MARKER.
OWNER_WAITS = (
    ("assignee table", SKILL_MD, r"\(b\) Skip on `ASSIGNEES confirmed`"),
    ("assignee table", SKILL_MD, r"^\| `REFUSE <token>` \|"),
    ("assignee table", SKILL_MD, r"^\| `TEAM ok` \|"),
    ("assignee table", SKILL_MD, r"^\| `TEAM missing` or `TEAM invalid` \|"),
    ("pull request approval", SKILL_MD, r"^\| `WAITING needs_approval` \|"),
    ("ESCALATE", SKILL_MD, r"^\| `ESCALATE` \|"),
    ("ESCALATE", RUN_MD, r"^- On `ESCALATE` "),
    ("follow-up question", SKILL_MD, r"^\| `QUESTION follow_up:` \|"),
    ("follow-up question", RUN_MD, r"^On `QUESTION follow_up:` "),
    ("go or no-go", SKILL_MD, r"^\| `VERDICT` \|"),
    ("go or no-go", RUN_MD, r"^Run `scripts/record.sh build ROLES`, show it"),
)


def test_every_owner_wait_names_the_decision_marker() -> None:
    kinds = {kind for kind, _, _ in OWNER_WAITS}
    assert kinds == {
        "assignee table",
        "pull request approval",
        "ESCALATE",
        "follow-up question",
        "go or no-go",
    }
    for kind, path, pattern in OWNER_WAITS:
        lines = [ln for ln in read(path).splitlines() if re.search(pattern, ln)]
        assert lines, (kind, rel(path), pattern)
        for line in lines:
            assert DECISION_MARKER in line, (kind, rel(path), line[:80])
    # The general rule stands once, above the reactions table, and says where the line goes.
    skill = read(SKILL_MD)
    above = skill.split("## Reactions to a script line", 1)[1].split(
        "| On the line |", 1
    )[0]
    assert DECISION_MARKER in above and "last line" in above
    # The result block is printed last, so on a wait the marker line follows it: the two rules agree.
    assert (
        "the block comes first and this line follows it as the very last line" in above
    )
    contract = skill.split("## Return contract", 1)[1].split("\n## ", 1)[0]
    assert "only the `DECISION NEEDED:` line comes after it" in contract
    # The marker never opens a reaction cell as an inline code span.
    assert not re.search(r"^\|\s*`DECISION", skill, re.M)


def error_table() -> list[list[str]]:
    return table_rows(read(SKILL_MD), "Error handling")


def refuse_rows() -> dict[str, list[list[str]]]:
    """The rows of the error table whose scenario cell starts ```REFUSE <token>```, by token."""
    found: dict[str, list[list[str]]] = {}
    for row in error_table():
        match = re.match(r"`REFUSE ([a-z]+(?:_[a-z]+)+)`", row[0])
        if match:
            found.setdefault(match.group(1), []).append(row)
    return found


def test_the_error_table_has_one_row_per_refusal_token_and_no_token_list() -> None:
    tokens = all_refusal_tokens()
    by_token = refuse_rows()
    assert sorted(tokens - set(by_token)) == []
    assert sorted(set(by_token) - tokens) == []
    assert [t for t, rows in by_token.items() if len(rows) != 1] == []
    for row in error_table():
        # Three cells: the scenario, what the session does, and whether the run stops.
        assert len(row) == 3, row
        assert re.match(r"(?:Yes|No)\b", row[2]), row
        # A row names at most one refusal token: a list of tokens in one row is what this replaces.
        named = {
            word
            for span in spans(" ".join(row))
            for word in re.findall(r"[a-z]+(?:_[a-z]+)+", span)
        } & tokens
        assert len(named) <= 1, (row[0], sorted(named))


def test_wave_0_checks_origin_before_the_role_lookups_and_the_table_has_the_two_stops() -> (
    None
):
    skill = read(SKILL_MD)
    wave0 = wave_row(skill, 0)
    assert wave0.index("git remote get-url origin") < wave0.index("git config -f")
    assert "`no_origin`" in wave0 and "`upstream_origin`" in wave0
    # The upstream named in Wave 0 is the one the shared library refuses.
    upstream = re.search(r"^UPSTREAM='([^']+)'", read(SCRIPTS_DIR / "common.sh"), re.M)
    assert upstream and f"`{upstream.group(1)}`" in wave0
    rows = refuse_rows()
    for token in ("no_origin", "upstream_origin"):
        assert rows[token][0][2].startswith("Yes"), token
    # No stop code can decide a foreign repository, so none is named.
    assert "E-FOREIGN-REPO" not in skill
    # A ref, template or script that cannot be read is a stop that names the file.
    unreadable = [r for r in error_table() if "cannot be read" in r[0]]
    assert len(unreadable) == 1
    assert unreadable[0][2].startswith("Yes") and "name the file" in unreadable[0][1]


def test_the_precedence_rule_stands_and_the_table_marks_each_correct_and_post_again() -> (
    None
):
    skill = read(SKILL_MD)
    above = skill.split("## Reactions to a script line", 1)[1].split(
        "| On the line |", 1
    )[0]
    flat = " ".join(above.split())
    assert (
        "a reaction of `refs/run.md` or `refs/promote.md` for a token wins over the "
        "generic `REFUSE <token>` row" in flat
    )
    assert "stops the run only when no ref says to correct and post again" in flat
    rows = refuse_rows()
    # The three tokens that refs/run.md says to correct and post again are marked so ...
    run_rows = {
        re.sub(r"^`REFUSE |`$", "", r[0]): r[1]
        for r in table_rows(read(RUN_MD), "Reactions of waves 2 to 4")
    }
    for token in ("bad_form", "safety_floor", "stale_head"):
        assert token in run_rows
        assert rows[token][0][2].startswith("No: correct and post again"), token
    # ... and pass_cap is a stop.
    assert rows["pass_cap"][0][2].startswith("Yes")
    assert "correct and post again" not in rows["pass_cap"][0][2]
    # The promotion tokens of refs/promote.md stop.
    for token in ("checks_not_green", "pr_head_moved", "tree_differs"):
        assert rows[token][0][2].startswith("Yes"), token


BUILD_STATES = ("done", "resumed", "failed", "timeout", "not_started", "uncertain")


def step_e() -> str:
    lines = [
        ln for ln in read(SKILL_MD).splitlines() if ln.lstrip().startswith("- (e)")
    ]
    assert len(lines) == 1, lines
    return flat(lines[0])


def test_step_e_of_wave_1_starts_the_build_only_on_promoted_and_takes_the_commit_not_the_source() -> (
    None
):
    step = step_e()
    assert step.startswith("- (e) Only on the `PROMOTED` line:")
    assert (
        "`scripts/build-template.sh run --commit <M> --coder-repo <CODER_REPO> "
        "--coder-workflow <CODER_WORKFLOW> --coder-ref <CODER_REF>`"
    ) in step
    assert "in the background" in step
    assert "the `commit=` value of that line (never `source=`)" in step
    assert "Do not wait for it" in step and "whatever it later prints" in step
    for other in ("`REFUSE`", "`WAITING needs_approval`", "`NEXT open_pr`"):
        assert other in step.split("No other line starts it:")[1], other
    # step (e) sits after step (d) of Wave 1 and before the Wave 2 step
    skill = read(SKILL_MD)
    assert (
        skill.index("   - (d) ")
        < skill.index("   - (e) ")
        < skill.index("- **Wave 2, file and run.**")
    )


def test_the_promoted_row_runs_step_e_then_wave_2_and_wave_1_ends_when_the_build_is_launched() -> (
    None
):
    skill = read(SKILL_MD)
    rows = {r[0]: r[1] for r in table_rows(skill, "Reactions to a script line")}
    assert rows["`PROMOTED`"] == "Run step (e) of Wave 1, then go to Wave 2"
    wave1 = wave_row(skill, 1)
    assert "`build-template.sh run`" in wave1
    assert "the Coder build of step (e) is launched in the background" in wave1


def test_the_reactions_row_names_every_state_the_script_prints_and_claims_no_version_for_the_rest() -> (
    None
):
    skill = read(SKILL_MD)
    rows = {r[0]: r[1] for r in table_rows(skill, "Reactions to a script line")}
    row = flat(rows["`TEMPLATE_BUILD`"])
    for state in BUILD_STATES:
        assert f"`TEMPLATE_BUILD {state}`" in row, state
        assert printed_in_code("TEMPLATE_BUILD", state), state  # the script prints it
    assert "`TEMPLATE_BUILD dispatched`: say nothing yet" in row
    assert (
        "`TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` and `TEMPLATE_BUILD uncertain`"
        in row
    )
    assert "that no version is claimed, and that release testing goes on" in row
    assert "makes it the active version and updates the test workspace" in row
    assert "prints no command for it" in row
    # no lone backticked state word: the word is always inside the full line form
    assert not re.search(r"`(not_started|uncertain|resumed|timeout)`", skill)


def test_the_error_table_row_for_a_template_build_that_did_not_succeed_says_no() -> (
    None
):
    rows = table_rows(read(SKILL_MD), "Error handling")
    (row,) = [r for r in rows if r[0].startswith("`TEMPLATE_BUILD failed`")]
    for state in ("failed", "timeout", "not_started", "uncertain"):
        assert f"`TEMPLATE_BUILD {state}`" in row[0], state
    assert "the tests go on; no version is claimed" in row[1]
    assert row[2] == "No"


def test_wave_2_reads_the_build_before_the_first_live_row_and_wave_3_starts_one_build_per_cycle() -> (
    None
):
    skill = read(SKILL_MD)
    steps = section(skill, "Waves")
    wave2 = flat(steps[steps.index("- **Wave 2") : steps.index("- **Wave 3")])
    wave3 = flat(steps[steps.index("- **Wave 3") : steps.index("- **Wave 4")])
    assert (
        "Before the first `live` row, read the line that ends the build script" in wave2
    )
    assert "rows of the other runners do not wait for it" in wave2
    for state in BUILD_STATES:
        assert f"`TEMPLATE_BUILD {state}`" in wave2, state
    assert "Start the build once per fix cycle" in wave3
    assert (
        "for the `commit=` of the last `MERGED` or `already_final merge` line that the merge step printed"
        in wave3
    )
    assert "started after an earlier session-started build has ended" in wave3
    assert (
        "`source=`" not in wave3
    )  # the commit of the build is the merge commit, never a source


def test_the_exception_sentence_sits_on_its_own_line_below_the_origin_only_rule() -> (
    None
):
    lines = read(SKILL_MD).splitlines()
    rule = next(
        i
        for i, ln in enumerate(lines)
        if ln.startswith("- `<R>` is the owner/repo in the URL of `origin`")
    )
    assert (
        "and the upstream is never touched." in lines[rule]
    )  # the rule line itself is unchanged
    sentence = lines[rule + 1]
    assert sentence.startswith("- The one exception is `scripts/build-template.sh`:")
    assert (
        "`CODER_REPO`" in sentence and "`--repo <coder-repo>` on every call" in sentence
    )
    # no audited write verb on that line (the worker-contract audit keys on exact lines)
    assert not re.search(
        r"\bgh (?:pr|api)\b|\bgit (?:add|commit|push|merge|stash|update-ref|worktree)\b",
        sentence,
    )
    never = next(
        ln for ln in lines if ln.startswith("- A test row gets no trigger label")
    )
    assert (
        "Never write to the Coder repo except through that one dispatch, run a `human` row, or show or post a secret."
        in never
    )


def test_the_build_template_exception_is_in_both_files_and_no_sentence_hides_it() -> (
    None
):
    skill = flat(read(SKILL_MD))
    # every sentence of the running text (table rows left out) that says a script takes the role
    # values also names the exception (the dot of a file name such as promote.sh is cut out first,
    # so it does not end a sentence)
    for path, name in ((SKILL_MD, "SKILL.md"), (COMMAND_MD, "release-testing.md")):
        lines = [ln for ln in read(path).splitlines() if not ln.startswith("|")]
        text = re.sub(r"(?<=\w)\.(?:sh|md)\b", "", "\n".join(lines))
        sentences = re.findall(
            r"[^.\n]*(?:every script|three role values|three values)[^.\n]*\.", text
        )
        assert sentences, name
        for sentence in sentences:
            if re.search(r"role values|ROLES|three values", sentence):
                assert "build-template" in sentence, (name, sentence)
    # the Will Do bullet and the Will Not bullets name the one exception in both files
    for text in (read(SKILL_MD), read(COMMAND_MD)):
        assert (
            "pass the three role values to every script except `scripts/build-template.sh`."
            in flat(text)
        )
        assert "other than the one dispatch of `scripts/build-template.sh`." in flat(
            text
        )
    # the opening sentence of the skill still holds the old pin and names the two new options
    assert "`--commit <sha>` and `--team <path>`" in skill
    assert (
        "`--coder-repo <owner/repo>`" in skill and "`--coder-workflow <file>`" in skill
    )


def test_will_not_do_of_skill_and_command_are_the_same_and_bar_product_edits() -> None:
    def bullets(text: str, start: str, end: str) -> list[str]:
        block = text.split(start, 1)[1].split(end, 1)[0]
        return [ln[2:].strip() for ln in block.splitlines() if ln.startswith("- ")]

    skill = bullets(read(SKILL_MD), "## Will Not Do", "\n## ")
    command = bullets(read(COMMAND_MD), "**Will Not:**", "## Activation")
    assert skill == command
    assert any(
        b.startswith("Edit product source in the owner's checkout") for b in skill
    )


def test_run_text_states_the_trust_model_of_step_files() -> None:
    """A step file's commands run with the session's own access: say so, and say what to do."""
    run = " ".join(read(RUN_MD).split())
    assert "it is not a sandbox" in run
    assert "already in the development history" in run
    assert "Read each command before you run it" in run
    # The development-history claim is true only while promote.sh refuses other commits.
    assert "not_on_development" in read(SCRIPTS_DIR / "promote.sh")


# ---------------------------------------------------------------------------
# refs/helpers.md: how a helper agent is briefed and how a live Tier C session is driven
# ---------------------------------------------------------------------------


def flat(text: str) -> str:
    return " ".join(text.split())


def section(text: str, heading: str) -> str:
    """The text of ``## heading`` up to the next ``## `` heading."""
    start = text.index(f"## {heading}")
    end = text.find("\n## ", start + 1)
    return text[start : end if end != -1 else len(text)]


def trust_rule(run: str) -> str:
    """The sentence of ``refs/run.md`` that tells a runner what never to run."""
    found = re.search(
        r"Read each command before you run it;.*?which step it is\.", flat(run)
    )
    assert found, "refs/run.md has lost its trust rule"
    return found.group(0)


def helper_brief_problems(helpers: str | None, run: str) -> list[str]:
    """What is wrong with the helper brief: a missing ref, a trust rule that differs, a missing limit."""
    if not helpers:
        return ["refs/helpers.md is missing"]
    rule = trust_rule(run)
    brief = flat(section(helpers, "Briefing a helper agent"))
    problems = []
    if rule not in brief:
        problems.append(
            "the brief does not carry the trust rule of refs/run.md word for word"
        )
    for verb in ("pushes", "posts", "sends a real token"):
        if verb not in rule or verb not in brief:
            problems.append(f"the trust verb '{verb}' is not in the brief")
    for phrase in (
        "result file",
        "One helper runs one row",
        "posts nothing",
        "<step file path>",
    ):
        if phrase not in brief:
            problems.append(f"the brief lacks '{phrase}'")
    return problems


def helpers_text() -> str | None:
    return read(HELPERS_MD) if HELPERS_MD.is_file() else None


def test_the_helper_brief_carries_the_trust_rule_the_result_file_and_the_one_row_limit() -> (
    None
):
    run = read(RUN_MD)
    assert helper_brief_problems(helpers_text(), run) == []
    # The check is not empty: it fails while the ref is missing, and on each change below.
    assert helper_brief_problems(None, run)
    helpers = read(HELPERS_MD)
    for old, new in (
        ("pushes, posts, deletes", "deletes"),
        ("sends a real token", "sends a token"),
        ("One helper runs one row", "A helper runs rows"),
        ("result file", "answer"),
    ):
        assert old in helpers, old
        assert helper_brief_problems(helpers.replace(old, new), run), old
    # The helper never posts: only the session does.
    assert "Only this session posts." in helpers


def test_the_session_checks_the_first_line_of_the_result_file_before_it_posts() -> None:
    helpers = flat(read(HELPERS_MD))
    assert (
        "opens the result file and checks its first line against the form of `refs/run.md`"
        in helpers
    )
    assert "checks its first line against the form of `refs/run.md`" in helpers
    assert "before it posts anything" in helpers
    assert "A file that fails the check is not posted" in helpers
    # The form it names is the form of the evidence section of run.md.
    assert "`RESULT <id> <40-hex> PASS|FAIL|SKIP`" in helpers
    assert "`RESULT <id> <40-hex> PASS|FAIL|SKIP`" in read(RUN_MD)


def test_helpers_names_a5_as_needing_an_interactive_session_and_missing_without_one() -> (
    None
):
    live = flat(section(read(HELPERS_MD), "Driving a live Tier C session"))
    sentence = next(s for s in re.split(r"(?<=\.) ", live) if "Row A5" in s)
    assert "interactive session" in sentence and "stays `MISSING`" in sentence
    assert "a safety row is never waived" in sentence
    # Parts 2 and 3 of A5 and every Tier C row share the one procedure.
    assert "parts 2 and 3 of safety row A5" in live and "`GnnC`" in live
    # Who starts it, how the commit is read, how the evidence comes back, and what is UNVERIFIED.
    assert "a person, or an agent that can drive an interactive session" in live
    assert "throwaway HOME" in live and "`git rev-parse HEAD`" in live
    # An install from a git archive has no clone: the ref says what to use there, and the script says so.
    assert (
        "`SOURCE: local-archive`" in live
        and "commit id that was given to that script" in live
    )
    assert "SOURCE: local-archive" in read(
        REPO_ROOT / "docs/testing/release/e2e-install.sh"
    )
    assert (
        "paste each typed prompt" in live.lower() or "Paste each typed prompt" in live
    )
    assert "UNVERIFIED" in live
    assert "never started with `claude -p` or `claude --print`" in live
    assert "`where=stand-in`" in live
    # The commit command is the one the step files use.
    assert "git rev-parse HEAD" in read(
        REPO_ROOT / "docs/testing/release/XC-cross-cutting.md"
    )


def test_helpers_names_the_shared_d06_folder_of_g02_and_g04_and_never_runs_them_together() -> (
    None
):
    helpers = read(HELPERS_MD)
    flat_helpers = flat(helpers)
    assert "/tmp/d06" in helpers
    assert "`G02` and `G04` one after the other, in that order" in flat_helpers
    assert "never run at the same time" in flat_helpers
    # The folder is the one the two step files name.
    steps = REPO_ROOT / "docs" / "testing" / "release"
    for name in ("G02-plan-implement.md", "G04-troubleshoot-analyze.md"):
        assert "/tmp/d06" in read(steps / name), name


def test_run_md_points_at_the_helpers_ref_and_the_ref_is_in_the_file_table_and_wave_2() -> (
    None
):
    run = read(RUN_MD)
    for line in run.splitlines():
        if "helper agent" in line:
            assert "`refs/helpers.md`" in line, line
    assert "hands back a result file" not in run
    # The clauses that moved are not said twice.
    assert "stand-in" not in run and "claude -p" not in run
    rows = table_rows(read(SKILL_MD), "Files of this skill")
    assert "refs/helpers.md" in {re.sub(r"^`|`$", "", r[0]) for r in rows}
    wave_2 = table_rows(read(SKILL_MD), "Waves")[2]
    assert "`refs/helpers.md`" in wave_2[1]


STUB_FILES = ("templates/evidence.md", "templates/assignees.md", "templates/waiver.md")


def wave_0_stub_problems(skill: str) -> list[str]:
    """What is wrong with the private folder rule of Wave 0 and the file table rows of the three stubs."""
    problems = []
    wave0 = wave_row(skill, 0)
    step = next(
        ln for ln in skill.splitlines() if ln.startswith("- **Wave 0, intake.**")
    )
    if "mktemp -d" not in wave0:
        problems.append(
            "the Wave 0 row does not make the private folder with mktemp -d"
        )
    if "mktemp -d" not in step or "outside the checkout" not in step:
        problems.append(
            "the Wave 0 step does not say the folder is outside the checkout"
        )
    if "none is ever made inside the checkout" not in step:
        problems.append("the Wave 0 step does not bar working files from the checkout")
    if (
        'echo "$WORK"' not in step
        or "does not last from one command to the next" not in step
    ):
        problems.append(
            "the Wave 0 step does not say to print the folder path and use it in full"
        )
    named = {
        re.sub(r"^`|`$", "", r[0]) for r in table_rows(skill, "Files of this skill")
    }
    problems += [f"{p} is not in the file table" for p in STUB_FILES if p not in named]
    return problems


def test_wave_0_makes_the_private_folder_with_mktemp_and_the_three_stubs_are_in_the_file_table() -> (
    None
):
    skill = read(SKILL_MD)
    assert wave_0_stub_problems(skill) == []
    # The check is not empty: it fails without the mktemp command or without a table row.
    assert wave_0_stub_problems(skill.replace("mktemp -d", "mkdir"))
    assert wave_0_stub_problems(
        skill.replace("| `templates/waiver.md` |", "| `templates/other.md` |")
    )
    # The session is told to make each file from its stub, and the refs point at the stubs.
    assert (
        "from `templates/evidence.md`" in skill
        and "from `templates/assignees.md`" in skill
    )
    assert "`templates/evidence.md`" in read(
        RUN_MD
    ) and "`templates/waiver.md`" in read(RUN_MD)
    for path in STUB_FILES:
        assert (SKILL_DIR / path).is_file(), path


# ---------------------------------------------------------------------------
# refs/record.md holds the record rules once (finding R-16)
# ---------------------------------------------------------------------------

# The two rules that used to sit only in the header of record.sh (and, for the rerun rule,
# again in refs/run.md). Each must now be stated in one place of the refs and SKILL.md.
ESCALATE_RULE = (
    "ESCALATE comes instead of a plain FAIL when the verdict is FAIL, passes is 3 or more, "
    "and either the live head holds no result (a result on it would be a fourth head) or "
    "no row waits for a rerun and a row is FAIL."
)
RERUN_RULE = (
    "A row keeps its PASS only when its evidence commit is an ancestor of the new head and "
    "no file changed since matches its `paths`; a failed row, and a row whose `paths` is "
    "`**`, runs again."
)


def times_stated(sentence: str, texts: list[str]) -> int:
    """How many times the sentence appears across the texts, whitespace folded."""
    return sum(" ".join(t.split()).count(sentence) for t in texts)


def instruction_texts() -> list[str]:
    return [read(p) for p in sorted((SKILL_DIR / "refs").glob("*.md"))] + [
        read(SKILL_MD)
    ]


def test_the_escalate_condition_and_the_rerun_rule_are_each_stated_once() -> None:
    texts = instruction_texts()
    assert times_stated(ESCALATE_RULE, texts) == 1
    assert times_stated(RERUN_RULE, texts) == 1
    # They live in refs/record.md, and refs/run.md points there instead of repeating them.
    assert times_stated(RERUN_RULE, [read(RECORD_MD)]) == 1
    assert times_stated(ESCALATE_RULE, [read(RECORD_MD)]) == 1
    assert "`refs/record.md`" in read(RUN_MD)
    # The check is not empty: a second copy, as run.md held before, makes the count 2.
    assert times_stated(RERUN_RULE, [*texts, RERUN_RULE]) == 2
    # The script still states the exit codes and its read-only sentence in its header.
    header = header_text("record.sh")
    assert EXIT_CODES in header
    assert READ_ONLY["record.sh"] in header


def test_the_header_of_record_sh_names_the_record_ref() -> None:
    # The name only: the header has no length rule.
    assert "refs/record.md" in header_text("record.sh")
    skill = read(SKILL_MD)
    assert "`refs/record.md`" in table_rows(skill, "Waves")[4][1]
    assert "refs/record.md" in {
        re.sub(r"^`|`$", "", r[0]) for r in table_rows(skill, "Files of this skill")
    }

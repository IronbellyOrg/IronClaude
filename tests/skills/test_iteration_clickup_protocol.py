"""Static checks of the sc-iteration-clickup-protocol skill folder. Nothing here runs the driver or touches ClickUp."""

import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = ROOT / "src" / "superclaude" / "skills" / "sc-iteration-clickup-protocol"
SKILL = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
WIDE_DASH = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")


def files():
    return sorted(
        p.relative_to(SKILL_DIR).as_posix()
        for p in SKILL_DIR.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts and p.name != "SKILL.md"
    )


def listed():
    """Every path the Files table of SKILL.md names."""
    table = SKILL.split("## Files of this skill")[1].split("\n## ")[0]
    return sorted(set(re.findall(r"`((?:refs|scripts|templates)/[^`]+)`", table)))


def test_the_skill_names_itself_and_has_the_three_required_headings():
    assert SKILL.startswith("---\nname: sc:iteration-clickup-protocol\n")
    tools = SKILL.split("\n---\n")[0].split("allowed-tools:")[1].splitlines()[0]
    # the session reads untrusted story titles: Bash starts only the driver by absolute path, Edit only texts.md
    assert "python *" not in tools and "Edit(//**/texts.md)" in tools
    assert "Edit," not in tools
    verbs = set(re.findall(r'iterclick\.py"? (\w+) \*\)', tools))
    # apply is the only verb that writes to ClickUp: it is left out so the person is asked before it runs
    assert verbs == {"intake", "read", "derive", "texts", "preview", "resume"}
    for heading in ("Error handling", "Will Do", "Will Not Do"):
        assert f"\n## {heading}\n" in SKILL


def test_every_file_of_the_skill_is_listed_and_every_listed_file_exists():
    assert listed() == files()


def test_nothing_in_the_skill_says_a_built_part_is_not_built_and_no_wide_dash_is_used():
    for path in [
        SKILL_DIR / "SKILL.md",
        *(SKILL_DIR / n for n in files() if n.endswith(".md")),
    ]:
        text = path.read_text(encoding="utf-8").casefold()
        assert "not built" not in text and "read only in this version" not in text, (
            path.name
        )
        assert not WIDE_DASH.search(text), path.name


def test_no_installed_primitive_names_a_source_tree_path():
    for path in [SKILL_DIR / n for n in files() if n.endswith((".md", ".py"))] + [
        SKILL_DIR / "SKILL.md"
    ]:
        assert "src/superclaude" not in path.read_text(encoding="utf-8"), path.name


def test_every_script_imports_only_the_standard_library_and_its_own_lib():
    allowed = set(sys.stdlib_module_names) | {"lib"}
    for name in files():
        if not name.endswith(".py"):
            continue
        for node in ast.walk(ast.parse((SKILL_DIR / name).read_text(encoding="utf-8"))):
            if isinstance(node, ast.Import):
                modules = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and not node.level:
                modules = [node.module or ""]
            else:
                modules = []
            for module in modules:
                assert module.split(".")[0] in allowed, f"{name} imports {module}"


def test_the_environment_is_read_only_in_the_client_and_no_delete_can_be_sent():
    for name in files():
        if name.endswith(".py") and name != "scripts/lib/clickup_api.py":
            text = (SKILL_DIR / name).read_text(encoding="utf-8")
            assert "os.environ" not in text and "getenv(" not in text, name
    client = (SKILL_DIR / "scripts/lib/clickup_api.py").read_text(encoding="utf-8")
    assert 'METHODS = frozenset({"GET", "POST", "PUT"})' in client


def test_the_headers_and_the_skill_say_the_checks_do_not_prove_an_approval():
    skills = Path(__file__).resolve().parents[2] / "src/superclaude/skills"
    planning = skills / "sc-iteration-plan-protocol/scripts"
    clickup = skills / "sc-iteration-clickup-protocol"
    for path in (
        clickup / "scripts/iterclick.py",
        planning / "iterplan.py",
        planning / "lib/rulings.py",
        planning / "lib/brief.py",
    ):
        doc = " ".join(ast.get_docstring(ast.parse(path.read_text("utf-8"))).split())
        assert "do not prove that a person approved" in doc, path.name
    text = (clickup / "SKILL.md").read_text("utf-8")
    assert "do not prove that a person approved" in text

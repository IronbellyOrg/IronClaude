"""Pin the saved-reviewer-prompt rules of the sc-implement-protocol refs.

Rule A: the comparison of a saved prompt with the reviewer template is stated once,
        in "## FINAL derived test", and a difference only in blank lines or trailing
        whitespace is a note.
Rule B: a defective saved prompt is recovered by a template-exact re-review and an
        unchanged move to superseded-prompts/, started from step 6 of the archive gate.
The plugin copy of each ref must stay byte-identical to the source copy.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pytest

from tests.evidence.cli_repo import repo_fixture  # noqa: F401  (``repo``)

_REPO = Path(__file__).resolve().parents[2]
_SRC = _REPO / "src/superclaude/skills/sc-implement-protocol/refs"
_PLUGIN = _REPO / "plugins/superclaude/skills/sc-implement-protocol/refs"
_REFS = ("qa.md", "ledger.md", "managed-workspace.md", "retry.md")


def _read(root: Path, name: str) -> str:
    return (root / name).read_text(encoding="utf-8")


@pytest.fixture(params=[_SRC, _PLUGIN], ids=["src", "plugin"])
def root(request) -> Path:
    return request.param


def test_old_when_they_differ_wording_is_gone(root):
    assert "when they differ" not in _read(root, "qa.md")


@pytest.mark.parametrize(
    "phrase",
    [
        "differs only in blank lines or trailing whitespace",
        "after the start-sha header",
        "### Defective saved prompt (recovery)",
        "next unused `j` of the same `k`",
        "appends the task's `complete` line again",
        "moved unchanged",
        "In a legacy run",
        "is not a confirmed blocker",
        "is an unfinished re-review",
        "after the `FINAL:` line that flagged the prompt",
        "so the blocker never reaches the retry ladder",
        "must be a real directory, not a symlink",
        "a file move that never replaces an existing file",
        "superseded-prompts/T<id>-prompt-<k>-<j>.md",
        "elides each non-empty slot body to one line",
        "is slot content for that comparison",
        "(the `argv:` to `raw:` lines) is not compared with the template",
        "only when its hash matches",
        "`redactions=0`",
        "its original provenance is verified",
        "builds a new template-exact prompt",
        "first runs `superclaude evidence check --files`",
    ],
)
def test_qa_has_rule_wording(root, phrase):
    assert phrase in _read(root, "qa.md"), phrase


def test_ledger_has_re_review_complete_line_section(root):
    assert "## Re-review complete line" in _read(root, "ledger.md")


def test_step_six_of_the_archive_gate_starts_the_recovery(root):
    lines = [
        line
        for line in _read(root, "managed-workspace.md").splitlines()
        if line.startswith("6. `pass` → run the helper")
    ]
    assert len(lines) == 1
    assert "every `issues` item of the FINAL concerns a saved prompt" in lines[0]
    assert "`issues` → STOP `E-ARCHIVE-BLOCKED`" in lines[0]


def test_managed_workspace_names_superseded_prompts(root):
    assert "superseded-prompts/" in _read(root, "managed-workspace.md")


def test_managed_workspace_says_the_helper_refuses_a_symlinked_folder(root):
    text = _read(root, "managed-workspace.md")
    assert (
        "the folder must be a real directory: the helper refuses a symlink there"
        in text
    )


def test_archive_helper_plugin_copy_is_byte_identical_to_source():
    src = _SRC.parent / "scripts/archive_workspace.py"
    plugin = _PLUGIN.parent / "scripts/archive_workspace.py"
    assert src.read_bytes() == plugin.read_bytes()


@pytest.mark.parametrize("name", _REFS)
def test_plugin_copy_is_byte_identical_to_source(name):
    assert (_SRC / name).read_bytes() == (_PLUGIN / name).read_bytes(), name


SHA = "0123456789abcdef0123456789abcdef01234567"


def _template() -> str:
    text = _read(_SRC, "qa.md")
    start = text.index("Review one task for spec compliance.\n")
    return text[start : text.index("\n```", start)]


def _outside_slots(saved: str) -> list[str]:
    """Drop the start-sha line, the header block through ``raw:`` and the slots."""
    lines = saved.split("\n")[1:]
    if lines[0].startswith("argv: "):
        lines = lines[
            1 + next(i for i, x in enumerate(lines) if x.startswith("raw: ")) :
        ]
    return _plain([re.sub(r"<<slot elided: [^>]*>>", "", line) for line in lines])


def _plain(lines: list[str]) -> list[str]:
    return [line.rstrip() for line in lines if line.strip()]


def _save_prompt(repo, name: str, diff: str) -> tuple[str, str]:  # noqa: F811
    """Write the whole prompt, then run the command of qa.md on it, as worded."""
    slots = {
        "task_brief": "## Task 4\n\nDo it.",
        "global_constraints": "none",
        "start_sha": SHA,
        "diff": diff,
    }
    prompt = re.sub(r"\{(\w+)\}", lambda m: slots.get(m[1], ""), _template())
    path = f".dev/implement/s/retries/T4/{name}"
    repo.write(path, f"{SHA}\n{prompt}\n")
    (line,) = [
        x.strip()
        for x in _read(_SRC, "qa.md").splitlines()
        if x.strip().startswith("superclaude evidence capture")
    ]
    words = line.replace("<prompt.md>", path).replace("<owner>", "s").split()[2:]
    done = repo.run(*[word.strip('"') for word in words])
    assert done.exit_code == 0, done.output
    return (repo.path / path).read_text(), f"{SHA}\n{prompt}\n"


def test_an_elided_saved_prompt_passes_the_template_comparison(repo):  # noqa: F811
    diff = "\n".join(f"+line {n}" for n in range(3000))
    saved, whole = _save_prompt(repo, "prompt-1-1.md", diff)
    lines = saved.split("\n")
    assert lines[0] == SHA and lines[1].startswith("argv: ")
    assert len(lines) < 60 and "+line 2999" not in saved
    assert "Diff against the start snapshot: <<slot elided: name=diff " in saved
    assert _outside_slots(saved) == _plain(
        re.sub(r"\{\w+\}", "", _template()).split("\n")
    )
    # A changed template line is still a difference.
    assert _outside_slots(saved.replace("Require citations", "Cite")) != _outside_slots(
        saved
    )

    # What the resend rule reads: the spool copy is the prompt as it was built.
    raw = next(x for x in lines if x.startswith("raw: ")).split()
    assert "redactions=0" in raw and "complete: yes" in lines
    assert any(x.startswith("summary: kind=prompt ") for x in lines)
    digest = subprocess.run(
        ["sha256sum", raw[1]], cwd=repo.path, capture_output=True, text=True, check=True
    ).stdout.split()[0]
    assert raw[2] == f"sha256={digest}"
    assert (repo.path / raw[1]).read_text() == whole


def test_a_redacted_saved_prompt_is_not_resendable(repo):  # noqa: F811
    token = "gh" + "p_" + "a1B2" * 9
    saved, _ = _save_prompt(repo, "prompt-2-1.md", f"+token = {token}")
    assert token not in saved
    assert " redactions=1\n" in saved
